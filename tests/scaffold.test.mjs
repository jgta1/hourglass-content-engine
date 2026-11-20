import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import path from 'node:path';
import {spawnSync} from 'node:child_process';
import {randomUUID} from 'node:crypto';
import {ROOT} from '../scripts/elevenlabs.mjs';
test('A new story starts unapproved with local assets, and cannot overwrite an existing project',async t=>{
 const name='test-'+randomUUID(),directory=path.join(ROOT,'projects',name);t.after(()=>fs.rm(directory,{recursive:true,force:true}));
 const run=()=>spawnSync(process.execPath,['scripts/hg.mjs','new',name],{cwd:ROOT,encoding:'utf8'});
 const first=run();assert.equal(first.status,0,first.stderr);
 const state=JSON.parse(await fs.readFile(path.join(directory,'project-state.json'),'utf8'));assert.equal(state.current_stage,'idea');assert.ok(Object.values(state.approved).every(x=>x===false));
 await fs.access(path.join(directory,'assets/gsap.min.js'));await fs.access(path.join(directory,'BRIEF.yaml'));await fs.access(path.join(directory,'review-record.json'));
 assert.deepEqual(await fs.readdir(path.join(directory,'assets/audio')),[]); // No silently inherited demo soundtrack/effects.
 const soundPlan=JSON.parse(await fs.readFile(path.join(directory,'music-cue-sheet.json'),'utf8'));assert.equal(soundPlan.project_id,name);assert.equal(soundPlan.music_decision.track_id,null);assert.equal(soundPlan.music_decision.status,'unselected');assert.deepEqual(soundPlan.sfx,[]);
 assert.notEqual(run().status,0);
});
test('Scaffold rejects a path outside the projects area',()=>{const r=spawnSync(process.execPath,['scripts/hg.mjs','new','../escape'],{cwd:ROOT,encoding:'utf8'});assert.notEqual(r.status,0);assert.match(r.stderr,/lowercase project name/);});
