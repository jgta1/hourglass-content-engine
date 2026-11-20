import test from 'node:test';import assert from 'node:assert/strict';
import fs from 'node:fs/promises';import os from 'node:os';import path from 'node:path';import vm from 'node:vm';
import {fileURLToPath} from 'node:url';import {createRequire} from 'node:module';
import {validateShots,validateVisualStory} from '../scripts/visual-story.mjs';
import {shotSchedule,compareShots,sampleTimes,expectedTransform} from '../scripts/shots.mjs';
import {guardMode,isolateEssential,essentialIntrusion,bottomDetail,regularTimes,ESSENTIAL_KEY} from '../scripts/frames.mjs';
import {validateContract} from '../scripts/production-contract.mjs';
const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const require=createRequire(path.join(ROOT,'package.json'));
const temp=async t=>{const d=await fs.mkdtemp(path.join(os.tmpdir(),'hg-spatial-'));t.after(()=>fs.rm(d,{recursive:true,force:true}));return d;};

async function helpers(elements){
 const context={window:{},document:{querySelector:s=>elements.get(s)}};vm.createContext(context);
 vm.runInContext(await fs.readFile(path.join(ROOT,'assets/runtime/hourglass-motion.js'),'utf8'),context);return context.window.HG;
}
const element=(cls=[])=>{const attrs={};return {style:{},classList:{contains:c=>cls.includes(c)},setAttribute:(k,v)=>{attrs[k]=v;},getAttribute:k=>attrs[k]??null,attrs};};
const timeline=()=>{const calls=[];return {calls,set:(...a)=>calls.push(['set',...a]),fromTo:(...a)=>calls.push(['fromTo',...a]),to:(...a)=>calls.push(['to',...a])};};

test('World camera frames a world point, records every framing and refuses clips or overlaps',async()=>{
 const world=element(),clip=element(['clip']);const HG=await helpers(new Map([['#world',world],['#clip',clip]]));const tl=timeline();
 HG.world(tl,'#world',{focus:[900,1100],scale:1.5});
 assert.equal(world.style.transformOrigin,'0 0');assert.match(world.style.transform,/translate\(-810px, -1010px\) scale\(1.5\)/);
 HG.camera(tl,'#world',{at:8,duration:1.6,focus:[2050,1100],scale:.75});HG.camera(tl,'#world',{at:13.25,duration:0,focus:[535,1150],scale:3});
 const log=JSON.parse(world.getAttribute('data-hg-camera'));assert.deepEqual(log.map(x=>x.type),['initial','move','cut']);
 assert.equal(log[1].x,540-2050*.75);const move=tl.calls.find(c=>c[0]==='fromTo');assert.equal(move[1],world);assert.equal(move[2].scale,1.5);assert.equal(move[3].scale,.75);assert.equal(move[3].immediateRender,false);
 assert.ok(tl.calls.some(c=>c[0]==='set'&&c[3]===13.25&&c[2].scale===3),'a zero-duration framing is a cut');
 assert.throws(()=>HG.camera(tl,'#world',{at:13,duration:.5,focus:[0,0],scale:1}),/overlap/);
 assert.throws(()=>HG.world(tl,'#clip',{focus:[0,0]}),/inside the timed clip/);
 const other=element();const HG2=await helpers(new Map([['#w',other]]));assert.throws(()=>HG2.camera(timeline(),'#w',{at:1,focus:[0,0],scale:1}),/HG.world/);
});

const shot=(id,over={})=>({id,subject:'the case file on a desk',viewer_relationship:'over the desk',action:'details lift off the file',visible_state:'redacted strips leave the page',handoff:'the strips',camera:{type:'cut',at_sec:0,focus:[900,1100],scale:1.5,reason:'establish where the report is written'},...over});

