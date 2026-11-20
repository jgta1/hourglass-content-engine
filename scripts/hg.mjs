import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
import {spawnSync} from 'node:child_process';
import crypto from 'node:crypto';
import {stableReview} from './review-inputs.mjs';
const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const require=createRequire(path.join(ROOT,'package.json'));
const cli=path.join(ROOT,'node_modules/hyperframes/dist/cli.js');
import {assertLocalCommand,rendererReadiness,mediaEnvironment} from './runtime-controls.mjs';
const [command,...args]=process.argv.slice(2);
const exists=async p=>fs.access(p).then(()=>true,()=>false);
const json=(p,v)=>fs.writeFile(p,JSON.stringify(v,null,2)+'\n');
function project(name){if(!name)throw Error('Supply a project path, e.g. projects/my-story.');const p=path.resolve(ROOT,name);if(!p.startsWith(ROOT+path.sep))throw Error('Project must be inside this pack.');return p;}
function environment(){const ff=require('ffmpeg-static'),fp=require('ffprobe-static').path;const env=mediaEnvironment(process.env);return {...env,HYPERFRAMES_NO_TELEMETRY:process.env.HYPERFRAMES_NO_TELEMETRY??'1',PATH:[path.dirname(ff),path.dirname(fp),process.env.PATH].join(path.delimiter)};}
function run(argv,cwd,{capture=false}={}){const r=spawnSync(process.execPath,[cli,...argv],{cwd,env:environment(),encoding:'utf8',maxBuffer:32*1024*1024,stdio:capture?'pipe':'inherit'});if(r.error)throw r.error;return r;}
async function check(p,{draft=false}={}){
 await fs.mkdir(path.join(p,'qa'),{recursive:true});let reviewed;
 try{
  reviewed=await stableReview(p,async()=>{
   const state=await fs.readFile(path.join(p,'project-state.json'),'utf8').then(JSON.parse,e=>{if(e.code==='ENOENT')return {};throw e;});
   const {parse}=await import('yaml');
   const brief=await fs.readFile(path.join(p,'BRIEF.yaml'),'utf8').then(parse,e=>{if(e.code==='ENOENT')return {};throw e;});
   let shots=null;
   if(Math.max(Number(state.contract_version)||0,Number(brief?.contract_version)||0)>=4){
    const {checkShots}=await import('./shots.mjs');shots=await checkShots(p);
    if(!shots.ok)throw Object.assign(Error('The built camera does not deliver the planned framing: '+shots.errors.join(', ')),{code:'shot_runtime_failed'});
   }
   const map=await fs.readFile(path.join(p,'sync-map.json'),'utf8').then(JSON.parse,e=>{if(e.code==='ENOENT')return null;throw e;});
   const {checkSampling}=await import('./check-sampling.mjs');
   const sampling=checkSampling({map,shots,draft});
   return {run:run(['check','--samples','20','--at-transitions',...sampling.args,'--caption-zone','x0=0;y0=.74;x1=1;y1=1;severity=error;seek=.1,.5,1','--json'],p,{capture:true}),shots,sampling};
  });
 }catch(error){await json(path.join(p,'qa/check-report.json'),{ok:false,error:error.code||'check_failed',note:error.message});throw error;}
 const {run:r,shots,sampling}=reviewed.result;
 await fs.writeFile(path.join(p,'qa/check-log.txt'),(r.stdout||'')+'\n'+(r.stderr||''));
 const start=(r.stdout||'').indexOf('{');if(start<0)throw Error('Check produced no JSON; see qa/check-log.txt');
 const report={...JSON.parse(r.stdout.slice(start)),review_inputs_sha256:reviewed.inputs_sha256,sampling:{...sampling,args:undefined},...(shots?{shot_plan_runtime:{ok:shots.ok,report:'qa/shots/latest.json',planned:shots.planned_shots,inputs_sha256:shots.inputs_sha256}}:{})};
 await json(path.join(p,'qa/check-report.json'),report);
 console.log(JSON.stringify({ok:report.ok,lint:report.lint?.errorCount,runtime:report.runtime?.errorCount,layout:report.layout?.errorCount,layoutSamples:report.layout?.samples?.length,motion:report.motion?.errorCount,contrast:report.contrast&&[report.contrast.passed,report.contrast.checked],shotPlan:shots?.ok??'legacy_not_required'}));
 if(r.status!==0||!report.ok)throw Error('Fix the recorded findings before rendering.');
}
const MISSING_DEPENDENCIES={ok:false,stage:'dependencies_missing',next:'Claude runs `npm run setup` once for the locked dependencies. If setup already failed, inspect its reported cause instead of repeating doctor/setup. Research and script drafting remain available; retry installation when the named host or prerequisite is ready.'};
async function dependenciesPresent(){return await exists(path.join(ROOT,'node_modules/hyperframes/dist/cli.js'))&&await exists(path.join(ROOT,'node_modules/ffmpeg-static'));}
async function setup(){
 const steps=[];
 if(!await dependenciesPresent()){const npm=process.platform==='win32'?'npm.cmd':'npm';const r=spawnSync(npm,['ci','--no-fund','--no-audit'],{cwd:ROOT,stdio:'inherit'});steps.push({step:'npm ci',ok:r.status===0});if(r.status!==0){console.log(JSON.stringify({ok:false,steps,next:'The locked install failed; inspect the installer output above. A GitHub media-binary timeout is an upstream download problem, not missing voice credentials. After one bounded retry, stop and report the named component/host. Keep the lock unchanged. Research, script drafts and integrity verification remain available; voice CLI, environment checks and rendering wait for installation.'},null,2));process.exitCode=1;return;}}
 else steps.push({step:'npm ci',ok:true,skipped:'already installed'});
 const v=spawnSync(process.execPath,[path.join(ROOT,'scripts/hg.mjs'),'verify'],{cwd:ROOT,encoding:'utf8'});steps.push({step:'verify',ok:v.status===0,detail:(v.stdout||'').trim().slice(0,400)});
 const d=spawnSync(process.execPath,[path.join(ROOT,'scripts/hg.mjs'),'doctor'],{cwd:ROOT,encoding:'utf8'});steps.push({step:'doctor',ok:d.status===0,report:'test-results/doctor.json'});
 const c=spawnSync(process.execPath,[path.join(ROOT,'scripts/voice-connect.mjs')],{cwd:ROOT,encoding:'utf8'});let voice;try{voice=JSON.parse(c.stdout);}catch{voice={stage:'unreadable'};}
 steps.push({step:'voice',ok:voice.ok===true,stage:voice.stage,account:voice.account,note:voice.ok?'Saved connection reused.':'Not blocking: ideas and scripts need no voice. Connect when narration is approved.'});
 const ok=steps.slice(0,3).every(s=>s.ok);
 console.log(JSON.stringify({ok,steps,cold_machine_tested:false,next:ok?'Setup complete. Say Start, or give a topic or URL.':'Fix the first failing step above; its report names the cause.'},null,2));if(!ok)process.exitCode=1;
}
async function doctor(){if(!await dependenciesPresent()){console.log(JSON.stringify(MISSING_DEPENDENCIES,null,2));process.exitCode=1;return;}const items=[];items.push({check:'node_22_or_newer',ok:Number(process.versions.node.split('.')[0])>=22});for(const p of ['node_modules/hyperframes/dist/cli.js','assets/runtime/gsap.min.js','assets/fonts/hourglass-instrument-serif-400-latin.woff2','projects/cadence-ai-native-r2/index.html','projects/commbank-scam-bots-r2/index.html','projects/open-sauce-skills-r4/index.html'])items.push({check:p,ok:await exists(path.join(ROOT,p))});for(const [name,bin] of [['ffmpeg',require('ffmpeg-static')],['ffprobe',require('ffprobe-static').path]]){const r=spawnSync(bin,['-version'],{encoding:'utf8'});items.push({check:name,ok:r.status===0,version:r.stdout?.split('\n')[0]});}const py=spawnSync('python3',['--version'],{encoding:'utf8'});items.push({check:'python3_review_controls',ok:py.status===0,version:py.stdout?.trim()});const renderer=await rendererReadiness({root:ROOT,cli,environment:environment()});items.push(...renderer.items);const ok=items.every(x=>x.ok);const report={ok,renderer,cold_machine_tested:false,platform:process.platform,arch:process.arch,items,provider_access:'run npm run tts -- check with your own configuration; not part of this offline check'};await fs.mkdir(path.join(ROOT,'test-results'),{recursive:true});await json(path.join(ROOT,'test-results/doctor.json'),report);console.log(JSON.stringify(report,null,2));if(!ok)process.exitCode=1;}
async function verify(){if(!await exists(path.join(ROOT,'MANIFEST.json'))){console.log(JSON.stringify({ok:true,checked:0,scope:'Git checkout: no integrity manifest. Git records changes to this copy; use git status and git diff.'}));return;}const manifest=JSON.parse(await fs.readFile(path.join(ROOT,'MANIFEST.json'),'utf8'));const bad=[];for(const f of manifest.files){const p=path.resolve(ROOT,f.path);if(!p.startsWith(ROOT+path.sep)){bad.push(f.path);continue;}try{const d=crypto.createHash('sha256').update(await fs.readFile(p)).digest('hex');if(d!==f.sha256)bad.push(f.path);}catch{bad.push(f.path);}}console.log(JSON.stringify({ok:bad.length===0,checked:manifest.files.length,scope:manifest.scope||'Legacy full manifest',mutable_not_hashed:manifest.mutable_not_hashed||[],changedOrMissing:bad}));if(bad.length)process.exitCode=1;}
async function fresh(name){if(!/^[a-z][a-z0-9-]{1,60}$/.test(name||''))throw Error('Use a new lowercase project name.');const p=path.join(ROOT,'projects',name);await fs.mkdir(path.dirname(p),{recursive:true});await fs.mkdir(p,{recursive:false});await fs.mkdir(path.join(p,'assets/audio'),{recursive:true});for(const name of await fs.readdir(path.join(ROOT,'assets/fonts')))await fs.copyFile(path.join(ROOT,'assets/fonts',name),path.join(p,'assets',name));await fs.copyFile(path.join(ROOT,'assets/runtime/gsap.min.js'),path.join(p,'assets/gsap.min.js'));await fs.copyFile(path.join(ROOT,'assets/runtime/hourglass-motion.js'),path.join(p,'assets/hourglass-motion.js'));await fs.copyFile(path.join(ROOT,'runtime/visual-story.template.json'),path.join(p,'visual-story.json'));for(const [src,dst] of [['engine/assets/templates/reel-brief.yaml','BRIEF.yaml'],['engine/assets/templates/review-record.json','review-record.json'],['runtime/COMPOSITION.md','COMPOSITION.md'],['runtime/music-cue-sheet.template.json','music-cue-sheet.json']])await fs.copyFile(path.join(ROOT,src),path.join(p,dst));const record=JSON.parse(await fs.readFile(path.join(p,'review-record.json'),'utf8'));const soundPlan=JSON.parse(await fs.readFile(path.join(p,'music-cue-sheet.json'),'utf8'));soundPlan.project_id=name;await json(path.join(p,'music-cue-sheet.json'),soundPlan);record.project_id=name;record.candidate='draft-01';await json(path.join(p,'review-record.json'),record);await json(path.join(p,'project-state.json'),{contract_version:4,project_id:name,current_stage:'idea',approved:{idea:false,script:false,storyboard:false,picture:false,voice:false,mix:false,render:false},artifacts:{},provider_calls:[]});console.log(JSON.stringify({created:path.relative(ROOT,p),next:'Read CLAUDE.md. Research and approve the story before generating narration or authoring its film.'}));}
async function hideMusic(directory){
 for(const entry of await fs.readdir(directory,{withFileTypes:true})){
  const file=path.join(directory,entry.name);
  if(entry.isDirectory())await hideMusic(file);
  else if(entry.name.endsWith('.html')){
   const source=await fs.readFile(file,'utf8');
   const modified=source.replace(/<audio\b[^>]*>/g,tag=>/data-audio-group=["']music["']/.test(tag)?tag.replace(/\sdata-hidden=["'][^"']*["']/g,'').replace(/>$/,' data-hidden="true">'):tag);
   await fs.writeFile(file,modified);
  }
 }
}
async function render(p,musicless,{draft=false}={}){
 const map=await fs.readFile(path.join(p,'sync-map.json'),'utf8').then(JSON.parse,e=>{if(e.code==='ENOENT')return null;throw e;});
 const {assertExportTiming}=await import('./check-sampling.mjs');assertExportTiming(map,{draft});
 const out=path.join(p,'renders');await fs.mkdir(out,{recursive:true});await check(p,{draft});
 for(const mode of musicless?['musicless']:['original-score','musicless']){
  let target=p;
  if(mode==='musicless'){
   target=path.join(ROOT,'.work',path.relative(ROOT,p)+'-musicless');
   if(await exists(target))await fs.rm(target,{recursive:true});
   await fs.cp(p,target,{recursive:true,filter:src=>!src.split(path.sep).some(s=>['node_modules','renders','qa','snapshots','.hyperframes'].includes(s))});
   await hideMusic(target);
  }
  const output=path.join(out,(draft?'draft-':'')+mode+'.mp4');
  const r=run(['render','--quality','looks','--fps','30','--output',output],target);
  if(r.status!==0)throw Error('Render failed; inspect the output above.');
 }
 console.log(JSON.stringify({renders:path.relative(ROOT,out),human_acceptance:'not inferred from successful rendering'}));
}
try{
 if(command==='setup')await setup();
 else if(command==='doctor')await doctor();
 else if(command==='verify')await verify();
 else if(command==='new')await fresh(args[0]);
 else if(command==='check')await check(project(args[0]),{draft:args.includes('--draft')});
 else if(command==='render')await render(project(args[0]),args.includes('--musicless-only'),{draft:args.includes('--draft')});
 else if(command==='preview'){const p=project(args[0]);const r=run(['preview','--background',...(args.includes('--port')?['--port',args[args.indexOf('--port')+1]]:[])],p);process.exitCode=r.status||0;}
 else if(command==='transcribe'){const p=project(args[0]);const file=args[1];if(!file||path.isAbsolute(file)||file.includes('..'))throw Error('Supply the project-relative narration file.');const r=run(['transcribe',file,'--engine','parakeet','--language','en','--json'],p);process.exitCode=r.status||0;}
 else if(command==='timing'){const r=spawnSync(process.execPath,[path.join(ROOT,'scripts/verify-narration.mjs')],{cwd:project(args[0]),stdio:'inherit'});if(r.error)throw r.error;process.exitCode=r.status||0;}
 else if(command==='hf'){assertLocalCommand(args);const split=args.indexOf('--project');const p=split>=0?project(args[split+1]):ROOT;const av=split>=0?args.filter((_,i)=>i!==split&&i!==split+1):args;const r=run(av,p);process.exitCode=r.status||0;}
 else throw Error('Use setup, doctor, verify, new NAME, check PROJECT, preview PROJECT, render PROJECT, transcribe PROJECT FILE, or hf COMMAND --project PROJECT.');
}catch(e){console.error(JSON.stringify({ok:false,error:e.message}));process.exitCode=1;}
