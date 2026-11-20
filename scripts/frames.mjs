// Semantic frame review: snapshot frame 0, every sync-map landing and the end card (or a regular
// time grid with --every SECONDS), draw the platform guards on each frame, and lint for marks that
// paint before their entrance. Local only: frames are never sent to a vision service.
//
// Guards protect ESSENTIAL content (speech captions, text, numbers, faces, logos, outcome marks),
// not the picture. Authors mark scenery with data-hg-layer="scenery"; an essential label nested in
// scenery carries data-hg-essential. Annotated films get a second capture with scenery hidden on a
// key colour, so nested labels stay measured and dark ink on hidden paper still registers. Without
// annotations the tool cannot tell scenery from essential content and says so (legacy/unknown).
// The bottom 500 px guard must stay quiet in every mode (low detail, no essential content).
// All findings are advisory review prompts, not proof of quality or of platform overlay safety.
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
import {spawnSync} from 'node:child_process';
import {lintEarlyMarks} from './early-marks.mjs';
import {stableReview,reviewFingerprint} from './review-inputs.mjs';
import {writeSheets} from './qa-sheets.mjs';
export {lintEarlyMarks} from './early-marks.mjs';
const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const require=createRequire(path.join(ROOT,'package.json'));
export const GUARDS={top:150,right:150,bottom:500,caption:[1160,1390]};
export const ESSENTIAL_KEY=[255,0,255];
export const LIMITS={intrusion:.002,bottom_detail:.01};

function regions(W,H){const sx=W/1080,sy=H/1920;return {top:[0,0,W,Math.round(GUARDS.top*sy)],right:[W-Math.round(GUARDS.right*sx),Math.round(GUARDS.top*sy),W,H-Math.round(GUARDS.bottom*sy)],bottom:[0,H-Math.round(GUARDS.bottom*sy),W,H]};}
async function pixels(file){const sharp=require('sharp');const {data,info}=await sharp(file).removeAlpha().raw().toBuffer({resolveWithObject:true});return {data,W:info.width,H:info.height};}

// Fraction of pixels inside each guard that differ clearly from a background colour.
export async function guardIntrusion(file,{background=[10,20,18],threshold=40}={}){
 const {data,W,H}=await pixels(file);const out={};
 for(const [name,[x0,y0,x1,y1]] of Object.entries(regions(W,H))){let n=0,hit=0;for(let y=y0;y<y1;y+=2)for(let x=x0;x<x1;x+=2){const i=(y*W+x)*3;n++;if(Math.max(Math.abs(data[i]-background[0]),Math.abs(data[i+1]-background[1]),Math.abs(data[i+2]-background[2]))>threshold)hit++;}out[name]=+(hit/n).toFixed(4);}
 return out;
}
// Essential content on the scenery-hidden capture: anything that is not the key colour.
export function essentialIntrusion(file){return guardIntrusion(file,{background:ESSENTIAL_KEY,threshold:60});}
// Local detail in the bottom guard of the full picture: a flat or softly graded floor passes;
// lines, text, texture and objects do not.
export async function bottomDetail(file,{step=3,threshold=24}={}){
 const {data,W,H}=await pixels(file);const [x0,y0,x1,y1]=regions(W,H).bottom;let n=0,hit=0;
 const d=(a,b)=>Math.max(Math.abs(data[a]-data[b]),Math.abs(data[a+1]-data[b+1]),Math.abs(data[a+2]-data[b+2]));
 for(let y=y0;y<y1-step;y+=2)for(let x=x0;x<x1-step;x+=2){const i=(y*W+x)*3;n++;if(d(i,i+step*3)>threshold||d(i,i+step*W*3)>threshold)hit++;}
 return +(hit/n).toFixed(4);
}