test('Shot plans need a real subject/action and a reasoned framing; labels and shot counts are not required',()=>{
 assert.deepEqual(validateShots({},{required:true}).errors,['shot_plan_missing']);
 assert.deepEqual(validateShots({shots:[]}).errors,['shot_plan_empty']);
 const one={shots:[{...shot('S1'),handoff:undefined}]};assert.deepEqual(validateShots(one,{required:true}).errors,[],'a single stated shot is valid; no count quota');
 assert.ok(!('label' in one.shots[0]),'nonverbal visible state needs no label');
 const plan={shots:[shot('S1'),shot('S2',{subject:'the OpenAI service outside the department',camera:{type:'move',event_id:'ev-openai',focus:[2050,1100],scale:.75,reason:'follow the details out'}})]};
 assert.ok(validateShots(plan).errors.includes('shot_camera_duration_missing:S2'));
 plan.shots[1].camera.duration_sec=1.6;assert.deepEqual(validateShots(plan).errors,[]);
 assert.ok(validateShots({shots:[shot('S1',{camera:{type:'hold',at_sec:0,reason:'x'}})]}).errors.includes('shot_first_needs_framing:S1'));
 assert.ok(validateShots({shots:[shot('S1',{camera:{type:'move',at_sec:1,duration_sec:1,focus:[0,0],scale:2}})]}).errors.includes('shot_camera_incomplete:S1'),'a move needs a reason');
 const zoom={shots:[shot('S1'),shot('S2',{camera:{type:'move',at_sec:4,duration_sec:1,focus:[900,1100],scale:2.4,reason:'closer'}})]};
 assert.ok(validateShots(zoom).warnings.some(w=>w.startsWith('shot_reframes_same_subject:S2')),'a bigger zoom on the same subject is surfaced');
 assert.ok(validateShots({shots:[shot('S1',{visible_state:'',label:''})]}).errors.includes('shot_incomplete:S1'));
});

test('Visible states may be nonverbal; contract-3 projects without shots stay valid; contract 4 requires the plan',async t=>{
 const dir=await temp(t);
 const beat={id:'doll',role:'central_proof',kind:'reclassification',same_object_id:'doll',source_claims:['C04'],viewer_understanding:'u',original_meaning:'o',changed_meaning:'c',consequence:'k',factual_limit:'f',
  states:[{role:'evidence',visible_state:'the doll carries its allegation tag',event_id:'a'},{role:'interpretation',visible_state:'the same tag turns over to read as a strength',event_id:'b'},{role:'consequence',visible_label:'Risk played down',event_id:'c'}]};
 await fs.writeFile(path.join(dir,'visual-story.json'),JSON.stringify({beats:[beat]}));
 assert.deepEqual((await validateVisualStory(dir,{required:true})).errors,[]);
 assert.deepEqual((await validateVisualStory(dir,{required:true,shotsRequired:true})).errors,['shot_plan_missing']);
 await fs.writeFile(path.join(dir,'visual-story.json'),JSON.stringify({beats:[beat],shots:[shot('S1',{camera:{type:'cut',event_id:'ev-x',focus:[1,1],scale:1,reason:'r'}})]}));
 await fs.writeFile(path.join(dir,'sync-map.json'),JSON.stringify({events:[{id:'a',visual_time_sec:1},{id:'b',visual_time_sec:2},{id:'c',visual_time_sec:3}]}));
 assert.ok((await validateVisualStory(dir,{stage:'preview',required:true,shotsRequired:true})).errors.includes('shot_event_missing:ev-x'));
});

test('Runtime comparison catches a promised-but-unbuilt reframe and an unplanned move during a hold',()=>{
 const plan={camera:{frame:[540,640]},shots:[shot('S1'),shot('S2',{subject:'the doll',camera:{type:'move',event_id:'doll',duration_sec:1,focus:[535,1150],scale:3,reason:'meet the subject'}}),shot('S3',{subject:'the doll',camera:{type:'hold',at_sec:20,reason:'let the change read'}})]};
 const {schedule,errors}=shotSchedule(plan,[{id:'doll',visual_time_sec:13}],24);assert.deepEqual(errors,[]);
 const times=sampleTimes(schedule);const start=expectedTransform({focus:[900,1100],scale:1.5}),close=expectedTransform({focus:[535,1150],scale:3});
 const built=times.map(t=>({t,transform:t<14?start:close}));assert.equal(compareShots(schedule,built).ok,true);
 const unbuilt=times.map(t=>({t,transform:start}));const r=compareShots(schedule,unbuilt);assert.equal(r.ok,false);assert.equal(r.results.find(x=>x.id==='S2').finding,'promised_framing_not_built');
 const drift=times.map(t=>({t,transform:t<14?start:t>23?{...close,scale:3.6}:close}));assert.equal(compareShots(schedule,drift).results.find(x=>x.id==='S3').finding,'camera_moved_during_planned_hold');
 assert.ok(shotSchedule({shots:[shot('S1',{camera:{type:'cut',event_id:'nope',focus:[0,0],scale:1,reason:'r'}})]},[]).errors.includes('shot_time_unresolved:S1'));
});

