import {readFileSync} from 'node:fs';
const contract=JSON.parse(readFileSync('timing-contract.json','utf8'));
const transcript=JSON.parse(readFileSync(contract.transcript,'utf8'));
const words=(Array.isArray(transcript)?transcript:transcript.words).map((w,i)=>({...w,id:w.id??`w${i}`,text:w.text??w.word}));
const html=readFileSync('index.html','utf8');
const normal=s=>s.toLowerCase().replace(/[^a-z0-9 ]/g,'').replace(/\s+/g,' ').trim();
const checks=[];
const opening=words.slice(0,contract.expectedOpening.trim().split(/\s+/).length).map(w=>w.text).join(' ');
checks.push({id:'first-phrase-wording',pass:normal(opening)===normal(contract.expectedOpening),actual:opening});
for(const reveal of contract.reveals){
  const word=words.find(w=>w.id===reveal.word);
  const lag=word?Number((reveal.at-word.start-contract.narrationOffset).toFixed(3)):null;
  checks.push({id:reveal.id,pass:!!word&&normal(word.text)===normal(reveal.expectedWord)&&lag>=contract.minRevealLag&&lag<=contract.maxRevealLag,word:word?.text,lagSeconds:lag});
}
for(const cue of contract.soundActions){
  const tag=html.match(new RegExp(`<audio[^>]*id="${cue.audioId}"[^>]*>`))?.[0];
  const start=Number(tag?.match(/data-start="([\d.]+)"/)?.[1]);
  checks.push({id:cue.audioId,pass:Number.isFinite(start)&&Math.abs(start-cue.at)<.034,actualStart:start,action:cue.action});
}
console.log(JSON.stringify({ok:checks.every(c=>c.pass),checks,limitations:contract.limitations},null,2));
if(checks.some(c=>!c.pass))process.exitCode=1;
