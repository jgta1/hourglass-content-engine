// Shot-plan runtime check: does the built timeline actually deliver the framings promised in
// visual-story.json → shots? Samples the #world camera transform in the pinned renderer browser at
// each planned landing (and across each stated hold). It catches a promised-but-unbuilt reframe and
// an unplanned move during a hold. It does not judge whether the framing is good or the story clear.
import fs from 'node:fs/promises';
import path from 'node:path';
import crypto from 'node:crypto';
import os from 'node:os';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
import {spawnSync} from 'node:child_process';
import {stableReview} from './review-inputs.mjs';
const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const require=createRequire(path.join(ROOT,'package.json'));
const DEFAULT_FRAME=[540,640];

export function expectedTransform({focus,scale,frame=DEFAULT_FRAME}){return {x:frame[0]-focus[0]*scale,y:frame[1]-focus[1]*scale,scale};}

// Resolve every shot to times and expected transforms. Holds inherit the previous framing.
export function shotSchedule(plan,events=[],duration=Infinity){
 const errors=[],schedule=[];let previous=null;
 const frame=plan?.camera?.frame||DEFAULT_FRAME;
 const shots=plan?.shots||[];
 const at=c=>Number.isFinite(c?.at_sec)?c.at_sec:events.find(e=>e.id===c?.event_id)?.visual_time_sec;
 shots.forEach((s,i)=>{
  const c=s.camera||{},start=at(c);
  if(!Number.isFinite(start)){errors.push('shot_time_unresolved:'+s.id);return;}
  const nextStart=shots.slice(i+1).map(n=>at(n.camera)).find(Number.isFinite)??duration;
  if(c.type==='hold'){
   if(!previous){errors.push('shot_hold_without_framing:'+s.id);return;}
   schedule.push({id:s.id,type:'hold',start,end:nextStart,expect:previous});return;
  }
  const expect=expectedTransform({focus:c.focus,scale:c.scale,frame:c.frame||frame});
  const land=start+(c.type==='move'?c.duration_sec:0);
  if(land>nextStart+1e-6)errors.push('shot_move_overruns_next_shot:'+s.id);
  schedule.push({id:s.id,type:c.type,start,land,end:nextStart,expect});previous=expect;
 });
 return {schedule,errors};
}

// Sample times: just after each landing, and the start/end of each hold window.
export function sampleTimes(schedule){
 const t=new Set();
 for(const s of schedule){
  if(s.type==='hold'){t.add(+(s.start+.02).toFixed(3));if(Number.isFinite(s.end))t.add(+(Math.max(s.start+.02,s.end-.04)).toFixed(3));}
  else{t.add(+(s.land+.02).toFixed(3));if(Number.isFinite(s.end))t.add(+(Math.max(s.land+.02,s.end-.04)).toFixed(3));}
 }
 return [...t].sort((a,b)=>a-b);
}

export function compareShots(schedule,samples,{tolerancePx=16,toleranceScale=.03}={}){
 const near=(a,b)=>a&&b&&Math.abs(a.x-b.x)<=tolerancePx&&Math.abs(a.y-b.y)<=tolerancePx&&Math.abs(a.scale-b.scale)<=toleranceScale*Math.max(1,b.scale);
 const find=t=>samples.find(x=>Math.abs(x.t-t)<1e-3)?.transform;
 const results=[];
 for(const s of schedule){
  const checks=s.type==='hold'?[s.start+.02,...(Number.isFinite(s.end)?[Math.max(s.start+.02,s.end-.04)]:[])]:[s.land+.02,...(Number.isFinite(s.end)?[Math.max(s.land+.02,s.end-.04)]:[])];
  const actual=checks.map(t=>({t:+t.toFixed(3),transform:find(+t.toFixed(3))}));
  const missing=actual.some(a=>!a.transform);
  const ok=!missing&&actual.every(a=>near(a.transform,s.expect));
  results.push({id:s.id,type:s.type,ok,expected:s.expect,actual,
   finding:missing?'not_sampled':ok?null:s.type==='hold'?'camera_moved_during_planned_hold':actual[0].transform&&near(actual[0].transform,s.expect)?'framing_not_held_until_next_shot':'promised_framing_not_built'});
 }
 return {ok:results.every(r=>r.ok),results};
}

