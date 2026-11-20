import test from 'node:test';import assert from 'node:assert/strict';
import fs from 'node:fs/promises';import os from 'node:os';import path from 'node:path';import sharp from 'sharp';
import {writeSheets,sheetLayout} from '../scripts/qa-sheets.mjs';
import {checkSampling,assertExportTiming} from '../scripts/check-sampling.mjs';
import {imageArtifactErrors,landingFrames} from '../scripts/viewpoint-review.mjs';
import crypto from 'node:crypto';
test('Long frame reviews paginate without losing frames or exceeding readable image bounds',async t=>{
 const directory=await fs.mkdtemp(path.join(os.tmpdir(),'hg-pages-'));t.after(()=>fs.rm(directory,{recursive:true,force:true}));
 const img=await sharp({create:{width:27,height:48,channels:3,background:'#123'}}).png().toBuffer();
 const pages=await writeSheets({directory,basename:'contact-sheet',panels:Array(25).fill(img),cellWidth:270,cellHeight:480,columns:3});
 assert.equal(pages.length,3);assert.deepEqual(pages.flatMap(p=>Array.from({length:p.end-p.start},(_,i)=>p.start+i)),Array.from({length:25},(_,i)=>i));
 for(const page of pages){const m=await sharp(page.file).metadata();assert.ok(m.width<=2048&&m.height<=2048);}
 assert.throws(()=>sheetLayout(1,{cellWidth:3000,cellHeight:10}));
});
test('Draft sampling retains every authored landing, caption seam and camera pose while final checks remain uncapped',()=>{
 const map={duration_sec:10,events:[{id:'rare-label',visual_time_sec:4.2}],captions:[{start:2,end:4}],};
 const shots={camera_log:[{at:6,duration:1.2}],results:[{actual:[{t:7.22}]}]};const p=checkSampling({map,shots,draft:true});
 for(const t of [0,4.16,4.5,4.8,1.96,2.08,3.92,4.04,5.96,6,6.6,7.24,7.22])assert.ok(p.explicit_times.includes(t),String(t));
 assert.equal(p.automatic_transition_cap,240);assert.match(p.scope,/Not full final QA/);assert.deepEqual(checkSampling().args,[]);assert.equal(checkSampling().automatic_transition_cap,null);
});
test('A frame exactly at the following cut does not certify the previous viewpoint',()=>{
 const schedule=[{id:'a',type:'cut',start:0,land:0,end:5},{id:'b',type:'cut',start:5,land:5,end:8}];
 const frames=[{t:4.9,phase:'after',event:'old',file:'old.png'},{t:5,phase:'after',event:'new',file:'new.png'},{t:5.6,phase:'after',event:'new',file:'new-settled.png'}];
 assert.deepEqual(landingFrames(schedule,frames).map(x=>x.frame),['old.png','new-settled.png']);
});
test('Viewpoint approval cannot survive changed or missing reviewed image bytes',async t=>{
 const project=await fs.mkdtemp(path.join(os.tmpdir(),'hg-image-proof-'));t.after(()=>fs.rm(project,{recursive:true,force:true}));
 const bytes=Buffer.from('reviewed image fixture'),file='frame.png';await fs.writeFile(path.join(project,file),bytes);
 const review={shots:[{shot:'S1',verdict:'delivered',frame:file,frame_sha256:crypto.createHash('sha256').update(bytes).digest('hex')}]};
 assert.deepEqual(await imageArtifactErrors(project,review),[]);await fs.writeFile(path.join(project,file),'changed image');assert.deepEqual(await imageArtifactErrors(project,review),['viewpoint_image_changed:S1']);await fs.rm(path.join(project,file));assert.deepEqual(await imageArtifactErrors(project,review),['viewpoint_image_missing:S1']);
});

test('Provisional narration timing cannot be exported under a final filename',()=>{
 assert.throws(()=>assertExportTiming({provisional:true}),/provisional narration timings/);
 assert.doesNotThrow(()=>assertExportTiming({provisional:true},{draft:true}));
 assert.doesNotThrow(()=>assertExportTiming({provisional:false}));
 assert.doesNotThrow(()=>assertExportTiming(null));
});
