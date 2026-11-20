// Phone-scale legibility and frame-use lint (advisory; added after the 9 November 2026 audit).
// For each landing time it measures visible essential text and captions: rendered font size scaled
// to a 360-px-wide phone, and contrast against the pixels just outside the text box. It also reports
// the share of the protected picture area (inside the guards, above the caption band) that is
// effectively empty canvas. Heuristics only: they point a reviewer at frames to inspect; they do not
// certify readability, comprehension or good composition.
import fs from 'node:fs/promises';import os from 'node:os';import path from 'node:path';
import {createRequire} from 'node:module';import {spawnSync} from 'node:child_process';import {fileURLToPath} from 'node:url';
const require=createRequire(import.meta.url);
const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
export const LEGIBILITY={phoneWidth:360,minPhonePx:9,minContrast:4.5,maxEmptyShare:.6,picture:[0,150,930,1160],boxSlackPx:3,maxCentreOffsetPx:16};

function lum([r,g,b]){const f=v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4;};return .2126*f(r)+.7152*f(g)+.0722*f(b);}
export function contrastRatio(a,b){const [x,y]=[lum(a),lum(b)].sort((p,q)=>q-p);return +((x+.05)/(y+.05)).toFixed(2);}
export function phonePx(renderedPx,{frameWidth=1080,phoneWidth=LEGIBILITY.phoneWidth}={}){return +(renderedPx*phoneWidth/frameWidth).toFixed(2);}

// Pure evaluation of sampled text items, so the rule is testable without a browser.
export function legibilityFindings(samples,{minPhonePx=LEGIBILITY.minPhonePx,minContrast=LEGIBILITY.minContrast}={}){
 const out=[];
 for(const s of samples)for(const item of s.items||[]){
  const px=phonePx(item.fontPx);
  if(px<minPhonePx)out.push({t:s.t,event:s.event,kind:'text_too_small_at_phone_scale',target:item.target,text:item.text,phone_px:px});
  if(item.color&&item.background){const ratio=contrastRatio(item.color,item.background);if(ratio<minContrast)out.push({t:s.t,event:s.event,kind:'low_contrast',target:item.target,text:item.text,contrast:ratio});}
  if(item.overflow_px>LEGIBILITY.boxSlackPx)out.push({t:s.t,event:s.event,kind:'text_overflows_box',target:item.target,text:item.text,overflow_px:+item.overflow_px.toFixed(1)});
 }
 return out;
}

// Horizontal balance of the picture: margins between the frame edges and the outermost non-canvas
// columns (picture rows only). Content hugging one side while the other side stays empty reads as an
// accidental strip, even when the empty side is the platform's right guard. Advisory.
export function centreOffset(data,W,H,{background=[10,20,18],threshold=8,rows=[150,1160],step=3}={}){
 // Rows of full-bleed scenery (content touching both frame edges) say nothing about balance; measure the
 // remaining rows, and fall back to all rows only when everything is full-bleed.
 const sx=W/1080,sy=H/1920,y0=Math.round(rows[0]*sy),y1=Math.round(rows[1]*sy);
 const hit=(x,y)=>{const i=(y*W+x)*3;return Math.max(Math.abs(data[i]-background[0]),Math.abs(data[i+1]-background[1]),Math.abs(data[i+2]-background[2]))>threshold;};
 let first=-1,last=-1,anyFirst=-1,anyLast=-1;
 for(let y=y0;y<y1;y+=step){let f=-1,l=-1;for(let x=0;x<W;x+=step)if(hit(x,y)){if(f<0)f=x;l=x;}if(f<0)continue;
  if(anyFirst<0||f<anyFirst)anyFirst=f;if(l>anyLast)anyLast=l;
  if(f<=step&&l>=W-1-step)continue;if(first<0||f<first)first=f;if(l>last)last=l;}
 if(first<0){first=anyFirst;last=anyLast;}if(first<0)return null;
 const left=first/sx,right=1080-last/sx;return {left_px:Math.round(left),right_px:Math.round(right),offset_px:Math.round(right-left)};
}

// Share of sampled pixels in the protected picture area that are within `threshold` of the canvas colour.
export function emptyShare(data,W,H,{background=[10,20,18],threshold=8,area=LEGIBILITY.picture,step=4}={}){
 const sx=W/1080,sy=H/1920,[x0,y0,x1,y1]=area.map((v,i)=>Math.round(v*(i%2?sy:sx)));let n=0,empty=0;
 for(let y=y0;y<y1;y+=step)for(let x=x0;x<x1;x+=step){const i=(y*W+x)*3;n++;if(Math.max(Math.abs(data[i]-background[0]),Math.abs(data[i+1]-background[1]),Math.abs(data[i+2]-background[2]))<=threshold)empty++;}
 return n?+(empty/n).toFixed(3):0;
}

function chromePath(){
 const r=spawnSync(process.execPath,[path.join(ROOT,'node_modules/hyperframes/dist/cli.js'),'browser','path'],{encoding:'utf8',env:{...process.env,HYPERFRAMES_NO_TELEMETRY:'1'}});
 const line=(r.stdout||'').trim().split('\n').map(x=>x.trim()).filter(Boolean).at(-1);
 if(r.status!==0||!line)throw Error('Renderer browser not found; run npm run setup.');return line;
}