function chromePath(){
 const cli=path.join(ROOT,'node_modules/hyperframes/dist/cli.js');
 const r=spawnSync(process.execPath,[cli,'browser','path'],{encoding:'utf8',env:{...process.env,HYPERFRAMES_NO_TELEMETRY:'1'}});
 const line=(r.stdout||'').trim().split('\n').map(x=>x.trim()).filter(Boolean).at(-1);
 if(r.status!==0||!line)throw Error('Renderer browser not found; run npm run setup.');
 return line;
}

// Project-scoped loopback server: serves only regular files inside the project (no symlinks, no
// credentials, no QA/renders), so the sampler never reads outside the composition.
const MIME={'.html':'text/html','.js':'text/javascript','.mjs':'text/javascript','.css':'text/css','.json':'application/json','.svg':'image/svg+xml','.png':'image/png','.jpg':'image/jpeg','.jpeg':'image/jpeg','.webp':'image/webp','.woff2':'font/woff2','.woff':'font/woff','.mp3':'audio/mpeg','.wav':'audio/wav','.mp4':'video/mp4'};
const DENY=/(^|\/)(\.env[^/]*|\.voice|\.git|qa|renders|node_modules)(\/|$)/;
export async function projectServer(project){
 const http=await import('node:http');const base=await fs.realpath(project);const refused=[];
 const server=http.createServer(async(req,res)=>{
  try{
   const rel=decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname).replace(/^\/+/,'')||'index.html';
   const file=path.resolve(base,rel);
   if(req.method!=='GET'||DENY.test(rel)||!file.startsWith(base+path.sep))throw Error('outside');
   const stat=await fs.lstat(file);if(!stat.isFile()||stat.isSymbolicLink())throw Error('not a regular file');
   const real=await fs.realpath(file);
   if(real!==file||!real.startsWith(base+path.sep)||DENY.test(path.relative(base,real).split(path.sep).join('/')))throw Error('symlink or protected target');
   res.writeHead(200,{'content-type':MIME[path.extname(file).toLowerCase()]||'application/octet-stream'});res.end(await fs.readFile(file));
  }catch{refused.push(req.url);res.writeHead(404);res.end();}
 });
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 return {origin:'http://127.0.0.1:'+server.address().port,refused,close:()=>new Promise(r=>server.close(r))};
}

export async function sampleWorld(project,selector,times){
 const puppeteer=require('puppeteer-core');
 const served=await projectServer(project);const profile=await fs.mkdtemp(path.join(os.tmpdir(),'hg-shots-profile-'));
 const blocked=[];let browser;
 try{
  browser=await puppeteer.launch({executablePath:chromePath(),headless:true,userDataDir:profile,args:['--mute-audio','--no-first-run','--disable-extensions']});
  const page=await browser.newPage();await page.setViewport({width:1080,height:1920});
  await page.setRequestInterception(true);
  page.on('request',r=>{const u=r.url();if(u.startsWith(served.origin+'/')||u.startsWith('data:')||u.startsWith('blob:'))r.continue();else{blocked.push(u);r.abort();}});
  await page.goto(served.origin+'/index.html',{waitUntil:'load'});
  await page.waitForFunction(()=>window.__timelines&&Object.keys(window.__timelines).length>0,{timeout:10000});
  const result=await page.evaluate((selector,times)=>{
   const root=document.querySelector('[data-composition-id]');const id=root?.getAttribute('data-composition-id');
   const tl=(id&&window.__timelines[id])||Object.values(window.__timelines)[0];
   const e=document.querySelector(selector);if(!e)return {error:'world_missing'};
   if(e.classList.contains('clip'))return {error:'world_is_clip'};
   tl.pause();const out=[];
   for(const t of times){tl.time(t,false);out.push({t,transform:{x:+gsap.getProperty(e,'x'),y:+gsap.getProperty(e,'y'),scale:+gsap.getProperty(e,'scaleX')}});}
   return {samples:out,log:JSON.parse(e.getAttribute('data-hg-camera')||'[]')};
  },selector,times);
  return {...result,blocked_requests:blocked,refused_requests:[...served.refused]};
 }finally{if(browser)await browser.close();await served.close();await fs.rm(profile,{recursive:true,force:true});}
}

