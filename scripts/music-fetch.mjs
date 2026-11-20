import fs from 'node:fs/promises';import path from 'node:path';import crypto from 'node:crypto';import {fileURLToPath} from 'node:url';
const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
export async function fetchMusic(id,{root=ROOT,fetcher=fetch}={}){
 const catalogue=JSON.parse(await fs.readFile(path.join(root,'runtime/music-candidates.json'),'utf8'));
 const track=catalogue.tracks.find(t=>t.id===id);if(!track)throw Error('Choose a registered music candidate. No paid or external account call is needed.');
 const directory=path.join(root,'.work/music-cache');await fs.mkdir(directory,{recursive:true});const file=path.join(directory,id+'.mp3');
 const digest=b=>crypto.createHash('sha256').update(b).digest('hex');
 try{const stat=await fs.lstat(file);if(stat.isSymbolicLink())throw Error('Refusing a symbolic-link music cache file.');const cached=await fs.readFile(file);if(digest(cached)!==track.sha256)throw Error('Cached music differs from the verified file; preserve it and investigate.');return {...track,file,cached:true,paid_call:false};}catch(e){if(e.code!=='ENOENT')throw e;}
 const response=await fetcher(track.url,{signal:AbortSignal.timeout(300000)});if(!response.ok)throw Error('Music download HTTP '+response.status);
 const buffer=Buffer.from(await response.arrayBuffer());if(digest(buffer)!==track.sha256)throw Error('Downloaded music differs from the verified source. Nothing adopted.');
 await fs.writeFile(file,buffer,{flag:'wx'});await fs.writeFile(path.join(directory,id+'.credit.json'),JSON.stringify(track,null,2)+'\n');return {...track,file,cached:false,paid_call:false};
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url))fetchMusic(process.argv[2]).then(r=>console.log(JSON.stringify(r,null,2))).catch(e=>{console.error(JSON.stringify({ok:false,error:e.message}));process.exitCode=1;});
