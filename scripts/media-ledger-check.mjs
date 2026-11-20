// Completeness and byte integrity of local media records; not a licence or truth certificate.
import fs from 'node:fs/promises';import path from 'node:path';import crypto from 'node:crypto';
export async function mediaLedgerErrors(project,{required=false}={}){
 if(!required)return [];
 const html=await fs.readFile(path.join(project,'index.html'),'utf8').catch(e=>{if(e.code==='ENOENT')return '';throw e;});
 const {Parser}=await import('htmlparser2'),refs=new Set();
 const add=src=>{if(src&&!/^(?:data:|blob:)/i.test(src))refs.add(src);};
 const parser=new Parser({onopentag(name,a){if(['audio','video','img','source'].includes(name))add(a.src);if(name==='video')add(a.poster);if(name==='image')add(a.href||a['xlink:href']);}});parser.write(html);parser.end();
 if(!refs.size)return [];
 let ledger;try{ledger=JSON.parse(await fs.readFile(path.join(project,'media-ledger.json'),'utf8'));}catch(e){if(e.code==='ENOENT')return ['media_ledger_missing: register used audio/images before frame capture'];throw e;}
 const errors=[],assets=ledger.assets||[];
 for(const src of refs){if(/^[a-z]+:/i.test(src)||src.startsWith('//')){errors.push('media_not_frozen_locally:'+src);continue;}
  const relative=decodeURIComponent(src.split(/[?#]/)[0]),file=path.resolve(project,relative);
  if(!file.startsWith(path.resolve(project)+path.sep)){errors.push('media_outside_project:'+relative);continue;}
  const record=assets.find(x=>(x.file||x.path)===relative);
  if(!record){errors.push('media_unregistered:'+relative);continue;}
  if(!record.source||!(record.usage_basis||record.rights)||!/^[a-f0-9]{64}$/i.test(record.sha256||'')){errors.push('media_record_incomplete:'+relative);continue;}
  try{if(crypto.createHash('sha256').update(await fs.readFile(file)).digest('hex')!==record.sha256)errors.push('media_bytes_changed:'+relative);}catch{errors.push('media_file_missing:'+relative);}
 }
 return errors;
}
