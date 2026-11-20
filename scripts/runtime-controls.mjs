import fs from 'node:fs/promises';
export function mediaEnvironment(environment=process.env){
 const env={...environment};
 if(!['1','true'].includes(env.HOURGLASS_ALLOW_VISION_UPLOAD))delete env.GEMINI_API_KEY;
 return env;
}
import {spawnSync} from 'node:child_process';
export function assertLocalCommand(args){
 const command=args.find(a=>!a.startsWith('-'));
 // An allowlist avoids forwarding future external/account operations by accident.
 const local=new Set(['help','version','doctor','browser','info','catalog','add','capture','lint','check','snapshot','timeline','keyframes','compare','grade-compare','compositions','beats','preview','play','render','transcribe','docs']);
 if(!command||!local.has(command))throw Error('External publishing, uploads, account changes and runtime upgrades are not available through this local pack wrapper. Use a separately reviewed, explicitly authorised operation.');
 if(command==='render'&&args.some(a=>/^--(?:cloud|lambda|cloudrun|publish|upload|docker)(?:=|$)/.test(a)))throw Error('Only local rendering is enabled in this wrapper.');
 // Capture and add support local production sourcing; neither is a blanket publishing grant.
}
export async function rendererReadiness({cli,environment}){
 const run=args=>spawnSync(process.execPath,[cli,...args],{env:environment,encoding:'utf8',timeout:45000,maxBuffer:4*1024*1024});
 const items=[];
 if(environment.HYPERFRAMES_BROWSER_PATH){const exists=await fs.access(environment.HYPERFRAMES_BROWSER_PATH).then(()=>true,()=>false);items.push({check:'configured_browser_path',ok:exists});}
 const result=run(['doctor','--json']);let report;
 try{report=JSON.parse(result.stdout.slice(result.stdout.indexOf('{')));}catch{items.push({check:'renderer_diagnostics',ok:false,next:'Run npm run hf -- doctor --json and diagnose locally.'});return {items,diagnostics_readable:false};}
 for(const name of ['Node.js','FFmpeg','FFprobe','Chrome']){const check=report.checks?.find(c=>c.name===name);items.push({check:'renderer_'+name.toLowerCase(),ok:check?.ok===true,...(check?.ok?{}:{next:name==='Chrome'?'Run npm run hf -- browser ensure (network download), then rerun doctor.':'Resolve the missing local prerequisite, then rerun doctor.'})});}
 const optional=report.checks?.filter(c=>!c.ok&&!['Node.js','FFmpeg','FFprobe','Chrome'].includes(c.name)).map(c=>({check:c.name,status:'optional_or_version_notice'}));
 return {items,diagnostics_readable:true,optional_notices:optional,cold_cache_installation_proven:false};
}
