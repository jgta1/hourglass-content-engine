import http from 'node:http';
import crypto from 'node:crypto';
import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {loadVoiceConfig,checkVoiceConfig,saveVoiceConfig} from './voice-config.mjs';

const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
export async function startSetup({root=ROOT,fetcher=fetch,port=0}={}){
 const token=crypto.randomBytes(24).toString('hex');const page=await fs.readFile(path.join(ROOT,'runtime/voice-setup.html'),'utf8');
 let pending=null,busy=false,base='';
 const server=http.createServer(async(req,res)=>{
  const reply=(code,data,type='application/json')=>{res.writeHead(code,{'Content-Type':type,'Cache-Control':'no-store','X-Content-Type-Options':'nosniff','Referrer-Policy':'no-referrer','Content-Security-Policy':"default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; connect-src 'self'; frame-ancestors 'none'; form-action 'self'"});res.end(type==='application/json'?JSON.stringify(data):data);};
  if(!base)return reply(503,{error:'Setup is starting.'});
  if(req.headers.host!==new URL(base).host)return reply(403,{error:'Use the exact local setup URL.'});
  const url=new URL(req.url,base);
  if(req.method==='GET'&&url.pathname==='/'){
   if(url.searchParams.get('session')!==token)return reply(403,{error:'Open the setup URL printed by the command.'});
   return reply(200,page,'text/html; charset=utf-8');
  }
  const origin=req.headers.origin;
  if(req.headers['x-hourglass-session']!==token||(origin&&origin!==base)||(req.method==='POST'&&origin!==base))return reply(403,{error:'This request did not come from the local setup page.'});
  if(req.method==='GET'&&url.pathname==='/api/status'){
   try{const c=await loadVoiceConfig(root);return reply(200,{key_configured:!!c.key,voice_id:c.voiceId,model_id:c.modelId});}catch{return reply(400,{error:'The existing local credential file could not be read. Check its format locally without printing it in chat.'});}
  }
  if(req.method!=='POST')return reply(404,{error:'Not found.'});
  if(busy)return reply(409,{error:'A setup request is already running.'});busy=true;
  try{
   let body='';for await(const chunk of req){body+=chunk;if(body.length>8192)throw Error('Setup input is too large.');}
   const input=JSON.parse(body||'{}');
   if(url.pathname==='/api/connect'){
    const current=await loadVoiceConfig(root,{});const config={...current,key:(input.key||current.key||'').trim()};
    const access=await checkVoiceConfig(config,fetcher);await saveVoiceConfig(root,config);
    return reply(200,{...access,saved:true,file:'.env.local',paid_call:false,next:'Return to Claude; connection does not authorise speech generation.'});
   }
   return reply(404,{error:'Not found.'});
  }catch(error){return reply(400,{error:error.message});}finally{busy=false;}
 });
 await new Promise((resolve,reject)=>{server.once('error',reject);server.listen(port,'127.0.0.1',resolve);});base='http://127.0.0.1:'+server.address().port;
 const timer=setTimeout(()=>server.close(),20*60*1000);timer.unref();
 return {server,url:base+'/?session='+token,close:()=>{clearTimeout(timer);server.close();}};
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 startSetup().then(({url})=>console.log(JSON.stringify({setup_url:url,expires_in_minutes:20,paid_calls:0,instructions:'Open this URL in your own browser. Enter the key there, never in chat. Leave this process running until setup is saved; stop it afterwards.'}))).catch(e=>{console.error(JSON.stringify({ok:false,error:e.message}));process.exitCode=1;});
}
