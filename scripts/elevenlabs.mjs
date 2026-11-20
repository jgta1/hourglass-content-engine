import fs from 'node:fs/promises';
import path from 'node:path';
import {housePreset,assertHouseVoice} from './house-voice.mjs';
import crypto from 'node:crypto';
import {providerFailure,failureMessage} from './provider-error.mjs';
import {fileURLToPath} from 'node:url';
import {loadVoiceConfig,providerGet,checkVoiceConfig,accountAllowance,allowanceFit} from './voice-config.mjs';
export const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const API='https://api.elevenlabs.io/v1';
export function wordsFromAlignment(a){
 if(!a||!Array.isArray(a.characters)||a.characters.length!==a.character_start_times_seconds?.length||a.characters.length!==a.character_end_times_seconds?.length)throw Error('Missing or inconsistent provider alignment; retain audio and reconcile before generating again.');
 const words=[];let word='',start=0,end=0;
 for(let i=0;i<a.characters.length;i++){const c=a.characters[i];if(/\s/.test(c)){if(word){words.push({word,start,end});word='';}}else{if(!word)start=a.character_start_times_seconds[i];word+=c;end=a.character_end_times_seconds[i];}}
 if(word)words.push({word,start,end});return words;
}
// Restricted keys often cannot read account data (GET /v1/user/subscription is denied). Then the
// remaining balance is unknown and must not be guessed: the account owner reads it in the official
// ElevenLabs UI the same day and the operator passes it explicitly. Never widen key permissions or
// reconnect just to read a balance. Added 2026-11-07 after a fresh run: the restricted key could not
// read its balance, the official UI showed 111 credits, and the approved draft needed 1,063.
export function operatorBalance(flags=[],today=new Date().toLocaleDateString('en-CA')){
 const at=flags.indexOf('--operator-balance');if(at<0)return null;
 const remaining=Number(flags[at+1]),d=flags.indexOf('--balance-checked-on'),checked_on=d<0?null:flags[d+1];
 if(!Number.isInteger(remaining)||remaining<0)throw Error('--operator-balance needs a whole number of remaining credits read in the official ElevenLabs UI.');
 if(!/^\d{4}-\d{2}-\d{2}$/.test(checked_on||''))throw Error('Add --balance-checked-on YYYY-MM-DD for the official-UI reading.');
 if(checked_on!==today)throw Error(`The official-UI balance was read on ${checked_on}; read it again today (${today}) before a paid call.`);
 return {known:true,characters_remaining:remaining,checked_on,source:'operator_read_official_ui',paid_call:false};
}
export async function allowancePreflight(characters,key,fetcher=fetch,{operator=null,requireKnown=false}={}){
 let account=await accountAllowance(key,fetcher);
 if(!account.known&&operator)account=operator;
 if(!account.known&&requireKnown){const e=Error(`allowance_unknown: this key cannot read the account balance (${account.reason||'unknown'}). Ask the account owner to read the remaining credits in the official ElevenLabs UI today and pass --operator-balance N --balance-checked-on YYYY-MM-DD. Do not reconnect or widen key permissions to read it. No paid call or generation intent was created.`);e.code='allowance_unknown';throw e;}
 const fit=allowanceFit(characters,account);
 if(fit.fits===false){const e=Error(`allowance_insufficient: this narration needs ${characters} characters but the account has ${fit.remaining} left${fit.resets_on?' (resets '+fit.resets_on+')':''}${account.source==='operator_read_official_ui'?' (official-UI reading '+account.checked_on+')':''}. No paid call or generation intent was created. Shorten the approved text, wait for the reset, or ask the owner about the account; do not retry automatically.`);e.code='allowance_insufficient';e.fit=fit;throw e;}
 return {...fit,source:account.source||null};
}
export const MIN_FREE_BYTES=500*1024*1024;
export async function diskPreflight(directory,statfs=fs.statfs,min=MIN_FREE_BYTES){
 let st;try{st=await statfs(directory);}catch{return null;} // unknown filesystems are not blocked
 const free=Number(st.bavail)*Number(st.bsize);
 if(Number.isFinite(free)&&free<min){const e=Error(`disk_space_low: only ${Math.round(free/1048576)} MB free where the narration will be saved; free at least ${Math.round(min/1048576)} MB before a paid call. No paid call or generation intent was created.`);e.code='disk_space_low';throw e;}
 return free;
}
export async function generate({directory,text,voiceId,modelId,key,allowPaid=false,maxChars=1200,fetcher=fetch,statfs=fs.statfs,settings={stability:.3,similarity_boost:.55,speed:1}}){
 if(!allowPaid)throw Error('Generation needs --allow-paid after the approved plan.');
 if(!text.trim()||text.length>maxChars)throw Error('Narration is empty or exceeds the approved character limit.');
 assertHouseVoice({voiceId,modelId},await housePreset());
 if(!key)throw Error('Missing saved voice access. Run npm run voice:connect.');
 await fs.mkdir(directory,{recursive:true});
 // A paid result that cannot be written is lost (16 Nov 2026: ENOSPC after a successful call). Refuse before paying.
 await diskPreflight(directory,statfs);
 // Atomic intent prevents a retry after a timeout or ambiguous provider outcome.
 const intent=path.join(directory,'generation-intent.json');
 const handle=await fs.open(intent,'wx').catch(()=>{throw Error('A generation intent already exists. Reconcile its outcome before another paid call; use a new version directory for an authorised retry.');});
 await handle.writeFile(JSON.stringify({status:'submitted_or_unknown',created:new Date().toISOString(),characters:text.length,text_sha256:crypto.createHash('sha256').update(text).digest('hex'),voice_id:voiceId,model_id:modelId,automatic_retries:0},null,2));await handle.close();
 const response=await fetcher(`${API}/text-to-speech/${encodeURIComponent(voiceId)}/with-timestamps?output_format=mp3_44100_128`,{method:'POST',headers:{'xi-api-key':key,'content-type':'application/json'},body:JSON.stringify({text,model_id:modelId,voice_settings:settings}),signal:AbortSignal.timeout(120000)});
 if(!response.ok){const failure=await providerFailure(response);const prior=JSON.parse(await fs.readFile(intent,'utf8'));await fs.writeFile(intent,JSON.stringify({...prior,status:'provider_rejected',failure},null,2));throw Error(failureMessage(failure));}
 const result=await response.json();
 if(!result.audio_base64)throw Error('Provider returned no audio; reconcile the retained intent.');
 await fs.writeFile(path.join(directory,'narration-provider-original.mp3'),Buffer.from(result.audio_base64,'base64'),{flag:'wx'});
 const alignment=result.normalized_alignment||result.alignment;
 await fs.writeFile(path.join(directory,'alignment.json'),JSON.stringify({alignment:result.alignment,normalized_alignment:result.normalized_alignment},null,2),{flag:'wx'});
 const words=wordsFromAlignment(alignment);await fs.writeFile(path.join(directory,'word-timings.json'),JSON.stringify({source:'provider_character_alignment',words},null,2),{flag:'wx'});
 const ledger={status:'downloaded',characters:text.length,voice_id:voiceId,model_id:modelId,request_id:response.headers.get('request-id'),usd_cost:'unknown',credits:'unknown_unless_confirmed_by_account',audio_sha256:crypto.createHash('sha256').update(Buffer.from(result.audio_base64,'base64')).digest('hex'),human_acceptance:'pending'};
 await fs.writeFile(intent,JSON.stringify(ledger,null,2));return ledger;
}
async function main(){
 const configAccess=await loadVoiceConfig(ROOT);
 const [command,project,...flags]=process.argv.slice(2);const {key,voiceId,modelId}=configAccess;
 if(command==='models'||command==='check'){
  if(command==='check'){console.log(JSON.stringify(await checkVoiceConfig(configAccess),null,2));return;}
  if(!key)throw Error('ELEVENLABS_API_KEY is not configured. Run npm run voice:connect.');
  const data=await providerGet('/v1/models',key);console.log(JSON.stringify(data.filter(x=>x.can_do_text_to_speech).map(x=>({model_id:x.model_id,name:x.name})),null,2));return;
 }
 if(!['plan','generate'].includes(command)||!project)throw Error('Use plan PROJECT, models, check, or generate PROJECT --allow-paid --max-chars 1200.');
 const p=path.resolve(ROOT,project);if(!p.startsWith(ROOT+path.sep))throw Error('Project must be inside this pack.');
 let text;try{text=(await fs.readFile(path.join(p,'narration.txt'),'utf8')).trim();}catch(e){if(e.code==='ENOENT')throw Error('No narration.txt in this project folder. Use the approved revision directory, e.g. projects/STORY-SLUG.');throw e;}
 const at=flags.indexOf('--max-chars');const maxChars=at<0?1200:Number(flags[at+1]);if(!Number.isInteger(maxChars)||maxChars<1||maxChars>5000)throw Error('Character limit must be an integer between 1 and 5000.');
 const preset=await housePreset();assertHouseVoice(configAccess,preset);const settings=preset.settings;
 if(command==='plan'){let account=key&&!flags.includes('--offline')?await accountAllowance(key):{known:false,reason:key?'offline':'not_connected'};const operator=operatorBalance(flags);if(!account.known&&operator)account={...operator,provider_read:account.reason};console.log(JSON.stringify({characters:text.length,account,allowance_fit:allowanceFit(text.length,account),maxChars,within_limit:text.length<=maxChars,voice_configured:!!voiceId,model_configured:!!modelId,key_configured:!!key,connection_ready:!!(key&&voiceId&&modelId),setup_if_missing:'npm run voice:connect',key_cap_known:false,key_permissions:'read access is checked separately; speech access and provider cap are not inferred',local_limit_is_not_provider_credit_cap:true,settings,paid_call:false,word_timing_route:'provider alignment returned with generation; local transcription only if missing or for a specific cross-check',usd_estimate:'Check your provider plan before approval; character counts are not a price quote.',restricted_key_balance:account.known?null:'Balance unreadable with this key. Ask the owner to read remaining credits in the official ElevenLabs UI today; rerun plan with --operator-balance N --balance-checked-on YYYY-MM-DD. generate refuses while the balance is unknown. Do not reconnect or widen permissions.'},null,2));return;}
 if(!flags.includes('--allow-paid'))throw Error('Generation needs --allow-paid after the approved plan.');
 await checkVoiceConfig(configAccess);
 await allowancePreflight(text.length,key,fetch,{operator:operatorBalance(flags),requireKnown:true});
 console.log(JSON.stringify(await generate({directory:path.join(p,'assets/audio/generated'),text,voiceId,modelId,key,settings,allowPaid:flags.includes('--allow-paid'),maxChars}),null,2));
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url))main().catch(e=>{console.error(JSON.stringify({ok:false,error:e.message}));process.exitCode=1;});
