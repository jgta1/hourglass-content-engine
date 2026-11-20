import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {parse} from 'yaml';
import {validateVisualStory} from './visual-story.mjs';
import {approvalProvenanceErrors} from './status.mjs';
import {reviewFingerprint} from './review-inputs.mjs';
import {shotReportErrors} from './shots.mjs';
import {reviewErrors as viewpointErrors,imageArtifactErrors} from './viewpoint-review.mjs';
import crypto from 'node:crypto';
import {Parser} from 'htmlparser2';
import {mediaLedgerErrors} from './media-ledger-check.mjs';
import {EVENT_STATUSES,isOpen,wordingUpgrade,statusUpgrades,statusMessage} from './claim-status.mjs';
const filled=x=>typeof x==='string'&&x.trim()&&!/^(pending|null|tbd|todo|n\/a)$/i.test(x.trim());
const read=async(file,format=JSON.parse)=>{try{return format(await fs.readFile(file,'utf8'));}catch(e){if(e.code==='ENOENT')return null;throw e;}};
// Visible text grouped by block (a caption <p> with <span> lines is one sentence; each SVG <text> is one label).
const BLOCKS=new Set(['p','div','li','h1','h2','h3','h4','h5','h6','text','figcaption','td','th','button','label']);
function visibleText(html){const out=[],stack=[];let skip=0;const p=new Parser({onopentag(n){if(n==='script'||n==='style')skip++;else if(BLOCKS.has(n))stack.push([]);},onclosetag(n){if(n==='script'||n==='style')skip--;else if(BLOCKS.has(n)){const t=stack.pop().join(' ').replace(/\s+/g,' ').trim();if(t)out.push(t);}},ontext(t){if(!skip&&t.trim()){if(stack.length)stack[stack.length-1].push(t.trim());else out.push(t.trim());}}});p.write(html);p.end();return out;}
export async function claimStatusErrors(project,{stage='story'}={}){
 const ledger=await read(path.join(project,'claims.json'));if(!ledger)return [];
 const claims=Array.isArray(ledger.claims)?ledger.claims:[],errors=[];
 for(const c of claims){
  if(c.event_status!==undefined&&!EVENT_STATUSES.includes(c.event_status))errors.push('claim_event_status_invalid:'+c.id);
  const verb=wordingUpgrade(c);if(verb)errors.push(`claim_status_upgraded:${c.id}: wording uses "${verb}" for an action that is ${c.event_status||'described as planned/agreed in its source'}`);
 }
 const open=claims.filter(isOpen);if(!open.length)return errors;
 const narration=await fs.readFile(path.join(project,'narration.txt'),'utf8').catch(()=>'');
 const paragraphs=narration.split(/\n\s*\n/).map(x=>x.trim()).filter(Boolean);
 // Check the paragraph each open claim is used in, plus the opening paragraph (the hook) for all open claims.
 const scoped=new Map();
 for(const c of open){const lines=[1,...(Array.isArray(c.subject_terms)&&c.subject_terms.length?paragraphs.map((_,i)=>i+1):Number.isInteger(c.script_line)?[c.script_line]:paragraphs.map((_,i)=>i+1))];for(const n of lines){if(!scoped.has(n))scoped.set(n,[]);scoped.get(n).push(c);}}
 for(const [n,cs] of scoped)for(const u of statusUpgrades(paragraphs[n-1],cs,{where:'narration paragraph '+n}))errors.push('claim_status_upgraded_in_text:'+statusMessage(u));
 if(stage!=='story'){
  const map=await read(path.join(project,'sync-map.json'));
  for(const cap of map?.captions||[])for(const u of statusUpgrades(String(cap.text||'').replace(/\s*\/\s*/g,' '),open,{where:'caption'}))errors.push('claim_status_upgraded_in_text:'+statusMessage(u));
  const html=await fs.readFile(path.join(project,'index.html'),'utf8').catch(()=>null);
  if(html)for(const t of visibleText(html))for(const u of statusUpgrades(t,open,{where:'on-screen text'}))errors.push('claim_status_upgraded_in_text:'+statusMessage(u));
 }
 return [...new Set(errors)];
}
// Disputed or attributed figures should read as statements, not live meters (2026-11-09 audit, rule 3).
// Every HG.counter target must either cite its claims (data-hg-claims="C1 C2") or declare itself a
// dramatised clock/timer (data-hg-illustrative="..."). A counter citing a claim that is not
// verification "supported" is flagged. Advisory: it reads markup, not meaning.
export async function counterClaimWarnings(project){
 const html=await fs.readFile(path.join(project,'index.html'),'utf8').catch(()=>null);if(!html)return [];
 const ledger=await read(path.join(project,'claims.json'));const claims=new Map((ledger?.claims||[]).map(c=>[c.id,c]));
 const ids=[...new Set([...html.matchAll(/HG\.counter\(\s*\w+\s*,\s*['"]#([\w-]+)['"]/g)].map(m=>m[1]))],out=[];
 for(const id of ids){
  const tag=html.match(new RegExp('<[a-zA-Z]+[^>]*\\sid=["\']'+id+'["\'][^>]*>'))?.[0]||'';
  if(/data-hg-illustrative\s*=/.test(tag))continue;
  const cited=(tag.match(/data-hg-claims\s*=\s*["']([^"']*)["']/)?.[1]||'').split(/[\s,]+/).filter(Boolean);
  if(!cited.length){out.push('counter_claim_unlinked:#'+id+' (cite data-hg-claims, or mark data-hg-illustrative for a dramatised clock)');continue;}
  for(const c of cited){const claim=claims.get(c);if(!claim)out.push('counter_claim_unknown:#'+id+':'+c);else if(claim.verification!=='supported')out.push('counter_animates_unsupported_claim:#'+id+':'+c+' (show an attributed figure as a quoted statement, not a counting meter)');}
 }
 return out;
}
// Story-specific endings: the ask must grow out of this film and must not be boilerplate or copied
// from a sibling project. Warnings only: a person judges whether the ask is earned.
const GENERIC_CTA=[/follow for more/i,/like and (subscribe|follow)/i,/smash (that|the) like/i,/link in (the )?bio/i,/^(what do you think\??|thoughts\??)$/i,/let (me|us) know (what you think )?in the comments\.?$/i,/contact us today/i,/don'?t forget to (like|follow|subscribe)/i,/share (this )?with a friend/i];
const norm=x=>String(x||'').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();
// A superseded project (current_stage "superseded", e.g. a folder replaced by a re-narrated copy) is a record,
// not a live sibling: its ending and track are expected to match its replacement.
async function liveSibling(dir){const st=await fs.readFile(path.join(dir,'project-state.json'),'utf8').then(JSON.parse).catch(()=>null);return st?.current_stage!=='superseded';}
export async function endingCtaWarnings(project,brief){
 const c=brief?.ending_cta;const out=[];
 if(!c||!filled(c.kind)){out.push('ending_cta_missing');return out;}
 if(c.kind==='none'){if(!filled(c.none_reason))out.push('ending_cta_none_without_reason');return out;}
 if(!['comment_prompt','contact','resource','follow'].includes(c.kind))out.push('ending_cta_kind_unknown:'+c.kind);
 if(!filled(c.spoken_line)&&!filled(c.on_screen_line))out.push('ending_cta_lines_missing');
 if(!filled(c.connects_to))out.push('ending_cta_connection_missing');
 for(const line of [c.spoken_line,c.on_screen_line].filter(filled))if(GENERIC_CTA.some(r=>r.test(line.trim())))out.push('ending_cta_generic:'+line.trim());
 const mine=new Set([c.spoken_line,c.on_screen_line].filter(filled).map(norm));
 const siblings=await fs.readdir(path.dirname(project),{withFileTypes:true}).catch(()=>[]);
 for(const entry of siblings.filter(e=>e.isDirectory()&&e.name!==path.basename(project))){
  if(!await liveSibling(path.join(path.dirname(project),entry.name)))continue;
  const other=await read(path.join(path.dirname(project),entry.name,'BRIEF.yaml'),parse).catch(()=>null);
  const o=other?.ending_cta;if(!o)continue;
  for(const line of [o.spoken_line,o.on_screen_line].filter(filled))if(mine.has(norm(line)))out.push('ending_cta_repeated:'+entry.name);
 }
 return [...new Set(out)];
}
// A music bed that drops out and returns, or steps level between sections, reads as a mistake
// (owner review, 16 Nov 2026: "comes in and cuts out"). One continuous bed is the default; a deliberate
// change of level or a cut needs a person to listen. Placement heuristic only; not a listening verdict.
export async function musicContinuityWarnings(project){
 const html=await fs.readFile(path.join(project,'index.html'),'utf8').catch(()=>null);if(!html)return [];
 const nodes=[];const p=new Parser({onopentag(n,a){if(n==='audio'&&a['data-audio-group']==='music'){const start=Number(a['data-start']),dur=Number(a['data-duration']),vol=Number(a['data-volume']??1);if(Number.isFinite(start)&&Number.isFinite(dur))nodes.push({id:a.id||'?',start,end:start+dur,vol:Number.isFinite(vol)?vol:1});}}});p.write(html);p.end();
 nodes.sort((a,b)=>a.start-b.start);const out=[];
 for(let i=1;i<nodes.length;i++){const a=nodes[i-1],b=nodes[i];
  if(b.start-a.end>0.05)out.push(`music_bed_gap:${a.end.toFixed(2)}-${b.start.toFixed(2)}`);
  const hi=Math.max(a.vol,b.vol),lo=Math.min(a.vol,b.vol);if(lo>0&&hi/lo>1.25)out.push(`music_level_step:${a.vol}->${b.vol}@${b.start.toFixed(2)}`);}
 return out;
}
// Spoken lists that restart their own count ("One cleans up… One studies…") sound like a slip.
// Flags an enumerator that opens more than one sentence. Lexical heuristic; a listener still judges.
export function enumerationRepeatWarnings(narration){
 const words=['one','first','second','third','another','next'];const counts={};
 for(const sentence of String(narration||'').split(/(?<=[.!?])\s+|\n+/)){const w=(sentence.trim().match(/^(?:and\s+|then\s+|the\s+)?([a-z]+)/i)||[])[1];if(w&&words.includes(w.toLowerCase()))counts[w.toLowerCase()]=(counts[w.toLowerCase()]||0)+1;}
 return Object.entries(counts).filter(([w,n])=>n>1&&w!=='another'&&w!=='next').map(([w,n])=>`enumeration_repeats:${w}x${n}`);
}
export async function validateContract(project,{stage='story',tracks}={}){
 const brief=await read(path.join(project,'BRIEF.yaml'),parse),state=await read(path.join(project,'project-state.json'));
 const version=Math.max(Number(brief?.contract_version)||0,Number(state?.contract_version)||0);
 const required=[2,3,4].includes(version);
 const errors=[],warnings=[];
 if(!required)return {required:false,errors,warnings,scope:'Legacy reference: no new-contract acceptance inferred.'};
 if(!brief){errors.push('brief_missing');return {required,errors,warnings};}
 errors.push(...approvalProvenanceErrors(state||{}));
 errors.push(...await mediaLedgerErrors(project,{required:version>=4}));
 const visual=await validateVisualStory(project,{stage,required:version>=3,shotsRequired:version>=4});
 errors.push(...visual.errors);warnings.push(...(visual.warnings||[]));
 if(stage!=='story')warnings.push(...await counterClaimWarnings(project));
 // Contract 4 preview: the built camera must match the shot plan for the current inputs.
 if(version>=4&&stage!=='story'){
  const shots=await read(path.join(project,'qa/shots/latest.json'));
  const raw=await fs.readFile(path.join(project,'visual-story.json')).catch(()=>null);
  const plan=raw?JSON.parse(raw.toString('utf8')):null;
  errors.push(...shotReportErrors(shots,{plan,inputs:await reviewFingerprint(project),planHash:raw?crypto.createHash('sha256').update(raw).digest('hex'):null}));
  // Coordinates are not a viewpoint: each shot's actual landing frame must be reviewed against its promise.
  if(plan?.shots?.length){const view=await read(path.join(project,'viewpoint-review.json'));errors.push(...viewpointErrors(view,{inputs:await reviewFingerprint(project),shots:plan.shots}),...await imageArtifactErrors(project,view));}
 }
 // Claim-stage status consistency: narration (and, at preview, captions and on-screen text) must not
 // voice a proposed/agreed/withdrawn action as completed. Lexical heuristic; a person still checks meaning.
 errors.push(...await claimStatusErrors(project,{stage}));
 const ending=brief.story_clarity?.ending||{};
 if(!['documented_outcome','higher_level_meaning','evidence_bridge','viewer_relevance','source_and_scope_limit','opening_payoff'].every(k=>filled(ending[k])))errors.push('brief_ending_incomplete');
 if(!filled(brief.story_clarity?.governing_question)||!filled(brief.story_clarity?.plain_language_retelling))errors.push('story_clarity_incomplete');
 if(brief.voice?.route!=='house_preset')errors.push('voice_route_not_house_preset');
 if(version>=4)warnings.push(...await endingCtaWarnings(project,brief));
 if(version>=4){warnings.push(...enumerationRepeatWarnings(await fs.readFile(path.join(project,'narration.txt'),'utf8').catch(()=>'')));if(stage!=='story')warnings.push(...await musicContinuityWarnings(project));}
 const cue=await read(path.join(project,'music-cue-sheet.json'));
 if(!cue){errors.push('music_cue_sheet_missing');return {required,errors,warnings};}
 const d=cue.music_decision||{};
 if(!['selected','intentional_silence'].includes(d.status)||!['story_emotion','musical_character','fit_reason'].every(k=>filled(d[k]))||(d.status==='selected'&&!filled(d.track_id)))errors.push('music_decision_incomplete');
 if(!Array.isArray(d.recent_projects_checked)||(!d.recent_projects_checked.length&&!filled(d.history_note)))errors.push('music_history_not_checked');
 if(d.status==='selected')for(const ref of d.recent_projects_checked||[]){
  if(!ref||!filled(ref.project_id)||!filled(ref.track_id)){errors.push('music_history_record_incomplete');continue;}
  if(ref.track_id===d.track_id&&!filled(d.reuse_reason_if_applicable))warnings.push('music_track_reused_without_reason:'+ref.project_id);
 }
 // Also inspect actual sibling projects; declared history alone is not proof of variety.
 const siblings=await fs.readdir(path.dirname(project),{withFileTypes:true});
 for(const entry of siblings.filter(e=>e.isDirectory()&&e.name!==path.basename(project))){
  if(!await liveSibling(path.join(path.dirname(project),entry.name)))continue;
  const previous=await read(path.join(path.dirname(project),entry.name,'music-cue-sheet.json'));
  if(d.status==='selected'&&previous?.music_decision?.track_id===d.track_id&&!filled(d.reuse_reason_if_applicable))warnings.push('music_track_reused_without_reason:'+entry.name);
 }
// Music chosen against written criteria from a real comparison, not by default (owner review, Nov 2026). Warnings only.
 if(d.status==='selected'){
  const c=d.criteria||{};if(!['story_emotion','energy_arc','genre_and_texture'].every(k=>filled(c[k])))warnings.push('music_criteria_missing');
  if(!Array.isArray(d.candidates_considered)||d.candidates_considered.filter(x=>x&&filled(x.track_id||x.reference)&&filled(x.verdict)).length<2)warnings.push('music_candidates_not_compared');
  const ps=d.platform_sound;if(ps?.wanted&&!(filled(ps.reference)&&Array.isArray(ps.search_terms)&&ps.search_terms.length&&filled(ps.fallback_master_track_id)))warnings.push('platform_sound_plan_incomplete');
 }
 if(!Array.isArray(cue.sfx))errors.push('sfx_plan_missing');
 if(!cue.sfx?.length&&!filled(cue.sound_design?.no_sfx_reason))errors.push('sfx_silence_reason_missing');
 const ids=new Set();const map=stage==='story'?null:await read(path.join(project,'sync-map.json'));
 for(const s of cue.sfx||[]){
  if(!['id','file','visible_action_id','material','sync_point','reason'].every(k=>filled(s[k])))errors.push('sfx_cue_incomplete:'+String(s.id));
  if(ids.has(s.id))errors.push('sfx_duplicate_id:'+s.id);ids.add(s.id);
  if(stage!=='story'){
   if(!Number.isFinite(s.start)||s.start<0||!Number.isFinite(s.duration)||s.duration<=0)errors.push('sfx_timing_invalid:'+s.id);
   const event=map?.events?.find(e=>e.id===s.visible_action_id);
   if(!event||!Number.isFinite(event.visual_time_sec))errors.push('sfx_visible_event_missing:'+s.id);
   else if(Math.abs(s.start-event.visual_time_sec)>.12)errors.push('sfx_sync_mismatch:'+s.id);
   const file=path.resolve(project,s.file||'');
   if(!file.startsWith(path.resolve(project)+path.sep))errors.push('sfx_path_outside_project:'+s.id);
   else if(!await fs.access(file).then(()=>true,()=>false))errors.push('sfx_file_missing:'+s.id);
   const placed=tracks?.find(t=>t.id===s.id&&t.group==='sfx');
   if(tracks&&(!placed||placed.src!==s.file||Math.abs(placed.start-s.start)>.02||Math.abs(placed.duration-s.duration)>.02))errors.push('sfx_placement_mismatch:'+s.id);
  }
 }
 if(stage!=='story'&&tracks){
  for(const t of tracks.filter(t=>t.group==='sfx'))if(!ids.has(t.id))errors.push('unplanned_sfx:'+t.id);
  const music=tracks.filter(t=>t.group==='music');
  if(d.status==='selected'&&!music.length)errors.push('selected_music_not_placed');
  if(d.status==='intentional_silence'&&music.length)errors.push('music_placed_despite_silence_plan');
 }
 return {required,errors:[...new Set(errors)],warnings:[...new Set(warnings)],scope:'Completeness, placement and cue timing only; not truth, engagement, perceived quality or human approval.'};
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 validateContract(path.resolve(process.argv[2]),{stage:process.argv[3]||'story'}).then(r=>{console.log(JSON.stringify(r));if(r.errors.length)process.exitCode=1;}).catch(()=>{console.log(JSON.stringify({required:true,errors:['production_contract_unreadable'],warnings:[]}));process.exitCode=1;});
}
