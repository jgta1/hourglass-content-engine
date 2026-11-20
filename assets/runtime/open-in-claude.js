/* Official Desktop deep link: folder is derived locally; no account or remote request. */
(function(global){
 'use strict';
 function urlForPage(page){
  const source=new URL(page);
  if(source.protocol!=='file:')return null;
  const folder=new URL('.',source);let localPath=decodeURIComponent(folder.pathname);
  if(folder.hostname&&folder.hostname!=='localhost')localPath='//'+folder.hostname+localPath;
  if(/^\/[a-zA-Z]:\//.test(localPath))localPath=localPath.slice(1);
  if(!localPath)throw Error('Cannot identify the cloned repository folder.');
  const link=new URL('claude://code/new');link.searchParams.set('folder',localPath);link.searchParams.set('q','Start');return link.toString();
 }
 global.HourglassDesktop=Object.freeze({urlForPage});
 if(typeof document!=='undefined'){
  function wire(){const link=document.getElementById('open-claude'),note=document.getElementById('open-claude-note');if(!link)return;
   const url=urlForPage(global.location.href);
   if(url){link.href=url;link.removeAttribute('aria-disabled');if(note)note.textContent='Confirm this folder in Claude, then send the prefilled “Start”. No terminal or long prompt needed.';}
   else{link.removeAttribute('href');link.setAttribute('aria-disabled','true');link.addEventListener('click',event=>event.preventDefault());if(note)note.textContent='To select the correct folder automatically, unzip the pack and open this OPEN-ME.html directly from Finder or File Explorer. Or select the extracted folder manually in Claude Code and say Start.';}
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',wire,{once:true});else wire();
 }
})(typeof window==='undefined'?globalThis:window);
