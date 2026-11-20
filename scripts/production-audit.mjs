import {validateContract} from './production-contract.mjs';
import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
import {spawnSync} from 'node:child_process';
const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const require=createRequire(path.join(ROOT,'package.json'));
// Heuristic thresholds for review attention, not quality judgments. Speech is "active" above -35 dBFS mean.
// music_gap_inaudible_db tightened from 24 to 15 after owner review (13 Nov 2026): scores 15-21 dB under the voice
// were reported as barely audible on a phone. House target: about 10-13 dB under narration.
export const MIX_RULES={speech_active_dbfs:-35,music_gap_inaudible_db:15,music_gap_competes_db:10,sfx_masked_margin_db:-6};
export function classifyMix({windows=[],sfx=[]},rules=MIX_RULES){
 const music=windows.map(w=>{const active=w.voice_mean_dbfs>rules.speech_active_dbfs&&Number.isFinite(w.music_mean_dbfs);const gap=active?+(w.voice_mean_dbfs-w.music_mean_dbfs).toFixed(1):null;
  return {...w,music_below_voice_db:gap,flag:gap===null?null:gap>rules.music_gap_inaudible_db?'music_may_be_inaudible_under_speech':gap<rules.music_gap_competes_db?'music_may_compete_with_speech':null};});
 const cues=sfx.map(c=>{const active=c.speech_mean_dbfs>rules.speech_active_dbfs;const margin=active?+(c.sfx_peak_dbfs-c.speech_mean_dbfs).toFixed(1):null;
  return {...c,peak_minus_speech_db:margin,flag:margin!==null&&margin<rules.sfx_masked_margin_db?'sfx_may_be_masked_by_speech':null};});
 return {music_windows:music,sfx_cues:cues,flags:[...music,...cues].filter(x=>x.flag).length,rules,limit:'Level heuristics only. They point the listener at moments to check; they do not establish audibility, fit or quality.'};
}
export function openingWords(words,offset=.2,seconds=3){return words.filter(w=>w.start+offset<seconds&&w.end+offset>0).map(w=>w.word).join(' ');}
export function audioTracks(html){return [...html.matchAll(/<audio\b([^>]*)>/g)].map(([_,tag])=>{
 const a=Object.fromEntries([...tag.matchAll(/([\w-]+)\s*=\s*["']([^"']*)["']/g)].map(m=>[m[1],m[2]]));
 const n=(key,fallback)=>{const v=Number(a[key]??fallback);if(!Number.isFinite(v)||v<0)throw Error('Invalid audio timing/gain: '+key);return v;};
 if(a['data-fx-chain']||a['data-automation']||a['data-playback-rate'])throw Error('This audit mixer supports static-gain audio only; use the renderer offline mix for effects, automation or playback rate.');
 return {id:a.id,src:a.src,group:a['data-audio-group']||'other',start:n('data-start',0),duration:n('data-duration',0),volume:n('data-volume',1),mediaStart:n('data-media-start',0),fadeIn:n('data-fade-in',0),fadeOut:n('data-fade-out',0)};
 });}
