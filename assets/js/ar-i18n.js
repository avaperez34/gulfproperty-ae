/* Infinitle Arabic runtime: path shim + DOM translation for JS-rendered text. Loaded only on /ar/ pages. */
(function(){
'use strict';
function fix(u){ return (typeof u==='string' && /^(data|assets)\//.test(u)) ? '../'+u : u; }
var of=window.fetch; if(of){ window.fetch=function(u,o){ return of.call(this, fix(u), o); }; }
function fixNode(n){ if(!n||n.nodeType!==1) return;
  if((n.tagName==='SCRIPT'||n.tagName==='IMG') && n.getAttribute('src')) { var s=n.getAttribute('src'), f=fix(s); if(f!==s) n.setAttribute('src',f); }
  if(n.tagName==='LINK' && n.getAttribute('href')) { var h=n.getAttribute('href'), g=fix(h); if(g!==h) n.setAttribute('href',g); } }
['appendChild','insertBefore'].forEach(function(m){ var o=Node.prototype[m]; Node.prototype[m]=function(n){ fixNode(n); return o.apply(this,arguments); }; });
var D=window.AR_DICT||{exact:{},tpl:[]}, EX=D.exact||{}, TPL=(D.tpl||[]).map(function(t){ return [new RegExp('^'+t[0]+'$'), t[1]]; }), cache=new Map();
var SENT=/(?<=[.!?])\s+(?=[A-Z0-9\u201c"(])/;
function tr(s, depth){
  depth=depth||0; if(depth>3) return s;
  var k=s.replace(/\s+/g,' ').trim(); if(!k || !/[A-Za-z]{2}/.test(k)) return s;
  if(cache.has(k)) return cache.get(k);
  var r=null;
  if(Object.prototype.hasOwnProperty.call(EX,k)) r=EX[k];
  if(r==null) for(var i=0;i<TPL.length;i++){ var m=k.match(TPL[i][0]); if(m){ r=TPL[i][1].replace(/\{(\d+)\}/g,function(_,j){ var v=m[+j+1]; return v==null?'':tr(v,depth+1); }); break; } }
  if(r==null){ var parts=k.split(SENT); if(parts.length>1){ var changed=false, out=parts.map(function(p){ var t=tr(p,depth+1); if(t!==p) changed=true; return t; }); if(changed) r=out.join(' '); } }
  if(r==null) r=s; else { var lead=s.match(/^\s*/)[0], trail=s.match(/\s*$/)[0]; r=lead+r+trail; }
  cache.set(k,r); return r;
}
window.AR_TR=tr;
var SKIP={SCRIPT:1,STYLE:1,NOSCRIPT:1,CODE:1,TEXTAREA:1};
var ATTRS=['placeholder','title','aria-label','alt'];
function walk(root){
  if(root.nodeType===3){ var p=root.parentNode; if(p && !SKIP[p.nodeName] && !(p.closest && p.closest('[translate=no]'))){ var v=root.nodeValue, t=tr(v); if(t!==v) root.nodeValue=t; } return; }
  if(root.nodeType!==1 || SKIP[root.nodeName]) return;
  if(root.nodeName==='IMG'){ var s=root.getAttribute('src'); if(s&&/^assets\//.test(s)) root.setAttribute('src','../'+s); }
  ATTRS.forEach(function(a){ var v=root.getAttribute&&root.getAttribute(a); if(v){ var t=tr(v); if(t!==v) root.setAttribute(a,t); } });
  if(root.querySelectorAll) root.querySelectorAll('img[src^="assets/"]').forEach(function(im){ im.setAttribute('src','../'+im.getAttribute('src')); });
  var w=document.createTreeWalker(root, NodeFilter.SHOW_TEXT|NodeFilter.SHOW_ELEMENT), n;
  while((n=w.nextNode())){
    if(n.nodeType===1){ if(SKIP[n.nodeName]) continue; ATTRS.forEach(function(a){ var v=n.getAttribute(a); if(v){ var t=tr(v); if(t!==v) n.setAttribute(a,t); } }); }
    else { var p=n.parentNode; if(!p || SKIP[p.nodeName] || (p.closest && p.closest('[translate=no]'))) continue; var v=n.nodeValue, t=tr(v); if(t!==v) n.nodeValue=t; }
  }
}
var busy=false;
function titleFix(){ var t=document.title, x=tr(t); if(x!==t) document.title=x; var md=document.querySelector('meta[name=description]'); if(md){ var c=md.getAttribute('content'), y=c&&tr(c); if(y&&y!==c) md.setAttribute('content',y); } }
var mo=new MutationObserver(function(ms){ if(busy) return; busy=true; try{ ms.forEach(function(m){ if(m.type==='characterData') walk(m.target); else m.addedNodes.forEach(walk); }); titleFix(); } finally { busy=false; } });
function start(){ walk(document.body); titleFix(); mo.observe(document.documentElement,{childList:true,subtree:true,characterData:true}); }
if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',start); else start();
var oa=window.alert; window.alert=function(m){ return oa.call(window, typeof m==='string'?tr(m):m); };
})();
