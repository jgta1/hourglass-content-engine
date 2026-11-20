import fs from 'node:fs/promises';
import path from 'node:path';
import crypto from 'node:crypto';
// Review inputs: everything that decides what the film shows or plays, including the shot plan and
// any authored child composition (HTML/CSS/JS anywhere in the project). Excluded: QA output,
// renders, snapshots, dependencies, state/approval/review logs, credentials and source documents,
// so a review-log update does not invalidate evidence but an edit to the plan or a scene does.
const NAMED=['index.html','sync-map.json','word-timings.json','music-cue-sheet.json','media-ledger.json','visual-story.json','hyperframes.json'];
const SKIP_DIRS=new Set(['qa','renders','snapshots','node_modules','.hyperframes','.git','.voice','sources','evidence']);
const AUTHORED=/(\.(html?|css|m?js)|\.motion\.json)$/i;
export async function reviewInputFiles(project){
 const files=new Set();
 for(const name of NAMED)if(await fs.access(path.join(project,name)).then(()=>true,()=>false))files.add(path.join(project,name));
 async function walk(dir,all){for(const e of await fs.readdir(dir,{withFileTypes:true}).catch(()=>[])){
  const file=path.join(dir,e.name);
  if(e.isSymbolicLink()||e.name.startsWith('.env'))continue;
  if(e.isDirectory()){if(!SKIP_DIRS.has(e.name))await walk(file,all);}
  else if(e.isFile()&&(all||AUTHORED.test(e.name)))files.add(file);
 }}
 await walk(path.join(project,'assets'),true);
 await walk(project,false);
 return [...files].sort();
}
export async function reviewFingerprint(project){
 const hash=crypto.createHash('sha256');
 for(const file of await reviewInputFiles(project)){hash.update(path.relative(project,file));hash.update(await fs.readFile(file));}
 return hash.digest('hex');
}
export async function stableReview(project,operation){
 const before=await reviewFingerprint(project),result=await operation(),after=await reviewFingerprint(project);
 if(before!==after){const error=Error('Review inputs changed during capture/check. Its results are stale; finish the edit, freeze the candidate and rerun.');error.code='review_inputs_changed';error.before=before;error.after=after;throw error;}
 return {result,inputs_sha256:before};
}
