(async function(){
  const {projects, meta} = await GP.load();
  const id = (window.__DETAIL_ID__||new URLSearchParams(location.search).get('id')||(location.pathname.match(/\/project\/([^\/]+)\.html$/)||[])[1]);
  const p = projects.find(x=>x.id===id);
  const root = document.getElementById('project');
  if(!p){ root.innerHTML=`<section><div class="container"><h1>Project not found</h1><p>This project is not in the directory. <a href="${(/^ar\b/i.test(document.documentElement.lang||'')?'/ar/':'/')}index.html#directory">Browse all projects</a>.</p></div></section>`; return; }
  const e=GP.esc; const loc=[p.area,p.city].filter((v,i,a)=>v&&a.indexOf(v)===i).join(', ');
  document.title = `${p.name} – ${p.city}, ${p.country} | GulfProperty.ae`;
  const md=document.querySelector('meta[name=description]'); if(md) md.content=`${p.name} by ${p.developer} in ${loc}, ${p.country}: status, property types, starting price and handover as published by the source.`;
  const similar = projects.filter(x=>x.id!==p.id && (x.city===p.city || x.developer===p.developer)).slice(0,3);
  const inCmp = () => GP.compareList().includes(p.id);
  root.innerHTML = `
  <section class="d-hero"><div class="container">
    <div class="crumbs"><a href="${(/^ar\b/i.test(document.documentElement.lang||'')?'/ar/':'/')}index.html">Home</a> / <a href="${(/^ar\b/i.test(document.documentElement.lang||'')?'/ar/':'/')}index.html?country=${encodeURIComponent(p.country)}#directory">${e(p.country)}</a> / <a href="${(/^ar\b/i.test(document.documentElement.lang||'')?'/ar/':'/')}index.html?country=${encodeURIComponent(p.country)}&city=${encodeURIComponent(p.city)}#directory">${e(p.city)}</a></div>
    <div class="eyebrow">${e(p.types.join(' · '))}</div>
    <h1>${e(p.name)}</h1>
    <div class="sub">${e(loc)}, ${e(p.country)} · by <a style="color:#E9D7AE" href="${(/^ar\b/i.test(document.documentElement.lang||'')?'/ar/':'/')}index.html?developer=${encodeURIComponent(p.developer)}#directory">${e(p.developer)}</a></div>
    <div class="badges">${GP.statusBadge(p)}</div>
  </div></section>
  <section style="padding-top:40px"><div class="container d-grid">
    <div>
      <div class="panel">
        <h2 style="font-size:30px">Project details</h2>
        ${p.note?`<p style="color:#3B4A52;margin-top:0">${e(p.note)}</p>`:''}
        <table class="facts">
          <tr><th>Country</th><td>${e(p.country)}</td></tr>
          <tr><th>City / area</th><td>${e(loc)}</td></tr>
          <tr><th>Developer</th><td>${e(p.developer)}</td></tr>
          <tr><th>Property types</th><td>${p.types.map(t=>`<span class="pill">${e(t)}</span>`).join(' ')}</td></tr>
          <tr><th>Status</th><td>${p.status?e(p.status):'<span class="np">Not published</span>'}</td></tr>
          <tr><th>Starting price</th><td>${p.price_from?`<b>${e(GP.money(p))}</b> <span class="price-usd">${GP.usd(p)}</span>`:'<span class="np">Not published</span>'}</td></tr>
          <tr><th>Handover / completion</th><td>${GP.handoverHTML(p)}</td></tr>
          <tr><th>${/wikipedia\.org|gulfconstructiononline\.com/.test(p.source)?'No verified website':'Official developer page'}</th><td><a href="${e(p.source)}" target="_blank" rel="noopener nofollow">${/wikipedia\.org|gulfconstructiononline\.com/.test(p.source)?'Source: ':''}${e(p.source_host)} ↗</a> <span style="color:var(--muted)">· checked 2026-12-28</span></td></tr>
        </table>
      </div>
      ${similar.length?`<h3 style="margin:40px 0 16px">More in ${e(p.city)} and from ${e(p.developer)}</h3><div class="similar">${similar.map(GP.card).join('')}</div>`:''}
    </div>
    <aside class="side">
      <div class="panel">
        <div class="eyebrow" style="color:var(--muted)">Starting price</div>
        <div class="price-big">${p.price_from?e(GP.money(p)):'<span class="np" style="font-size:26px">Not published</span>'}</div>
        <div class="price-usd">${p.price_from?GP.usd(p)+' at the USD peg':'The source does not publish a starting price.'}</div>
        <hr style="border:0;border-top:1px solid var(--line);margin:18px 0">
        <div class="eyebrow" style="color:var(--muted)">Handover</div>
        <div style="font-size:18px;font-weight:700;color:var(--ink)">${GP.handoverHTML(p)}</div>
        <hr style="border:0;border-top:1px solid var(--line);margin:18px 0">
        <button class="btn gold" id="cmp-btn"></button>
        <a class="btn" href="${e(p.source)}" target="_blank" rel="noopener nofollow">${/wikipedia\.org|gulfconstructiononline\.com/.test(p.source)?'View source ↗':'Official developer page ↗'}</a>
      </div>
      <div class="panel note">Details are recorded only as published by the source linked above, links checked 2026-12-28. Prices and dates change; always confirm with the developer or a RERA/REGA-licensed broker before buying.</div>
    </aside>
  </div></section>`;
  const pageUrl='https://gulfproperty.ae'+(/^ar\b/i.test(document.documentElement.lang||'')?'/ar/':'/')+'project/'+encodeURIComponent(p.id)+'.html';
  const CC={UAE:'AE','Saudi Arabia':'SA',Qatar:'QA',Bahrain:'BH',Kuwait:'KW',Oman:'OM'};
  const types=(p.types||[]).map(x=>String(x).toLowerCase());
  const apt=['apartments','penthouses','duplexes'];
  const house=['villas','houses','townhouses','mansions','chalets','plots','branded residences'];
  const hasApt=types.some(x=>apt.includes(x)), hasHouse=types.some(x=>house.includes(x));
  const typ=(hasApt&&!hasHouse)?'ApartmentComplex':(hasHouse&&!hasApt)?'Residence':'Place';
  const addr={'@type':'PostalAddress',addressCountry:CC[p.country]||p.country};
  if(p.city) addr.addressLocality=p.city;
  if(p.area) addr.addressRegion=p.area;
  const ld={'@context':'https://schema.org','@type':typ,name:p.name,url:pageUrl,address:addr};
  if(p.source && !/wikipedia\.org|gulfconstructiononline\.com/.test(p.source)) ld.sameAs=p.source;
  const crumbs={'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[
    {'@type':'ListItem','position':1,name:'Home',item:'https://gulfproperty.ae/'},
    {'@type':'ListItem','position':2,name:p.country,item:'https://gulfproperty.ae/index.html?country='+encodeURIComponent(p.country)+'#directory'},
    {'@type':'ListItem','position':3,name:p.city,item:'https://gulfproperty.ae/index.html?country='+encodeURIComponent(p.country)+'&city='+encodeURIComponent(p.city)+'#directory'},
    {'@type':'ListItem','position':4,name:p.name,item:pageUrl}
  ]};
  function addLd(obj){ if(document.querySelector('script[data-static-ld]')) return; const sc=document.createElement('script'); sc.type='application/ld+json'; sc.textContent=JSON.stringify(obj); document.head.appendChild(sc); }
  addLd(ld); addLd(crumbs);
  const btn=document.getElementById('cmp-btn');
  const label=()=>btn.textContent = inCmp() ? '✓ Added to compare – view' : '+ Add to compare';
  btn.addEventListener('click',()=>{ if(inCmp()){ location.href=(/^ar\b/i.test(document.documentElement.lang||'')?'/ar/':'/')+'compare.html'; return; } if(GP.toggleCompare(p.id,true)) label(); });
  label();
  root.addEventListener('change',ev=>{const c=ev.target.closest('[data-cmp]'); if(!c) return; if(!GP.toggleCompare(c.dataset.cmp,c.checked)) c.checked=false; label();});
})();
