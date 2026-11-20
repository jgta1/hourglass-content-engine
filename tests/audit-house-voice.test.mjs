import {fileURLToPath} from 'node:url';
// Audit probes: each test asserts the behaviour a fixed-preset house voice SHOULD have.
// A failure demonstrates a current defect. Mocked provider only; no network, no paid call.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
const PACK = process.env.PACK || path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const {connectVoice} = await import(path.join(PACK, 'scripts/voice-connect.mjs'));
const REF = '8NHcqrc9YdLfrfDMi8tb';
async function temp(t){const r=await fs.mkdtemp(path.join(os.tmpdir(),'hg-audit-'));t.after(()=>fs.rm(r,{recursive:true,force:true}));return r;}
const models=[{model_id:'eleven_v4',name:'Eleven v4',can_do_text_to_speech:true}];
function provider(voices){const log=[];const f=async url=>{log.push(url);
 if(url.endsWith('/v1/models'))return Response.json(models);
 if(url.includes('/v2/voices'))return Response.json({voices,has_more:false});
 const id=decodeURIComponent(url.split('/v1/voices/')[1]||'');const v=voices.find(x=>x.voice_id===id);
 return v?Response.json(v):Response.json({detail:{status:'voice_not_found'}},{status:404});};f.log=log;return f;}

test('A look-alike voice with the house NAME but a different ID must not become the house voice', async t=>{
 const root=await temp(t);
 await fs.writeFile(path.join(root,'.env.local'),'ELEVENLABS_API_KEY=TEST_ONLY\n');
 const fetcher=provider([{voice_id:'impostor123',name:'Hourglass Signal AU 01',category:'generated'}]);
 const r=await connectVoice({root,environment:{},fetcher,run:()=>{throw Error('no login expected');}});
 assert.notEqual(r.stage,'connected','display-name match was accepted as voice identity');
});

test('Reused saved access must still prove the saved voice IS the reference voice', async t=>{
 const root=await temp(t);
 await fs.writeFile(path.join(root,'.env.local'),'ELEVENLABS_API_KEY=TEST_ONLY\nELEVENLABS_VOICE_ID=someOtherVoice\nELEVENLABS_MODEL_ID=eleven_v4\n');
 const fetcher=provider([{voice_id:'someOtherVoice',name:'Rachel',category:'premade'}]);
 const r=await connectVoice({root,environment:{},fetcher});
 assert.notEqual(r.stage,'existing_connection_reused','a non-reference voice was reused as the house voice');
});

test('Missing reference voice must report a specific access problem, not a generic voice chooser', async t=>{
 const root=await temp(t);
 await fs.writeFile(path.join(root,'.env.local'),'ELEVENLABS_API_KEY=TEST_ONLY\n');
 const fetcher=provider([{voice_id:'a',name:'Rachel'},{voice_id:'b',name:'Adam'}]);
 const r=await connectVoice({root,environment:{},fetcher});
 assert.ok(!Array.isArray(r.voices),'returned the full voice list for selection');
 assert.match(String(r.stage),/reference_voice_not_accessible/);
});

test('The reference ID is checked directly (GET /v1/voices/ID), so workspace-shared voices are found', async t=>{
 const root=await temp(t);
 await fs.writeFile(path.join(root,'.env.local'),'ELEVENLABS_API_KEY=TEST_ONLY\n');
 // Shared voice is retrievable by ID but absent from the default /v2/voices page the wrapper scans.
 const shared={voice_id:REF,name:'Hourglass Signal AU 01',category:'generated'};
 const fetcher=async url=>{if(url.endsWith('/v1/models'))return Response.json(models);if(url.includes('/v2/voices'))return Response.json({voices:[],has_more:false});if(url.endsWith('/v1/voices/'+REF))return Response.json(shared);return new Response('',{status:404});};
 const r=await connectVoice({root,environment:{},fetcher});
 assert.equal(r.stage,'connected');
});

test('The normal first CLI reply (next=wait) should continue waiting in the same command', async t=>{
 const root=await temp(t);let calls=0;
 const run=async(c,args)=>{calls++;if(args.includes('--wait')){await fs.writeFile(path.join(root,'.env.local'),'ELEVENLABS_API_KEY=TEST_ONLY\n');return {next:'done'};}return {next:'wait',run:'elevenlabs onboard connect --wait',say:'Waiting for you to approve ElevenLabs in the browser.'};};
 const fetcher=provider([{voice_id:REF,name:'Hourglass Signal AU 01',category:'generated'}]);
 const r=await connectVoice({root,environment:{},authorise:true,run,fetcher});
 assert.notEqual(r.stage,'browser_approval_pending','every first-time sign-in needs a second manual command');
});
