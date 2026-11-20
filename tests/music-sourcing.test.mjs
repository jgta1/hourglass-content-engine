import test from 'node:test';import assert from 'node:assert/strict';import fs from 'node:fs/promises';import os from 'node:os';import path from 'node:path';
import {registerMusic} from '../scripts/music-register.mjs';

async function root(t){const r=await fs.mkdtemp(path.join(os.tmpdir(),'hg-music-'));t.after(()=>fs.rm(r,{recursive:true,force:true}));await fs.mkdir(path.join(r,'runtime'));await fs.writeFile(path.join(r,'runtime/music-candidates.json'),JSON.stringify({tracks:[{id:'machina',url:'https://example.org/machina.mp3'}]}));return r;}
const mp3=Buffer.concat([Buffer.from('ID3'),Buffer.alloc(4000,7)]);
const fetcher=async()=>({ok:true,arrayBuffer:async()=>mp3});
const base={id:'night-signal',title:'Night Signal',artist:'A. Composer',url:'https://example.org/night.mp3',source:'https://example.org/night',license:'CC-BY-4.0',credit:"'Night Signal' by A. Composer, CC-BY 4.0",mood:'investigative_dark_electronic',fit:'piano over pulse for an investigation'};

test('A new open-licence track is hashed, cached and registered for any future film',async t=>{
 const r=await root(t);const out=await registerMusic(base,{root:r,fetcher,today:'2026-11-15'});
 assert.match(out.sha256,/^[a-f0-9]{64}$/);assert.equal(out.license_url,'https://creativecommons.org/licenses/by/4.0/');assert.equal(out.acceptance,'candidate_not_human_accepted');
 const cat=JSON.parse(await fs.readFile(path.join(r,'runtime/music-candidates.json'),'utf8'));assert.deepEqual(cat.tracks.map(x=>x.id),['machina','night-signal']);
 await fs.access(path.join(r,'.work/music-cache/night-signal.mp3'));
});
test('Registration refuses non-commercial licences, unknown licences, duplicates and non-audio downloads',async t=>{
 const r=await root(t);
 await assert.rejects(registerMusic({...base,license:'CC-BY-NC-4.0','license-url':'https://creativecommons.org/licenses/by-nc/4.0/'},{root:r,fetcher}),/NonCommercial/);
 await assert.rejects(registerMusic({...base,license:'Some-Licence'},{root:r,fetcher}),/not a known open licence/);
 await assert.rejects(registerMusic({...base,id:'machina'},{root:r,fetcher}),/already registered/);
 await assert.rejects(registerMusic(base,{root:r,fetcher:async()=>({ok:true,arrayBuffer:async()=>Buffer.from('<html>not audio</html>'.repeat(100))})}),/not an audio file/);
 await assert.rejects(registerMusic({...base,fit:''},{root:r,fetcher}),/Missing --fit/);
});
