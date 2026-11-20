import {parseDocument} from 'htmlparser2';
const esc=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
const declarations=text=>Object.fromEntries((text||'').split(';').map(p=>p.split(':').map(x=>x.trim())).filter(p=>p.length===2));
function simpleMatch(node,selector){
 const parts=selector.trim().split(/\s+/);const last=parts.pop();if(!last||/[>+~:[\]]/.test(last))return false;
 const tag=last.match(/^[\w-]+/)?.[0],id=last.match(/#([\w-]+)/)?.[1],classes=[...last.matchAll(/\.([\w-]+)/g)].map(m=>m[1]);
 if(tag&&tag!==node.name||id&&node.attribs?.id!==id||classes.some(c=>!node.attribs?.class?.split(/\s+/).includes(c)))return false;
 if(!parts.length)return true;
 for(let parent=node.parent;parent;parent=parent.parent)if(simpleMatch(parent,parts.join(' ')))return true;
 return false;
}
export function lintEarlyMarks(html){
 const doc=parseDocument(html),nodes=[];function visit(n){nodes.push(n);for(const c of n.children||[])visit(c);}visit(doc);
 const scripts=nodes.filter(n=>n.type==='script').map(n=>(n.children||[]).map(c=>c.data||'').join('')).join('\n');
 const css=nodes.filter(n=>n.name==='style').map(n=>(n.children||[]).map(c=>c.data||'').join('')).join('\n');
 const rules=[...css.matchAll(/([^{}]+)\{([^{}]+)\}/g)].flatMap(m=>m[1].split(',').map(selector=>({selector:selector.trim(),props:declarations(m[2]),specificity:(selector.match(/#/g)||[]).length*100+(selector.match(/\./g)||[]).length*10}))).sort((a,b)=>a.specificity-b.specificity);
 function property(node,key){let value=node.attribs?.[key];for(const r of rules)if(simpleMatch(node,r.selector)&&key in r.props)value=r.props[key];return declarations(node.attribs?.style)[key]??value;}
 function variables(id){return [...scripts.matchAll(new RegExp(`(?:const|let|var)\\s+([\\w$]+)\\s*=\\s*document\\.(?:getElementById\\(['"]${esc(id)}['"]\\)|querySelector\\(['"]#${esc(id)}['"]\\))`,'g'))].map(m=>m[1]);}
 function jsHidden(node){
  const id=node.attribs?.id,selectors=[...(id?['#'+id]:[]),...(node.attribs?.class||'').split(/\s+/).filter(Boolean).map(c=>'.'+c)];
  const targets=[...selectors.map(s=>`['"\x60]${esc(s)}['"\x60]`),...(id?variables(id).map(esc):[])];
  return targets.some(target=>new RegExp(`gsap\\.set\\(\\s*${target}\\s*,\\s*\\{[^}]*opacity\\s*:\\s*0\\b`).test(scripts)||new RegExp(`\\.set\\(\\s*${target}\\s*,\\s*\\{[^}]*opacity\\s*:\\s*0\\b[^}]*\\}\\s*,\\s*0\\s*\\)`).test(scripts)||[...scripts.matchAll(new RegExp(`fromTo\\(\\s*${target}\\s*,\\s*\\{\\s*opacity\\s*:\\s*0\\b[^;]*`,'g'))].some(m=>!/immediateRender\s*:\s*false/.test(m[0])));
 }
 const warnings=[];
 for(const node of nodes.filter(n=>n.name==='path'&&n.attribs?.id)){
  const id=node.attribs.id;let cap;for(let n=node;n&&!cap;n=n.parent)cap=property(n,'stroke-linecap');if(!['round','square'].includes(cap))continue;
  const mentioned=new RegExp(`['"\x60]#${esc(id)}['"\x60]|getElementById\\(['"]${esc(id)}['"]\\)`).test(scripts);
  if(!/strokeDashoffset|stroke-dashoffset/.test(scripts)||!mentioned)continue;
  let hidden=false;for(let n=node;n;n=n.parent)if(property(n,'opacity')==='0'||property(n,'display')==='none'||property(n,'visibility')==='hidden'||jsHidden(n)){hidden=true;break;}
  if(!hidden)warnings.push({id,code:'round_cap_paints_before_draw',fix:'Hide the path or its group until the draw begins. Use the bundled HG.drawLine helper; dash offset alone can paint a cap dot.'});
 }
 return warnings;
}
