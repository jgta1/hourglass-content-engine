/* Deterministic house primitives. Initialise children, never framework-owned .clip nodes. */
(function(global){
 'use strict';
 function node(selector){const e=typeof selector==='string'?document.querySelector(selector):selector;if(!e)throw Error('Missing motion target: '+selector);if(e.classList?.contains('clip'))throw Error('Animate a child inside the timed clip.');return e;}
 function record(e,kind,at,duration){if(!Number.isFinite(at)||at<0||!Number.isFinite(duration)||duration<=0)throw Error('Explicit finite motion timing required.');e.style.opacity='0';e.setAttribute('data-hg-motion',kind);e.setAttribute('data-hg-enter',String(at));e.setAttribute('data-hg-duration',String(duration));}
 function reveal(tl,selector,{at,duration=.25,from={},to={}}){const e=node(selector);record(e,'reveal',at,duration);tl.fromTo(e,{...from,opacity:0},{...to,opacity:1,duration,ease:'power2.out',immediateRender:false},at);return e;}
 function drawLine(tl,selector,{at,duration=.6,ease='power1.inOut'}){const e=node(selector),length=e.getTotalLength();record(e,'draw',at,duration);e.style.strokeDasharray=length+' '+(length+4);e.style.strokeDashoffset=String(length);tl.set(e,{opacity:1},at+.001);tl.fromTo(e,{strokeDashoffset:length},{strokeDashoffset:0,duration,ease,immediateRender:false},at);return e;}
 function counter(tl,selector,{at,duration=1,from=0,to,format=Math.round}){if(!Number.isFinite(to))throw Error('Counter target must be finite.');const e=node(selector),state={value:from};record(e,'counter',at,duration);e.textContent='';tl.set(e,{opacity:1},at);tl.fromTo(state,{value:from},{value:to,duration,ease:'power2.out',immediateRender:false,onUpdate:()=>{e.textContent=String(format(state.value));}},at);return e;}
 function stamp(tl,selector,{at,duration=.18}){return reveal(tl,selector,{at,duration,from:{scale:1.12,y:-6},to:{scale:1,y:0,ease:'power3.out'}});}
 function caption(tl,selector,{start,end}){if(!Number.isFinite(end)||end<=start)throw Error('Caption end must follow its start.');const e=reveal(tl,selector,{at:start,duration:Math.min(.1,(end-start)/3)});tl.to(e,{opacity:0,duration:Math.min(.08,(end-start)/3)},end-Math.min(.08,(end-start)/3));return e;}
 /* Word-synced caption. The caption element holds one [data-hg-word] span per spoken word (explicit
    line wraps stay in the markup). `words` gives each span's provider start time in film seconds.
    Unspoken words are dimmed; each word rises to full brightness on its own start and stays bright,
    so the eye can follow the voice. Times come from provider alignment, never estimates. */
 function wordCaption(tl,selector,{start,end,words,dim=.34,lift=5}){
  const e=caption(tl,selector,{start,end});
  const spans=Array.from(e.querySelectorAll('[data-hg-word]'));
  if(!Array.isArray(words)||spans.length!==words.length)throw Error('wordCaption needs one start time per [data-hg-word] span.');
  spans.forEach((s,i)=>{const at=words[i];
   if(!Number.isFinite(at)||at<start-.05||at>=end)throw Error('Word '+i+' timing must fall inside its caption.');
   s.style.display='inline-block';s.style.opacity=String(dim);s.style.transform='translateY('+lift+'px)';
   tl.set(s,{opacity:dim,y:lift},start);
   tl.fromTo(s,{opacity:dim,y:lift},{opacity:1,y:0,duration:.14,ease:'power2.out',immediateRender:false},Math.max(start,at-.02));});
  e.setAttribute('data-hg-motion','word-caption');return e;
 }

 /* World camera. #world is an ordinary (non-clip) child holding the illustrated story world in
    world coordinates. A framing puts world point `focus` at frame point `frame` (default 540,640,
    above the caption band) at `scale`. Every framing is recorded in data-hg-camera, so the
    shot-plan runtime check can compare the promised framing with the built one. A framing follows
    a subject or action; it is not a quota and not a substitute for changing what is shown. */
 const cameras=new WeakMap();
 function framing({focus,scale=1,frame=[540,640]}){
  if(!Array.isArray(focus)||focus.length!==2||!focus.every(Number.isFinite))throw Error('Camera focus must be [x,y] in world units.');
  if(!Number.isFinite(scale)||scale<=0)throw Error('Camera scale must be positive.');
  if(!Array.isArray(frame)||frame.length!==2||!frame.every(Number.isFinite))throw Error('Camera frame point must be [x,y].');
  return {x:+(frame[0]-focus[0]*scale).toFixed(3),y:+(frame[1]-focus[1]*scale).toFixed(3),scale};
 }
 function log(e,entry){const list=JSON.parse(e.getAttribute('data-hg-camera')||'[]');list.push(entry);e.setAttribute('data-hg-camera',JSON.stringify(list));}
 function world(tl,selector,{focus,scale=1,frame}={}){
  const e=node(selector);if(cameras.has(e))throw Error('World camera already initialised: '+selector);
  const t=framing({focus,scale,frame});
  e.style.transformOrigin='0 0';e.style.transform=`translate(${t.x}px, ${t.y}px) scale(${t.scale})`;
  tl.set(e,{x:t.x,y:t.y,scale:t.scale,transformOrigin:'0 0'},0);
  cameras.set(e,{...t,end:0});log(e,{type:'initial',at:0,duration:0,focus,frame:frame||[540,640],...t});return e;
 }
 function camera(tl,selector,{at,duration=.8,focus,scale,frame,ease='power2.inOut'}){
  const e=node(selector),state=cameras.get(e);
  if(!state)throw Error('Call HG.world() before moving the camera: '+selector);
  if(!Number.isFinite(at)||at<0||!Number.isFinite(duration)||duration<0)throw Error('Explicit finite camera timing required.');
  if(at<state.end-1e-6)throw Error('Camera moves must not overlap; the previous move ends at '+state.end);
  const t=framing({focus,scale:scale??state.scale,frame});
  if(duration===0)tl.set(e,{x:t.x,y:t.y,scale:t.scale},at);
  else tl.fromTo(e,{x:state.x,y:state.y,scale:state.scale},{x:t.x,y:t.y,scale:t.scale,duration,ease,immediateRender:false},at);
  cameras.set(e,{...t,end:at+duration});log(e,{type:duration===0?'cut':'move',at,duration,focus,frame:frame||[540,640],...t});return e;
 }
 global.HG=Object.freeze({reveal,drawLine,counter,stamp,caption,wordCaption,world,camera,framing});
})(window);
