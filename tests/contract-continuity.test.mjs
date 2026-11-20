import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import {musicContinuityWarnings,enumerationRepeatWarnings} from '../scripts/production-contract.mjs';

async function project(t,html){const p=await fs.mkdtemp(path.join(os.tmpdir(),'hg-music-'));t.after(()=>fs.rm(p,{recursive:true,force:true}));await fs.writeFile(path.join(p,'index.html'),html);return p;}
const node=(id,start,dur,vol)=>`<audio id="${id}" src="m.mp3" data-start="${start}" data-duration="${dur}" data-volume="${vol}" data-audio-group="music"></audio>`;

test('One continuous music bed passes',async t=>{
 assert.deepEqual(await musicContinuityWarnings(await project(t,node('music',0,80,0.13))),[]);
});

test('A bed that drops out or steps level is flagged for listening',async t=>{
 const w=await musicContinuityWarnings(await project(t,node('music',0,22.5,0.24)+node('music-2',22.1,47,0.135)+node('music-3',71.6,20,0.085)));
 assert.ok(w.includes('music_bed_gap:69.10-71.60'),w.join());
 assert.ok(w.some(x=>x.startsWith('music_level_step:0.24->0.135')),w.join());
 assert.ok(w.some(x=>x.startsWith('music_level_step:0.135->0.085')),w.join());
});

test('A short crossfade overlap at the same level is not a gap',async t=>{
 assert.deepEqual(await musicContinuityWarnings(await project(t,node('music',0,30.4,0.12)+node('music-2',30,40,0.12))),[]);
});

test('A spoken list that restarts its count is flagged',()=>{
 assert.deepEqual(enumerationRepeatWarnings('Here are three. One cleans up drafts. One studies a competitor. And one, the skill maker, turns a job into a skill.'),['enumeration_repeats:onex3']);
 assert.deepEqual(enumerationRepeatWarnings('Here are three. The first cleans up drafts. The second studies a competitor. And the third, the skill maker, turns a job into a skill.'),[]);
 assert.deepEqual(enumerationRepeatWarnings('One job first. Then the next.'),[]);
});
