// Actual-image versus promised-viewpoint review (added 2026-11-07). `npm run shots` proves the camera
// reached the planned coordinates; it cannot prove the picture delivers the promised relationship to
// the subject. In a fresh run S5 promised "among the desks, at headset height" and its frame was the
// same overhead icon grid at a larger scale; shots passed. This tool puts each shot's actual landing
// frame beside its promised subject/viewpoint on one sheet and writes viewpoint-review.json, whose
// verdicts a person (or the operating agent, recorded as such) fills in after looking at the image.
// No shot count, camera-move quota or pixel heuristic: a stated hold or a cut is as valid as a move.
import fs from 'node:fs/promises';
import crypto from 'node:crypto';
import {writeSheets} from './qa-sheets.mjs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
import {reviewFingerprint} from './review-inputs.mjs';
import {shotSchedule} from './shots.mjs';
const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const require=createRequire(path.join(ROOT,'package.json'));
export const VERDICTS=['pending','delivered','not_delivered'];
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const wrap=(s,n)=>{const out=[];let line='';for(const w of String(s||'').split(/\s+/)){if((line+' '+w).trim().length>n){if(line)out.push(line);line=w;}else line=(line+' '+w).trim();}if(line)out.push(line);return out;};

// Pick, for each shot, its last settled frame between landing (move end, or cut/hold start) and the next
// shot, i.e. the state the shot delivers rather than the instant of the cut.
export function landingFrames(schedule,frames){
 return schedule.map(s=>{const land=(s.type==='hold'?s.start:s.land)??s.start;
  const after=frames.filter(f=>f.t>=land-1e-6&&(!Number.isFinite(s.end)||f.t<s.end-1e-6)).sort((a,b)=>a.t-b.t);
  const settled=after.filter(f=>!['before','during'].includes(f.phase)&&!/-(before|during)$/.test(f.event||''));const pick=settled.at(-1)||after.at(-1)||null;
  return {shot:s.id,land:+land.toFixed(3),frame:pick?.file||null,t:pick?.t??null};});
}
export function reviewErrors(review,{inputs,shots}){
 if(!review)return ['viewpoint_review_missing'];
 if(review.frames_inputs_sha256!==inputs)return ['viewpoint_review_stale'];
 const errors=[];
 for(const s of shots){const r=(review.shots||[]).find(x=>x.shot===s.id);
  if(!r||!VERDICTS.includes(r.verdict)||r.verdict==='pending')errors.push('viewpoint_review_pending:'+s.id);
  else if(r.verdict==='not_delivered')errors.push('viewpoint_not_delivered:'+s.id);
  else if(!r.frame||!/^[a-f0-9]{64}$/.test(r.frame_sha256||''))errors.push('viewpoint_frame_missing:'+s.id);
  else if(!(typeof r.image_shows==='string'&&r.image_shows.trim().length>=12)||!r.reviewed_by)errors.push('viewpoint_review_incomplete:'+s.id);}
 return errors;
}
export async function imageArtifactErrors(project,review){
 const errors=[];for(const s of review?.shots||[]){if(s.verdict!=='delivered')continue;
  const file=path.resolve(project,s.frame||'');if(!file.startsWith(path.resolve(project)+path.sep)||!s.frame){errors.push('viewpoint_frame_invalid:'+s.shot);continue;}
  try{const bytes=await fs.readFile(file);if(crypto.createHash('sha256').update(bytes).digest('hex')!==s.frame_sha256)errors.push('viewpoint_image_changed:'+s.shot);}catch{errors.push('viewpoint_image_missing:'+s.shot);}
 }return errors;
}
export async function buildViewpointReview(project){
 const inputs=await reviewFingerprint(project);
 const latest=JSON.parse(await fs.readFile(path.join(project,'qa/frames/latest.json'),'utf8').catch(()=>'null'));
 if(!latest||latest.inputs_sha256!==inputs||latest.scoped_review)throw Error('Run a full `npm run frames -- PROJECT` on the current inputs first (no --from/--to).');
 const report=JSON.parse(await fs.readFile(path.join(project,latest.directory,'frames.json'),'utf8'));
 const plan=JSON.parse(await fs.readFile(path.join(project,'visual-story.json'),'utf8'));
 const map=JSON.parse(await fs.readFile(path.join(project,'sync-map.json'),'utf8'));
 const {schedule,errors}=shotSchedule(plan,map.events||[],map.duration_sec??Infinity);if(errors.length)throw Error(errors.join(', '));
 const picks=landingFrames(schedule,report.frames||[]);
 const sharp=require('sharp');const W=360,H=640,TEXT=230;
 const panels=[];
 for(const [i,p] of picks.entries()){const shot=plan.shots.find(s=>s.id===p.shot);
  const img=p.frame?await sharp(path.resolve(project,p.frame)).resize(W,H).png().toBuffer():await sharp({create:{width:W,height:H,channels:3,background:'#400'}}).png().toBuffer();
  const lines=[`${shot.id} · ${shot.camera?.type||''} @ ${p.land}s`,...wrap('SUBJECT: '+shot.subject,44),...wrap('PROMISED VIEW: '+shot.viewer_relationship,44)].slice(0,10);
  const svg=`<svg width="${W}" height="${TEXT}" xmlns="http://www.w3.org/2000/svg"><rect width="100%" height="100%" fill="#f7f6f2"/>${lines.map((l,j)=>`<text x="10" y="${22+j*21}" font-family="Menlo,monospace" font-size="${j?13:15}" fill="#0a1412">${esc(l)}</text>`).join('')}</svg>`;
  p.frame_sha256=p.frame?crypto.createHash('sha256').update(await fs.readFile(path.resolve(project,p.frame))).digest('hex'):null;
  panels.push(await sharp({create:{width:W,height:H+TEXT,channels:3,background:'#f7f6f2'}}).composite([{input:img,left:0,top:0},{input:Buffer.from(svg),left:0,top:H}]).png().toBuffer());}
 const out=path.join(project,'qa/viewpoint',inputs.slice(0,12));await fs.mkdir(out,{recursive:true});
 const pages=await writeSheets({directory:out,basename:'viewpoint-sheet',panels,cellWidth:W,cellHeight:H+TEXT,columns:2,gap:8});
 const sheet=pages[0].file;
 // Preserve verdicts only for the same inputs; otherwise keep them as stale history and start pending.
 const file=path.join(project,'viewpoint-review.json');const old=JSON.parse(await fs.readFile(file,'utf8').catch(()=>'null'));
 const same=old?.frames_inputs_sha256===inputs;
 const review={schema_version:2,purpose:'Actual landing frame versus promised subject/viewpoint, per shot. Fill verdict (delivered | not_delivered), image_shows (what the frame actually shows) and reviewed_by after looking at the sheet. Not a taste or comprehension approval.',
  frames_inputs_sha256:inputs,sheet:path.relative(project,sheet),sheets:pages.map(p=>path.relative(project,p.file)),
  shots:picks.map(p=>{const prev=same&&old.shots?.find(x=>x.shot===p.shot&&x.frame===p.frame&&x.frame_sha256===p.frame_sha256);const shot=plan.shots.find(s=>s.id===p.shot);
   return {shot:p.shot,frame:p.frame,frame_sha256:p.frame_sha256,captured_at_sec:p.t,promised_subject:shot.subject,promised_view:shot.viewer_relationship,verdict:prev?.verdict||'pending',image_shows:prev?.image_shows||'',reviewed_by:prev?.reviewed_by||null};}),
  history:[...(old?.history||[]),...(old&&!same?[{frames_inputs_sha256:old.frames_inputs_sha256,shots:old.shots}]:[])]};
 await fs.writeFile(file,JSON.stringify(review,null,2)+'\n');
 return {sheet:path.relative(project,sheet),sheets:pages.map(p=>path.relative(project,p.file)),review:'viewpoint-review.json',pending:review.shots.filter(s=>s.verdict==='pending').map(s=>s.shot),inputs_sha256:inputs};
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const arg=process.argv[2];const project=path.resolve(ROOT,arg||'');
 if(!arg||!project.startsWith(ROOT+path.sep)){console.error(JSON.stringify({ok:false,error:'Supply a project inside this pack, e.g. npm run viewpoint -- projects/SLUG'}));process.exit(1);}
 buildViewpointReview(project).then(r=>console.log(JSON.stringify({ok:true,...r,next:'The operating agent opens every sheets page and records the actual image and verdict internally. Human final visual/comprehension approval remains separate; do not ask the human to fill a review file.'},null,2))).catch(e=>{console.error(JSON.stringify({ok:false,error:e.message}));process.exitCode=1;});
}
