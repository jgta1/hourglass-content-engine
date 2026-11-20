import fs from 'node:fs/promises';
import path from 'node:path';
const filled=x=>typeof x==='string'&&x.trim()&&!/^(tbd|todo|pending|null|n\/a)$/i.test(x.trim());
// A state is visible when the viewer can see it: a nonverbal change (visible_state) is as valid as a
// written label (visible_label). Labels are optional.
const visible=s=>filled(s?.visible_state)||filled(s?.visible_label);
const point=p=>Array.isArray(p)&&p.length===2&&p.every(Number.isFinite);

// Spatial shot plan (contract 4). Records the viewer's relationship to an actual subject/action and
// the promised framing, so a reframe can be checked against the built timeline. No shot count and
// no movement quota: a stated hold is valid; a move or cut needs a reason tied to the action.
export function validateShots(data,{required=false}={}){
 const errors=[],warnings=[],shots=data?.shots;
 if(shots===undefined)return {errors:required?['shot_plan_missing']:[],warnings};
 if(!Array.isArray(shots)||!shots.length)return {errors:['shot_plan_empty'],warnings};
 const ids=new Set();
 shots.forEach((s,i)=>{
  const id=filled(s?.id)?s.id:'#'+(i+1);
  if(ids.has(id))errors.push('shot_duplicate_id:'+id);ids.add(id);
  if(!['subject','viewer_relationship','action'].every(k=>filled(s?.[k]))||!visible(s))errors.push('shot_incomplete:'+id);
  if(i<shots.length-1&&!filled(s?.handoff))errors.push('shot_handoff_missing:'+id);
  const c=s?.camera;
  if(!c||!['move','cut','hold'].includes(c.type)||!filled(c.reason)){errors.push('shot_camera_incomplete:'+id);return;}
  if(!filled(c.event_id)&&!Number.isFinite(c.at_sec))errors.push('shot_camera_time_missing:'+id);
  if(c.type!=='hold'&&(!point(c.focus)||!Number.isFinite(c.scale)||c.scale<=0))errors.push('shot_camera_framing_missing:'+id);
  if(c.type==='move'&&!(Number.isFinite(c.duration_sec)&&c.duration_sec>0))errors.push('shot_camera_duration_missing:'+id);
  if(i===0&&c.type==='hold')errors.push('shot_first_needs_framing:'+id);
  const prev=shots[i-1];
  if(prev&&c.type!=='hold'&&filled(prev.subject)&&prev.subject.trim().toLowerCase()===String(s.subject||'').trim().toLowerCase())
   warnings.push('shot_reframes_same_subject:'+id+' (a closer view of the same thing is not a new relationship to the subject; confirm the action changes)');
 });
 return {errors,warnings};
}

export async function validateVisualStory(project,{stage='story',required=false,shotsRequired=false}={}){
 let data;try{data=JSON.parse(await fs.readFile(path.join(project,'visual-story.json'),'utf8'));}catch(e){if(e.code==='ENOENT')return {required,errors:required?['visual_story_missing']:[],warnings:[],scope:'Completeness, not visual comprehension.'};throw e;}
 const errors=[],beats=data.beats;
 if(!Array.isArray(beats)||!beats.some(b=>b.role==='central_proof'))errors.push('visual_central_proof_missing');
 let events=[];if(stage!=='story')try{events=JSON.parse(await fs.readFile(path.join(project,'sync-map.json'),'utf8')).events||[];}catch{}
 for(const b of beats||[]){
  if(!['id','kind','viewer_understanding','original_meaning','changed_meaning','consequence','factual_limit'].every(k=>filled(b[k]))||!Array.isArray(b.source_claims)||!b.source_claims.length||!b.source_claims.every(filled))errors.push('visual_explanation_incomplete:'+b.id);
  if(b.role==='central_proof'&&(!Array.isArray(b.states)||b.states.length<2||!b.states.every(s=>filled(s.role)&&visible(s)&&filled(s.event_id))))errors.push('visual_states_missing:'+b.id);
  if(b.kind==='reclassification'){
   if(!filled(b.same_object_id)||!['evidence','interpretation','consequence'].every(role=>b.states?.some(s=>s.role===role&&visible(s)&&filled(s.event_id))))errors.push('reclassification_states_missing:'+b.id);
  }
  if(stage!=='story')for(const s of b.states||[])if(!events.some(e=>e.id===s.event_id&&Number.isFinite(e.visual_time_sec)))errors.push('visual_event_missing:'+s.event_id);
 }
 const shots=validateShots(data,{required:shotsRequired});errors.push(...shots.errors);
 if(stage!=='story')for(const s of data.shots||[])if(filled(s?.camera?.event_id)&&!events.some(e=>e.id===s.camera.event_id&&Number.isFinite(e.visual_time_sec)))errors.push('shot_event_missing:'+s.camera.event_id);
 return {required,errors:[...new Set(errors)],warnings:[...new Set(shots.warnings)],scope:'Recorded explanatory chain, shot plan and event references only. A person must still judge whether the pictures explain it.'};
}
