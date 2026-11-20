import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import {readFileSync} from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {spawnSync} from 'node:child_process';
import {recreationPlan,generateRecipe,saveRecreatedVoice,auditionRecreatedVoice,acceptAlternative,hash} from '../scripts/voice-recreate.mjs';
import {housePreset,assertHouseVoice} from '../scripts/house-voice.mjs';
import {connectVoice} from '../scripts/voice-connect.mjs';
const PACK=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
async function fixture(t){
 const root=await fs.mkdtemp(path.join(os.tmpdir(),'hg-recreate-'));t.after(()=>fs.rm(root,{recursive:true,force:true}));
 await fs.mkdir(path.join(root,'runtime/voice-recreation'),{recursive:true});
 for(const f of ['option3.json','option3-preview.mp3'])await fs.copyFile(path.join(PACK,'runtime/voice-recreation',f),path.join(root,'runtime/voice-recreation',f));
 await fs.copyFile(path.join(PACK,'runtime/house-voice.json'),path.join(root,'runtime/house-voice.json'));
 await fs.writeFile(path.join(root,'.env.local'),'ELEVENLABS_API_KEY=TEST_ONLY\n');return root;
}
function provider(root,{mismatch=false,rejection=false,timeout=false}={}){
 const calls=[];const sample=readFileSync(path.join(root,'runtime/voice-recreation/option3-preview.mp3'));
 const fetcher=async(url,options={})=>{
  calls.push({url,method:options.method||'GET',body:options.body?JSON.parse(options.body):null});
  if(url.endsWith('/text-to-voice/design')){
   if(timeout)throw Error('Synthetic timeout');
   if(rejection)return Response.json({detail:{status:'feature_unavailable',message:'Creating a voice through the API is only available on a paid plan.'}},{status:403});
   return Response.json({text:JSON.parse(options.body).text,previews:[1,2,3].map(i=>({generated_voice_id:'recipientVoice'+i,media_type:'audio/mpeg',audio_base_64:(i===3&&!mismatch?sample:Buffer.from('SYNTHETIC_'+i)).toString('base64')}))},{headers:{'character-cost':'352'}});
  }
  if(url.endsWith('/text-to-voice'))return Response.json({voice_id:'recipientVoice3',name:'Hourglass AU Portable Option 3'});
  if(url.includes('/text-to-speech/recipientVoice3'))return new Response(Buffer.from('SYNTHETIC_AUDITION_BYTES'),{headers:{'content-type':'audio/mpeg','character-cost':'352'}});
  if(url.endsWith('/models'))return Response.json([{model_id:'eleven_v4',name:'Eleven v4',can_do_text_to_speech:true}]);
  if(url.includes('/voices/recipientVoice3'))return Response.json({voice_id:'recipientVoice3',name:'Hourglass AU Portable Option 3'});
  throw Error('Unexpected mocked endpoint');
 };fetcher.calls=calls;return fetcher;
}
const decode=file=>hash(readFileSync(file)); // Synthetic bytes: tests controls, not audio quality.
async function generated(root,fetcher){return generateRecipe({root,key:'TEST_ONLY',allowPaid:true,maxChars:352,fetcher,decode});}
async function auditioned(root,fetcher){await generated(root,fetcher);await saveRecreatedVoice({root,key:'TEST_ONLY',fetcher});await auditionRecreatedVoice({root,key:'TEST_ONLY',allowPaid:true,maxChars:352,fetcher});}

