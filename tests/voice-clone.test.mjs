import test from 'node:test';import assert from 'node:assert/strict';import fs from 'node:fs/promises';import path from 'node:path';import os from 'node:os';import {fileURLToPath} from 'node:url';
import {clonePlan,createClone,auditionClone,acceptClone} from '../scripts/voice-clone.mjs';
import {housePreset} from '../scripts/house-voice.mjs';import {loadVoiceConfig} from '../scripts/voice-config.mjs';
const PACK=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
async function fixture(t){
 const root=await fs.mkdtemp(path.join(os.tmpdir(),'hg-clone-'));t.after(()=>fs.rm(root,{recursive:true,force:true}));
 await fs.mkdir(path.join(root,'runtime'));await fs.copyFile(path.join(PACK,'runtime/house-voice.json'),path.join(root,'runtime/house-voice.json'));
 const sample='projects/open-sauce-skills-r4/assets/audio/generated/narration-provider-original.mp3';
 await fs.mkdir(path.join(root,path.dirname(sample)),{recursive:true});
 await fs.copyFile(path.join(PACK,sample),path.join(root,sample));
 const extra=path.join(root,'projects/private-story/assets/audio/generated');
 await fs.mkdir(extra,{recursive:true});
 await fs.writeFile(path.join(extra,'narration-provider-original.mp3'),'UNRELATED_NARRATION');
 await fs.writeFile(path.join(root,'.env.local'),'ELEVENLABS_API_KEY=TEST_ONLY\n');
 const calls=[];
 const fetcher=async(url,init={})=>{calls.push({url,init});
  if(url.endsWith('/voices/add'))return {ok:true,headers:new Headers(),json:async()=>({voice_id:'cloneVoice123',requires_verification:false})};
  if(url.includes('/v1/voices/cloneVoice123'))return {ok:true,json:async()=>({voice_id:'cloneVoice123'})};
  if(url.endsWith('/v1/models'))return {ok:true,json:async()=>[{model_id:'eleven_v4',can_do_text_to_speech:true}]};
  if(url.endsWith('/v1/user/subscription'))return {ok:true,json:async()=>({character_count:0,character_limit:150})};
  if(url.includes('/text-to-speech/'))return {ok:true,headers:new Headers({'content-type':'audio/mpeg'}),arrayBuffer:async()=>Buffer.from('SPOKEN')};
  throw Error('unexpected '+url);};
 return {root,calls,fetcher};
}
test('plan is offline and lists the narration used as the voice sample',async t=>{const f=await fixture(t);const plan=await clonePlan(f.root);assert.deepEqual(plan.reference_files.map(file=>file.film),['open-sauce-skills-r4']);assert.equal(f.calls.length,0);});
test('create needs the flag, makes one multipart request and refuses a second clone',async t=>{
 const f=await fixture(t);
 await assert.rejects(createClone({root:f.root,key:'k',fetcher:f.fetcher}),/--allow-clone/);
 await assert.rejects(createClone({root:f.root,key:'k',allowClone:true,fetcher:f.fetcher}),/sample eligibility/);
 const r=await createClone({root:f.root,key:'k',allowClone:true,sampleEligibilityConfirmed:true,fetcher:f.fetcher});
 assert.equal(r.voice_id,'cloneVoice123');assert.equal(f.calls.length,1);assert.ok(f.calls[0].init.body instanceof FormData);assert.deepEqual(f.calls[0].init.body.getAll('files').map(file=>file.name),['open-sauce-skills-r4-narration.mp3']);
 await assert.rejects(createClone({root:f.root,key:'k',allowClone:true,sampleEligibilityConfirmed:true,fetcher:f.fetcher}),/already exists/);
});
test('audition needs create and an explicit allowance; accept needs a named human and the same audio',async t=>{
 const f=await fixture(t);
 await assert.rejects(auditionClone({root:f.root,key:'k',allowPaid:true,maxChars:150,fetcher:f.fetcher}),/Create the clone first/);
 await createClone({root:f.root,key:'k',allowClone:true,sampleEligibilityConfirmed:true,fetcher:f.fetcher});
 await assert.rejects(auditionClone({root:f.root,key:'k',fetcher:f.fetcher}),/--allow-paid/);
 const a=await auditionClone({root:f.root,key:'k',allowPaid:true,maxChars:150,fetcher:f.fetcher});assert.ok(a.ok);
 await assert.rejects(acceptClone({root:f.root,environment:{}}),/listening approval/);
 await fs.writeFile(path.join(f.root,'.voice/clone/audition.mp3'),'changed');
 await assert.rejects(acceptClone({root:f.root,approvedBy:'Finlay',approveClone:true,environment:{}}),/changed audition/);
});
test('an accepted clone becomes the narrator while the committed Take B preset stays unchanged',async t=>{
 const f=await fixture(t);const before=await fs.readFile(path.join(f.root,'runtime/house-voice.json'));
 await createClone({root:f.root,key:'k',allowClone:true,sampleEligibilityConfirmed:true,fetcher:f.fetcher});await auditionClone({root:f.root,key:'k',allowPaid:true,maxChars:150,fetcher:f.fetcher});
 const r=await acceptClone({root:f.root,approvedBy:'Finlay',approveClone:true,environment:{}});assert.equal(r.stage,'clone_active');
 const config=await loadVoiceConfig(f.root,{});assert.equal(config.voiceId,'cloneVoice123');
 assert.equal((await housePreset(f.root)).approved_aliases[0].kind,'reference_audio_clone');
 assert.deepEqual(await fs.readFile(path.join(f.root,'runtime/house-voice.json')),before);
});
