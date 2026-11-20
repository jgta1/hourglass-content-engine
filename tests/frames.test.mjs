import test from 'node:test';import assert from 'node:assert/strict';
import {landingTimes,lintEarlyMarks} from '../scripts/frames.mjs';
test('Frame review covers frame 0, each sync landing and the end card',()=>{const t=landingTimes([{id:'hook',visual_time_sec:0.2},{id:'turn',visual_time_sec:10},{id:'proof',visual_time_sec:10.3}],20);assert.equal(t[0].id,'frame-0');assert.ok(t.some(x=>x.id==='turn'&&x.t<10.3));assert.equal(t.at(-1).id,'end-card');});
test('A round-capped path drawn by dash offset without hiding is flagged',()=>{const bad='<path id="p1" stroke-linecap="round"/><script>tl.fromTo(\'#p1\',{strokeDashoffset:L},{strokeDashoffset:0})</script>';assert.equal(lintEarlyMarks(bad)[0].code,'round_cap_paints_before_draw');const ok='<style>#p1{opacity:0}</style>'+bad;assert.equal(lintEarlyMarks(ok).length,0);const butt='<path id="p2" stroke-linecap="butt"/><script>tl.fromTo(\'#p2\',{strokeDashoffset:L},{strokeDashoffset:0})</script>';assert.equal(lintEarlyMarks(butt).length,0);});
test('A fromTo that does not render immediately does not count as hidden',()=>{const html='<path id="q" stroke-linecap="round"/><script>tl.fromTo(\'#q\',{opacity:0},{opacity:1,immediateRender:false},3);tl.fromTo(\'#q\',{strokeDashoffset:L},{strokeDashoffset:0})</script>';assert.equal(lintEarlyMarks(html).length,1);});
test('A path drawn through a variable reference is still checked',()=>{const html='<path id="wp" stroke-linecap="round"/><script>const p=document.getElementById(\'wp\');tl.fromTo(p,{strokeDashoffset:L},{strokeDashoffset:0})</script>';assert.equal(lintEarlyMarks(html)[0]?.id,'wp');});
test('Hiding through the same variable counts as hidden',()=>{const html='<path id="wp" stroke-linecap="round"/><script>const p=document.getElementById(\'wp\');gsap.set(p,{strokeDasharray:L,opacity:0});tl.fromTo(p,{strokeDashoffset:L},{strokeDashoffset:0})</script>';assert.equal(lintEarlyMarks(html).length,0);});
test('Snapshot order is numeric, so 100+ review frames keep their times (2026-11-09 regression)',async()=>{
 const {pngList}=await import('../scripts/frames.mjs');const fsp=await import('node:fs/promises');const os=await import('node:os');const path=await import('node:path');
 const dir=await fsp.mkdtemp(path.join(os.tmpdir(),'hg-png-'));
 try{for(let i=0;i<102;i++)await fsp.writeFile(path.join(dir,`frame-${String(i).padStart(2,'0')}-at-${i}s.png`),'');
  const list=await pngList(dir,102);assert.equal(list[10],'frame-10-at-10s.png');assert.equal(list[11],'frame-11-at-11s.png');assert.equal(list[100],'frame-100-at-100s.png');}
 finally{await fsp.rm(dir,{recursive:true,force:true});}
});
test('Phone-scale legibility lint flags tiny or low-contrast text and empty picture areas, not captions',async()=>{
 const {legibilityFindings,contrastRatio,emptyShare,phonePx}=await import('../scripts/legibility.mjs');
 assert.equal(phonePx(52),17.33);assert.ok(contrastRatio([247,246,242],[10,20,18])>15);
 const caption={target:'.caption',text:'A readable caption',fontPx:52,color:[247,246,242],background:[10,20,18]};
 const tiny={target:'#label',text:'FEWER CALLS A WEEK',fontPx:17,color:[159,179,166],background:[10,20,18]};
 const faint={target:'#faint',text:'near background',fontPx:40,color:[40,60,55],background:[10,20,18]};
 const f=legibilityFindings([{t:15.5,event:'ev',items:[caption,tiny,faint]}]);
 assert.deepEqual(f.map(x=>x.kind),['text_too_small_at_phone_scale','low_contrast']);
 const W=108,H=192,data=Buffer.alloc(W*H*3);for(let i=0;i<W*H;i++){data[i*3]=10;data[i*3+1]=20;data[i*3+2]=18;}
 assert.equal(emptyShare(data,W,H,{step:1}),1);
 for(let y=15;y<116;y++)for(let x=0;x<93;x++){const i=(y*W+x)*3;data[i]=200;}
 assert.equal(emptyShare(data,W,H,{step:1}),0);
});

test('Lint flags text that runs past its panel and pictures that hug one side',async()=>{
 const {legibilityFindings,centreOffset}=await import('../scripts/legibility.mjs');
 const fits={target:'#b1',text:'Your account',fontPx:34,color:[247,246,242],background:[58,26,28],overflow_px:0};
 const spills={...fits,text:"Your account's been compromised.",overflow_px:24};
 const f=legibilityFindings([{t:50,event:'ev',items:[fits,spills]}]);
 assert.deepEqual(f.map(x=>x.kind),['text_overflows_box']);assert.equal(f[0].overflow_px,24);
 const W=108,H=192,img=Buffer.alloc(W*H*3);for(let i=0;i<W*H;i++){img[i*3]=10;img[i*3+1]=20;img[i*3+2]=18;}
 for(let y=20;y<110;y++)for(let x=9;x<93;x++){const i=(y*W+x)*3;img[i]=200;img[i+1]=200;img[i+2]=200;}
 const off=centreOffset(img,W,H,{step:1});assert.ok(off.offset_px>16,JSON.stringify(off));
 for(let x=0;x<W;x++)for(let y=12;y<16;y++){const i=(y*W+x)*3;img[i]=200;img[i+1]=200;img[i+2]=200;}
 assert.ok(centreOffset(img,W,H,{step:1}).offset_px>16,'a full-bleed band must not hide the imbalance');
 for(let y=20;y<110;y++)for(let x=93;x<99;x++){const i=(y*W+x)*3;img[i]=200;img[i+1]=200;img[i+2]=200;}
 assert.ok(Math.abs(centreOffset(img,W,H,{step:1}).offset_px)<=20);
});