// Browser sampling through the same project-only loopback server the shot check uses.
export async function sampleLegibility(project,landings,{background=[10,20,18]}={}){
 const {projectServer}=await import('./shots.mjs');const puppeteer=require('puppeteer-core');const sharp=require('sharp');
 const served=await projectServer(project);const profile=await fs.mkdtemp(path.join(os.tmpdir(),'hg-legibility-'));let browser;
 try{
  browser=await puppeteer.launch({executablePath:chromePath(),headless:true,userDataDir:profile,args:['--mute-audio','--no-first-run','--disable-extensions']});
  const page=await browser.newPage();await page.setViewport({width:1080,height:1920});
  await page.setRequestInterception(true);
  page.on('request',r=>{const u=r.url();if(u.startsWith(served.origin+'/')||u.startsWith('data:')||u.startsWith('blob:'))r.continue();else r.abort();});
  await page.goto(served.origin+'/index.html',{waitUntil:'load'});
  await page.waitForFunction(()=>window.__timelines&&Object.keys(window.__timelines).length>0,{timeout:10000});
  await page.evaluate(()=>document.fonts&&document.fonts.ready);
  const samples=[],frameUse=[];
  for(const {t,event} of landings){
   const items=await page.evaluate(t=>{
    const root=document.querySelector('[data-composition-id]');const id=root?.getAttribute('data-composition-id');
    const tl=(id&&window.__timelines[id])||Object.values(window.__timelines)[0];tl.pause();tl.time(t,false);
    const rgb=s=>{const m=String(s).match(/rgba?\(([\d.]+)[ ,]+([\d.]+)[ ,]+([\d.]+)/);return m?[+m[1],+m[2],+m[3]]:null;};
    const opacity=e=>{let o=1;for(let n=e;n&&n.nodeType===1;n=n.parentElement||n.parentNode){const cs=getComputedStyle(n);o*=+cs.opacity;if(cs.display==='none'||cs.visibility==='hidden')return 0;}return o;};
    const out=[];
    for(const e of document.querySelectorAll('[data-hg-essential],.caption')){
     const leaves=e.matches('text,tspan')||!e.querySelector('text,span,.ln')?[e]:[...e.querySelectorAll('text,.ln')];
     for(const leaf of leaves){
      if(!(leaf.textContent||'').trim()||opacity(leaf)<.5)continue;
      const r=leaf.getBoundingClientRect();if(r.width<1||r.height<1||r.right<0||r.bottom<0||r.left>1080||r.top>1920)continue;
      const cs=getComputedStyle(leaf);let scale=1;
      if(leaf instanceof SVGGraphicsElement){const m=leaf.getScreenCTM();if(m)scale=Math.hypot(m.a,m.b);}
      else if(leaf.offsetWidth)scale=r.width/leaf.offsetWidth;
      // SVG text drawn on a panel: the smallest sibling/ancestor-level <rect> that contains the text's start point is its box.
      let overflow=0;
      if(leaf instanceof SVGTextElement){let best=null;for(let g=leaf.parentNode;g&&g.tagName!=='svg'&&!best;g=g.parentNode){for(const rc of g.querySelectorAll(':scope > rect')){const b=rc.getBoundingClientRect();if(b.width<20||b.height<16)continue;if(r.left+2>=b.left&&r.left<=b.right&&(r.top+r.bottom)/2>=b.top&&(r.top+r.bottom)/2<=b.bottom&&(!best||b.width*b.height<best.width*best.height))best=b;}}
       if(best)overflow=Math.max(0,r.right-best.right,best.left-r.left);}
      out.push({target:(e.id?'#'+e.id:e.className?.baseVal??e.className??e.tagName),text:leaf.textContent.trim().slice(0,48),fontPx:parseFloat(cs.fontSize)*scale,color:rgb(leaf instanceof SVGElement?cs.fill:cs.color),box:[r.left,r.top,r.right,r.bottom],overflow_px:overflow});
     }
    }
    return out;
   },t);
   const shot=await page.screenshot({type:'png'});const {data,info}=await sharp(shot).removeAlpha().raw().toBuffer({resolveWithObject:true});
   const px=(x,y)=>{x=Math.max(0,Math.min(info.width-1,Math.round(x)));y=Math.max(0,Math.min(info.height-1,Math.round(y)));const i=(y*info.width+x)*3;return [data[i],data[i+1],data[i+2]];};
   for(const item of items){const [l,tp,rt,b]=item.box,pts=[[l-4,tp-4],[rt+4,tp-4],[l-4,b+4],[rt+4,b+4],[(l+rt)/2,tp-5],[(l+rt)/2,b+5]].map(([x,y])=>px(x,y));
    item.background=[0,1,2].map(c=>Math.round(pts.reduce((s,p)=>s+p[c],0)/pts.length));delete item.box;}
   samples.push({t,event,items});frameUse.push({t,event,empty_share:emptyShare(data,info.width,info.height,{background}),balance:centreOffset(data,info.width,info.height,{background})});
  }
  const warnings=legibilityFindings(samples);
  for(const f of frameUse)if(f.empty_share>LEGIBILITY.maxEmptyShare)warnings.push({t:f.t,event:f.event,kind:'picture_area_mostly_empty',empty_share:f.empty_share});
  for(const f of frameUse)if(f.balance&&Math.abs(f.balance.offset_px)>LEGIBILITY.maxCentreOffsetPx)warnings.push({t:f.t,event:f.event,kind:'picture_off_centre',left_px:f.balance.left_px,right_px:f.balance.right_px});
  return {warnings,frame_use:frameUse,thresholds:LEGIBILITY,scope:'Advisory heuristics: phone-scale size and edge-sampled contrast of visible essential text and captions, plus empty share of the protected picture area. Inspect flagged frames; this does not certify readability or composition.'};
 }finally{if(browser)await browser.close();await served.close();await fs.rm(profile,{recursive:true,force:true});}
}
