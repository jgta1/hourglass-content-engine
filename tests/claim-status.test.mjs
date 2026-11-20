import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import {inspectIdeas} from '../scripts/idea-review.mjs';
import {claimStatusErrors} from '../scripts/production-contract.mjs';
import {statusUpgrades,wordingUpgrade} from '../scripts/claim-status.mjs';

// Regression from the 2026-11-07 fresh end-to-end run (CBA voice-bot story). The first-pass proposal
// passed ideas:check although its hook turned an announced, later withdrawn plan into completed job
// losses. Preserved evidence: test-results/idea-proposals.first-pass-failed-2026-11-07.json (local).
const firstPass=()=>({ideas:[{id:'cba-voice-bot-reversal',recommended:true,
 viewer_stake:'Operators are told AI will absorb workload; a bank planned cuts on a bot saving, then reversed.',
 opening_3s:{spoken:'A bank cut 45 jobs for a voice bot.',estimated_wpm:180,first_picture:'45 lit headsets on desks.',visible_claim:'COMMONWEALTH BANK · JULY 2025 · 45 ROLES'},
 opening_beat:'A bank cut 45 jobs for a voice bot. Five weeks later, the bank apologised.',
 opening_claim_ids:['C2'],
 claims:[{id:'C2',wording:'In July 2025 CBA said 45 customer service roles in direct banking would be cut, linked to the voice bot.',source_url:'https://www.fsunion.org.au/cba-backflips-on-ai-cuts-but-the-threat-remains/',checked_on:'2026-11-07',support_excerpt:'In July, CBA announced it would cut 45 customer service roles',verification:'supported',event_status:'proposed'}]}]});

test('The actual first-pass hook fails: an announced redundancy plan cannot be voiced as completed cuts',()=>{
 const r=inspectIdeas(firstPass());assert.equal(r.ok,false);
 assert.ok(r.errors.some(e=>e.includes('opening_3s.spoken')&&e.includes('"cut"')),r.errors.join('\n'));
 assert.ok(r.errors.some(e=>e.includes('opening_beat')));
});
test('A status-preserving hook passes, and a withdrawn plan is a valid recorded status',()=>{
 const p=firstPass();p.ideas[0].opening_3s.spoken='Forty-five jobs were going to a voice bot.';
 p.ideas[0].opening_beat='A bank announced it would cut 45 jobs for a voice bot. Then the bank apologised.';
 p.ideas[0].claims[0].event_status='withdrawn';
 assert.deepEqual(inspectIdeas(p).errors,[]);
});
test('Claim wording cannot itself upgrade an open status; completed claims are untouched',()=>{
 assert.equal(wordingUpgrade({wording:'CBA cut 45 roles.',event_status:'withdrawn'}),'cut');
 assert.equal(wordingUpgrade({wording:'CBA said 45 roles would be cut.',event_status:'withdrawn'}),null);
 assert.equal(wordingUpgrade({wording:'The airline refunded the fare.',event_status:'completed',support_excerpt:'The airline refunded the fare on 3 May.'}),null);
 assert.deepEqual(statusUpgrades('The bank cut jobs.',[{id:'X',event_status:'completed'}]),[]);
});
test('Story contract flags the hook, captions and on-screen labels against the project claim ledger',async t=>{
 const dir=await fs.mkdtemp(path.join(os.tmpdir(),'hg-status-'));t.after(()=>fs.rm(dir,{recursive:true,force:true}));
 await fs.writeFile(path.join(dir,'claims.json'),JSON.stringify({claims:[{id:'C1',script_line:2,wording:'In July 2025 the bank said 45 roles would be cut.',event_status:'withdrawn',subject_terms:['jobs','roles']}]}));
 await fs.writeFile(path.join(dir,'narration.txt'),'A bank cut forty-five jobs for a voice bot.\n\nIn July, it said the roles would go.\n');
 let errors=await claimStatusErrors(dir);assert.ok(errors.some(e=>e.includes('narration paragraph 1')),errors.join('\n'));
 await fs.writeFile(path.join(dir,'narration.txt'),'A bank planned to cut forty-five jobs for a voice bot.\n\nIn July, it said the roles would go.\n');
 assert.deepEqual(await claimStatusErrors(dir),[]);
 await fs.writeFile(path.join(dir,'sync-map.json'),JSON.stringify({captions:[{text:'Forty-five jobs / axed for a bot.'}]}));
 await fs.writeFile(path.join(dir,'index.html'),'<div data-hg-essential>45 ROLES CUT</div><div>ANNOUNCED · TO BE CUT</div><script>const cut=1</script>');
 errors=await claimStatusErrors(dir,{stage:'preview'});
 assert.ok(errors.some(e=>e.includes('caption')));assert.ok(errors.some(e=>e.includes('on-screen text')&&e.includes('45 ROLES CUT')));
 assert.ok(!errors.some(e=>e.includes('TO BE CUT')));
 // A caption split across line spans is read as one sentence: attribution on line 1 covers line 2.
 await fs.writeFile(path.join(dir,'sync-map.json'),JSON.stringify({captions:[]}));
 await fs.writeFile(path.join(dir,'index.html'),'<p class="caption"><span class="ln">The bank said the bot had</span><span class="ln">cut calls by 2,000 a week.</span></p>');
 assert.deepEqual(await claimStatusErrors(dir,{stage:'preview'}),[]);
});

