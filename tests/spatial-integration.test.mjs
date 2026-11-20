// Real-browser checks of the guard split and the shot-plan runtime check on tiny fixture films.
// Skipped when the pinned renderer browser is not installed (run npm run setup first).
import test from 'node:test';import assert from 'node:assert/strict';
import fs from 'node:fs/promises';import path from 'node:path';import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {frames} from '../scripts/frames.mjs';
import {checkShots} from '../scripts/shots.mjs';
const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const browser=spawnSync(process.execPath,[path.join(ROOT,'node_modules/hyperframes/dist/cli.js'),'browser','path'],{encoding:'utf8',env:{...process.env,HYPERFRAMES_NO_TELEMETRY:'1'}});
const skip=browser.status!==0?'renderer browser not installed':false;

async function fixture(t,{annotated=true,labelLeft=360,move=false,external=false}={}){
 const dir=path.join(ROOT,'.work','spatial-'+process.pid+'-'+Math.random().toString(36).slice(2,8));
 await fs.mkdir(path.join(dir,'assets'),{recursive:true});t.after(()=>fs.rm(dir,{recursive:true,force:true}));
 await fs.copyFile(path.join(ROOT,'assets/runtime/gsap.min.js'),path.join(dir,'assets/gsap.min.js'));
 await fs.copyFile(path.join(ROOT,'assets/runtime/hourglass-motion.js'),path.join(dir,'assets/hourglass-motion.js'));
 const layer=annotated?' data-hg-layer="scenery"':'',essential=annotated?' data-hg-essential':'';
 await fs.writeFile(path.join(dir,'index.html'),`<!doctype html><html><head><script src="assets/gsap.min.js"></script><script src="assets/hourglass-motion.js"></script>
<style>html,body{margin:0;width:100%;height:100%;overflow:hidden}#root{width:100%;height:100%;position:relative;background:#0A1412}.clip{position:absolute;inset:0}
#world{position:absolute;left:0;top:0;width:2000px;height:2000px}#sky{position:absolute;left:0;top:0;width:2000px;height:400px;background:#2A4A40}
#paper{position:absolute;left:600px;top:300px;width:600px;height:700px;background:#F7F6F2}#label{position:absolute;left:${labelLeft}px;top:300px;font:40px sans-serif;color:#0A1412}</style></head><body>
<div id="root" data-composition-id="film" data-start="0" data-duration="2" data-width="1080" data-height="1920"><div class="clip" data-start="0" data-duration="2">
<div id="world"${layer}>${external?'<img src="https://example.invalid/tracker.png" alt="">':''}<div id="sky"></div><div id="paper"><div id="label"${essential}>LABEL</div></div></div></div></div>
<script>const tl=gsap.timeline({paused:true});HG.world(tl,'#world',{focus:[540,640],scale:1});${move?"HG.camera(tl,'#world',{at:.5,duration:.5,focus:[900,700],scale:2});":''}tl.set({},{},2);
window.__timelines={film:tl};</script></body></html>`);
 await fs.writeFile(path.join(dir,'sync-map.json'),JSON.stringify({duration_sec:2,events:[{id:'e',visual_time_sec:1}]}));
 await fs.writeFile(path.join(dir,'visual-story.json'),JSON.stringify({camera:{world:'#world',frame:[540,640]},beats:[],shots:[
  {id:'S1',subject:'paper',viewer_relationship:'level with it',action:'paper waits',visible_state:'paper visible',handoff:'label',camera:{type:'cut',at_sec:0,focus:[540,640],scale:1,reason:'establish'}},
  {id:'S2',subject:'label',viewer_relationship:'close on the label',action:'label is read',visible_state:'label fills frame',camera:{type:'move',at_sec:.5,duration_sec:.5,focus:[900,700],scale:2,reason:'meet the label'}}]}));
 return dir;
}
const kinds=(r,kind)=>r.guard_warnings.filter(w=>w.kind===kind);

test('Nested dark essential label on full-bleed paper is found; scenery in the top/right guards is not',{skip,timeout:180000},async t=>{
 const r=await frames(await fixture(t));
 assert.equal(r.guard_mode,'annotated');
 assert.ok(kinds(r,'essential_in_guard').some(w=>w.guard==='right'),'the nested dark label inside the right guard is reported');
 assert.ok(!kinds(r,'essential_in_guard').some(w=>w.guard==='top'),'scenery in the top guard is not essential');
 assert.equal(kinds(r,'bottom_guard_not_quiet').length,0);
 const safe=await frames(await fixture(t,{labelLeft:40}));
 assert.equal(kinds(safe,'essential_in_guard').length,0,'same scenery, label moved into the safe area');
 const legacy=await frames(await fixture(t,{annotated:false}));
 assert.equal(legacy.guard_mode,'unannotated_legacy');assert.ok(kinds(legacy,'unclassified_in_guard').length>0);assert.equal(kinds(legacy,'essential_in_guard').length,0);
 assert.match(legacy.guard_note,/Unknown/);
});

test('A promised camera move that was never built fails the runtime shot check; the built move passes',{skip,timeout:120000},async t=>{
 const unbuilt=await checkShots(await fixture(t,{labelLeft:40}));
 assert.equal(unbuilt.ok,false);assert.ok(unbuilt.errors.includes('promised_framing_not_built:S2'));
 const built=await checkShots(await fixture(t,{labelLeft:40,move:true}));
 assert.equal(built.ok,true,JSON.stringify(built.errors));
});

test('The shot sampler serves only the project over loopback and blocks external assets',{skip,timeout:120000},async t=>{
 const r=await checkShots(await fixture(t,{labelLeft:40,move:true,external:true}));
 assert.equal(r.ok,false);assert.ok(r.errors.some(e=>e.startsWith('external_request_blocked:https://example.invalid/')),JSON.stringify(r.errors));
 assert.match(r.sampler,/loopback/);
});

// The normal check/render path must enforce the new proof, rather than rely on an optional command.
test('The production check refuses a promised-but-unbuilt reframe before rendering',{skip,timeout:120000},async t=>{
 const dir=await fixture(t,{labelLeft:40});await fs.writeFile(path.join(dir,'project-state.json'),JSON.stringify({contract_version:4}));
 const result=spawnSync(process.execPath,[path.join(ROOT,'scripts/hg.mjs'),'check',path.relative(ROOT,dir)],{cwd:ROOT,encoding:'utf8',timeout:90000});
 assert.equal(result.status,1);assert.match(result.stderr,/built camera does not deliver.*promised_framing_not_built/);
 const report=JSON.parse(await fs.readFile(path.join(dir,'qa/check-report.json'),'utf8'));assert.equal(report.error,'shot_runtime_failed');
});