test('Contract 4 preview requires a current shot runtime report; contract 3 does not',async t=>{
 const dir=await temp(t);
 await fs.writeFile(path.join(dir,'BRIEF.yaml'),JSON.stringify({contract_version:4}));
 await fs.writeFile(path.join(dir,'visual-story.json'),JSON.stringify({beats:[],shots:[shot('S1',{handoff:undefined})]}));
 assert.ok((await validateContract(dir,{stage:'preview'})).errors.includes('shot_runtime_unchecked'));
 await fs.mkdir(path.join(dir,'qa/shots'),{recursive:true});await fs.writeFile(path.join(dir,'qa/shots/latest.json'),JSON.stringify({inputs_sha256:'old',plan_sha256:'old',errors:[]}));
 assert.ok((await validateContract(dir,{stage:'preview'})).errors.includes('shot_runtime_stale'));
 await fs.writeFile(path.join(dir,'BRIEF.yaml'),JSON.stringify({contract_version:3}));
 const v3=await validateContract(dir,{stage:'preview'});assert.ok(!v3.errors.some(e=>e.startsWith('shot_')));
});

test('Guard isolation: annotation is detected, essential labels nested in scenery stay visible, key colour is measured',async t=>{
 assert.equal(guardMode('<div class="x"></div>'),'unannotated_legacy');
 assert.equal(guardMode('<div data-hg-layer="scenery"></div>'),'annotated');
 const css=isolateEssential('<html><head></head><body></body></html>');
 assert.match(css,/\[data-hg-layer~="scenery"\]\{visibility:hidden!important\}/);
 assert.match(css,/\[data-hg-layer~="scenery"\] \[data-hg-essential\][^{]*\{visibility:visible!important\}/);
 assert.match(css,/background:rgb\(255,0,255\)!important/);
 const sharp=require('sharp'),dir=await temp(t);
 const key={r:ESSENTIAL_KEY[0],g:ESSENTIAL_KEY[1],b:ESSENTIAL_KEY[2]};
 const clean=path.join(dir,'clean.png');await sharp({create:{width:1080,height:1920,channels:3,background:key}}).png().toFile(clean);
 assert.deepEqual(await essentialIntrusion(clean),{top:0,right:0,bottom:0});
 const dark=path.join(dir,'dark.png');const ink=await sharp({create:{width:120,height:60,channels:3,background:{r:10,g:20,b:18}}}).png().toBuffer();
 await sharp(clean).composite([{input:ink,left:950,top:600}]).png().toFile(dark);
 const hit=await essentialIntrusion(dark);assert.ok(hit.right>.002,'dark ink on hidden paper registers against the key');assert.equal(hit.top,0);
 const flat=path.join(dir,'flat.png');await sharp({create:{width:1080,height:1920,channels:3,background:{r:10,g:20,b:18}}}).png().toFile(flat);
 assert.equal(await bottomDetail(flat),0);
 const stripes=Buffer.alloc(1080*500*3);for(let y=0;y<500;y++)for(let x=0;x<1080;x++){const v=(x>>2)%2?240:10,i=(y*1080+x)*3;stripes[i]=stripes[i+1]=stripes[i+2]=v;}
 const busy=path.join(dir,'busy.png');await sharp(flat).composite([{input:stripes,raw:{width:1080,height:500,channels:3},left:0,top:1420}]).png().toFile(busy);
 assert.ok(await bottomDetail(busy)>.01,'detailed scenery in the bottom guard is not quiet');
});

test('Regular-time frames cover the whole sequence including the last moment',()=>{
 const t=regularTimes(2.4,.5);assert.deepEqual(t.map(x=>x.t),[0,.5,1,1.5,2,2.35]);assert.throws(()=>regularTimes(2,0));
});

import {reviewFingerprint} from '../scripts/review-inputs.mjs';
import {shotReportErrors,projectServer} from '../scripts/shots.mjs';
import {copyable} from '../scripts/frames.mjs';

test('Review freshness covers the shot plan and child compositions, not review logs or state',async t=>{
 const dir=await temp(t);await fs.mkdir(path.join(dir,'compositions'));await fs.mkdir(path.join(dir,'qa'));
 for(const [f,v] of [['index.html','<html></html>'],['visual-story.json','{"shots":[]}'],['compositions/scene.html','<div></div>'],['compositions/scene.css','a{}'],['review-record.json','{}'],['project-state.json','{}'],['qa/report.json','{}']])await fs.writeFile(path.join(dir,f),v);
 const base=await reviewFingerprint(dir);
 for(const f of ['review-record.json','project-state.json','qa/report.json']){await fs.writeFile(path.join(dir,f),'{"changed":true}');assert.equal(await reviewFingerprint(dir),base,f+' must not invalidate review evidence');}
 for(const f of ['visual-story.json','compositions/scene.html','compositions/scene.css']){const before=await reviewFingerprint(dir);await fs.appendFile(path.join(dir,f),' ');assert.notEqual(await reviewFingerprint(dir),before,f+' is a review input');}
});

test('Preview reads the runtime report fail-closed: not ok, missing shots or unsampled shots never pass',()=>{
 const plan={shots:[{id:'S1'},{id:'S2'}]};const cur={plan,inputs:'i',planHash:'p'};
 const good={ok:true,inputs_sha256:'i',plan_sha256:'p',errors:[],results:[{id:'S1',ok:true,actual:[{t:0,transform:{x:0,y:0,scale:1}}]},{id:'S2',ok:true,actual:[{t:1,transform:{x:0,y:0,scale:1}}]}]};
 assert.deepEqual(shotReportErrors(good,cur),[]);
 assert.deepEqual(shotReportErrors(null,cur),['shot_runtime_unchecked']);
 assert.deepEqual(shotReportErrors({...good,plan_sha256:'old'},cur),['shot_runtime_stale']);
 assert.ok(shotReportErrors({...good,ok:false},cur).includes('shot_runtime_failed'),'ok:false with an empty error list still fails');
 assert.ok(shotReportErrors({...good,ok:undefined},cur).includes('shot_runtime_failed'));
 assert.ok(shotReportErrors({...good,results:[good.results[0]]},cur).includes('shot_runtime_incomplete:S2'));
 assert.ok(shotReportErrors({...good,results:[good.results[0],{id:'S2',ok:true,actual:[{t:1}]}]},cur).includes('shot_runtime_incomplete:S2'));
});

test('Capture copies and the sampler server stay inside the project and skip credentials and symlinks',async t=>{
 const dir=await temp(t),outside=await temp(t);
 await fs.writeFile(path.join(outside,'secret.txt'),'TEST_ONLY_SECRET');
 await fs.writeFile(path.join(dir,'index.html'),'<html>ok</html>');await fs.writeFile(path.join(dir,'.env.local'),'KEY=TEST_ONLY');
 await fs.mkdir(path.join(dir,'.voice'));await fs.writeFile(path.join(dir,'.voice/active.json'),'{}');
 await fs.symlink(path.join(outside,'secret.txt'),path.join(dir,'link.txt'));
 const lst=async f=>fs.lstat(path.join(dir,f));
 assert.equal(copyable(dir,path.join(dir,'index.html'),await lst('index.html')),true);
 for(const f of ['.env.local','.voice/active.json','link.txt'])assert.equal(copyable(dir,path.join(dir,f),await lst(f)),false,f);
 assert.equal(copyable(dir,path.join(dir,'.git/HEAD'),null),false);
 const server=await projectServer(dir);t.after(()=>server.close());
 const get=async u=>(await fetch(server.origin+u)).status;
 assert.equal(await get('/index.html'),200);
 for(const u of ['/.env.local','/.voice/active.json','/link.txt','/%2e%2e/'+path.basename(outside)+'/secret.txt'])assert.equal(await get(u),404,u);
});