export async function audit(project,{makeMix=false}={}){
 const html=await fs.readFile(path.join(project,'index.html'),'utf8');
 if(/<hf-audio-group\b/.test(html))throw Error('Bus gains/effects require the renderer offline mix; this mixer will not claim parity.');
 const tracks=audioTracks(html);if(!tracks.length)throw Error('No placed audio tracks.');
 const duration=Math.max(...tracks.map(t=>t.start+t.duration));if(duration<=0||duration>600)throw Error('Invalid audit duration.');
 let timing;for(const file of ['word-timings.json','assets/audio/generated/word-timings.json']){try{timing=JSON.parse(await fs.readFile(path.join(project,file),'utf8'));break;}catch(e){if(e.code!=='ENOENT')throw e;}}
 const words=Array.isArray(timing)?timing:timing?.words;
 const offset=tracks.find(t=>t.group==='voiceover')?.start??0;
 const contract=await validateContract(project,{stage:'preview',tracks});
 const warnings=[...contract.warnings];
 const repeated=Object.entries(tracks.filter(t=>t.group==='sfx').reduce((o,t)=>(o[t.src]=(o[t.src]||0)+1,o),{})).filter(([,n])=>n>1);
 if(repeated.length)warnings.push('Repeated SFX files: check whether the visible material/action is actually the same. Repetition is not proof of a defect.');
 let cue;try{cue=JSON.parse(await fs.readFile(path.join(project,'music-cue-sheet.json'),'utf8'));}catch(e){if(e.code!=='ENOENT')throw e;}
 if(/bundled.{0,40}(procedural|score)|self-crossfade/i.test(JSON.stringify(cue)))warnings.push('Bundled demonstration score reused/extended. Production music selection needs actual listening acceptance; do not call this a story-specific score.');
 if(words?.length&&!openingWords(words,offset))warnings.push('No spoken words in first three seconds.');
 // Sound coverage of visible actions (owner direction, Nov 2026): meaningful arrivals and transformations
 // get a quiet material cue. Advisory share only; silence on a specific action can be right.
 let syncMap;try{syncMap=JSON.parse(await fs.readFile(path.join(project,'sync-map.json'),'utf8'));}catch(e){if(e.code!=='ENOENT')throw e;}
 const actionEvents=(syncMap?.events||[]).filter(e=>!/^ev-(open|endcard)$/.test(e.id));
 const voiced=new Set((cue?.sfx||[]).map(s=>s.visible_action_id));
 const soundCoverage=actionEvents.length?{events:actionEvents.length,with_sound:actionEvents.filter(e=>voiced.has(e.id)).length}:null;
 if(soundCoverage){soundCoverage.share=+(soundCoverage.with_sound/soundCoverage.events).toFixed(2);if(soundCoverage.share<.4)warnings.push(`Few visible actions carry sound (${soundCoverage.with_sound} of ${soundCoverage.events}). House direction: give meaningful arrivals and transformations a quiet material cue; leave decorative motion silent.`);}
 const out=path.join(project,'qa','production-audit');await fs.mkdir(out,{recursive:true});
 const report={production_contract:contract,duration_sec:duration,opening:{seconds:3,narration_offset:offset,actual_words:words?openingWords(words,offset):null,human_hook_judgment:'pending; these words plus the actual first picture must establish stakes without the editorial pitch'},tracks,repeated_sfx:repeated,sound_coverage:soundCoverage,warnings,audio_listening:'not_performed_by_this_tool',mix_parity:'static gain, trim, fade and delay only; no promise of browser sample-identical output'};
 const ffmpeg=require('ffmpeg-static');
 const run=args=>{const r=spawnSync(ffmpeg,args,{encoding:'utf8',maxBuffer:8*1024*1024});if(r.status!==0)throw Error('Audio review failed: '+(r.stderr||r.error?.message||'unknown').slice(-1600));return r;};
 if(makeMix){
  const args=['-hide_banner','-loglevel','error','-y'];const filters=[];
  for(let i=0;i<tracks.length;i++){
   const t=tracks[i];if(!t.src||path.isAbsolute(t.src))throw Error('Audio must use a frozen project-relative local file.');
   const file=await fs.realpath(path.resolve(project,t.src));const realProject=await fs.realpath(project);
   if(!file.startsWith(realProject+path.sep))throw Error('Audio source is outside the project.');
   args.push('-i',file);
   let f=`[${i}:a]atrim=start=${t.mediaStart}:duration=${t.duration},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume=${t.volume}`;
   if(t.fadeIn)f+=`,afade=t=in:st=0:d=${Math.min(t.fadeIn,t.duration)}`;
   if(t.fadeOut)f+=`,afade=t=out:st=${Math.max(0,t.duration-t.fadeOut)}:d=${Math.min(t.fadeOut,t.duration)}`;
   f+=`,adelay=${Math.round(t.start*1000)}:all=1[a${i}]`;filters.push(f);
  }
  filters.push(tracks.map((_,i)=>`[a${i}]`).join('')+`amix=inputs=${tracks.length}:normalize=0,apad,atrim=duration=${duration}[mix]`);
  const mix=path.join(out,'review-mix.wav');run([...args,'-filter_complex',filters.join(';'),'-map','[mix]','-c:a','pcm_f32le',mix]);
  const measure=run(['-hide_banner','-i',mix,'-af','volumedetect','-f','null','-']);
  report.peak_dbfs=Number(measure.stderr.match(/max_volume:\s*([-\d.]+) dB/)?.[1]??NaN);
  if(report.peak_dbfs>=-1)warnings.push('Mix peak reaches -1dBFS or higher; inspect and limit only if needed.');
  report.stem_levels_dbfs=[];
  for(const t of tracks){const measured=run(['-hide_banner','-ss',String(t.mediaStart),'-i',path.resolve(project,t.src),'-t',String(t.duration),'-af',`volume=${t.volume},volumedetect`,'-f','null','-']);report.stem_levels_dbfs.push({id:t.id,group:t.group,mean_dbfs:Number(measured.stderr.match(/mean_volume:\s*([-\d.]+) dB/)?.[1]??NaN),peak_dbfs:Number(measured.stderr.match(/max_volume:\s*([-\d.]+) dB/)?.[1]??NaN)});}
  // Group premixes for masking diagnostics.
  const premix=async(group,name)=>{const idx=tracks.map((t,i)=>t.group===group?i:-1).filter(i=>i>=0);if(!idx.length)return null;const a=['-hide_banner','-loglevel','error','-y'];const f=[];let n=0;
   for(const i of idx){const t=tracks[i];a.push('-i',path.resolve(project,t.src));let g=`[${n}:a]atrim=start=${t.mediaStart}:duration=${t.duration},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume=${t.volume}`;if(t.fadeIn)g+=`,afade=t=in:st=0:d=${Math.min(t.fadeIn,t.duration)}`;if(t.fadeOut)g+=`,afade=t=out:st=${Math.max(0,t.duration-t.fadeOut)}:d=${Math.min(t.fadeOut,t.duration)}`;f.push(g+`,adelay=${Math.round(t.start*1000)}:all=1[p${n}]`);n++;}
   f.push(Array.from({length:n},(_,k)=>`[p${k}]`).join('')+`amix=inputs=${n}:normalize=0,apad,atrim=duration=${duration}[m]`);const file=path.join(out,name+'.wav');run([...a,'-filter_complex',f.join(';'),'-map','[m]','-c:a','pcm_s16le',file]);return file;};
  const level=(file,start,length)=>{if(!file)return NaN;const m=run(['-hide_banner','-ss',String(Math.max(0,start)),'-t',String(Math.max(.05,length)),'-i',file,'-af','volumedetect','-f','null','-']);return Number(m.stderr.match(/mean_volume:\s*([-\d.]+) dB/)?.[1]??NaN);};
  const voiceFile=await premix('voiceover','stem-voice'),musicFile=await premix('music','stem-music');
  const count=Math.max(3,Math.min(8,Math.round(duration/10))),span=duration/count,windows=[];
  for(let k=0;k<count;k++)windows.push({start_sec:+(k*span).toFixed(2),duration_sec:+span.toFixed(2),voice_mean_dbfs:level(voiceFile,k*span,span),music_mean_dbfs:level(musicFile,k*span,span)});
  const peaks=Object.fromEntries(report.stem_levels_dbfs.map(x=>[x.id,x.peak_dbfs]));
  const sfx=tracks.filter(t=>t.group==='sfx').map(t=>({id:t.id,start_sec:t.start,sfx_peak_dbfs:peaks[t.id],speech_mean_dbfs:level(voiceFile,t.start,Math.max(t.duration,.3))}));
  report.mix_diagnostics=classifyMix({windows,sfx});
  for(const f of [voiceFile,musicFile])if(f)await fs.rm(f,{force:true});
  if(report.mix_diagnostics.flags)warnings.push(`Mix diagnostics flagged ${report.mix_diagnostics.flags} moment(s); listen to those first. Levels are not a listening verdict.`);
  report.level_measurement_limit='File-wide RMS/peak at placed gain; not integrated loudness, intelligibility or perceived quality. No automatic gain change.';
  report.excerpts=[];
  for(const [name,start]of [['opening',0],['middle',Math.max(0,duration/2-6)],['ending',Math.max(0,duration-12)]]){
   const target=path.join(out,name+'.wav');run(['-hide_banner','-loglevel','error','-y','-ss',String(start),'-i',mix,'-t',String(Math.min(12,duration-start)),'-c:a','pcm_s16le',target]);report.excerpts.push({file:path.relative(project,target),start_sec:start,duration_sec:Math.min(12,duration-start)});
  }
 }
 await fs.writeFile(path.join(out,'report.json'),JSON.stringify(report,null,2)+'\n');return report;
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const arg=process.argv[2];const project=path.resolve(ROOT,arg||'');
 if(!arg||!project.startsWith(ROOT+path.sep))throw Error('Supply a project inside this pack.');
 audit(project,{makeMix:process.argv.includes('--mix')}).then(r=>{console.log(JSON.stringify(r,null,2));if(r.production_contract.errors.length)process.exitCode=1;}).catch(e=>{console.error(JSON.stringify({ok:false,error:e.message}));process.exitCode=1;});
}
