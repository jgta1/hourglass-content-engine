// Bounded QA pages: a tall atlas becomes unreadable when a reviewer scales it to 2048 px.
import fs from 'node:fs/promises';
import path from 'node:path';
import {createRequire} from 'node:module';
const require=createRequire(import.meta.url);
export function sheetLayout(count,{cellWidth,cellHeight,columns=3,gap=6,maxWidth=2048,maxHeight=2048}){
 if(!Number.isInteger(count)||count<0||![cellWidth,cellHeight,columns,gap,maxWidth,maxHeight].every(Number.isFinite)||cellWidth<=0||cellHeight<=0||columns<1||gap<0)throw Error('Invalid QA page layout.');
 const cols=Math.min(Math.floor(columns),Math.floor((maxWidth-gap)/(cellWidth+gap))),rows=Math.floor((maxHeight-gap)/(cellHeight+gap));
 if(cols<1||rows<1)throw Error('A QA panel does not fit the page bounds.');
 const capacity=cols*rows,pages=[];
 for(let start=0;start<count;start+=capacity){const end=Math.min(count,start+capacity),n=end-start,c=Math.min(cols,n),r=Math.ceil(n/c);pages.push({start,end,columns:c,rows:r,width:c*(cellWidth+gap)+gap,height:r*(cellHeight+gap)+gap});}
 return pages;
}
export async function writeSheets({directory,basename,panels,cellWidth,cellHeight,columns=3,gap=6}){
 if(!/^[a-zA-Z0-9_.-]+$/.test(basename))throw Error('Invalid QA sheet name.');
 const sharp=require('sharp'),layout=sheetLayout(panels.length,{cellWidth,cellHeight,columns,gap});await fs.mkdir(directory,{recursive:true});const pages=[];
 for(const [pageIndex,page] of layout.entries()){
  const layers=[];
  for(let index=page.start;index<page.end;index++){const local=index-page.start;layers.push({input:await sharp(panels[index]).resize(cellWidth,cellHeight).png().toBuffer(),left:gap+(local%page.columns)*(cellWidth+gap),top:gap+Math.floor(local/page.columns)*(cellHeight+gap)});}
  const file=path.join(directory,basename+(pageIndex?'-p'+String(pageIndex+1).padStart(2,'0'):'')+'.png');
  await sharp({create:{width:page.width,height:page.height,channels:3,background:'#222'}}).composite(layers).png().toFile(file);pages.push({...page,file,page:pageIndex+1});
 }
 return pages;
}