export async function checkShots(project){
 const planFile=path.join(project,'visual-story.json');
 const reviewed=await stableReview(project,async()=>{
  // Read and hash the plan inside the frozen operation; visual-story.json is also a review input.
  const raw=await fs.readFile(planFile);const plan=JSON.parse(raw.toString('utf8'));
  const plan_sha256=crypto.createHash('sha256').update(raw).digest('hex');
  const map=JSON.parse(await fs.readFile(path.join(project,'sync-map.json'),'utf8').catch(()=>'{}'));
  const {schedule,errors}=shotSchedule(plan,map.events||[],map.duration_sec??Infinity);
  const selector=plan.camera?.world||'#world';
  const planned=(plan.shots||[]).map(s=>s.id);
  if(errors.length||!schedule.length)return {ok:false,errors:errors.length?errors:['shot_plan_empty'],results:[],planned_shots:planned,selector,plan_sha256};
  const sampled=await sampleWorld(project,selector,sampleTimes(schedule));
  if(sampled.error)return {ok:false,errors:[sampled.error],results:[],planned_shots:planned,selector,plan_sha256};
  const compared=compareShots(schedule,sampled.samples);
  const errs=compared.results.filter(r=>!r.ok).map(r=>r.finding+':'+r.id);
  for(const u of sampled.blocked_requests)errs.push('external_request_blocked:'+u);
  return {...compared,ok:compared.ok&&!sampled.blocked_requests.length,errors:errs,planned_shots:planned,selector,plan_sha256,
   blocked_requests:sampled.blocked_requests,refused_requests:sampled.refused_requests,camera_log:sampled.log};
 });
 const report={...reviewed.result,inputs_sha256:reviewed.inputs_sha256,sampler:'project-scoped loopback server; external requests blocked; throwaway browser profile',
  scope:'Built camera framing versus the shot plan only. Not a judgement of immersion, clarity or taste.'};
 await fs.mkdir(path.join(project,'qa/shots'),{recursive:true});
 await fs.writeFile(path.join(project,'qa/shots/latest.json'),JSON.stringify(report,null,2)+'\n');
 return report;
}

// Fail-closed reading of a runtime report: it must be ok, current, and cover every planned shot with
// successful samples. An empty error list alone is not a pass.
export function shotReportErrors(report,{plan,inputs,planHash}){
 if(!report)return ['shot_runtime_unchecked'];
 if(report.inputs_sha256!==inputs||report.plan_sha256!==planHash)return ['shot_runtime_stale'];
 const errors=[];
 if(report.ok!==true)errors.push('shot_runtime_failed');
 const ids=(plan?.shots||[]).map(s=>s.id),results=Array.isArray(report.results)?report.results:[];
 for(const id of ids){const r=results.find(x=>x.id===id);
  if(!r||r.ok!==true||!Array.isArray(r.actual)||!r.actual.length||r.actual.some(a=>!a?.transform))errors.push('shot_runtime_incomplete:'+id);}
 for(const e of report.errors||[])errors.push('shot_runtime:'+e);
 return [...new Set(errors)];
}

if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const arg=process.argv[2];const project=path.resolve(ROOT,arg||'');
 if(!arg||!project.startsWith(ROOT+path.sep)){console.error(JSON.stringify({ok:false,error:'Supply a project inside this pack, e.g. npm run shots -- projects/SLUG'}));process.exit(1);}
 checkShots(project).then(r=>{console.log(JSON.stringify({ok:r.ok,errors:r.errors,shots:r.results.map(x=>({id:x.id,type:x.type,ok:x.ok,finding:x.finding})),report:'qa/shots/latest.json'},null,2));if(!r.ok)process.exitCode=1;}).catch(e=>{console.error(JSON.stringify({ok:false,error:e.message}));process.exitCode=1;});
}
