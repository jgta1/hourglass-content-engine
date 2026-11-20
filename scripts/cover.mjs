// Cover maker: capture one frame of the film with captions and source rails hidden, set the cover
// headline over it, and write cover.png (9:16) and cover-4x5.png (4:5, cropped to fit the picture
// and headline). Local only: the frame is rendered in the pinned renderer browser and never uploaded.
//
//   npm run cover -- projects/SLUG --at 3.9 --headline "Bev, 72, isn't real."
//   options: --crop-top N (4:5 offset in px; default fits the content), --hide ".selector" (also hide)
//   npm run cover -- projects/SLUG --designed   re-renders a designed cover from renders/cover/index.html
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
import {spawnSync} from 'node:child_process';
import {projectServer} from './shots.mjs';
const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const require=createRequire(path.join(ROOT,'package.json'));
export const W=1080,H=1920,H45=1350,INK=[10,20,18];
export const HIDE='.caption,.rail,[data-hg-word]';

function chromePath(){
 const cli=path.join(ROOT,'node_modules/hyperframes/dist/cli.js');
 const r=spawnSync(process.execPath,[cli,'browser','path'],{encoding:'utf8',env:{...process.env,HYPERFRAMES_NO_TELEMETRY:'1'}});
 const line=(r.stdout||'').trim().split('\n').map(x=>x.trim()).filter(Boolean).at(-1);
 if(r.status!==0||!line)throw Error('Renderer browser not found; run npm run setup.');
 return line;
}

const escape=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
export function coverHtml({headline,frame,font}){
 const lines=String(headline).split(/\\n|\n/).map(escape).join('<br>');
 return `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Instrument;src:url('${font}')}
html,body{margin:0;width:${W}px;height:${H}px;background:#0a1412;overflow:hidden}
img{position:absolute;left:0;top:0;width:${W}px;height:${H}px}
h1{position:absolute;left:86px;top:1170px;width:900px;margin:0;font:400 92px/1.04 Instrument,serif;color:#f7f6f2;letter-spacing:-1px}
.wm{position:absolute;left:88px;top:1376px;font:400 40px Instrument,serif;color:#9fb3a6}
</style></head><body><img src="${frame}" alt=""><h1>${lines}</h1><div class="wm">hourglass ai</div></body></html>\n`;
}

// Centre the visible content (first to last busy row) in the 4:5 window; if it is taller than the
// window, keep the headline and wordmark and lose the top of the picture.
export function cropTopFor(busyRows){
 if(!busyRows.length)return Math.round((H-H45)/2);
 const top=busyRows[0],bottom=busyRows.at(-1)+1,span=bottom-top;
 const want=span<=H45?top-Math.floor((H45-span)/2):bottom+40-H45;
 return Math.max(0,Math.min(H-H45,Math.round(want)));
}

async function busyRows(png){
 const sharp=require('sharp');const {data,info}=await sharp(png).removeAlpha().raw().toBuffer({resolveWithObject:true});
 const rows=[];
 for(let y=0;y<info.height;y++){let hit=0;for(let x=0;x<info.width;x+=2){const i=(y*info.width+x)*3;
  if(Math.max(Math.abs(data[i]-INK[0]),Math.abs(data[i+1]-INK[1]),Math.abs(data[i+2]-INK[2]))>40)hit++;}
  if(hit>info.width/2*.005)rows.push(y);}
 return rows;
}

