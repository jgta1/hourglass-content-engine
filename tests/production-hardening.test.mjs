import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import vm from 'node:vm';
import {fileURLToPath} from 'node:url';
import {mediaEnvironment} from '../scripts/runtime-controls.mjs';
import {lintEarlyMarks,landingTimes} from '../scripts/frames.mjs';
import {stableReview} from '../scripts/review-inputs.mjs';
import {approvalProvenanceErrors,projectStatus} from '../scripts/status.mjs';
import {validateVisualStory} from '../scripts/visual-story.mjs';
const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
async function temp(t){const r=await fs.mkdtemp(path.join(os.tmpdir(),'hg-hardening-'));t.after(()=>fs.rm(r,{recursive:true,force:true}));return r;}
const draw='<script>tl.fromTo("#p",{strokeDashoffset:L},{strokeDashoffset:0})</script>';

test('Vision upload needs an explicit enable value; off strings do not forward keys',()=>{
 for(const value of [undefined,'','0','false','FALSE','yes'])assert.equal(mediaEnvironment({GEMINI_API_KEY:'SYNTHETIC',HOURGLASS_ALLOW_VISION_UPLOAD:value}).GEMINI_API_KEY,undefined);
 for(const value of ['1','true'])assert.equal(mediaEnvironment({GEMINI_API_KEY:'SYNTHETIC',HOURGLASS_ALLOW_VISION_UPLOAD:value}).GEMINI_API_KEY,'SYNTHETIC');
});
test('Early-mark lint respects SVG opacity and inherited group hiding',()=>{
 for(const html of ['<path id="p" opacity="0" stroke-linecap="round"/>','<g opacity="0"><path id="p" stroke-linecap="round"/></g>','<style>.ink{opacity:0}</style><g class="ink"><path id="p" stroke-linecap="round"/></g>'])assert.equal(lintEarlyMarks(html+draw).length,0);
});
test('Inherited round caps from SVG groups and CSS still expose a leak',()=>{
 for(const html of ['<g stroke-linecap="round"><path id="p"/></g>','<style>.ink{stroke-linecap:round}</style><g class="ink"><path id="p"/></g>'])assert.equal(lintEarlyMarks(html+draw).length,1);
});
test('Frame plan samples before, during and after each motion, not just a settled landing',()=>{
 const frames=landingTimes([{id:'move',visual_time_sec:10,duration_sec:2}],20);
 assert.ok(frames.some(x=>x.phase==='before'&&x.t<10));assert.ok(frames.some(x=>x.phase==='during'&&x.t>10&&x.t<12));assert.ok(frames.some(x=>x.phase==='after'&&x.t===12));
 assert.equal(frames[0].t,0);assert.equal(frames.at(-1).id,'end-card');
});
test('Changing review inputs during a capture invalidates the result',async t=>{
 const root=await temp(t);await fs.writeFile(path.join(root,'index.html'),'before');
 await assert.rejects(stableReview(root,()=>fs.writeFile(path.join(root,'index.html'),'after')),/inputs changed/);
 assert.equal((await stableReview(root,()=>Promise.resolve('captured'))).result,'captured');
});
test('An unanswered review is never attributed to the user as an implicit approval',()=>{
 assert.equal(approvalProvenanceErrors({approvals_log:[{by:'user (implicit)',decision:'retell exception',evidence:'Not answered'}]}).length,1);
 assert.equal(approvalProvenanceErrors({approvals_log:[{by:'user',decision:'story',evidence:'User explicitly replied Approve all three.'}]}).length,0);
});
test('Existing narration permits picture repairs without a recipient login',async t=>{
 const root=await temp(t);await fs.mkdir(path.join(root,'assets/audio/generated'),{recursive:true});await fs.writeFile(path.join(root,'assets/audio/generated/narration-provider-original.mp3'),'SYNTHETIC');
 await fs.writeFile(path.join(root,'project-state.json'),JSON.stringify({project_id:'test',current_stage:'picture_revision',voice:{connection:'browser_authorisation_required'}}));
 const status=await projectStatus(root);assert.equal(status.new_narration_required,false);assert.match(status.voice_access_action,/no sign-in/);assert.equal(status.recipient_account_test.required_from_sender,false);assert.equal(status.warnings.length,1);
});
test('Reclassification proof requires the same object, interpretation and consequence; transfer to another topic',async t=>{
 const root=await temp(t);
 const beat={id:'doll',role:'central_proof',kind:'reclassification',same_object_id:'doll',source_claims:['C04'],viewer_understanding:'Risk evidence became a positive claim.',original_meaning:'Evidence linked to allegations',changed_meaning:'Parenting strength',consequence:'Risk downplayed',factual_limit:'No measured score or changed court outcome',states:[{role:'evidence',visible_label:'Doll linked to allegations',event_id:'a'},{role:'interpretation',visible_label:'Age-appropriate toys',event_id:'b'},{role:'consequence',visible_label:'Risk downplayed',event_id:'c'}]};
 await fs.writeFile(path.join(root,'visual-story.json'),JSON.stringify({beats:[{...beat,consequence:''}]}));assert.ok((await validateVisualStory(root,{required:true})).errors.length);
 await fs.writeFile(path.join(root,'visual-story.json'),JSON.stringify({beats:[beat]}));assert.equal((await validateVisualStory(root,{required:true})).errors.length,0);
 const transferred={...beat,id:'airline',kind:'causal_change',original_meaning:'Chatbot promised a later refund.',changed_meaning:'Policy disallowed claims after travel.',consequence:'Traveller paid full price, then refund was refused.',factual_limit:'One documented case, not a universal legal claim.',states:[{role:'evidence',visible_label:'Fly now, claim later',event_id:'promise'},{role:'consequence',visible_label:'Claim refused',event_id:'refusal'}]};
 await fs.writeFile(path.join(root,'visual-story.json'),JSON.stringify({beats:[transferred]}));assert.equal((await validateVisualStory(root,{required:true})).errors.length,0);
 assert.ok((await validateVisualStory(root,{stage:'preview',required:true})).errors.some(x=>x==='visual_event_missing:promise'));
});
test('House motion primitives hide lines and counters before scheduling their entrance',async()=>{
 const elements=new Map(),calls=[];const make=id=>({style:{},textContent:'0',attrs:{},classList:{contains:()=>false},setAttribute(k,v){this.attrs[k]=v;},getTotalLength:()=>100});elements.set('#line',make());elements.set('#number',make());
 const context={window:{},document:{querySelector:s=>elements.get(s)}};vm.createContext(context);vm.runInContext(await fs.readFile(path.join(ROOT,'assets/runtime/hourglass-motion.js'),'utf8'),context);
 const tl={set:(...a)=>{calls.push(['set',...a]);return tl;},fromTo:(...a)=>{calls.push(['fromTo',...a]);return tl;},to:(...a)=>{calls.push(['to',...a]);return tl;}};
 context.window.HG.drawLine(tl,'#line',{at:5,duration:1});context.window.HG.counter(tl,'#number',{at:8,duration:1,to:900});
 assert.equal(elements.get('#line').style.opacity,'0');assert.equal(elements.get('#number').style.opacity,'0');assert.equal(elements.get('#number').textContent,'');assert.equal(elements.get('#line').attrs['data-hg-enter'],'5');
 assert.ok(calls.every(c=>c.at(-1)>=5));
});

