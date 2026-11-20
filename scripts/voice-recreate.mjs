import fs from 'node:fs/promises';
import path from 'node:path';
import crypto from 'node:crypto';
import {createRequire} from 'node:module';
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {loadVoiceConfig,saveVoiceConfig,providerGet} from './voice-config.mjs';
import {providerFailure} from './provider-error.mjs';

const require=createRequire(import.meta.url);
const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const API='https://api.elevenlabs.io/v1';
export const hash=bytes=>crypto.createHash('sha256').update(bytes).digest('hex');
const writeJSON=(file,value,options={})=>fs.writeFile(file,JSON.stringify(value,null,2)+'\n',options);
const readJSON=async file=>JSON.parse(await fs.readFile(file,'utf8'));
const directory=root=>path.join(root,'.voice','option3');
export async function recipeAt(root=ROOT){
 const recipe=await readJSON(path.join(root,'runtime/voice-recreation/option3.json'));
 if(recipe.id!=='hourglass-au-option3-seed380338'||recipe.request.seed!==380338||recipe.request.model_id!=='eleven_ttv_v3'||recipe.selected_preview!==3||recipe.request.text.length!==352)throw Error('Unexpected voice recreation recipe. Review any recipe change before generating.');
 return recipe;
}
export async function recreationPlan(root=ROOT){
 const recipe=await recipeAt(root);
 return {recipe_id:recipe.id,stage:'experimental_alternative_not_approved_take_b',live_replay_status:recipe.validation.status,model:recipe.request.model_id,seed:recipe.request.seed,selected_preview:3,design_characters:352,audition_characters:352,maximum_planned_input_characters:704,automatic_retries:0,paid_call:false,provider_credit_or_dollar_cap_known:false,prerequisites:['Official ElevenLabs browser connection in the recipient account','Account eligible for Voice Design API; Free development account rejected the replay','One available custom voice slot before saving','Explicit allowance for design and narration; no upgrade is automated'],production_voice_changed:false,next:'After account setup and a bounded allowance: generate, save the matching preview, audition, then accept only after a human listening decision. Claude handles these commands.'};
}
function allowance(allowPaid,maxChars){if(!allowPaid||!Number.isInteger(maxChars)||maxChars<352||maxChars>1200)throw Error('This stage requires explicit --allow-paid and --max-chars 352 (up to 1200). No request made.');}
async function intent(dir,name,details){
 await fs.mkdir(dir,{recursive:true});
 await writeJSON(path.join(dir,name+'-intent.json'),{status:'submitted_or_unknown',created_at:new Date().toISOString(),automatic_retries:0,...details},{flag:'wx'}).catch(e=>{if(e.code==='EEXIST')throw Error('An intent already exists. Reconcile it; do not automatically retry or delete the record.');throw e;});
}
async function rejectResponse(response,dir,name){
 const failure=await providerFailure(response);
 const result={ok:false,stage:['feature_not_available','feature_unavailable'].includes(failure.provider_code)?'provider_plan_required':'provider_rejected',failure,automatic_retries:0,paid_usage:'unknown_unless_provider_confirms',next:'Keep the saved connection. Resolve this specific plan/permission/allowance issue; do not buy, reconnect or retry automatically.'};
 await writeJSON(path.join(dir,name+'-result.json'),result);return result;
}
export function pcmHash(file){
 const run=spawnSync(require('ffmpeg-static'),['-v','error','-i',file,'-ac','1','-ar','44100','-f','f32le','-'],{maxBuffer:32*1024*1024});
 if(run.status!==0||!run.stdout?.length)throw Error('Audio could not be decoded. Keep the provider files; no retry.');
 return hash(run.stdout);
}
export async function generateRecipe({root=ROOT,key,allowPaid=false,maxChars,fetcher=fetch,decode=pcmHash}={}){
 allowance(allowPaid,maxChars);if(!key)throw Error('Connect ElevenLabs once through voice:connect; never paste credentials in chat.');
 const recipe=await recipeAt(root),dir=directory(root);const recipeHash=hash(JSON.stringify(recipe.request));
 const reference=path.join(root,'runtime/voice-recreation/option3-preview.mp3');
 if(hash(await fs.readFile(reference))!==recipe.reference_preview_sha256)throw Error('Bundled preview has changed; stop before paid generation.');
 const referencePCM=decode(reference); // Prove the local comparison tool works before spending.
 await intent(dir,'design',{recipe_id:recipe.id,recipe_sha256:recipeHash,characters:352});
 await writeJSON(path.join(dir,'request.json'),recipe.request,{flag:'wx'});
 const response=await fetcher(API+'/text-to-voice/design',{method:'POST',headers:{'xi-api-key':key,'content-type':'application/json'},body:JSON.stringify(recipe.request),signal:AbortSignal.timeout(120000)});
 if(!response.ok)return rejectResponse(response,dir,'design');
 const body=await response.json();
 if(!Array.isArray(body.previews)||body.previews.length!==3||body.text!==recipe.request.text)throw Error('Unexpected design response. Keep the intent; no automatic retry.');
 const previews=[];
 for(const [i,p]of body.previews.entries()){
  if(!/^[A-Za-z0-9]+$/.test(p.generated_voice_id||'')||p.media_type!=='audio/mpeg'||typeof p.audio_base_64!=='string'||p.audio_base_64.length>8*1024*1024)throw Error('Invalid provider preview. Keep the intent; no retry.');
  const file='preview-'+(i+1)+'.mp3',bytes=Buffer.from(p.audio_base_64,'base64');
  if(!bytes.length)throw Error('Empty voice preview; no retry.');
  await fs.writeFile(path.join(dir,file),bytes,{flag:'wx'});
  previews.push({index:i+1,voice_id:p.generated_voice_id,file,sha256:hash(bytes),pcm_sha256:decode(path.join(dir,file))});
 }
 const candidate=previews[2];
 const result={ok:true,stage:'design_preview_downloaded',recipe_id:recipe.id,recipe_sha256:recipeHash,previews,selected_preview:3,reference_pcm_sha256:referencePCM,option3_pcm_identical:candidate.pcm_sha256===referencePCM,request_id:response.headers.get('request-id'),character_cost:response.headers.get('character-cost'),cross_account_proven:false,human_acceptance:'pending'};
 await writeJSON(path.join(dir,'design-result.json'),result);
 return result;
}
export async function saveRecreatedVoice({root=ROOT,key,fetcher=fetch}={}){
 if(!key)throw Error('Missing saved connection.');
 const recipe=await recipeAt(root),dir=directory(root),result=await readJSON(path.join(dir,'design-result.json'));
 if(!result.ok||!result.option3_pcm_identical||result.recipe_sha256!==hash(JSON.stringify(recipe.request)))throw Error('The seeded replay has not passed exact decoded-audio comparison. Stop and review the previews; do not silently save a different voice.');
 const p=result.previews[2];
 if(hash(await fs.readFile(path.join(dir,p.file)))!==p.sha256)throw Error('Selected preview changed after comparison.');
 await intent(dir,'save',{voice_id:p.voice_id,recipe_sha256:result.recipe_sha256});
 const request={voice_name:'Hourglass AU Portable Option 3',voice_description:'Recipient-owned recreation of Option 3, seed 380338. Alternative narrator; not the original approved Take B voice.',generated_voice_id:p.voice_id};
 const response=await fetcher(API+'/text-to-voice',{method:'POST',headers:{'xi-api-key':key,'content-type':'application/json'},body:JSON.stringify(request),signal:AbortSignal.timeout(30000)});
 if(!response.ok)return rejectResponse(response,dir,'save');
 const body=await response.json();if(body.voice_id!==p.voice_id)throw Error('Saved voice ID does not match the selected preview. Reconcile before proceeding.');
 const saved={ok:true,voice_id:body.voice_id,name:body.name,recipe_sha256:result.recipe_sha256,relationship:'recreated_option3_not_original_take_b',production_voice_changed:false};
 await writeJSON(path.join(dir,'save-result.json'),saved);return saved;
}
export async function auditionRecreatedVoice({root=ROOT,key,allowPaid=false,maxChars,fetcher=fetch}={}){
 allowance(allowPaid,maxChars);if(!key)throw Error('Missing saved connection.');
 const recipe=await recipeAt(root),dir=directory(root),saved=await readJSON(path.join(dir,'save-result.json'));
 if(!saved.ok||saved.recipe_sha256!==hash(JSON.stringify(recipe.request)))throw Error('No matching saved recreation.');
 const voice=await providerGet('/v1/voices/'+encodeURIComponent(saved.voice_id),key,fetcher);
 const models=await providerGet('/v1/models',key,fetcher);
 if(voice.voice_id!==saved.voice_id||!models.some(m=>m.model_id===recipe.narration.model_id&&m.can_do_text_to_speech))throw Error('Exact test voice or narration model unavailable. No substitute or paid call.');
 const request={text:recipe.request.text,model_id:recipe.narration.model_id,voice_settings:recipe.narration.settings};
 await intent(dir,'audition',{voice_id:saved.voice_id,characters:352,recipe_sha256:saved.recipe_sha256});
 await writeJSON(path.join(dir,'audition-request.json'),request,{flag:'wx'});
 const response=await fetcher(API+'/text-to-speech/'+encodeURIComponent(saved.voice_id)+'?output_format=mp3_44100_128',{method:'POST',headers:{'xi-api-key':key,'content-type':'application/json'},body:JSON.stringify(request),signal:AbortSignal.timeout(120000)});
 if(!response.ok)return rejectResponse(response,dir,'audition');
 if(!response.headers.get('content-type')?.startsWith('audio/'))throw Error('Unexpected speech response. Keep intent; no retry.');
 const bytes=Buffer.from(await response.arrayBuffer());if(!bytes.length)throw Error('No speech audio; keep intent.');
 await fs.writeFile(path.join(dir,'audition.mp3'),bytes,{flag:'wx'});
 const result={ok:true,voice_id:saved.voice_id,model_id:recipe.narration.model_id,recipe_sha256:saved.recipe_sha256,audio_sha256:hash(bytes),request_id:response.headers.get('request-id'),character_cost:response.headers.get('character-cost'),human_acceptance:'pending',production_voice_changed:false};
 await writeJSON(path.join(dir,'audition-result.json'),result);return result;
}
export async function acceptAlternative({root=ROOT,approvedBy,approveAlternative=false,environment=process.env}={}){
 if(!approveAlternative||typeof approvedBy!=='string'||!approvedBy.trim())throw Error('A real human listening approval and reviewer name are required. Do not infer this from technical checks.');
 const recipe=await recipeAt(root),dir=directory(root),audition=await readJSON(path.join(dir,'audition-result.json'));
 if(!audition.ok||audition.model_id!==recipe.narration.model_id||audition.recipe_sha256!==hash(JSON.stringify(recipe.request))||hash(await fs.readFile(path.join(dir,'audition.mp3')))!==audition.audio_sha256)throw Error('Missing or changed audition; cannot activate.');
 if(environment.ELEVENLABS_VOICE_ID&&environment.ELEVENLABS_VOICE_ID!==audition.voice_id)throw Error('A shell voice override conflicts with this approval. Resolve it first; no local activation made.');
 const config=await loadVoiceConfig(root,environment);if(!config.key)throw Error('Keep the saved connection; no secret requested in chat.');
 const active={schema_version:1,kind:'owner_approved_alternative',recipe_id:recipe.id,recipe_sha256:audition.recipe_sha256,voice_id:audition.voice_id,model_id:audition.model_id,approved_by:approvedBy.trim(),approved_at:new Date().toISOString(),audio_sha256:audition.audio_sha256};
 await writeJSON(path.join(root,'.voice','active-voice.json'),active,{flag:'wx'});
 try{await saveVoiceConfig(root,{...config,voiceId:audition.voice_id,modelId:audition.model_id});}catch(error){await fs.rm(path.join(root,'.voice','active-voice.json'));throw error;}
 return {ok:true,stage:'owner_approved_alternative_active',voice_id:audition.voice_id,approved_by:active.approved_by,committed_take_b_preset_changed:false};
}
async function main(){
 const [command,...flags]=process.argv.slice(2);
 if(command==='plan'){console.log(JSON.stringify(await recreationPlan(),null,2));return;}
 if(!['generate','save','audition','accept'].includes(command))throw Error('Use plan, generate, save, audition, or accept. Read docs/VOICE-RECREATE.md.');
 const flagValue=name=>{const i=flags.indexOf(name);return i<0?undefined:flags[i+1];};
 const {key}=await loadVoiceConfig(ROOT);
 const options={key,allowPaid:flags.includes('--allow-paid'),maxChars:Number(flagValue('--max-chars'))};
 const result=command==='generate'?await generateRecipe(options):command==='save'?await saveRecreatedVoice(options):command==='audition'?await auditionRecreatedVoice(options):await acceptAlternative({approvedBy:flagValue('--approved-by'),approveAlternative:flags.includes('--approve-alternative')});
 console.log(JSON.stringify(result,null,2));if(result.ok===false)process.exitCode=1;
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url))main().catch(e=>{console.error(JSON.stringify({ok:false,error:e.message,automatic_retry:false}));process.exitCode=1;});