export async function makeCover(project,{at,headline,cropTop,hide=''}){
 if(!Number.isFinite(at)||at<0)throw Error('Give the frame time in seconds: --at 3.9');
 if(!headline?.trim())throw Error('Give the cover headline: --headline "..."');
 const puppeteer=require('puppeteer-core');
 const served=await projectServer(project);const profile=await fs.mkdtemp(path.join(os.tmpdir(),'hg-cover-profile-'));
 const outDir=path.join(project,'renders/cover');await fs.mkdir(outDir,{recursive:true});
 const blocked=[];let browser;
 try{
  browser=await puppeteer.launch({executablePath:chromePath(),headless:true,userDataDir:profile,args:['--mute-audio','--no-first-run','--disable-extensions']});
  const page=await browser.newPage();await page.setViewport({width:W,height:H});
  await page.setRequestInterception(true);
  page.on('request',r=>{const u=r.url();if(u.startsWith(served.origin+'/')||u.startsWith('data:')||u.startsWith('blob:'))r.continue();else{blocked.push(u);r.abort();}});
  await page.goto(served.origin+'/index.html',{waitUntil:'load'});
  await page.waitForFunction(()=>window.__timelines&&Object.keys(window.__timelines).length>0,{timeout:10000});
  await page.evaluate(async(t,hideSel)=>{
   const root=document.querySelector('[data-composition-id]');const id=root?.getAttribute('data-composition-id');
   const tl=(id&&window.__timelines[id])||Object.values(window.__timelines)[0];
   tl.pause();tl.time(t,false);
   const s=document.createElement('style');s.textContent=hideSel+'{visibility:hidden!important}';document.head.append(s);
   await document.fonts.ready;
  },at,[HIDE,hide].filter(Boolean).join(','));
  await new Promise(r=>setTimeout(r,250));
  const framePng=path.join(outDir,'poster-frame.png');
  await page.screenshot({path:framePng,clip:{x:0,y:0,width:W,height:H}});
  const font='data:font/woff2;base64,'+(await fs.readFile(path.join(ROOT,'assets/fonts/hourglass-instrument-serif-400-latin.woff2'))).toString('base64');
  // the saved HTML points at the files beside it; the render inlines them
  await fs.writeFile(path.join(outDir,'index.html'),coverHtml({headline,frame:'poster-frame.png',font:'../../assets/hourglass-instrument-serif-400-latin.woff2'}));
  const frame='data:image/png;base64,'+(await fs.readFile(framePng)).toString('base64');
  const card=await browser.newPage();await card.setViewport({width:W,height:H});
  await card.setContent(coverHtml({headline,frame,font}),{waitUntil:'load'});
  await card.evaluate(()=>document.fonts.ready);
  const cover=path.join(project,'cover.png');
  await card.screenshot({path:cover,clip:{x:0,y:0,width:W,height:H}});
  const top=Number.isFinite(cropTop)?Math.max(0,Math.min(H-H45,Math.round(cropTop))):cropTopFor(await busyRows(cover));
  const cover45=path.join(project,'cover-4x5.png');
  await card.screenshot({path:cover45,clip:{x:0,y:top,width:W,height:H45}});
  return {ok:!blocked.length,cover:path.relative(ROOT,cover),cover_4x5:path.relative(ROOT,cover45),at,headline,crop_top:top,
   blocked_requests:blocked,next:'Look at both images at phone size, then update COVER-SPEC.md if the headline, frame or crop changed.'};
 }finally{if(browser)await browser.close();await served.close();await fs.rm(profile,{recursive:true,force:true});}
}

// A designed cover is its own page in renders/cover/index.html; render it as it stands.
export async function renderDesigned(project,{cropTop}={}){
 const page0=path.join(project,'renders/cover/index.html');
 await fs.access(page0).catch(()=>{throw Error('No designed cover: renders/cover/index.html is missing.');});
 const puppeteer=require('puppeteer-core');const profile=await fs.mkdtemp(path.join(os.tmpdir(),'hg-cover-profile-'));
 const base=new URL('file://'+path.resolve(project)+'/').href;const blocked=[];let browser;
 try{
  browser=await puppeteer.launch({executablePath:chromePath(),headless:true,userDataDir:profile,args:['--mute-audio','--no-first-run','--disable-extensions','--allow-file-access-from-files']});
  const page=await browser.newPage();await page.setViewport({width:W,height:H});
  await page.setRequestInterception(true);
  page.on('request',r=>{const u=r.url();if(u.startsWith(base)||u.startsWith('data:'))r.continue();else{blocked.push(u);r.abort();}});
  await page.goto(new URL('renders/cover/index.html',base).href,{waitUntil:'load'});
  await page.evaluate(()=>document.fonts.ready);
  const cover=path.join(project,'cover.png');
  await page.screenshot({path:cover,clip:{x:0,y:0,width:W,height:H}});
  const top=Number.isFinite(cropTop)?Math.max(0,Math.min(H-H45,Math.round(cropTop))):cropTopFor(await busyRows(cover));
  const cover45=path.join(project,'cover-4x5.png');
  await page.screenshot({path:cover45,clip:{x:0,y:top,width:W,height:H45}});
  return {ok:!blocked.length,cover:path.relative(ROOT,cover),cover_4x5:path.relative(ROOT,cover45),designed:true,crop_top:top,blocked_requests:blocked,
   next:'Look at both images at phone size, then update COVER-SPEC.md if the design or headline changed.'};
 }finally{if(browser)await browser.close();await fs.rm(profile,{recursive:true,force:true});}
}

if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const args=process.argv.slice(2);const opt=k=>{const i=args.indexOf(k);return i>=0?args[i+1]:undefined;};
 const project=args.find(a=>!a.startsWith('--')&&!['--at','--headline','--crop-top','--hide'].includes(args[args.indexOf(a)-1]));
 if(!project){console.error('Usage: npm run cover -- projects/SLUG (--at SECONDS --headline "..." | --designed) [--crop-top N] [--hide SELECTOR]');process.exit(2);}
 const cropTop=opt('--crop-top')===undefined?undefined:Number(opt('--crop-top'));
 (args.includes('--designed')?renderDesigned(path.resolve(project),{cropTop}):makeCover(path.resolve(project),{at:Number(opt('--at')),headline:opt('--headline'),cropTop,hide:opt('--hide')}))
  .then(r=>{console.log(JSON.stringify(r,null,1));process.exit(r.ok?0:1);})
  .catch(e=>{console.error(JSON.stringify({ok:false,error:e.message}));process.exit(1);});
}
