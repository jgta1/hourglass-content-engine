import fs from 'node:fs/promises';
import path from 'node:path';
import {parseEnv} from 'node:util';
import {housePreset,assertHouseVoice} from './house-voice.mjs';
import {randomUUID} from 'node:crypto';
import {providerFailure,failureMessage} from './provider-error.mjs';

export const API='https://api.elevenlabs.io';
export async function loadVoiceConfig(root,environment=process.env){
 let local={};
 for(const name of ['.env','.env.local']){
  try{const file=path.join(root,name);if((await fs.lstat(file)).isSymbolicLink())throw Error('Refusing a symbolic-link credential file.');await fs.chmod(file,0o600);local={...local,...parseEnv(await fs.readFile(file,'utf8'))};}
  catch(e){if(e.code!=='ENOENT')throw e;}
 }
 // Explicit shell values win. Browser-onboarding .env.local wins over .env.
 const values={...local,...Object.fromEntries(Object.entries(environment).filter(([,v])=>v!==undefined&&v!==''))};
 const preset=await housePreset(root);
 return {key:values.ELEVENLABS_API_KEY||'',voiceId:values.ELEVENLABS_VOICE_ID||preset.voice_id,modelId:values.ELEVENLABS_MODEL_ID||preset.model_id};
}
export async function providerGet(endpoint,key,fetcher=fetch){
 const response=await fetcher(API+endpoint,{headers:{'xi-api-key':key},signal:AbortSignal.timeout(30000)});
 if(!response.ok){
  const failure=await providerFailure(response);const error=Error(failureMessage(failure));error.failure=failure;error.provider_endpoint=endpoint;throw error;
 }
 return response.json();
}
export async function discoverVoices(key,fetcher=fetch){
 if(!key||/[\r\n]/.test(key))throw Error('Enter a valid API key in this local form.');
 const rawModels=await providerGet('/v1/models',key,fetcher);
 const voices=[];let next='';let truncated=false;
 for(let page=0;page<10;page++){
  const params=new URLSearchParams({page_size:'100'});if(next)params.set('next_page_token',next);
  const data=await providerGet('/v2/voices?'+params,key,fetcher);
  voices.push(...(data.voices||[]).map(v=>({voice_id:v.voice_id,name:v.name,category:v.category||'unknown'})));
  if(!data.has_more)break;next=data.next_page_token;
  if(!next)throw Error('The provider returned an incomplete voice list.');
  if(page===9)truncated=true;
 }
 const models=rawModels.filter(m=>m.can_do_text_to_speech).map(m=>({model_id:m.model_id,name:m.name}));
 return {voices,models,truncated};
}
export async function checkVoiceConfig(config,fetcher=fetch,preset){
 assertHouseVoice(config,preset||await housePreset());
 const missing=[['ELEVENLABS_API_KEY',config.key],['ELEVENLABS_VOICE_ID',config.voiceId],['ELEVENLABS_MODEL_ID',config.modelId]].filter(([,v])=>!v).map(([k])=>k);
 if(missing.length)throw Error('Missing '+missing.join(', ')+'. Run npm run voice:connect.');
 const [voice,models]=await Promise.all([providerGet('/v1/voices/'+encodeURIComponent(config.voiceId),config.key,fetcher),providerGet('/v1/models',config.key,fetcher)]);
 if(voice.voice_id!==config.voiceId)throw Error('Voice identity mismatch in provider reply.');
 const model=models.find(m=>m.model_id===config.modelId&&m.can_do_text_to_speech);
 if(!model)throw Error('The configured model is absent from the current text-to-speech model list. Run npm run voice:connect; no model was substituted.');
 return {ok:true,voice_id:voice.voice_id,voice_name:voice.name,voice_category:voice.category||'unknown',model_id:model.model_id,model_name:model.name,identity_verified_by_id:true,key_cap_known:false,key_permissions_verified:['voices_read','models_read'],text_to_speech_permission_verified:false,generation_tested:false,billing_or_model_voice_combination_tested:false};
}
export async function saveVoiceConfig(root,config){
 assertHouseVoice(config,await housePreset(root));
 for(const value of [config.key,config.voiceId,config.modelId])if(!value||/[\r\n]/.test(value))throw Error('Invalid configuration value.');
 const target=path.join(root,'.env.local');let previous='';
 try{const stat=await fs.lstat(target);if(stat.isSymbolicLink())throw Error('Refusing a symbolic-link credential file.');previous=await fs.readFile(target,'utf8');}catch(e){if(e.code!=='ENOENT')throw e;}
 const keep=previous.split(/\r?\n/).filter(line=>!/^\s*(?:export\s+)?(?:ELEVENLABS_(?:API_KEY|VOICE_ID|MODEL_ID)|HOURGLASS_VOICE_VERIFIED)\s*=/.test(line));
 const text=keep.join('\n').trimEnd()+'\n'+Object.entries({ELEVENLABS_API_KEY:config.key,...(config.voiceId!==(await housePreset(root)).voice_id?{ELEVENLABS_VOICE_ID:config.voiceId}:{})}).map(([k,v])=>k+'='+JSON.stringify(v)).join('\n')+'\n';
 const temporary=target+'.tmp-'+randomUUID();
 try{await fs.writeFile(temporary,text,{mode:0o600,flag:'wx'});await fs.rename(temporary,target);}finally{await fs.rm(temporary,{force:true});}
 return {saved:true,file:'.env.local',secret_printed:false,paid_call:false};
}

// Read-only plan/allowance lookup. Never blocks setup: an unreadable answer is reported as unknown.
export async function accountAllowance(key,fetcher=fetch){
 if(!key)return {known:false,reason:'not_connected'};
 try{
  const s=await providerGet('/v1/user/subscription',key,fetcher);
  const used=Number(s?.character_count),limit=Number(s?.character_limit),reset=Number(s?.next_character_count_reset_unix);
  if(!Number.isFinite(used)||!Number.isFinite(limit))return {known:false,reason:'unreadable_reply'};
  const tier=typeof s.tier==='string'&&/^[\w .-]{1,40}$/.test(s.tier)?s.tier:'unknown';
  return {known:true,tier,characters_used:used,character_limit:limit,characters_remaining:Math.max(0,limit-used),resets_on:Number.isFinite(reset)&&reset>0?new Date(reset*1000).toISOString().slice(0,10):null,
   publication_check:/free/i.test(tier)?'Free plan: confirm the provider\'s current commercial-use and attribution terms before publishing.':null,
   source:'GET /v1/user/subscription (read-only)',paid_call:false};
 }catch(e){return {known:false,reason:e.failure?.kind||'unavailable',note:'The key may lack account-read permission. Generation allowance stays unknown; do not infer it from voice access.'};}
}
export function allowanceFit(characters,allowance){
 if(!allowance?.known)return {fits:'unknown',required:characters,note:'Allowance unreadable; state this in the spend plan.'};
 return {fits:characters<=allowance.characters_remaining,required:characters,remaining:allowance.characters_remaining,resets_on:allowance.resets_on,assumption:'One provider credit per character; confirm the model\'s rate on the account.'};
}
