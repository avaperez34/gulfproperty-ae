/* GulfProperty.ae shared helpers */
const GP = (() => {
  let cache = null;
  const COUNTRIES = ['UAE','Saudi Arabia','Qatar','Bahrain','Kuwait','Oman'];
  const CC = {'UAE':['#00732F','#C9A66B'],'Saudi Arabia':['#006C35','#9BC4A8'],'Qatar':['#8A1538','#D9A6B6'],'Bahrain':['#CE1126','#F1B2B9'],'Kuwait':['#007A3D','#D9C38E'],'Oman':['#C8102E','#7FB0A1']};
  const BANDS = {b1:'Under US$500k',b2:'US$500k – 1M',b3:'US$1M – 2.5M',b4:'Over US$2.5M',np:'Price not published'};
  async function load(){
    if(cache) return cache;
    const r = await fetch('/data/projects.json',{cache:'no-cache'});
    cache = await r.json();
    cache.projects.forEach(p=>{ if(p.band==='b5') p.band='b4'; });
    return cache;
  }
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&','<':'<','>':'>','"':'"',"'":'&#39;'}[c]));
  const money = p => p.price_from ? `${p.currency} ${Math.round(p.price_from).toLocaleString('en-US')}` : '';
  const priceHTML = p => p.price_from ? `From ${esc(money(p))}` : '<span class="np">Not published</span>';
  const usd = p => p.price_usd ? `≈ US$${Math.round(p.price_usd).toLocaleString('en-US')}` : '';
  const handoverHTML = p => p.handover ? esc(p.handover) : '<span class="np">Not published</span>';
  function statusClass(s){ return !s?'s-np': s==='Off-plan'?'s-offplan': s==='Under construction'?'s-uc': s==='Ready'?'s-ready': s==='Planned'?'s-planned':'s-mixed'; }
  const statusBadge = p => `<span class="status ${statusClass(p.status)}">${esc(p.status||'Status not published')}</span>`;
  // availability group used by the off-plan / ready switch
  const isOffplan = p => ['Off-plan','Under construction','Ready & off-plan','Planned'].includes(p.status);
  const isReady = p => ['Ready','Ready & off-plan'].includes(p.status);
  function hash(s){let h=2166136261;for(const c of s){h^=c.charCodeAt(0);h=Math.imul(h,16777619)}return h>>>0}
  // deterministic architectural artwork per project (no third-party imagery)
  function art(p){
    const h=hash(p.id), [c1,c2]=CC[p.country]||['#0B1F2A','#C9A66B'];
    const n=5+(h%5), w=400, ht=120; let bars='';
    let x=8; for(let i=0;i<n;i++){ const bw=22+((h>>>(i*3))%34); const bh=34+((h>>>(i*2+5))%70); const arch=((h>>>i)&3)===0;
      bars+= arch? `<path d="M${x} ${ht}V${ht-bh+bw/2}a${bw/2} ${bw/2} 0 0 1 ${bw} 0V${ht}" fill="rgba(255,255,255,.07)" stroke="rgba(233,215,174,.55)" stroke-width="1.2"/>`
                 : `<rect x="${x}" y="${ht-bh}" width="${bw}" height="${bh}" fill="rgba(255,255,255,.06)" stroke="rgba(233,215,174,.5)" stroke-width="1.2"/>`;
      x+=bw+6+((h>>>(i+7))%14); if(x>w-20) break; }
    const sun=60+(h%280);
    return `<svg viewBox="0 0 ${w} ${ht}" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><linearGradient id="g${p.id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B1F2A"/><stop offset="1" stop-color="${c1}" stop-opacity=".85"/></linearGradient></defs><rect width="${w}" height="${ht}" fill="url(#g${p.id})"/><circle cx="${sun}" cy="${34+(h%20)}" r="${14+(h%10)}" fill="${c2}" opacity=".35"/><g transform="translate(${(h%60)},0)">${bars}</g><path d="M0 ${ht-1}H${w}" stroke="rgba(233,215,174,.6)"/></svg>`;
  }
  function card(p){
    const inCmp = compareList().includes(p.id);
    return `<article class="card">
      <a class="art" href="${(/^ar\b/i.test(document.documentElement.lang||'')?'/ar/':'/')}project/${p.id}.html" aria-label="${esc(p.name)}">${art(p)}<span class="tag">${statusBadge(p)}</span><span class="ctry">${esc(p.country)}</span></a>
      <div class="body"><h3><a href="${(/^ar\b/i.test(document.documentElement.lang||'')?'/ar/':'/')}project/${p.id}.html">${esc(p.name)}</a></h3>
      <div class="loc">${esc([p.area,p.city].filter((v,i,a)=>v&&a.indexOf(v)===i).join(', '))}</div>
      <div class="dev">${esc(p.developer)}</div>
      <div class="entity-link">${/wikipedia\.org|gulfconstructiononline\.com/.test(p.source)?'<span class="np">No verified website</span> · ':''}<a href="${esc(p.source)}" target="_blank" rel="noopener">${/wikipedia\.org|gulfconstructiononline\.com/.test(p.source)?'Source ↗':'Official developer page ↗'}</a></div>
      <div class="types">${p.types.slice(0,4).map(t=>`<span class="pill">${esc(t)}</span>`).join('')}</div>
      <div class="meta"><div><small>Starting price</small><b>${priceHTML(p)}</b></div><div><small>Handover</small><b>${handoverHTML(p)}</b></div></div></div>
      <div class="foot"><label class="cmp-toggle"><input type="checkbox" data-cmp="${p.id}" ${inCmp?'checked':''}> Compare</label><a class="more" href="${(/^ar\b/i.test(document.documentElement.lang||'')?'/ar/':'/')}project/${p.id}.html">Details →</a></div>
    </article>`;
  }
  function compareList(){ try{return JSON.parse(localStorage.getItem('gp-compare')||'[]')}catch(e){return []} }
  function setCompare(l){ localStorage.setItem('gp-compare', JSON.stringify(l.slice(0,4))); updateNavCount(); }
  function toggleCompare(id, on){
    let l=compareList();
    if(on){ if(!l.includes(id)){ if(l.length>=4){ alert('You can compare up to 4 projects. Remove one first.'); return false;} l.push(id);} }
    else l=l.filter(x=>x!==id);
    setCompare(l); return true;
  }
  function updateNavCount(){ const n=compareList().length; document.querySelectorAll('[data-cmp-count]').forEach(e=>{e.textContent=n; e.style.display=n?'':'none'}); }
  function menu(){ const b=document.querySelector('.menu-btn'), n=document.querySelector('.nav'); if(b&&n) b.addEventListener('click',()=>n.classList.toggle('open')); updateNavCount(); }
  document.addEventListener('DOMContentLoaded', menu);
  return {load, esc, money, priceHTML, usd, handoverHTML, statusBadge, statusClass, isOffplan, isReady, art, card, compareList, setCompare, toggleCompare, updateNavCount, COUNTRIES, CC, BANDS};
})();

/* Infinitle assistant (loads the in-browser chat widget) */
(function(){var s=document.createElement('script');s.src='/assets/js/infinitle.js';s.defer=true;document.head.appendChild(s);})();
/* inf-legal-nav */
(function(){
  function mount(){
    if (document.querySelector('.inf-legal')) return;
    var net = document.querySelector('nav.inf-net');
    if (!net) return;
    var ar = /^ar\b/i.test(document.documentElement.lang || '');
    var nav = document.createElement('nav');
    nav.className = 'inf-legal';
    nav.setAttribute('aria-label', ar ? 'قانوني' : 'Legal');
    nav.innerHTML = ar
      ? '<a href="privacy.html">الخصوصية</a><span aria-hidden="true"> · </span><a href="contact.html">اتصل بنا</a>'
      : '<a href="privacy.html">Privacy</a><span aria-hidden="true"> · </span><a href="contact.html">Contact</a>';
    net.insertAdjacentElement('afterend', nav);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mount);
  else mount();
})();