export function guardMode(html){return /data-hg-layer\s*=\s*["'][^"']*\bscenery\b/.test(html)?'annotated':'unannotated_legacy';}
// Hide scenery but keep essential descendants (CSS visibility can be re-enabled on a child) and
// replace every background with the key colour. Inactive HyperFrames clips use display:none, which
// this does not override. Do not hide essential labels with visibility; use opacity reveals.
export function isolateEssential(html){
 const key=`rgb(${ESSENTIAL_KEY.join(',')})`;
 const css=`<style id="hg-essential-isolation">html,body,#root,[data-composition-id]{background:${key}!important;background-image:none!important}`+
  `[data-hg-layer~="scenery"]{visibility:hidden!important}`+
  `[data-hg-layer~="scenery"] [data-hg-essential],[data-hg-layer~="scenery"] [data-hg-layer~="essential"]{visibility:visible!important}</style>`;
 return /<\/head>/i.test(html)?html.replace(/<\/head>/i,css+'</head>'):css+html;
}

export function landingTimes(events,duration,{settle=.6,minGap=1/30}={}){
 const sorted=[...events].filter(e=>Number.isFinite(e.visual_time_sec)&&e.visual_time_sec>=0).sort((a,b)=>a.visual_time_sec-b.visual_time_sec);
 const out=[{t:0,id:'frame-0',phase:'initial'}];
 sorted.forEach((e,i)=>{
  const start=e.visual_time_sec,next=sorted.slice(i+1).find(n=>n.visual_time_sec>start)?.visual_time_sec??duration;
  const end=Math.min(start+Math.max(.08,e.duration_sec??settle),Math.max(start,next-.04),duration);
  out.push({t:Math.max(0,start-.04),id:e.id+'-before',event:e.id,phase:'before'});
  out.push({t:start+Math.max(0,end-start)/2,id:e.id+'-during',event:e.id,phase:'during'});
  out.push({t:end,id:e.id,event:e.id,phase:'after'});
 });
 out.push({t:Math.max(0,duration-.3),id:'end-card',phase:'ending'});
 const result=[];
 for(const frame of out.sort((a,b)=>a.t-b.t)){
  frame.t=+frame.t.toFixed(3);
  if(frame.t<=duration&&(!result.length||frame.t-result.at(-1).t>=minGap))result.push(frame);
 }
 return result;
}
// Regular time grid: judges the whole sequence (travel, transitions, holds), not only settled landings.
export function regularTimes(duration,every){
 if(!(every>0))throw Error('--every needs a positive number of seconds.');
 const out=[];for(let t=0;t<duration-1e-6;t+=every)out.push({t:+t.toFixed(3),id:'t-'+t.toFixed(2),phase:'regular'});
 out.push({t:+Math.max(0,duration-.05).toFixed(3),id:'end',phase:'regular'});return out;
}

function snapshot(dir,times,raw,env){
 const cli=path.join(ROOT,'node_modules/hyperframes/dist/cli.js');
 const r=spawnSync(process.execPath,[cli,'snapshot','--at',times.map(x=>x.t).join(','),'--no-end','--describe','false','--output',raw],{cwd:dir,env,encoding:'utf8',maxBuffer:16*1024*1024});
 if(r.status!==0)throw Error('Snapshot failed: '+(r.stderr||r.stdout||'').slice(-800));
}
export async function pngList(raw,count){const index=f=>Number(/^frame-(\d+)/.exec(f)[1]);const pngs=(await fs.readdir(raw)).filter(f=>/^frame-\d+.*\.png$/.test(f)).sort((a,b)=>index(a)-index(b));if(pngs.length!==count)throw Error('Snapshot count differs from the planned review; do not infer a pass.');return pngs;}

// Temporary scenery-hidden copy: only regular project files. No QA/renders/dependencies, no
// credentials (.env*, .voice), no .git and no symlinks (which could point outside the project).
export function copyable(project,src,stat){
 const parts=path.relative(project,src).split(path.sep).filter(Boolean);
 if(stat?.isSymbolicLink())return false;
 return !parts.some(s=>['qa','renders','snapshots','node_modules','.hyperframes','.voice','.git'].includes(s)||s.startsWith('.env'));
}
async function isolatedCopy(project){
 const target=await fs.mkdtemp(path.join(os.tmpdir(),'hg-essential-'));
 await fs.cp(project,target,{recursive:true,verbatimSymlinks:true,filter:async src=>copyable(project,src,await fs.lstat(src))});
 async function walk(dir){for(const e of await fs.readdir(dir,{withFileTypes:true})){const f=path.join(dir,e.name);if(e.isDirectory())await walk(f);else if(e.name.endsWith('.html'))await fs.writeFile(f,isolateEssential(await fs.readFile(f,'utf8')));}}
 await walk(target);return target;
}

async function captureFrames(project,{settle=.6,from=0,to=Infinity,every}={}){
 const map=JSON.parse(await fs.readFile(path.join(project,'sync-map.json'),'utf8'));
 const html=await fs.readFile(path.join(project,'index.html'),'utf8');
 const state=await fs.readFile(path.join(project,'project-state.json'),'utf8').then(JSON.parse,e=>{if(e.code==='ENOENT')return {};throw e;});
 const {mediaLedgerErrors}=await import('./media-ledger-check.mjs');const mediaErrors=await mediaLedgerErrors(project,{required:Number(state.contract_version)>=4});if(mediaErrors.length)throw Error(mediaErrors.join(', '));
 const duration=Number(map.duration_sec??html.match(/data-composition-id="[^"]+"[^>]*data-duration="([\d.]+)"/)?.[1]);
 if(!Number.isFinite(duration))throw Error('sync-map.json needs duration_sec, or index.html a root data-duration.');
 const plan=every?'regular':'landings';
 const times=(every?regularTimes(duration,every):landingTimes(map.events||[],duration,{settle})).filter(x=>x.t>=from&&x.t<=to);
 if(!times.length)throw Error('No frames in the requested range.');
 const fingerprint=await reviewFingerprint(project);
 const suffix=(every?'-every-'+every+'s':'')+(from>0||to<duration?'-scope-'+from+'-'+Math.min(to,duration):'');
 const out=path.join(project,'qa','frames',fingerprint.slice(0,12)+suffix);await fs.rm(out,{recursive:true,force:true});await fs.mkdir(out,{recursive:true});
 const env={...process.env,HYPERFRAMES_NO_TELEMETRY:'1'};delete env.GEMINI_API_KEY;
 const ff=require('ffmpeg-static'),fp=require('ffprobe-static').path;env.PATH=[path.dirname(ff),path.dirname(fp),env.PATH].join(path.delimiter);
 const raw=path.join(out,'raw');snapshot(project,times,raw,env);const pngs=await pngList(raw,times.length);
 const mode=guardMode(html);let isoPngs=null;const isoRaw=path.join(out,'raw-essential');
 if(mode==='annotated'){const copy=await isolatedCopy(project);try{snapshot(copy,times,isoRaw,env);isoPngs=await pngList(isoRaw,times.length);}finally{await fs.rm(copy,{recursive:true,force:true});}}
 const g=GUARDS,box=(x,y,w,h,c)=>`drawbox=x=${x}:y=${y}:w=${w}:h=${h}:color=${c}:t=fill`;
 const overlay=[box(0,0,1080,g.top,'red@0.18'),box(1080-g.right,0,g.right,1920,'red@0.18'),box(0,1920-g.bottom,1080,g.bottom,'red@0.18'),`drawbox=x=0:y=${g.caption[0]}:w=1080:h=${g.caption[1]-g.caption[0]}:color=yellow@0.5:t=3`].join(',');
 const index=[],warnings=[];
 for(let i=0;i<pngs.length;i++){
  const frame=path.join(raw,pngs[i]),target=path.join(out,`${String(i).padStart(3,'0')}-${String(times[i]?.id||'frame').replace(/[^a-zA-Z0-9_.-]/g,'-')}.png`);
  const detail=await bottomDetail(frame);if(detail>LIMITS.bottom_detail)warnings.push({t:times[i].t,event:times[i].id,kind:'bottom_guard_not_quiet',guard:'bottom',fraction:detail});
  let essential=null,unclassified=null;
  if(isoPngs){essential=await essentialIntrusion(path.join(isoRaw,isoPngs[i]));for(const [name,f] of Object.entries(essential))if(f>LIMITS.intrusion)warnings.push({t:times[i].t,event:times[i].id,kind:'essential_in_guard',guard:name,fraction:f});}
  else{unclassified=await guardIntrusion(frame);for(const [name,f] of Object.entries(unclassified))if(f>LIMITS.intrusion)warnings.push({t:times[i].t,event:times[i].id,kind:'unclassified_in_guard',guard:name,fraction:f});}
  const annotated=spawnSync(ff,['-loglevel','error','-y','-i',frame,'-vf',overlay,target],{encoding:'utf8'});if(annotated.status!==0)throw Error('Guard overlay failed: '+(annotated.stderr||annotated.error?.message||''));
  index.push({file:path.relative(project,target),t:times[i]?.t,event:times[i]?.event||times[i]?.id,phase:times[i]?.phase,essential_intrusion:essential,unclassified_intrusion:unclassified,bottom_detail:detail});
 }
 // Page every frame rather than shrinking an unbounded atlas to unreadable dimensions.
 const sheetStem=every?`contact-sheet-every-${every}s`:'contact-sheet';
 const pages=await writeSheets({directory:out,basename:sheetStem,panels:index.map((x,i)=>every?path.join(raw,pngs[i]):path.resolve(project,x.file)),cellWidth:270,cellHeight:480,columns:3});
 const sheetFile=path.basename(pages[0].file);
 const guardNote=mode==='annotated'
  ?'Declared essential content measured on a scenery-hidden capture; annotation coverage still needs visual review; scenery may extend into the top/right guards. Bottom guard must stay quiet in every frame.'
  :'Unknown: no data-hg-layer="scenery" annotations, so scenery and essential content cannot be separated. Unclassified pixels in a guard are reported, not judged. Annotate scenery to get essential-content results.';
 const report={status:'captured_unverified',plan,every:every??null,directory:path.relative(project,out),contact_sheet:path.join(path.relative(project,out),sheetFile),contact_sheets:pages.map(p=>path.relative(project,p.file)),sheet_pages:pages.map(p=>({...p,file:path.relative(project,p.file)})),scoped_review:from>0||to<duration,project:path.basename(project),frames:index,guards:g,guard_mode:mode,guard_note:guardNote,advisory:true,
  guard_warnings:warnings,early_mark_warnings:lintEarlyMarks(html),vision_upload:false,
  review:'Open all contact_sheets pages (contact_sheet is only page 1), then inspect critical individual PNGs at phone scale: red bands are platform guards (essential content stays out; the bottom band stays quiet), the yellow box is the caption band. Check nothing appears before its entrance, nothing overlaps, and the viewer\'s relationship to the subject changes when the story needs it. This tool does not judge meaning, immersion or taste.'};
 await fs.writeFile(path.join(out,'frames.json'),JSON.stringify(report,null,2)+'\n');return report;
}
export async function frames(project,options={}){
 const reviewed=await stableReview(project,async()=>{
  const r=await captureFrames(project,options);
  // Advisory phone-scale legibility and frame-use lint on landing frames (not before/during samples).
  if(!options.every&&!options.noLegibility){try{const {sampleLegibility}=await import('./legibility.mjs');r.legibility=await sampleLegibility(project,r.frames.filter(f=>!/-(before|during)\.png$/.test(f.file||'')).map(f=>({t:f.t,event:f.event})));}catch(e){r.legibility={error:'legibility_sampling_failed: '+e.message};}}
  return r;
 });
 const report={...reviewed.result,status:'inputs_unchanged',inputs_sha256:reviewed.inputs_sha256};
 await fs.writeFile(path.join(project,report.directory,'frames.json'),JSON.stringify(report,null,2)+'\n');
 if(!options.every)await fs.writeFile(path.join(project,'qa/frames/latest.json'),JSON.stringify({directory:report.directory,inputs_sha256:report.inputs_sha256,scoped_review:report.scoped_review,guard_mode:report.guard_mode},null,2)+'\n');
 if(!options.every&&!process.env.HG_KEEP_QA)await pruneSnapshots(project,{current:report.directory});
 return report;
}
// Each frames run writes 70-90 MB of PNGs under a new fingerprint folder; they accumulated to ~2 GB
// across three films and helped fill a disk mid-generation (16 Nov 2026). Keep the current capture and
// the newest previous one per kind (frames, viewpoint); older captures are regenerable. HG_KEEP_QA=1 opts out.
export async function pruneSnapshots(project,{current,keep=2}={}){
 const removed=[];
 for(const kind of ['frames','viewpoint']){
  const base=path.join(project,'qa',kind);const names=await fs.readdir(base,{withFileTypes:true}).catch(()=>[]);
  const dirs=[];for(const d of names)if(d.isDirectory()){const st=await fs.stat(path.join(base,d.name));dirs.push({name:d.name,mtime:st.mtimeMs});}
  dirs.sort((a,b)=>b.mtime-a.mtime);
  const cur=current?path.basename(current):null,curKey=cur?cur.slice(0,12):null;
  const kept=new Set(dirs.filter(d=>d.name===cur||d.name.slice(0,12)===curKey).map(d=>d.name));
  for(const d of dirs){if(kept.size>=keep)break;kept.add(d.name);}
  for(const d of dirs)if(!kept.has(d.name)){await fs.rm(path.join(base,d.name),{recursive:true,force:true});removed.push(`${kind}/${d.name}`);}
 }
 return removed;
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const arg=process.argv[2];const project=path.resolve(ROOT,arg||'');
 if(!arg||!project.startsWith(ROOT+path.sep)){console.error(JSON.stringify({ok:false,error:'Supply a project inside this pack, e.g. npm run frames -- projects/SLUG'}));process.exit(1);}
 const numberFlag=name=>{const i=process.argv.indexOf(name);return i<0?undefined:Number(process.argv[i+1]);};
 frames(project,{from:numberFlag('--from')??0,to:numberFlag('--to')??Infinity,every:numberFlag('--every')}).then(r=>console.log(JSON.stringify({ok:true,plan:r.plan,frames:r.frames.length,scoped_review:r.scoped_review,inputs_sha256:r.inputs_sha256,contact_sheet:r.contact_sheet,contact_sheets:r.contact_sheets,sheet_count:r.contact_sheets.length,guard_mode:r.guard_mode,guard_note:r.guard_note,guard_warnings:r.guard_warnings.length,first_guard_warnings:r.guard_warnings.slice(0,6),early_mark_warnings:r.early_mark_warnings,legibility_warnings:r.legibility?.warnings?.length??null,first_legibility_warnings:(r.legibility?.warnings||[]).slice(0,6),legibility_error:r.legibility?.error},null,2))).catch(e=>{console.error(JSON.stringify({ok:false,error:e.message}));process.exitCode=1;});
}
