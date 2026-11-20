import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import {spawnSync} from 'node:child_process';
import {evenMusic,evenFilter} from '../scripts/music-even.mjs';
const FF=path.resolve('node_modules/ffmpeg-static/ffmpeg');

test('Evening writes a new file and refuses to overwrite',async t=>{
 const dir=await fs.mkdtemp(path.join(os.tmpdir(),'hg-even-'));t.after(()=>fs.rm(dir,{recursive:true,force:true}));
 const src=path.join(dir,'src.mp3');
 spawnSync(FF,['-v','error','-f','lavfi','-i','sine=frequency=220:duration=4','-af','volume=0.05','-c:a','libmp3lame',src]);
 const out=path.join(dir,'src-even.mp3');
 const r=await evenMusic(src,out,{window:3});
 assert.match(r.sha256,/^[0-9a-f]{64}$/);
 await assert.rejects(evenMusic(src,out),/Output exists/);
 await assert.rejects(evenMusic(src,src),/new file/);
 assert.equal(evenFilter(15),'dynaudnorm=f=500:g=15:p=0.9:m=6:s=0');
 assert.equal(evenFilter(4),'dynaudnorm=f=500:g=5:p=0.9:m=6:s=0');
});