test('Offline recreation plan is candid about blocked live proof and does not activate anything',async t=>{
 const root=await fixture(t);const p=await recreationPlan(root);
 assert.equal(p.paid_call,false);assert.equal(p.maximum_planned_input_characters,704);assert.match(p.live_replay_status,/blocked/);assert.equal((await housePreset(root)).voice_id,'8NHcqrc9YdLfrfDMi8tb');
});
test('No approved allowance or an undersized cap means zero provider calls',async t=>{
 const root=await fixture(t);const f=provider(root);
 await assert.rejects(generateRecipe({root,key:'TEST_ONLY',maxChars:352,fetcher:f,decode}),/explicit/);
 await assert.rejects(generateRecipe({root,key:'TEST_ONLY',allowPaid:true,maxChars:351,fetcher:f,decode}),/explicit/);
 assert.equal(f.calls.length,0);
});
test('Missing decoder or changed bundled reference stops before any paid request',async t=>{
 const root=await fixture(t);const f=provider(root);
 await assert.rejects(generateRecipe({root,key:'TEST_ONLY',allowPaid:true,maxChars:352,fetcher:f,decode:()=>{throw Error('decoder unavailable');}}),/decoder unavailable/);
 await fs.appendFile(path.join(root,'runtime/voice-recreation/option3-preview.mp3'),'changed');
 await assert.rejects(generated(root,f),/preview has changed/);assert.equal(f.calls.length,0);
});
test('Replay sends the complete frozen request, keeps candidate 3 and requires a PCM match',async t=>{
 const root=await fixture(t);const f=provider(root),r=await generated(root,f);const recipe=JSON.parse(await fs.readFile(path.join(root,'runtime/voice-recreation/option3.json'),'utf8'));
 assert.deepEqual(f.calls[0].body,recipe.request);assert.equal(r.selected_preview,3);assert.equal(r.option3_pcm_identical,true);
 assert.equal(f.calls.length,1);assert.equal((await housePreset(root)).voice_id,'8NHcqrc9YdLfrfDMi8tb');
 await assert.rejects(generated(root,f),/intent already exists/);assert.equal(f.calls.length,1);
});
test('Actual Free-plan rejection shape retains connection and prevents automatic retry',async t=>{
 const root=await fixture(t);const f=provider(root,{rejection:true});const r=await generated(root,f);
 assert.equal(r.stage,'provider_plan_required');assert.equal(r.ok,false);assert.equal(r.automatic_retries,0);
 await assert.rejects(generated(root,f),/intent already exists/);assert.equal(f.calls.length,1);
 assert.match(await fs.readFile(path.join(root,'.env.local'),'utf8'),/TEST_ONLY/);
});
test('Timeout keeps intent and stops a second submission',async t=>{
 const root=await fixture(t);const f=provider(root,{timeout:true});await assert.rejects(generated(root,f),/timeout/);
 await assert.rejects(generated(root,f),/intent already exists/);assert.equal(f.calls.length,1);
});
test('A different replay cannot be saved by assuming the third preview is the same voice',async t=>{
 const root=await fixture(t);const f=provider(root,{mismatch:true});const r=await generated(root,f);assert.equal(r.option3_pcm_identical,false);
 await assert.rejects(saveRecreatedVoice({root,key:'TEST_ONLY',fetcher:f}),/has not passed/);assert.equal(f.calls.length,1);
});
test('Changed preview bytes invalidate saving even after a prior match',async t=>{
 const root=await fixture(t);const f=provider(root);await generated(root,f);
 await fs.appendFile(path.join(root,'.voice/option3/preview-3.mp3'),'changed');
 await assert.rejects(saveRecreatedVoice({root,key:'TEST_ONLY',fetcher:f}),/changed/);assert.equal(f.calls.length,1);
});
test('Saved alternative and narration still do not switch the production voice before human acceptance',async t=>{
 const root=await fixture(t);const f=provider(root);await auditioned(root,f);
 assert.equal((await housePreset(root)).voice_id,'8NHcqrc9YdLfrfDMi8tb');
 await assert.rejects(acceptAlternative({root,approvedBy:'Reviewer',environment:{}}),/human listening approval/);
 const speech=f.calls.find(c=>c.url.includes('/text-to-speech/'));assert.equal(speech.body.model_id,'eleven_v4');assert.equal(speech.body.voice_settings.stability,0.3);assert.equal(speech.body.voice_settings.similarity_boost,0.55);
});
test('Explicit accepted alternative reuses the key, keeps the original preset and is identified honestly',async t=>{
 const root=await fixture(t);const f=provider(root);const before=await fs.readFile(path.join(root,'runtime/house-voice.json'));await auditioned(root,f);
 await acceptAlternative({root,approvedBy:'Real listening reviewer',approveAlternative:true,environment:{}});
 const p=await housePreset(root);assert.equal(p.voice_id,'recipientVoice3');assert.equal(p.original_reference_voice_id,'8NHcqrc9YdLfrfDMi8tb');assert.equal(p.approved_aliases.length,0);assert.match(p.voice_relationship,/alternative_not_original/);
 assert.deepEqual(await fs.readFile(path.join(root,'runtime/house-voice.json')),before);
 const connection=await connectVoice({root,environment:{},fetcher:f});assert.equal(connection.ok,true);assert.match(connection.identity,/alternative_not_original/);
 assertHouseVoice({voiceId:'recipientVoice3',modelId:'eleven_v4'},p);assert.throws(()=>assertHouseVoice({voiceId:'unrelatedVoice',modelId:'eleven_v4'},p));
 await fs.mkdir(path.join(root,'scripts'));for(const name of ['elevenlabs.mjs','voice-config.mjs','house-voice.mjs','provider-error.mjs'])await fs.copyFile(path.join(PACK,'scripts',name),path.join(root,'scripts',name));
 await fs.mkdir(path.join(root,'projects/demo'),{recursive:true});await fs.writeFile(path.join(root,'projects/demo/narration.txt'),'An approved new story.');
 const plan=spawnSync(process.execPath,['scripts/elevenlabs.mjs','plan','projects/demo'],{cwd:root,encoding:'utf8',env:{PATH:process.env.PATH,HOME:process.env.HOME}});
 assert.equal(plan.status,0,plan.stderr);assert.equal(JSON.parse(plan.stdout).connection_ready,true);assert.equal(JSON.parse(plan.stdout).paid_call,false);
});
test('Edited audition invalidates local activation rather than falling back or making paid speech',async t=>{
 const root=await fixture(t);const f=provider(root);await auditioned(root,f);await acceptAlternative({root,approvedBy:'Reviewer',approveAlternative:true,environment:{}});
 await fs.appendFile(path.join(root,'.voice/option3/audition.mp3'),'changed');const calls=f.calls.length;
 await assert.rejects(housePreset(root),/missing or stale/);assert.equal(f.calls.length,calls);
});
