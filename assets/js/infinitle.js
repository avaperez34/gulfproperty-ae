/* Infinitle assistant v1 - runs entirely in the browser on this site's own JSON data.
   No external requests, no API keys, no cookies, no tracking. */
(function(){
'use strict';
if(window.__infinitle) return; window.__infinitle = true;
var esc = function(s){ return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];}); };
var STOP = new RegExp('^(?:'+('a an the and or of to in on at near with for from by me my our we i you your it its is are was were be do does did can could would should will '+
 'show find list give get tell want wanna need looking look search any some all which what where who how many much more most less than also please there here have has had '+
 'that this these those one ones kids kid child children son daughter family best top good great nice cheap cheapest affordable budget under below over above '+
 'around about between max maximum min minimum least up upto per year yearly month annual aed usd sar qar bhd omr kwd dollar dollars dirham dirhams '+
 'million thousand rated rating ratings fee fees tuition price prices priced cost costs curriculum curricula language languages teach teaches teaching taught '+
 'school schools project projects development developments community communities property properties real estate new gulf gcc middle east area areas city cities '+
 'country countries type types status handover delivery delivered lowest highest sorted option options recommend suggestions suggest something anything everything stuff things thing').split(' ').join('|')+')$');

/* ---- shared parsing helpers ---- */
var MULT = {k:1e3,thousand:1e3,m:1e6,mn:1e6,million:1e6,b:1e9,billion:1e9};
var CURW = {aed:'AED',dh:'AED',dhs:'AED',dirham:'AED',dirhams:'AED',usd:'USD','us$':'USD','$':'USD',dollar:'USD',dollars:'USD',sar:'SAR',riyal:'SAR',riyals:'SAR',qar:'QAR',bhd:'BHD',bd:'BHD',omr:'OMR',kwd:'KWD'};
/* finds money amounts, e.g. "under AED 60,000", "$1.5m", "below 40k", "between 20k and 40k". Returns {min,max,cur,rest} */
function parseMoney(q){
  var re=/(?:(aed|usd|sar|qar|bhd|omr|kwd|us\$|\$|dhs?)\s*)?(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)\s*(k|m|mn|million|thousand|billion|b)?\b\s*(aed|usd|dollars?|dirhams?|sar|riyals?|qar|bhd|bd|omr|kwd|dhs?)?/g;
  var m, found=[], rest=q;
  while((m=re.exec(q))){
    var raw=m[2].replace(/,/g,''), val=parseFloat(raw), suf=m[3]&&m[3].toLowerCase(), cur=(m[1]||m[4]||'').toLowerCase();
    if(suf) val*=MULT[suf];
    var isYear = !suf && !cur && /^20[0-4]\d$/.test(raw);
    if(isYear || (!suf && !cur && val<1000) ) continue;
    var before=q.slice(Math.max(0,m.index-24),m.index);
    var dir = /(under|below|less than|up to|upto|max(?:imum)?|at most|within|cheaper than|no more than|<)\s*(?:aed|usd|us\$|\$|sar|qar|\s)*$/.test(before) ? 'max'
            : /(over|above|more than|at least|min(?:imum)?|from|starting|>)\s*(?:aed|usd|us\$|\$|sar|qar|\s)*$/.test(before) ? 'min' : '';
    found.push({val:val,cur:CURW[cur]||'',dir:dir,text:m[0],idx:m.index});
  }
  if(!found.length) return {rest:q};
  var out={cur:'',rest:q};
  found.forEach(function(f){ if(f.cur && !out.cur) out.cur=f.cur; });
  if(found.length>=2 && /between|from .* to|\bto\b|-/.test(q)){
    var a=found[0].val,b=found[1].val; out.min=Math.min(a,b); out.max=Math.max(a,b);
  } else {
    var f=found[0]; if(f.dir==='min') out.min=f.val; else out.max=f.val;
  }
  found.slice(0,2).forEach(function(f){ out.rest=out.rest.replace(f.text,' '); });
  out.rest=out.rest.replace(/\b(under|below|less than|up to|upto|max(?:imum)?|at most|within|cheaper than|no more than|over|above|more than|at least|min(?:imum)?|starting|between)\b/g,' ');
  return out;
}
function take(q, re){ var m=q.match(re); return m ? {hit:m, rest:q.replace(re,' ')} : null; }
function tokens(rest){ return rest.split(/[^a-z0-9\u0600-\u06ff'\-]+/).filter(function(t){ return t && t.length>1 && !STOP.test(t) && !/^(in|and|of|or)$/.test(t); }); }
function stem(t){ return t.replace(/'s$/,'').replace(/ies$/,'y').replace(/s$/,''); }
function wordRe(w){ var b=stem(w).replace(/[.*+?^${}()|[\]\\]/g,'\\$&'); return new RegExp('(?:^|[^a-z0-9])'+b+'(?:s|es|ies|y)?(?![a-z0-9])'); }
function fmtN(n){ return Math.round(n).toLocaleString('en-US'); }

/* ---- UI ---- */
var CSS = [
'.inf-btn{position:fixed;right:18px;bottom:18px;z-index:70;display:flex;align-items:center;gap:8px;height:54px;padding:0 18px 0 8px;border:0;border-radius:999px;background:#fff;color:#1C1633;font:600 14px/1 var(--sans,system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif);cursor:pointer;box-shadow:0 6px 24px rgba(28,22,51,.28),0 0 0 2px rgba(255,255,255,.9);transition:transform .15s,bottom .25s}',
'.inf-btn:hover{transform:translateY(-2px)}.inf-btn:focus-visible,.inf-panel button:focus-visible,.inf-panel input:focus-visible,.inf-panel a:focus-visible{outline:3px solid #E5447F;outline-offset:2px}',
'.inf-btn img{width:46px;height:auto;display:block}',
'.inf-spin{display:inline-grid;place-items:center;perspective:180px;flex:none;line-height:0}',
'.inf-spin img{transform-origin:50% 50%;animation:inf-face-spin 5.5s ease-in-out infinite;backface-visibility:visible;will-change:transform}',
'@keyframes inf-face-spin{0%,72%{transform:rotateY(0deg)}94%{transform:rotateY(360deg)}100%{transform:rotateY(360deg)}}',
'@keyframes inf-face-spin-once{from{transform:rotateY(0deg)}to{transform:rotateY(360deg)}}',
'.inf-btn:hover .inf-spin img,.inf-logo:hover .inf-spin img,.network:hover .inf-spin img,.inf-spin:hover img{animation:inf-face-spin-once 1.2s ease-in-out}',
'.inf-panel{position:fixed;right:18px;bottom:84px;z-index:71;width:392px;max-width:calc(100vw - 20px);height:min(600px,calc(100vh - 110px));display:none;flex-direction:column;background:var(--ivory,#faf8f3);color:var(--ink,#0E1726);border:1px solid rgba(28,22,51,.14);border-radius:18px;box-shadow:0 24px 60px rgba(14,23,38,.35);overflow:hidden;font:400 14px/1.45 var(--sans,system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif)}',
'.inf-panel.open{display:flex}',
'.inf-head{display:flex;align-items:center;gap:10px;padding:10px 12px;background:var(--ink,#0E1726);color:#fff}',
'.inf-head .inf-logo{flex:none;width:52px;height:38px;border-radius:12px;background:#fff;display:grid;place-items:center}.inf-head .inf-logo img{width:42px;display:block}',
'.inf-head b{display:block;font-size:15px;line-height:1.2}.inf-head small{display:block;font-size:11.5px;opacity:.75;line-height:1.25}',
'.inf-head .inf-x{margin-left:auto;background:none;border:0;color:#fff;font-size:26px;line-height:1;cursor:pointer;padding:4px 8px;border-radius:8px}.inf-head .inf-x:hover{background:rgba(255,255,255,.14)}',
'.inf-log{flex:1;overflow:auto;padding:12px;display:flex;flex-direction:column;gap:10px;-webkit-overflow-scrolling:touch}',
'.inf-m{max-width:92%;padding:9px 12px;border-radius:14px;word-wrap:break-word;overflow-wrap:anywhere}',
'.inf-m.bot{align-self:flex-start;background:#fff;border:1px solid var(--line,#e7e2d8);border-top-left-radius:4px}',
'.inf-m.me{align-self:flex-end;background:var(--ink,#0E1726);color:#fff;border-top-right-radius:4px}',
'.inf-m p{margin:0 0 6px}.inf-m p:last-child{margin-bottom:0}',
'.inf-int{display:flex;flex-wrap:wrap;gap:4px;margin:2px 0 8px}.inf-int span{font-size:11.5px;background:#f1ece0;border:1px solid var(--line,#e7e2d8);border-radius:999px;padding:1px 8px;color:#4a4a55}',
'.inf-res{display:block;margin:6px 0 0;padding:8px 10px;border:1px solid var(--line,#e7e2d8);border-radius:10px;background:var(--ivory,#faf8f3);text-decoration:none;color:inherit}',
'.inf-res:hover{border-color:var(--gold,#b08d4c);box-shadow:0 2px 8px rgba(14,23,38,.08)}.inf-res b{display:block;font-size:14px;color:var(--ink,#0E1726)}.inf-res span{display:block;font-size:12.5px;color:#5a6270;margin-top:1px}',
'.inf-all{display:inline-block;margin-top:8px;font-weight:600;color:var(--ink,#0E1726);text-decoration:underline;text-underline-offset:2px}',
'.inf-note{font-size:12.5px;color:#5a6270}',
'.inf-ex{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.inf-ex button{font:inherit;font-size:12.5px;text-align:left;background:#fff;color:var(--ink,#0E1726);border:1px solid var(--gold,#b08d4c);border-radius:999px;padding:5px 11px;cursor:pointer}.inf-ex button:hover{background:var(--ink,#0E1726);color:#fff}',
'.inf-form{display:flex;gap:8px;padding:10px 12px;border-top:1px solid var(--line,#e7e2d8);background:#fff}',
'.inf-form input{flex:1;min-width:0;font:inherit;font-size:16px;border:1px solid var(--line,#d9d3c4);border-radius:999px;padding:9px 14px;color:var(--ink,#0E1726);background:#fff}',
'.inf-form button{flex:none;font:inherit;font-weight:700;border:0;border-radius:999px;padding:0 16px;background:linear-gradient(135deg,#6A3DF0,#E5447F 60%,#FF8A3D);color:#fff;cursor:pointer}',
'.inf-foot{padding:5px 12px 8px;text-align:center;font-size:11.5px;color:#7a808c;background:#fff}',
'@media (max-width:640px){.inf-btn{right:12px;bottom:12px;width:56px;height:56px;padding:0;justify-content:center}.inf-btn img{width:42px}.inf-btn .inf-lbl{display:none}',
'.inf-panel{left:8px;right:8px;width:auto;max-width:none;bottom:8px;height:min(78vh,calc(100vh - 24px));height:min(78dvh,calc(100dvh - 24px))}.inf-btn.inf-hide{display:none}}',
'@media (prefers-reduced-motion:reduce){.inf-btn{transition:none}.inf-spin img,.inf-btn:hover .inf-spin img,.inf-logo:hover .inf-spin img,.network:hover .inf-spin img,.inf-spin:hover img{animation:none!important}}'
].join('\n');

function boot(SITE){
  var st=document.createElement('style'); st.textContent=CSS; document.head.appendChild(st);
  var btn=document.createElement('button'); btn.type='button'; btn.className='inf-btn'; btn.setAttribute('aria-label','Ask Infinitle, the assistant'); btn.setAttribute('aria-expanded','false'); btn.setAttribute('aria-controls','inf-panel');
  btn.innerHTML='<span class="inf-spin"><img src="assets/img/infinitle-logo.svg" alt="" width="46" height="32"></span><span class="inf-lbl">Ask Infinitle</span>';
  var pan=document.createElement('div'); pan.className='inf-panel'; pan.id='inf-panel'; pan.setAttribute('role','dialog'); pan.setAttribute('aria-label','Infinitle assistant');
  pan.innerHTML='<div class="inf-head"><div class="inf-logo"><span class="inf-spin"><img src="assets/img/infinitle-logo.svg" alt="" width="42" height="29"></span></div><div><b>Infinitle</b><small>'+esc(SITE.tagline)+'</small></div><button type="button" class="inf-x" aria-label="Close assistant">&times;</button></div>'+
   '<div class="inf-log" role="log" aria-live="polite"></div>'+
   '<form class="inf-form" autocomplete="off"><input type="text" name="q" placeholder="'+esc(SITE.placeholder)+'" aria-label="Ask Infinitle a question" maxlength="200"><button type="submit">Ask</button></form>'+
   '<div class="inf-foot">Powered by Infinitle</div>';
  document.body.appendChild(pan); document.body.appendChild(btn);
  document.querySelectorAll('.network img, .site-footer img[src*="infinitle-logo"]').forEach(function(img){
    if(img.closest('.inf-spin')) return;
    var w=document.createElement('span'); w.className='inf-spin';
    img.parentNode.insertBefore(w,img); w.appendChild(img);
  });
  var log=pan.querySelector('.inf-log'), form=pan.querySelector('form'), inp=form.q, data=null, loading=null, started=false;
  function add(cls,html){ var d=document.createElement('div'); d.className='inf-m '+cls; d.innerHTML=html; log.appendChild(d); log.scrollTop=log.scrollHeight; return d; }
  function load(){ if(data) return Promise.resolve(data); if(!loading) loading=fetch(SITE.dataUrl).then(function(r){ if(!r.ok) throw new Error('HTTP '+r.status); return r.json(); }).then(function(j){ data=SITE.prepare(j); return data; }); return loading; }
  function start(){
    if(started) return; started=true;
    var ex=SITE.examples.map(function(e){ return '<button type="button">'+esc(e)+'</button>'; }).join('');
    add('bot','<p>'+esc(SITE.intro)+'</p><p class="inf-note">Try one of these:</p><div class="inf-ex">'+ex+'</div>');
    load().catch(function(){});
  }
  function open(){ pan.classList.add('open'); btn.setAttribute('aria-expanded','true'); btn.classList.add('inf-hide'); start(); setTimeout(function(){ inp.focus({preventScroll:true}); },30); }
  function close(){ pan.classList.remove('open'); btn.setAttribute('aria-expanded','false'); btn.classList.remove('inf-hide'); btn.focus({preventScroll:true}); }
  btn.addEventListener('click',open);
  pan.querySelector('.inf-x').addEventListener('click',close);
  document.addEventListener('keydown',function(e){ if(e.key==='Escape' && pan.classList.contains('open')) close(); });
  log.addEventListener('click',function(e){ var b=e.target.closest('.inf-ex button'); if(b) ask(b.textContent); });
  form.addEventListener('submit',function(e){ e.preventDefault(); var q=inp.value.trim(); if(q){ inp.value=''; ask(q); } });
  function ask(q){
    add('me',esc(q));
    var wait=add('bot','<span class="inf-note">Searching the directory…</span>');
    load().then(function(d){
      var r; try{ r=SITE.answer(q,d); }catch(err){ r={html:'<p>Sorry, something went wrong while searching. Please try the filters on the directory page.</p>'}; if(window.console) console.warn('Infinitle',err); }
      wait.innerHTML=r.html; log.scrollTop=log.scrollHeight;
    }).catch(function(){ wait.innerHTML='<p>I could not load the directory data just now. Please try again in a moment.</p>'; });
  }
  /* lift the button above this site's fixed compare bar on small screens */
  var bar=document.querySelector('.compare-bar,.tray');
  if(bar && window.MutationObserver){ var sync=function(){ var up=bar.classList.contains('show') && window.matchMedia('(max-width:640px)').matches; btn.style.bottom= up ? (bar.offsetHeight+28)+'px' : ''; }; new MutationObserver(sync).observe(bar,{attributes:true,attributeFilter:['class']}); window.addEventListener('resize',sync); sync(); }
}
window.__infinitleBoot = boot;
/* ---- GulfProperty.ae adapter ---- */
(function(){
var CTRY=[['UAE',/\buae\b|\bunited arab emirates\b|\bemirates\b/],['Saudi Arabia',/\bsaudi( arabia)?\b|\bksa\b/],['Qatar',/\bqatar\b/],['Bahrain',/\bbahrain\b/],['Kuwait',/\bkuwait\b/],['Oman',/\boman\b|\bomani\b/]];
var CITYALIAS={'ras al khaimah':/\bras al khaimah\b|\brak\b/,'Makkah':/\bmakkah\b|\bmecca\b/,'Madinah':/\bmadinah\b|\bmedina\b/,'Al Khobar':/\bal khobar\b|\bkhobar\b/,'Al Khiran':/\bal khiran\b|\bkhiran\b/,'Muscat':/\bmuscat\b/};
var TYPES=[['villa',/\bvillas?\b/,function(p){return p.types.some(function(x){return /Villa|Chalet/.test(x)})},'Villas'],
 ['apartment',/\b(apartments?|flats?|condos?|condominiums?)\b/,function(p){return p.types.some(function(x){return /Apartment|Duplex/.test(x)})},'Apartments'],
 ['townhouse',/\btown ?houses?\b/,function(p){return p.types.indexOf('Townhouses')>=0},'Townhouses'],
 ['penthouse',/\bpenthouses?\b/,function(p){return p.types.indexOf('Penthouses')>=0},'Penthouses'],
 ['mansion',/\bmansions?\b/,function(p){return p.types.indexOf('Mansions')>=0},'Mansions'],
 ['plot',/\b(plots?|land)\b/,function(p){return p.types.indexOf('Plots')>=0},'Plots'],
 ['branded residence',/\bbranded residences?\b/,function(p){return p.types.indexOf('Branded residences')>=0},'Branded residences'],
 ['house',/\bhouses?\b/,function(p){return p.types.indexOf('Houses')>=0},'Houses'],
 ['hotel',/\bhotels?\b/,function(p){return p.types.some(function(x){return /Hotel/.test(x)})},'Hotel'],
 ['office',/\boffices?\b/,function(p){return p.types.indexOf('Offices')>=0},'Offices'],
 ['mixed-use',/\bmixed[- ]use\b/,function(p){return p.types.indexOf('Mixed-use')>=0},'Mixed-use']];
var BANDS=[[5e5,'b1'],[1e6,'b2'],[2.5e6,'b3']];
var DEVSTOP=/^(properties|property|development|developments|developer|company|group|holding|holdings|real|estate|urban|public|authority|housing|welfare|global|united|hills|bay|central|island|city|the|and|with|omran|abu|dhabi|dubai|muscat|bahrain|doha|qatar|saudi|oman|kuwait|riyadh|jeddah)$/;
var RANK={}; 
function money(p){ return p.currency+' '+fmtN(p.price_from); }
function years(p){ var m=(p.handover||'').match(/20\d\d/g); return m? m.map(Number):[]; }
function prepare(j){
  var P=j.projects; j._cities={}; j._devTerms={}; j._devs={};
  P.forEach(function(p){ j._cities[p.city.toLowerCase()]=p.city; var d=p.developer; j._devs[d]=1;
    var base=d.replace(/\(.*?\)/g,' ').toLowerCase(); var paren=(d.match(/\((.*?)\)/)||[])[1]; 
    (base.match(/[a-z0-9]{3,}/g)||[]).forEach(function(w){ if(!DEVSTOP.test(w)){ (j._devTerms[w]=j._devTerms[w]||{})[d]=1; } });
    if(paren){ (paren.toLowerCase().match(/[a-z0-9]{3,}/g)||[]).forEach(function(w){ if(!DEVSTOP.test(w)&&w!=='with'&&w!=='nhc'&&w!=='hive'){ (j._devTerms[w]=j._devTerms[w]||{})[d]=1; } }); }
  });
  return j;
}
function answer(raw,D){
  var q=' '+raw.toLowerCase().replace(/[“”"]/g,' ').replace(/\s+/g,' ')+' ', rest=q, chips=[], t;
  var f={ctry:[],cities:[],devs:[],types:[],status:'',minUsd:null,maxUsd:null,hy:null,hdir:'',sort:''};
  if(/^\s*(hi|hello|hey|salam|marhaba|thanks|thank you)\W*\s*$/.test(q)) return {html:'<p>Hello! Ask me about new developments across the Gulf, for example by country, city, developer, property type, status, price or handover year.</p>'+exHtml()};
  // handover year
  var hm=rest.match(/\b(?:handover|handed over|deliver\w*|completion|complete[sd]?|ready|finish\w*)\s*(?:in|by|before|after|from|on)?\s*(?:q[1-4]\s*)?(20[2-4]\d)\b/)||rest.match(/\b(by|before|after|in|from)\s+(?:q[1-4]\s*)?(20[2-4]\d)\b/);
  if(hm){ var yr=+(hm[2]&&/^20/.test(hm[2])?hm[2]:hm[1]); var phrase=hm[0]; f.hy=yr; f.hdir=/\b(by|before)\b/.test(phrase)?'le':/\b(after|from)\b/.test(phrase)?'ge':'eq'; rest=rest.replace(hm[0],' ');
    chips.push('Handover '+(f.hdir==='le'?'by ':f.hdir==='ge'?'from ':'in ')+yr); }
  // money
  var mny=parseMoney(rest); rest=mny.rest;
  if(mny.max!=null||mny.min!=null){ var cur=mny.cur||'USD'; var rate=cur==='USD'?1:D.meta.usd_rates[cur];
    if(!rate) return {html:'<p>I don&rsquo;t have an exchange rate for '+esc(cur)+'. Try giving the price in USD, AED, SAR, QAR, BHD, OMR or KWD.</p>'};
    if(mny.max!=null) f.maxUsd=mny.max/rate; if(mny.min!=null) f.minUsd=mny.min/rate;
    var sym=cur==='USD'?'US$':cur+' ';
    if(mny.max!=null) chips.push('Price up to '+sym+fmtN(mny.max)+(mny.cur?'':' (assumed US$)')); if(mny.min!=null) chips.push('Price from '+sym+fmtN(mny.min)+(mny.cur?'':' (assumed US$)')); }
  // status
  if(t=take(rest,/\boff[- ]?plan\b/)){ f.status='offplan'; rest=t.rest; chips.push('Off-plan'); }
  else if(t=take(rest,/\bunder construction\b|\bbeing built\b/)){ f.status='uc'; rest=t.rest; chips.push('Under construction'); }
  else if(t=take(rest,/\bready\b|\bmove[- ]in\b|\bcompleted\b|\bfinished\b/)){ f.status='ready'; rest=t.rest; chips.push('Ready'); }
  else if(t=take(rest,/\bplanned\b/)){ f.status='planned'; rest=t.rest; chips.push('Planned'); }
  // types
  TYPES.forEach(function(T){ if(T[1].test(rest)){ f.types.push(T); rest=rest.replace(T[1],' '); } });
  if(f.types.length) chips.push(f.types.map(function(T){return T[3];}).join(' or '));
  // countries & cities
  CTRY.forEach(function(c){ if(c[1].test(rest)){ f.ctry.push(c[0]); rest=rest.replace(c[1],' '); } });
  var cityKeys=Object.keys(D._cities).sort(function(a,b){return b.length-a.length;});
  cityKeys.forEach(function(k){ var re=new RegExp('\\b'+k.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'\\b'); var alias=CITYALIAS[D._cities[k]]; if(re.test(rest)||(alias&&alias.test(rest))){ f.cities.push(D._cities[k]); rest=rest.replace(re,' '); if(alias) rest=rest.replace(alias,' '); } });
  if(f.ctry.length) chips.push(f.ctry.join(' / ')); if(f.cities.length) chips.push(f.cities.join(' / '));
  // developers: whole name first, then distinctive words
  Object.keys(D._devs).forEach(function(d){ var base=d.replace(/\(.*?\)/g,' ').replace(/\s+/g,' ').trim().toLowerCase(); if(base.length>3 && rest.indexOf(base)>=0 && f.devs.indexOf(d)<0){ f.devs.push(d); rest=rest.replace(base,' '); } });
  tokens(rest).forEach(function(w){ var m=D._devTerms[w]||D._devTerms[stem(w)]; if(m && w.length>=3){ Object.keys(m).forEach(function(d){ if(f.devs.indexOf(d)<0) f.devs.push(d); }); rest=rest.replace(new RegExp('\\b'+w+'\\b'),' '); } });
  if(f.devs.length) chips.push('Developer: '+(f.devs.length>3? f.devs.slice(0,3).join(', ')+'…' : f.devs.join(', ')));
  if(/\b(cheapest|cheap|affordable|lowest price|lowest priced|most affordable)\b/.test(rest)){ f.sort='asc'; chips.push('Lowest price first'); }
  else if(/\b(most expensive|highest price|priciest)\b/.test(rest)){ f.sort='desc'; chips.push('Highest price first'); }
  var toks=tokens(rest);
  var structured=f.ctry.length||f.cities.length||f.devs.length||f.types.length||f.status||f.maxUsd!=null||f.minUsd!=null||f.hy||f.sort;
  if(!structured && !toks.length) return {html:'<p>I can search these developments by country, city, developer, property type, status, price and handover year. For example: &ldquo;Off-plan villas in Dubai under $2M&rdquo;.</p>'+exHtml()};
  var pool=D.projects.filter(function(p){
    if(f.ctry.length && f.ctry.indexOf(p.country)<0) return false;
    if(f.cities.length && f.cities.indexOf(p.city)<0) return false;
    if(f.devs.length && f.devs.indexOf(p.developer)<0) return false;
    if(f.types.length && !f.types.some(function(T){return T[2](p);})) return false;
    if(f.status==='offplan' && !['Off-plan','Under construction','Ready & off-plan','Planned'].includes(p.status)) return false;
    if(f.status==='ready' && !['Ready','Ready & off-plan'].includes(p.status)) return false;
    if(f.status==='uc' && p.status!=='Under construction') return false;
    if(f.status==='planned' && p.status!=='Planned') return false;
    return true;
  });
  var noPrice=0,noDate=0;
  if(f.maxUsd!=null||f.minUsd!=null||f.sort){ pool=pool.filter(function(p){ if(p.price_usd==null){ noPrice++; return false; } if(f.maxUsd!=null&&p.price_usd>f.maxUsd) return false; if(f.minUsd!=null&&p.price_usd<f.minUsd) return false; return true; }); }
  if(f.hy){ pool=pool.filter(function(p){ var y=years(p); if(!y.length){ noDate++; return false; } return f.hdir==='le'? Math.min.apply(null,y)<=f.hy : f.hdir==='ge'? Math.max.apply(null,y)>=f.hy : y.indexOf(f.hy)>=0; }); }
  var used=[],ignored=[];
  function hay(p){ return p._h||(p._h=(p.name+' '+(p.area||'')+' '+p.city+' '+p.developer+' '+(p.note||'')).toLowerCase()); }
  toks.forEach(function(w){ var re=wordRe(w); var next=pool.filter(function(p){ return re.test(hay(p)); }); if(next.length){ pool=next; used.push(w); } else ignored.push(w); });
  if(toks.length && !used.length && !structured) return {html:'<p>I couldn&rsquo;t find a development matching &ldquo;'+esc(raw)+'&rdquo; in our directory. Try a country, city, developer or property type, or use the filters on the directory page.</p><a class="inf-all" href="index.html#directory">Open the directory filters &rarr;</a>'};
  if(used.length) chips.push('Mentions: '+used.join(', '));
  if(!pool.length){
    var m='<p>I couldn&rsquo;t find any development in our directory that matches all of that.';
    if(noPrice) m+=' '+noPrice+' otherwise matching project'+(noPrice>1?'s':'')+' don&rsquo;t publish a price.'; if(noDate) m+=' '+noDate+' otherwise matching project'+(noDate>1?'s':'')+' don&rsquo;t publish a handover date.';
    m+=' Try fewer conditions, or use the filters on the directory page.</p>';
    if(ignored.length) m+='<p class="inf-note">I didn&rsquo;t recognise: '+esc(ignored.join(', '))+'.</p>';
    return {html:intHtml(chips)+m+'<a class="inf-all" href="index.html#directory">Open the directory filters &rarr;</a>'};
  }
  function comp(p){ return (p.price_from?1:0)+(p.handover?1:0); }
  pool=pool.slice().sort(function(a,b){
    if(f.sort==='asc') return a.price_usd-b.price_usd; if(f.sort==='desc') return b.price_usd-a.price_usd;
    if(f.hy && f.hdir==='le') return Math.min.apply(null,years(a))-Math.min.apply(null,years(b))||(a.name<b.name?-1:1);
    return comp(b)-comp(a)||(a.name<b.name?-1:1);
  });
  var n=pool.length, top=pool.slice(0,5);
  var html=intHtml(chips)+'<p>I found <b>'+n+'</b> development'+(n>1?'s':'')+' in the directory'+(n>5?'. Here are the top 5:':':')+'</p>';
  top.forEach(function(p){
    var loc=[]; [p.area,p.city,p.country].forEach(function(x){ if(x && loc.join(', ').toLowerCase().indexOf(x.toLowerCase())<0) loc.push(x); }); var bits=[loc.join(', '), p.developer, p.types.join(', '), p.status||'Status not published', p.price_from? 'From '+money(p):'Price not published'];
    if(p.handover) bits.push('Handover '+p.handover);
    html+='<a class="inf-res" href="'+(/^ar\b/i.test(document.documentElement.lang||'')?'/ar/':'/')+'project/'+encodeURIComponent(p.id)+'.html"><b>'+esc(p.name)+'</b><span>'+esc(bits.join(' · '))+'</span></a>';
  });
  var link=seeAll(f,used,D); if(link) html+='<a class="inf-all" href="'+esc(link)+'">Open these filters in the directory &rarr;</a>';
  var notes=[];
  if(noPrice) notes.push(noPrice+' more project'+(noPrice>1?'s':'')+' match the other conditions but don&rsquo;t publish a price.');
  if(noDate) notes.push(noDate+' more match the other conditions but don&rsquo;t publish a handover date.');
  if(ignored.length) notes.push('I didn&rsquo;t use: '+esc(ignored.join(', '))+'.');
  if(f.maxUsd!=null||f.minUsd!=null) notes.push('Prices are the developer&rsquo;s published starting prices; other currencies are compared using the rates on the About page.');
  if(notes.length) html+='<p class="inf-note" style="margin-top:8px">'+notes.join(' ')+'</p>';
  return {html:html};
}
function seeAll(f,used,D){
  if(f.ctry.length>1||f.cities.length>1||f.devs.length>1||f.types.length>1||f.hy||f.minUsd!=null||used.length||f.sort||f.status==='uc'||f.status==='planned') return '';
  if(f.maxUsd!=null) return '';
  var p=new URLSearchParams(); var ctry=f.ctry[0]; if(f.cities.length){ var city=f.cities[0]; var any=D.projects.filter(function(x){return x.city===city;})[0]; ctry=ctry||any.country; p.set('city',city); }
  if(ctry) p.set('country',ctry); if(f.devs.length) p.set('developer',f.devs[0]);
  if(f.types.length){ var tn=f.types[0][3]; if(['Apartments','Villas','Townhouses','Penthouses','Mansions','Branded residences','Plots','Houses','Mixed-use','Hotel'].indexOf(tn)<0) return ''; p.set('type',tn); }
  if(f.status) p.set('status',f.status); var s=p.toString(); return s?('index.html?'+s+'#directory'):'';
}
function intHtml(c){ return c.length? '<div class="inf-int">'+c.map(function(x){return '<span>'+esc(x)+'</span>';}).join('')+'</div>' : ''; }
function exHtml(){ return '<div class="inf-ex">'+SITE.examples.map(function(e){return '<button type="button">'+esc(e)+'</button>';}).join('')+'</div>'; }
var SITE={
  tagline:'Middle East answer engine · property',
  placeholder:'Ask about Gulf developments…',
  intro:'Hi, I\u2019m Infinitle, the Middle East\u2019s answer engine and part of the Infinitle network. Ask me about new developments across the Gulf and I\u2019ll find matches from our sourced directory.',
  examples:['Off-plan villas in Dubai under $2M','Apartments by Emaar','Ready apartments in Doha','Handover by 2028 in Dubai'],
  dataUrl:'data/projects.json', prepare:prepare, answer:answer
};
function go(){ window.__infinitleBoot(SITE); }
if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',go); else go();
})();

})();
