import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
export function approvalProvenanceErrors(state){
 return (state.approvals_log||[]).filter(a=>/user/i.test(a.by||'')&&(/implicit|inferred/i.test(a.by||'')||/not answered|no (?:answer|reply|response)|silence/i.test(a.evidence||''))).map(a=>'approval_not_explicit:'+a.decision);
}
export async function projectStatus(project){
 const state=JSON.parse(await fs.readFile(path.join(project,'project-state.json'),'utf8'));
 const original=path.join(project,'assets/audio/generated/narration-provider-original.mp3');
 const hasNarration=await fs.access(original).then(()=>true,()=>false);
 const needsNewNarration=state.current_stage==='narration'&&!hasNarration;
 const warnings=approvalProvenanceErrors(state);
 if(hasNarration&&state.voice?.connection==='browser_authorisation_required')warnings.push('stale_voice_status_existing_narration_must_be_reused');
 return {project_id:state.project_id,stage:state.current_stage,approved:state.approved,narration_available:hasNarration,new_narration_required:needsNewNarration,voice_access_action:hasNarration?'Reuse existing narration; no sign-in needed for picture work.':needsNewNarration?'Check saved access before offering sign-in.':'No narration asset yet. Continue the current stage; connect only when approved narration is needed.',voice_access_for_future_generation:'Historical generation is not current recipient access.',warnings,recipient_account_test:{owner:'Hourglass during its own onboarding',required_from_sender:false,required_for_recipient_new_speech:true,verified:state.voice?.recipient_access_verified===true},scope:'Derived local status; no login, provider request or approval is created.'};
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const project=path.resolve(ROOT,process.argv[2]||'');
 if(!process.argv[2]||!project.startsWith(ROOT+path.sep))throw Error('Supply a project inside this pack.');
 projectStatus(project).then(r=>console.log(JSON.stringify(r,null,2))).catch(e=>{console.error(JSON.stringify({ok:false,error:e.message}));process.exitCode=1;});
}
