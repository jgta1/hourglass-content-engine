import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import crypto from 'node:crypto';
const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');

// A provider-approved copy is recipient-local configuration, never an edit to the hashed preset.
// These are owner evidence records, not proof that the provider offers a transfer to every account.
async function localVoiceCopies(root,preset){
 const base=path.join(root,'.voice'),file=path.join(base,'approved-copies.json');
 let text;
 try{if((await fs.lstat(base)).isSymbolicLink()||(await fs.lstat(file)).isSymbolicLink())throw Error('Local voice-copy records must not be symbolic links.');text=await fs.readFile(file,'utf8');}catch(e){if(e.code==='ENOENT')return [];throw e;}
 let record;try{record=JSON.parse(text);}catch{throw Error('Local voice-copy approval record is unreadable; no voice was selected.');}
 if(record.schema_version!==1||!Array.isArray(record.copies))throw Error('Invalid local voice-copy approval record.');
 const ids=new Set();
 for(const copy of record.copies){
  if(!['provider_copied_voice','reference_audio_clone'].includes(copy.kind)||copy.source_voice_id!==preset.voice_id||copy.model_id!==preset.model_id||typeof copy.voice_id!=='string'||!copy.voice_id.trim()||copy.voice_id===preset.voice_id||ids.has(copy.voice_id)||copy.approved!==true||copy.listening_match!=='approved'||!['copied_by','approved_by','provenance','audition_file'].every(k=>typeof copy[k]==='string'&&copy[k].trim())||!Number.isFinite(Date.parse(copy.copied_at))||!Number.isFinite(Date.parse(copy.approved_at))||!/^[a-f0-9]{64}$/i.test(copy.audition_sha256||''))throw Error('Local voice-copy approval is incomplete or is not a documented copy of Take B.');
  ids.add(copy.voice_id);
  const audio=path.resolve(root,copy.audition_file),boundary=path.resolve(base)+path.sep;
  if(!audio.startsWith(boundary))throw Error('Local copy audition must stay inside .voice/.');
  const real=await fs.realpath(audio),realBoundary=(await fs.realpath(base))+path.sep;if(!real.startsWith(realBoundary))throw Error('Local copy audition points outside .voice/.');
  if(crypto.createHash('sha256').update(await fs.readFile(real)).digest('hex')!==copy.audition_sha256)throw Error('Local copy audition changed; renew the listening approval before narration.');
 }
 return record.copies;
}

export async function housePreset(root=ROOT){
 let text;try{text=await fs.readFile(path.join(root,'runtime/house-voice.json'),'utf8');}catch(e){if(e.code!=='ENOENT')throw e;text=await fs.readFile(path.join(ROOT,'runtime/house-voice.json'),'utf8');}
 const p=JSON.parse(text);
 if(!p.voice_id||!p.model_id||!p.settings||!Array.isArray(p.approved_aliases))throw Error('Invalid committed house-voice preset.');
 p.approved_aliases=[...p.approved_aliases,...await localVoiceCopies(root,p)];
 const local=path.join(root,'.voice','active-voice.json');
 let active;try{active=JSON.parse(await fs.readFile(local,'utf8'));}catch(e){if(e.code==='ENOENT')return p;throw e;}
 const digest=x=>crypto.createHash('sha256').update(x).digest('hex');
 const read=async relative=>JSON.parse(await fs.readFile(path.join(root,relative),'utf8'));
 const recipe=await read('runtime/voice-recreation/option3.json');
 const design=await read('.voice/option3/design-result.json');
 const saved=await read('.voice/option3/save-result.json');
 const audition=await read('.voice/option3/audition-result.json');
 const recipeHash=digest(JSON.stringify(recipe.request));
 if(active.kind!=='owner_approved_alternative'||active.recipe_id!==recipe.id||active.recipe_sha256!==recipeHash||!active.approved_by?.trim()||!Number.isFinite(Date.parse(active.approved_at))||active.model_id!==p.model_id||active.model_id!==recipe.narration.model_id||!design.ok||!design.option3_pcm_identical||design.recipe_sha256!==recipeHash||!saved.ok||saved.voice_id!==active.voice_id||saved.recipe_sha256!==recipeHash||!audition.ok||audition.voice_id!==active.voice_id||audition.model_id!==active.model_id||audition.recipe_sha256!==recipeHash||audition.audio_sha256!==active.audio_sha256||digest(await fs.readFile(path.join(root,'.voice/option3/audition.mp3')))!==active.audio_sha256)throw Error('Local alternative voice approval is missing or stale. Preserve the original preset; review the recreation records before using speech.');
 return {...p,name:'Hourglass AU Portable Option 3',voice_id:active.voice_id,settings:recipe.narration.settings,reference_audio:'.voice/option3/audition.mp3',approved_aliases:[],voice_relationship:'owner_approved_alternative_not_original_take_b',original_reference_voice_id:p.voice_id};
}
export function assertHouseVoice({voiceId,modelId},p){
 const alias=p.approved_aliases.find(a=>a.voice_id===voiceId&&a.source_voice_id===p.voice_id&&a.approved===true&&a.listening_match==='approved'&&['copied_by','copied_at','approved_by','provenance'].every(k=>typeof a[k]==='string'&&a[k].trim()));
 if(voiceId!==p.voice_id&&!alias){const e=Error('voice_not_house_preset: this saved or shell voice ID is not the approved narrator or a documented owner-approved copy. No replacement or paid call was made.');e.code='voice_not_house_preset';throw e;}
 if(modelId!==p.model_id){const e=Error('model_not_house_preset: use the committed model; no silent model change is permitted.');e.code='model_not_house_preset';throw e;}
 return {voiceId,modelId};
}
