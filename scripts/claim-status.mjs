// Claim-stage event-status consistency (added 2026-11-07 after a fresh-run failure: an announced,
// later withdrawn redundancy plan was voiced as "A bank cut 45 jobs"). A planned, agreed or withdrawn
// action must not be spoken, captioned or labelled as completed. Deliberately lexical and clause-
// scoped: it catches the common upgrade (completed verb with no status qualifier in the same
// clause); it cannot establish truth, and a qualifier word does not prove the wording is accurate.
export const OPEN_STATUSES=Object.freeze(['proposed','agreed','withdrawn']);
export const EVENT_STATUSES=Object.freeze(['not_applicable',...OPEN_STATUSES,'completed']);
const COMPLETED=/\b(?:cut|cuts|axed|axes|sacked|sacks|fired|fires|laid off|lays off|made redundant|makes redundant|replaced|replaces|refunded|repaid|paid back|closed|closes|shut|shuts|banned|bans|scrapped|scraps|cancell?ed|deleted|removed|eliminated|slashed|dumped)\b/i;
const QUALIFIER=/\b(?:announc\w*|plan|plans|planned|planning|propos\w*|would|will|to be|set to|going to|agree\w*|promis\w*|offer\w*|intend\w*|threaten\w*|wanted|tried|attempt\w*|could|might|may|consider\w*|backed down|back down|revers\w*|withdr\w*|never|didn't|did not)\b/i;
const FUTURE_EXCERPT=/\b(?:agreed to|will|would|plans? to|planned|proposed|to be|intends? to|set to)\b/i;
export function sentences(text){return String(text||'').split(/(?<=[.!?])\s+|\n+/).map(s=>s.trim()).filter(Boolean);}
export function clauses(text){return String(text||'').split(/\s*(?:;|\b(?:and|but|whereas|while)\b)\s*/i).map(s=>s.trim()).filter(Boolean);}
export function completedVerb(sentence){const m=COMPLETED.exec(sentence);return m&&!QUALIFIER.test(sentence)?m[0]:null;}
export const isOpen=claim=>OPEN_STATUSES.includes(claim?.event_status);
// Text that refers to open claims must keep their status in every sentence that uses a completion verb.
// Mixed-claim scoping (2026-11-07): a claim may declare subject_terms (e.g. ["jobs","roles","45"]); it
// then governs only sentences that mention one of them, so an attributed completed figure in the same
// story ("the bank said the bot cut calls") is not tested against an unrelated open claim. A claim
// without subject_terms stays conservative and governs every sentence.
const mentions=(sentence,claim)=>!Array.isArray(claim.subject_terms)||!claim.subject_terms.length||claim.subject_terms.some(t=>new RegExp('(^|[^\\w])'+String(t).replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'($|[^\\w])','i').test(sentence));
export function statusUpgrades(text,claims,{where='text'}={}){
 const open=(claims||[]).filter(isOpen);if(!open.length)return [];
 return sentences(text).flatMap(s=>clauses(s).flatMap(clause=>{const verb=completedVerb(clause);if(!verb)return [];const relevant=open.filter(c=>mentions(clause,c));return relevant.length?[{where,sentence:clause,verb,claim_ids:relevant.map(c=>c.id)}]:[];}));
}
// The claim's own wording: open status, or an excerpt that describes a plan/agreement, cannot be worded as done.
export function wordingUpgrade(claim){
 const verb=clauses(claim?.wording||'').map(completedVerb).find(Boolean);
 return verb&&(isOpen(claim)||FUTURE_EXCERPT.test(claim?.support_excerpt||claim?.exact_source_text||''))?verb:null;
}
export const statusMessage=u=>`${u.where}: "${u.sentence}" uses "${u.verb}" as a completed action, but claim ${u.claim_ids.join('/')} is ${'proposed/agreed/withdrawn'}; keep the status (announced, planned, said it would, agreed to).`;
