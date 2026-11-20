import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import {stringify} from 'yaml';
import {endingCtaWarnings} from '../scripts/production-contract.mjs';

async function projects(t){const root=await fs.mkdtemp(path.join(os.tmpdir(),'hg-cta-'));t.after(()=>fs.rm(root,{recursive:true,force:true}));return root;}
async function brief(root,name,ending_cta){const p=path.join(root,name);await fs.mkdir(p,{recursive:true});await fs.writeFile(path.join(p,'BRIEF.yaml'),stringify({contract_version:4,ending_cta}));return p;}

test('A story-specific ending passes without warnings',async t=>{
 const root=await projects(t);
 const p=await brief(root,'scam-film',{kind:'comment_prompt',spoken_line:'What could your conversations teach you? Talk to Hourglass.',on_screen_line:'Would you keep a scammer talking? Tell us below.',connects_to:'the opening scam call'});
 assert.deepEqual(await endingCtaWarnings(p,{ending_cta:{kind:'comment_prompt',spoken_line:'What could your conversations teach you? Talk to Hourglass.',on_screen_line:'Would you keep a scammer talking? Tell us below.',connects_to:'the opening scam call'}}),[]);
});

test('Missing, generic, unconnected and copied endings are flagged',async t=>{
 const root=await projects(t);
 await brief(root,'first',{kind:'contact',spoken_line:'Book a call with Hourglass.',connects_to:'x'});
 const p=await brief(root,'second',{});
 assert.deepEqual(await endingCtaWarnings(p,{}),['ending_cta_missing']);
 const w=await endingCtaWarnings(p,{ending_cta:{kind:'follow',spoken_line:'Follow for more',on_screen_line:'Book a call with Hourglass.'}});
 assert.ok(w.includes('ending_cta_connection_missing'));
 assert.ok(w.includes('ending_cta_generic:Follow for more'));
 assert.ok(w.includes('ending_cta_repeated:first'));
 assert.deepEqual(await endingCtaWarnings(p,{ending_cta:{kind:'none'}}),['ending_cta_none_without_reason']);
});

test('A superseded predecessor (re-narrated copy) is not counted as a repeated ending',async t=>{
 const root=await projects(t);
 const line='Which job would you turn into a skill first?';
 const old=await brief(root,'promo',{kind:'comment_prompt',spoken_line:line,connects_to:'x'});
 await fs.writeFile(path.join(old,'project-state.json'),JSON.stringify({current_stage:'superseded',superseded_by:'projects/promo-r3'}));
 const p=await brief(root,'promo-r3',{kind:'comment_prompt',spoken_line:line,connects_to:'x'});
 assert.deepEqual(await endingCtaWarnings(p,{ending_cta:{kind:'comment_prompt',spoken_line:line,connects_to:'the opening problem'}}),[]);
});
