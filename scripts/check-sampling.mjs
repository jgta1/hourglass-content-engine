// Draft-only bounded sampling. Final/default checks keep unlimited transition sampling.
import {landingTimes} from './frames.mjs';
export function checkSampling({map=null,shots=null,draft=false}={}){
 if(!draft)return {mode:'full_transition_sampling',args:[],explicit_times:[],automatic_transition_cap:null,scope:'All transition-derived samples requested; this is still sampled validation, not human acceptance.'};
 const duration=Number(map?.duration_sec),times=new Set();
 const add=t=>{if(Number.isFinite(t)&&t>=0&&(!Number.isFinite(duration)||t<=duration))times.add(+t.toFixed(3));};
 if(Number.isFinite(duration))for(const x of landingTimes(map.events||[],duration))add(x.t);
 for(const c of map?.captions||[]){const a=Number(c.start??c.start_sec),b=Number(c.end??c.end_sec);for(const t of [a-.04,a+.08,b-.08,b+.04])add(t);}
 for(const x of shots?.camera_log||[]){const a=Number(x.at),d=Number(x.duration)||0;for(const t of [a-.04,a,a+d/2,a+d+.04])add(t);}
 for(const x of shots?.results||[])for(const a of x.actual||[])add(a.t);
 const explicit_times=[...times].sort((a,b)=>a-b),args=['--max-transition-samples','240'];if(explicit_times.length)args.push('--at',explicit_times.join(','));
 return {mode:'bounded_draft_review',args,explicit_times,automatic_transition_cap:240,scope:'Draft: all registered story/caption/camera review times retained, plus 20 duration samples and up to 240 automatic tween samples. Omitted automatic transitions remain reported by HyperFrames. Not full final QA or creative acceptance.'};
}

export function assertExportTiming(map,{draft=false}={}){
 if(map?.provisional===true&&!draft)throw Error('This film uses provisional narration timings. Use --draft for an unvoiced review export; generate the approved narration once, rebuild from actual word timings, and rerun full QA before final export.');
}