test('Word captions dim unspoken words and light each one on its provider start',async()=>{
 const mk=()=>({style:{},attrs:{},classList:{contains:()=>false},setAttribute(k,v){this.attrs[k]=v;}});
 const words=[mk(),mk(),mk()];const cap={...mk(),querySelectorAll:()=>words};
 const context={window:{},document:{querySelector:s=>s==='#cap'?cap:undefined}};vm.createContext(context);vm.runInContext(await fs.readFile(path.join(ROOT,'assets/runtime/hourglass-motion.js'),'utf8'),context);
 const calls=[];const tl={set:(...a)=>{calls.push(['set',...a]);return tl;},fromTo:(...a)=>{calls.push(['fromTo',...a]);return tl;},to:(...a)=>{calls.push(['to',...a]);return tl;}};
 context.window.HG.wordCaption(tl,'#cap',{start:2,end:4,words:[2,2.5,3.1]});
 assert.equal(cap.attrs['data-hg-motion'],'word-caption');assert.equal(cap.style.opacity,'0');
 assert.ok(words.every(w=>Number(w.style.opacity)<1));
 const lights=calls.filter(c=>c[0]==='fromTo'&&words.includes(c[1])).map(c=>c.at(-1));
 assert.deepEqual(lights.map(x=>+x.toFixed(2)),[2,2.48,3.08]);
 assert.throws(()=>context.window.HG.wordCaption(tl,'#cap',{start:2,end:4,words:[2,2.5]}),/one start time/);
 assert.throws(()=>context.window.HG.wordCaption(tl,'#cap',{start:2,end:4,words:[2,2.5,4.5]}),/inside its caption/);
});

// Version 3 gates are exercised through the production entry point, not just the helper.
test('New contract refuses a missing central proof before accepting a story',async t=>{
 const root=await temp(t);await fs.writeFile(path.join(root,'BRIEF.yaml'),JSON.stringify({contract_version:3}));
 const {validateContract}=await import('../scripts/production-contract.mjs');
 const result=await validateContract(root);assert.ok(result.required);assert.ok(result.errors.includes('visual_story_missing'));
 await fs.writeFile(path.join(root,'visual-story.json'),JSON.stringify({beats:[]}));
 assert.ok((await validateContract(root)).errors.includes('visual_central_proof_missing'));
});

test('Idea-stage resume does not invent an existing narration or demand sign-in',async t=>{
 const root=await temp(t);await fs.writeFile(path.join(root,'project-state.json'),JSON.stringify({project_id:'new-idea',current_stage:'idea'}));
 const result=await projectStatus(root);assert.equal(result.narration_available,false);assert.equal(result.new_narration_required,false);assert.match(result.voice_access_action,/No narration asset yet/);assert.equal(result.recipient_account_test.required_from_sender,false);
});
