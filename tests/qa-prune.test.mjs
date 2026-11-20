import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import {pruneSnapshots} from '../scripts/frames.mjs';

test('Old frame and viewpoint captures are pruned; current and newest previous kept',async t=>{
 const p=await fs.mkdtemp(path.join(os.tmpdir(),'hg-prune-'));t.after(()=>fs.rm(p,{recursive:true,force:true}));
 const names=['aaaaaaaaaaaa','bbbbbbbbbbbb','cccccccccccc','dddddddddddd'];
 for(const [i,n] of names.entries())for(const kind of ['frames','viewpoint']){const d=path.join(p,'qa',kind,n);await fs.mkdir(d,{recursive:true});await fs.writeFile(path.join(d,'x.png'),'x');const tm=new Date(Date.now()-(10-i)*60000);await fs.utimes(d,tm,tm);}
 await fs.writeFile(path.join(p,'qa/frames/latest.json'),'{}');
 const removed=await pruneSnapshots(p,{current:'qa/frames/bbbbbbbbbbbb'});
 const left=async k=>(await fs.readdir(path.join(p,'qa',k))).filter(x=>!x.endsWith('.json')).sort();
 assert.deepEqual(await left('frames'),['bbbbbbbbbbbb','dddddddddddd']);
 assert.deepEqual(await left('viewpoint'),['bbbbbbbbbbbb','dddddddddddd']);
 assert.equal(removed.length,4);
 assert.ok((await fs.readdir(path.join(p,'qa/frames'))).includes('latest.json'));
});
