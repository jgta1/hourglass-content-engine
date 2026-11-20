import fs from 'node:fs/promises';
import path from 'node:path';
import crypto from 'node:crypto';
import {fileURLToPath} from 'node:url';
import {loadVoiceConfig,saveVoiceConfig,providerGet} from './voice-config.mjs';
import {housePreset} from './house-voice.mjs';
import {providerFailure} from './provider-error.mjs';
import {allowancePreflight,operatorBalance} from './elevenlabs.mjs';

const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const API='https://api.elevenlabs.io/v1';
const SAMPLE='This is the Hourglass narrator. Every story we tell starts with one question: what is actually true, and why does it matter to the person watching?';
const hash=bytes=>crypto.createHash('sha256').update(bytes).digest('hex');
const writeJSON=(file,value,options={})=>fs.writeFile(file,JSON.stringify(value,null,2)+'\n',options);
const readJSON=async file=>JSON.parse(await fs.readFile(file,'utf8'));
const directory=root=>path.join(root,'.voice','clone');

// The original Open Sauce recording is clean Take B audio and runs for 83 seconds.
const SAMPLE_FILM='open-sauce-skills-r4';
const SAMPLE_SHA256='323dfb66c0c607d496170b982a227571ff9c0c91ec70c4c35d8afa28abe31925';
export async function referenceFiles(root=ROOT){
 const file=path.join(root,'projects',SAMPLE_FILM,'assets/audio/generated/narration-provider-original.mp3');
 if(!(await fs.lstat(file)).isFile())throw Error('Expected a bundled narration file.');
 const bytes=await fs.readFile(file),sha256=hash(bytes);
 if(sha256!==SAMPLE_SHA256)throw Error('The bundled Take B reference changed. No audio may be uploaded.');
 return [{film:SAMPLE_FILM,file,bytes:bytes.length,sha256}];
}
export async function clonePlan(root=ROOT){
 const files=await referenceFiles(root);
 return {stage:'voice_clone_from_take_b_narration',reference_files:files.map(({film,bytes,sha256})=>({film,bytes,sha256})),total_megabytes:+(files.reduce((n,f)=>n+f.bytes,0)/1048576).toFixed(1),creates:'one Instant Voice Clone in the connected account (uses one custom voice slot)',audition_characters:SAMPLE.length,automatic_retries:0,prerequisites:['Official ElevenLabs connection in the account that will own the clone','A plan that includes Instant Voice Cloning (the free plan rejects it)','One free custom voice slot','ElevenLabs has confirmed this synthetic sample is eligible, Johan permits its use, and the Hourglass account owner approves the upload'],not_exact_take_b:'This is a candidate match made from audio. Listen to assess how close it sounds before activating it.',production_voice_changed:false,next:'create --allow-clone --confirm-synthetic-sample, then audition --allow-paid --max-chars '+SAMPLE.length+', then accept after listening.'};
}
async function intent(dir,name,details){
 await fs.mkdir(dir,{recursive:true});
 await writeJSON(path.join(dir,name+'-intent.json'),{status:'submitted_or_unknown',created_at:new Date().toISOString(),automatic_retries:0,...details},{flag:'wx'}).catch(e=>{if(e.code==='EEXIST')throw Error('An intent already exists. Reconcile it; do not automatically retry or delete the record.');throw e;});
}
async function reject(response,dir,name){
 const failure=await providerFailure(response);
 const result={ok:false,stage:/paid|plan|subscription|upgrade|not_available|unavailable/i.test(JSON.stringify(failure))?'provider_plan_required':'provider_rejected',failure,automatic_retries:0,next:'Keep the saved connection. Resolve this specific plan, slot or permission issue; do not buy, reconnect or retry automatically.'};
 await writeJSON(path.join(dir,name+'-result.json'),result);return result;
}
export async function createClone({root=ROOT,key,allowClone=false,sampleEligibilityConfirmed=false,fetcher=fetch}={}){
 if(!allowClone)throw Error('Creating the clone needs --allow-clone. No request made.');
 if(!sampleEligibilityConfirmed)throw Error('Confirm sample eligibility with ElevenLabs before using --confirm-synthetic-sample. No request made.');
 if(!key)throw Error('Connect ElevenLabs once through voice:connect; never paste credentials in chat.');
 const dir=directory(root),files=await referenceFiles(root);
 try{if((await readJSON(path.join(dir,'create-result.json'))).ok)throw Error('A clone already exists in .voice/clone. Audition or accept it; do not create another.');}catch(e){if(e.code!=='ENOENT')throw e;}
 const preset=await housePreset(root);
 await intent(dir,'create',{reference_sha256:files.map(f=>f.sha256)});
 const form=new FormData();
 form.set('name','Hourglass Narrator (clone of '+preset.name+')');
 form.set('description','Instant clone made from the clean Open Sauce narration. Not the original voice.');
 form.set('remove_background_noise','false');
 for(const file of files){
  const bytes=await fs.readFile(file.file);
  if(hash(bytes)!==file.sha256)throw Error('The reference changed after planning. No audio uploaded.');
  form.append('files',new Blob([bytes],{type:'audio/mpeg'}),file.film+'-narration.mp3');
 }
 const response=await fetcher(API+'/voices/add',{method:'POST',headers:{'xi-api-key':key},body:form,signal:AbortSignal.timeout(180000)});
 if(!response.ok)return reject(response,dir,'create');
 const body=await response.json();
 if(!/^[A-Za-z0-9]+$/.test(body.voice_id||''))throw Error('Unexpected clone response. Keep the intent; no automatic retry.');
 const result={ok:true,stage:'clone_created',voice_id:body.voice_id,requires_verification:!!body.requires_verification,reference_sha256:files.map(f=>f.sha256),created_at:new Date().toISOString(),request_id:response.headers?.get?.('request-id')||null,human_acceptance:'pending',production_voice_changed:false};
 await writeJSON(path.join(dir,'create-result.json'),result);return result;
}
export async function auditionClone({root=ROOT,key,allowPaid=false,maxChars,operator=null,fetcher=fetch}={}){
 if(!allowPaid||!Number.isInteger(maxChars)||maxChars<SAMPLE.length||maxChars>400)throw Error('The audition needs --allow-paid and --max-chars '+SAMPLE.length+' (up to 400). No request made.');
 if(!key)throw Error('Missing saved connection.');
 const dir=directory(root),created=await readJSON(path.join(dir,'create-result.json')).catch(()=>({}));
 if(!created.ok)throw Error('Create the clone first.');
 if(created.requires_verification)throw Error('ElevenLabs requires voice verification. Complete provider verification and reconcile the result before auditioning. No paid call made.');
 const preset=await housePreset(root);
 const voice=await providerGet('/v1/voices/'+encodeURIComponent(created.voice_id),key,fetcher);
 const models=await providerGet('/v1/models',key,fetcher);
 if(voice.voice_id!==created.voice_id||!models.some(m=>m.model_id===preset.model_id&&m.can_do_text_to_speech))throw Error('The clone or the narration model is unavailable. No substitute and no paid call.');
 await allowancePreflight(SAMPLE.length,key,fetcher,{operator,requireKnown:true});
 const request={text:SAMPLE,model_id:preset.model_id,voice_settings:preset.settings};
 await intent(dir,'audition',{voice_id:created.voice_id,characters:SAMPLE.length});
 await writeJSON(path.join(dir,'audition-request.json'),request,{flag:'wx'});
 const response=await fetcher(API+'/text-to-speech/'+encodeURIComponent(created.voice_id)+'?output_format=mp3_44100_128',{method:'POST',headers:{'xi-api-key':key,'content-type':'application/json'},body:JSON.stringify(request),signal:AbortSignal.timeout(120000)});
 if(!response.ok)return reject(response,dir,'audition');
 if(!response.headers.get('content-type')?.startsWith('audio/'))throw Error('Unexpected speech response. Keep intent; no retry.');
 const bytes=Buffer.from(await response.arrayBuffer());if(!bytes.length)throw Error('No speech audio; keep intent.');
 await fs.writeFile(path.join(dir,'audition.mp3'),bytes,{flag:'wx'});
 const result={ok:true,voice_id:created.voice_id,model_id:preset.model_id,audio_sha256:hash(bytes),characters:SAMPLE.length,listen_to:'.voice/clone/audition.mp3',compare_with:preset.reference_audio,human_acceptance:'pending',production_voice_changed:false};
 await writeJSON(path.join(dir,'audition-result.json'),result);return result;
}
export async function acceptClone({root=ROOT,approvedBy,approveClone=false,environment=process.env}={}){
 if(!approveClone||typeof approvedBy!=='string'||!approvedBy.trim())throw Error('A real listening approval and the reviewer name are required. Do not infer it from technical checks.');
 const dir=directory(root),created=await readJSON(path.join(dir,'create-result.json')).catch(()=>({})),audition=await readJSON(path.join(dir,'audition-result.json')).catch(()=>({}));
 const file=path.join(dir,'audition.mp3');
 if(!created.ok||!audition.ok||audition.voice_id!==created.voice_id||hash(await fs.readFile(file).catch(()=>Buffer.alloc(0)))!==audition.audio_sha256)throw Error('Missing or changed audition; cannot activate.');
 if(environment.ELEVENLABS_VOICE_ID&&environment.ELEVENLABS_VOICE_ID!==created.voice_id)throw Error('A shell voice override conflicts with this approval. Resolve it first.');
 const preset=await housePreset(root),config=await loadVoiceConfig(root,environment);
 if(!config.key)throw Error('Keep the saved connection; no secret requested in chat.');
 const target=path.join(root,'.voice','approved-copies.json');
 let record={schema_version:1,copies:[]},had=false;
 try{record=await readJSON(target);had=true;}catch(e){if(e.code!=='ENOENT')throw e;}
 const entry={kind:'reference_audio_clone',voice_id:created.voice_id,source_voice_id:preset.voice_id,model_id:preset.model_id,copied_by:'Hourglass voice:clone (Instant Voice Clone of the Take B showcase narration)',copied_at:created.created_at,provenance:'ElevenLabs Instant Voice Clone from bundled Take B narration, source sha256 '+created.reference_sha256.join(','),approved:true,approved_by:approvedBy.trim(),approved_at:new Date().toISOString(),listening_match:'approved',audition_file:'.voice/clone/audition.mp3',audition_sha256:audition.audio_sha256};
 const updated={...record,copies:[...record.copies.filter(c=>c.voice_id!==entry.voice_id),entry]};
 await writeJSON(target,updated);
 try{await saveVoiceConfig(root,{...config,voiceId:created.voice_id});}
 catch(error){if(had)await writeJSON(target,record);else await fs.rm(target);throw error;}
 return {ok:true,stage:'clone_active',voice_id:created.voice_id,approved_by:entry.approved_by,committed_take_b_preset_changed:false};
}
async function main(){
 const [command,...flags]=process.argv.slice(2);
 if(command==='plan'){console.log(JSON.stringify(await clonePlan(),null,2));return;}
 if(!['create','audition','accept'].includes(command))throw Error('Use plan, create, audition or accept. Read docs/VOICE-CLONE.md.');
 const flagValue=name=>{const i=flags.indexOf(name);return i<0?undefined:flags[i+1];};
 const {key}=await loadVoiceConfig(ROOT);
 const result=command==='create'?await createClone({key,allowClone:flags.includes('--allow-clone'),sampleEligibilityConfirmed:flags.includes('--confirm-synthetic-sample')}):command==='audition'?await auditionClone({key,allowPaid:flags.includes('--allow-paid'),maxChars:Number(flagValue('--max-chars')),operator:operatorBalance(flags)}):await acceptClone({approvedBy:flagValue('--approved-by'),approveClone:flags.includes('--approve-clone')});
 console.log(JSON.stringify(result,null,2));if(result.ok===false)process.exitCode=1;
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url))main().catch(e=>{console.error(JSON.stringify({ok:false,error:e.message,automatic_retry:false}));process.exitCode=1;});
