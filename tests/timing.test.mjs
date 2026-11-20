import test from 'node:test';import assert from 'node:assert/strict';import fs from 'node:fs/promises';import path from 'node:path';import os from 'node:os';import {spawnSync} from 'node:child_process';import {ROOT} from '../scripts/elevenlabs.mjs';
test('Timing gate accepts imported ASR and generated alignment, and detects a changed word',async t=>{
 const directory=await fs.mkdtemp(path.join(os.tmpdir(),'hg-timing-'));t.after(()=>fs.rm(directory,{recursive:true,force:true}));
 const contract={transcript:'words.json',narrationOffset:.1,expectedOpening:'One clear idea.',minRevealLag:-.08,maxRevealLag:.4,reveals:[{id:'idea',word:'w2',expectedWord:'idea.',at:.7}],soundActions:[]};
 await fs.writeFile(path.join(directory,'timing-contract.json'),JSON.stringify(contract));await fs.writeFile(path.join(directory,'index.html'),'<div></div>');
 const words=[{word:'One',start:0,end:.2},{word:'clear',start:.25,end:.5},{word:'idea.',start:.6,end:1}];const run=()=>spawnSync(process.execPath,[path.join(ROOT,'scripts/verify-narration.mjs')],{cwd:directory,encoding:'utf8'});
 await fs.writeFile(path.join(directory,'words.json'),JSON.stringify({source:'provider_character_alignment',words}));assert.equal(run().status,0);
 await fs.writeFile(path.join(directory,'words.json'),JSON.stringify(words.map((w,i)=>({id:'w'+i,text:w.word,start:w.start,end:w.end}))));assert.equal(run().status,0);
 words[2].word='wrong';await fs.writeFile(path.join(directory,'words.json'),JSON.stringify({words}));assert.equal(run().status,1);
});
