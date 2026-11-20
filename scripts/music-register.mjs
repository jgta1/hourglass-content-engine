// Register a newly found licensed track in runtime/music-candidates.json so a film is not limited to the
// tracks already listed. Downloads once, checks it is audio, hashes it, caches it and records licence,
// credit and fit. No paid or account call. A licence is the operator's reading of the source page; this
// tool records it, it does not certify it. Recognisable commercial songs are NOT registered here: they go
// in the cue sheet's platform_sound plan and are added at posting time from the platform's licensed library.
import fs from 'node:fs/promises';import path from 'node:path';import crypto from 'node:crypto';import {fileURLToPath} from 'node:url';
const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
export const OPEN_LICENCES={
 'CC-BY-4.0':'https://creativecommons.org/licenses/by/4.0/',
 'CC-BY-3.0':'https://creativecommons.org/licenses/by/3.0/',
 'CC0-1.0':'https://creativecommons.org/publicdomain/zero/1.0/',
};
const AUDIO=b=>b.length>1024&&(b.subarray(0,3).toString('latin1')==='ID3'||(b[0]===0xff&&(b[1]&0xe0)===0xe0)||b.subarray(0,4).toString('latin1')==='RIFF'||b.subarray(4,8).toString('latin1')==='ftyp'||b.subarray(0,4).toString('latin1')==='fLaC'||b.subarray(0,4).toString('latin1')==='OggS');
export async function registerMusic(o,{root=ROOT,fetcher=fetch,today=new Date().toISOString().slice(0,10)}={}){
 for(const k of ['id','title','artist','url','source','license','credit','mood','fit'])if(!o[k]||!String(o[k]).trim())throw Error('Missing --'+k+'. Record where the track came from, its licence, credit and why it fits.');
 if(!/^[a-z][a-z0-9-]{1,40}$/.test(o.id))throw Error('Use a short lowercase id, e.g. night-signal.');
 if(!/^https?:\/\//.test(o.url)||!/^https?:\/\//.test(o.source))throw Error('--url (the audio file) and --source (the licence/track page) must be web addresses.');
 const licenseUrl=o['license-url']||OPEN_LICENCES[o.license];
 if(!licenseUrl)throw Error(`Licence ${o.license} is not a known open licence. Pass --license-url to the licence text you read, and make sure it allows commercial use in social video.`);
 if(/\bnc\b|non-?commercial|\bnd\b|no-?deriv/i.test(o.license))throw Error('NonCommercial or NoDerivatives licences cannot be used for Hourglass social films.');
 const file=path.join(root,'runtime/music-candidates.json');const catalogue=JSON.parse(await fs.readFile(file,'utf8'));
 if(catalogue.tracks.some(t=>t.id===o.id||t.url===o.url))throw Error('That track is already registered: use npm run music:fetch -- '+o.id);
 const response=await fetcher(o.url,{signal:AbortSignal.timeout(300000)});if(!response.ok)throw Error('Music download HTTP '+response.status);
 const buffer=Buffer.from(await response.arrayBuffer());if(!AUDIO(buffer))throw Error('The download is not an audio file; nothing registered.');
 const sha256=crypto.createHash('sha256').update(buffer).digest('hex');
 const cache=path.join(root,'.work/music-cache');await fs.mkdir(cache,{recursive:true});await fs.writeFile(path.join(cache,o.id+'.mp3'),buffer,{flag:'wx'});
 const track={id:o.id,title:o.title,artist:o.artist,source:o.source,url:o.url,sha256,license:o.license,license_url:licenseUrl,usage_source:o['usage-source']||o.source,
  credit:o.credit,fit_hypothesis:o.fit,acceptance:'candidate_not_human_accepted',raw_redistribution:'Do not bundle raw tracks in the reusable pack. Use in credited productions; do not register in fingerprinting services.',
  mood:o.mood,verified_on:today,registered_by:'npm run music:register',...(o.reference?{reference_match:o.reference}:{})};
 catalogue.tracks.push(track);await fs.writeFile(file,JSON.stringify(catalogue,null,2)+'\n');
 await fs.writeFile(path.join(cache,o.id+'.credit.json'),JSON.stringify(track,null,2)+'\n');
 return {...track,bytes:buffer.length,paid_call:false,next:'npm run music:fetch -- '+o.id+' verifies it again; record the comparison in music-cue-sheet.json music_decision.candidates_considered.'};
}
function args(argv){const o={};for(let i=0;i<argv.length;i++){if(argv[i].startsWith('--')){o[argv[i].slice(2)]=argv[i+1];i++;}}return o;}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url))registerMusic(args(process.argv.slice(2))).then(r=>console.log(JSON.stringify(r,null,2))).catch(e=>{console.error(JSON.stringify({ok:false,error:e.message}));process.exitCode=1;});
