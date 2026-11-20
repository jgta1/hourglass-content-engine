import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import {diskPreflight,generate} from '../scripts/elevenlabs.mjs';

test('Low free disk refuses before any paid call or intent',async t=>{
 const dir=await fs.mkdtemp(path.join(os.tmpdir(),'hg-disk-'));t.after(()=>fs.rm(dir,{recursive:true,force:true}));
 const statfs=async()=>({bavail:10,bsize:4096});
 await assert.rejects(diskPreflight(dir,statfs),/disk_space_low/);
 let called=false;const fetcher=async()=>{called=true;throw Error('should not be called');};
 const house=JSON.parse(await fs.readFile(new URL('../runtime/house-voice.json',import.meta.url),'utf8'));
 const voiceId=house.voice_id??house.voice?.voice_id,modelId=house.model_id??house.voice?.model_id;
 await assert.rejects(generate({directory:dir,text:'Hello there.',voiceId,modelId,key:'k',allowPaid:true,fetcher,statfs}),/disk_space_low/);
 assert.equal(called,false);
 await assert.rejects(fs.access(path.join(dir,'generation-intent.json')));
});

test('Enough free disk passes; an unreadable filesystem is not blocked',async()=>{
 assert.ok(await diskPreflight('.',async()=>({bavail:1e6,bsize:4096}))>0);
 assert.equal(await diskPreflight('.',async()=>{throw Error('unsupported');}),null);
});