test('Mixed claims: subject_terms scope an open claim to sentences about it; undeclared claims stay conservative',()=>{
 const jobs={id:'C1',event_status:'withdrawn',subject_terms:['jobs','roles','forty-five','45']},payout={id:'C7',event_status:'agreed',subject_terms:['stay','payout']};
 assert.deepEqual(statusUpgrades('The bot cut calls by 2,000 a week.',[jobs,payout]),[],'an unrelated completed figure is not tested against open job/payout claims');
 const hit=statusUpgrades('The bank cut 45 roles.',[jobs,payout]);assert.equal(hit.length,1);assert.deepEqual(hit[0].claim_ids,['C1']);
 assert.equal(statusUpgrades('The bot cut calls by 2,000 a week.',[{id:'C9',event_status:'proposed'}]).length,1,'no subject_terms: conservative');
 assert.equal(statusUpgrades('Forty-five jobs were axed.',[jobs]).length,1);
});

test('A qualifier in a different clause cannot turn a completed refund into an agreed one',()=>{
 const claim={id:'R1',event_status:'agreed',subject_terms:['fee','refund']};
 assert.equal(statusUpgrades('The firm agreed to a review and refunded part of its fee.',[claim]).length,1);
 assert.equal(statusUpgrades('The firm removed a reference and agreed to refund part of its fee.',[claim]).length,0);
 assert.equal(statusUpgrades('The firm said it refunded part of its fee.',[claim]).length,1,'attribution alone does not preserve an agreed event status');
});

test('A recurring scoped claim is checked outside its original ledger paragraph',async t=>{
 const dir=await fs.mkdtemp(path.join(os.tmpdir(),'hg-recurring-'));t.after(()=>fs.rm(dir,{recursive:true,force:true}));
 await fs.writeFile(path.join(dir,'claims.json'),JSON.stringify({claims:[{id:'R1',event_status:'agreed',script_line:3,subject_terms:['fee','refund'],wording:'The firm agreed to refund part of its fee.'}]}));
 await fs.writeFile(path.join(dir,'narration.txt'),'A report had errors.\n\nThe firm agreed to a review and refunded part of its fee.\n\nThe firm agreed to refund part of its fee.');
 assert.ok((await claimStatusErrors(dir)).some(x=>x.includes('paragraph 2')));
});
test('Announcing an already completed act is not itself proof that it was only planned',()=>{
 assert.equal(wordingUpgrade({wording:'The company closed its branch.',event_status:'completed',support_excerpt:'The company announced the branch closed last Friday.'}),null);
});
