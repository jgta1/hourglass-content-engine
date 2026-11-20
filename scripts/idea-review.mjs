import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {EVENT_STATUSES,wordingUpgrade,statusUpgrades,statusMessage} from './claim-status.mjs';
// Proposal preflight only: cannot establish source truth, relevance, comprehension or taste.
export function inspectIdeas(record){
 const errors=[],warnings=[],items=record?.ideas;
 if(!Array.isArray(items)||items.length<1||items.length>3)return {ok:false,errors:['Supply one to three ideas.'],scope:'mechanical proposal preflight'};
 for(const [i,idea] of items.entries()){
  const key=idea.id||String(i+1),o=idea.opening_3s||{};
  const words=String(o.spoken||'').trim().split(/\s+/).filter(Boolean).length,wpm=Number(o.estimated_wpm);
  const estimated=60*words/wpm;
  if(!words||!Number.isFinite(wpm)||wpm<100||wpm>200||estimated>3)errors.push(`${key}: opening_3s is not a credible <=3-second natural-read estimate; put the longer opening in opening_beat.`);
  if(!o.first_picture||!o.visible_claim||!idea.viewer_stake)errors.push(`${key}: supply the actual first picture, visible claim and audience stake.`);
  if(!Array.isArray(idea.claims)||!idea.claims.length)errors.push(`${key}: claims need checked source evidence, even at proposal stage.`);
  const used=new Set();
  for(const claim of idea.claims||[]){
   if(!claim.id||used.has(claim.id))errors.push(`${key}: missing or duplicate claim id.`);used.add(claim.id);
   if(!claim.wording||!claim.source_url||!/^https:\/\//.test(claim.source_url)||!claim.checked_on||!claim.support_excerpt)errors.push(`${key}/${claim.id}: record source URL, checked date and a short supporting excerpt.`);
   if(!['supported','attributed','pending'].includes(claim.verification))errors.push(`${key}/${claim.id}: mark supported, attributed or pending.`);
   if(!EVENT_STATUSES.includes(claim.event_status))errors.push(`${key}/${claim.id}: record the event status (${EVENT_STATUSES.join(', ')}); an announcement or agreement is not completion.`);
   // Status regression guard (generalised 2026-11-07 from the repayment case): wording must keep a
   // proposed/agreed/withdrawn action, or an excerpt describing a plan, from reading as completed.
   const upgraded=wordingUpgrade(claim);
   if(upgraded)errors.push(`${key}/${claim.id}: wording upgrades a proposed/agreed/withdrawn action to a completed one ("${upgraded}").`);
   if(idea.recommended&&claim.verification==='pending')errors.push(`${key}/${claim.id}: do not recommend a story whose central claim is still pending.`);
  }
  for(const id of idea.opening_claim_ids||[])if(!used.has(id))errors.push(`${key}: unknown opening claim id ${id}.`);
  // Visible-mechanism test (advisory, 2026-11-09 audit): name one object or state change the source
  // establishes that the viewer can watch happen. Competing attributed statements alone are flagged.
  const vm=idea.visible_mechanism,vmText=typeof vm==='string'?vm:vm?.description;
  const vmIds=(typeof vm==='object'&&vm?Array.isArray(vm.claim_ids)?vm.claim_ids:[]:[]).concat(Array.isArray(idea.visible_mechanism_claim_ids)?idea.visible_mechanism_claim_ids:[]);
  if(!String(vmText||'').trim())warnings.push(`${key}: no visible_mechanism; name one object or state change the viewer can watch happen.`);
  else if(!vmIds.length)warnings.push(`${key}: visible_mechanism cites no claim IDs; link it to the claim that establishes it.`);
  else{const cited=(idea.claims||[]).filter(c=>vmIds.includes(c.id));
   for(const id of vmIds)if(!used.has(id))warnings.push(`${key}: visible_mechanism cites unknown claim id ${id}.`);
   if(cited.length&&cited.every(c=>c.verification!=='supported'))warnings.push(`${key}: visible_mechanism rests only on attributed or pending claims; flag, defer or reframe unless a primary source shows the state change.`);}
  if(!Array.isArray(idea.opening_claim_ids)||!idea.opening_claim_ids.length)errors.push(`${key}: link the opening's facts to claim IDs.`);
  // The opening must carry the same status as the claims it cites (hook words and the longer beat).
  const cited=(idea.claims||[]).filter(c=>(idea.opening_claim_ids||[]).includes(c.id));
  for(const [where,text] of [['opening_3s.spoken',o.spoken],['opening_beat',idea.opening_beat],['opening_3s.visible_claim',o.visible_claim]])
   for(const u of statusUpgrades(text,cited,{where}))errors.push(`${key}: ${statusMessage(u)}`);
 }
 return {ok:errors.length===0,errors,warnings,scope:'Mechanical opening-budget, evidence-record and event-status checks only (lexical, sentence-scoped status guard); visible-mechanism warnings are advisory. Source truth, the first picture, audience relevance and taste require editorial review.'};
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 try{const file=process.argv[2];if(!file)throw Error('Supply the proposal JSON file.');const result=inspectIdeas(JSON.parse(await fs.readFile(file,'utf8')));console.log(JSON.stringify(result,null,2));if(!result.ok)process.exitCode=1;}
 catch(e){console.error(JSON.stringify({ok:false,error:e.message}));process.exitCode=1;}
}
