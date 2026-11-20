import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import {generate,wordsFromAlignment} from '../scripts/elevenlabs.mjs';
const fake={voiceId:'8NHcqrc9YdLfrfDMi8tb',modelId:'eleven_v4',key:'test-only-not-a-real-key',text:'Hello world',allowPaid:true};
const alignment={characters:[...'Hi AI'],character_start_times_seconds:[0,.1,.2,.3,.4],character_end_times_seconds:[.1,.2,.3,.4,.5]};
async function temp(t){const p=await fs.mkdtemp(path.join(os.tmpdir(),'hourglass-provider-'));t.after(()=>fs.rm(p,{recursive:true,force:true}));return p;}
test('Character alignment becomes stable word timings',()=>assert.deepEqual(wordsFromAlignment(alignment),[{word:'Hi',start:0,end:.2},{word:'AI',start:.3,end:.5}]));
test('No approval or oversize text cannot reach provider',async t=>{let calls=0;const directory=await temp(t),fetcher=()=>{calls++;};await assert.rejects(generate({...fake,directory,fetcher,allowPaid:false}));await assert.rejects(generate({...fake,directory,fetcher,maxChars:2}));assert.equal(calls,0);});
test('One authorised request freezes original audio, timings and ledger',async t=>{let calls=0;const directory=await temp(t);const fetcher=async(url,options)=>{calls++;assert.match(url,/with-timestamps/);assert.equal(JSON.parse(options.body).model_id,'eleven_v4');return new Response(JSON.stringify({audio_base64:Buffer.from('test-audio').toString('base64'),alignment}),{headers:{'request-id':'test-request'}});};const result=await generate({...fake,directory,fetcher});assert.equal(result.status,'downloaded');assert.equal(result.request_id,'test-request');assert.equal(await fs.readFile(path.join(directory,'narration-provider-original.mp3'),'utf8'),'test-audio');await assert.rejects(generate({...fake,directory,fetcher}),/intent already exists/);assert.equal(calls,1);});
test('Ambiguous network failure retains intent and blocks duplicate spend',async t=>{let calls=0;const directory=await temp(t),fetcher=async()=>{calls++;throw Error('timeout');};await assert.rejects(generate({...fake,directory,fetcher}),/timeout/);await assert.rejects(generate({...fake,directory,fetcher}),/intent already exists/);assert.equal(calls,1);});
test('Downloaded audio survives malformed alignment for reconciliation',async t=>{const directory=await temp(t);await assert.rejects(generate({...fake,directory,fetcher:async()=>new Response(JSON.stringify({audio_base64:Buffer.from('saved').toString('base64')}))}),/alignment/);assert.equal(await fs.readFile(path.join(directory,'narration-provider-original.mp3'),'utf8'),'saved');});
