import fs from 'node:fs/promises';
import path from 'node:path';
import {housePreset,assertHouseVoice} from './house-voice.mjs';
import {spawn} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {loadVoiceConfig,checkVoiceConfig,saveVoiceConfig,accountAllowance} from './voice-config.mjs';
const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
export const CLI_VERSION='1.8.0';
export function officialCommand(wait=false){return {command:process.execPath,args:[path.join(ROOT,'node_modules/@elevenlabs/cli/bin/cli.js'),'onboard','connect','--env-path','.env.local','--format','json',...(wait?['--wait']:[])]};}
const launch=(command,args,{cwd})=>new Promise((resolve,reject)=>{const oldMask=process.umask(0o077);let child;try{child=spawn(command,args,{cwd,stdio:['ignore','pipe','pipe'],env:{...process.env,ELEVENLABS_TELEMETRY:'off',DO_NOT_TRACK:'1'}});}finally{process.umask(oldMask);}let output='';child.stdout.on('data',d=>{output+=d;if(output.length>1024*1024)child.kill();});child.stderr.resume();child.once('error',()=>reject(Error('Official CLI could not start. Check Node/network access; no speech was generated.')));child.once('exit',code=>{if(code!==0)return reject(Error('Official browser authorisation did not finish. Keep saved access; no speech was generated.'));try{resolve(JSON.parse(output));}catch{reject(Error('Official CLI reply was unreadable; inspect its connection state without printing credential files.'));}});});
export async function connectVoice({root=ROOT,environment=process.env,authorise=false,wait=false,run=launch,fetcher=fetch}={}){
 const preset=await housePreset(root);let config=await loadVoiceConfig(root,environment);const saved=await fs.readFile(path.join(root,'.env.local'),'utf8').catch(()=> '');const reused=!!config.key&&/(ELEVENLABS_VOICE_ID\s*=|HOURGLASS_VOICE_VERIFIED\s*=)/.test(saved);
 try{assertHouseVoice(config,preset);}catch(e){return {ok:false,stage:e.code,error:e.message,paid_call:false};}
 if(!config.key){
  if(!authorise)return {stage:'browser_authorisation_required',next:'Ask once to open official ElevenLabs sign-in, then run npm run voice:connect -- --authorise. No speech test follows.',paid_call:false};
  const target=path.join(root,'.env.local');
  for(const name of ['.env','.env.local']){try{const file=path.join(root,name);if((await fs.lstat(file)).isSymbolicLink())throw Error('Refusing a symbolic-link credential file.');await fs.chmod(file,0o600);}catch(e){if(e.code!=='ENOENT')throw e;}}
  // Create privately before the official CLI writes. Never run provider-supplied shell text.
  try{await fs.writeFile(target,'',{flag:'wx',mode:0o600});}catch(e){if(e.code!=='EEXIST')throw e;}
  let reply;
  for(let attempt=0;attempt<2;attempt++){
   const command=officialCommand(wait||attempt>0);reply=await run(command.command,command.args,{cwd:root});
   await fs.chmod(target,0o600);config=await loadVoiceConfig(root,environment);
   if(config.key||reply?.next!=='wait')break;
  }
  if(!config.key)return {ok:false,stage:reply?.next==='wait'?'browser_approval_pending':'browser_connection_needs_attention',next:reply?.next==='wait'?'Keep the same approval open. Claude continues npm run voice:connect -- --authorise --wait without another consent question.':'Explain the official connection status; do not restart login or request a secret in chat.',paid_call:false};
 }
 try{
  assertHouseVoice(config,preset);
  const access=await checkVoiceConfig(config,fetcher,preset);
  await saveVoiceConfig(root,config);
  await fs.appendFile(path.join(root,'.env.local'),'HOURGLASS_VOICE_VERIFIED=1\n',{mode:0o600});
  for(const name of ['.env','.env.local']){try{await fs.chmod(path.join(root,name),0o600);}catch(e){if(e.code!=='ENOENT')throw e;}}
  const account=await accountAllowance(config.key,fetcher);
  return {...access,stage:reused?'existing_connection_reused':'connected',identity:preset.voice_relationship||'approved_house_voice',account,account_owner_note:'Voice access shows which account was signed in to, not whose company owns it. Confirm the account belongs to the recipient before publication.',paid_call:false};
 }catch(error){
  const f=error.failure;
  if(error.provider_endpoint?.startsWith('/v1/voices/')&&[400,404].includes(f?.http_status)&&['voice_not_found','unknown'].includes(f.provider_code))return {ok:false,stage:'reference_voice_not_accessible',voice_id:config.voiceId,next:'The saved connection is retained, but this account cannot access the configured narrator. Take B is a private Voice Design voice: signing in does not transfer it. Current provider documentation limits designed-voice sharing to its workspace. For a separate account, see docs/VOICE-CLONE.md and run the offline plan. Ask before uploading audio or choosing a different narrator.',paid_call:false};
  if(error.code)return {ok:false,stage:error.code,error:error.message,paid_call:false};
  throw error;
 }

}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url))connectVoice({authorise:process.argv.includes('--authorise'),wait:process.argv.includes('--wait')}).then(r=>{console.log(JSON.stringify(r,null,2));if(r.ok===false)process.exitCode=1;}).catch(e=>{console.error(JSON.stringify({ok:false,error:e.message}));process.exitCode=1;});
