// Level-even a licensed music bed so one continuous track sits steadily under narration
// (owner review, 16 Nov 2026: segmented beds that drop out or step level read as mistakes).
// Writes a new file; never overwrites the source. Register the derivative in the media ledger
// with the source credit and these settings. Usage: npm run music:even -- IN.mp3 OUT.mp3 [--window 15]
import {spawnSync} from 'node:child_process';
import fs from 'node:fs/promises';
import path from 'node:path';
import crypto from 'node:crypto';
import {fileURLToPath} from 'node:url';
const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
export function evenFilter(window=15){const g=Math.max(3,Math.min(301,Math.round(window)|1));return `dynaudnorm=f=500:g=${g}:p=0.9:m=6:s=0`;}
export async function evenMusic(input,output,{window=15,ffmpeg=path.join(ROOT,'node_modules/ffmpeg-static/ffmpeg')}={}){
 if(path.resolve(input)===path.resolve(output))throw Error('Write the evened bed to a new file; keep the licensed source unchanged.');
 await fs.access(input);
 if(await fs.access(output).then(()=>true,()=>false))throw Error('Output exists: choose a new versioned name.');
 const filter=evenFilter(window);
 const r=spawnSync(ffmpeg,['-v','error','-i',input,'-af',filter,'-c:a','libmp3lame','-b:a','192k',output],{encoding:'utf8'});
 if(r.status!==0)throw Error('ffmpeg failed: '+(r.stderr||'').trim().slice(0,300));
 const sha=crypto.createHash('sha256').update(await fs.readFile(output)).digest('hex');
 return {input,output,filter,sha256:sha,note:'Set the bed gain after evening and re-run production:audit --mix; evening changes overall level.'};
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const [input,output]=process.argv.slice(2);const i=process.argv.indexOf('--window');
 if(!input||!output){console.error('Usage: npm run music:even -- IN.mp3 OUT.mp3 [--window 15]');process.exit(1);}
 evenMusic(input,output,{window:i<0?15:Number(process.argv[i+1])}).then(r=>console.log(JSON.stringify(r,null,2))).catch(e=>{console.error(JSON.stringify({ok:false,error:e.message}));process.exit(1);});
}
