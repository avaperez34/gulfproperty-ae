(async function(){
  const {projects, meta} = await GP.load();
  const $ = s => document.querySelector(s);
  const P = new URLSearchParams(location.search);
  const state = {q:P.get('q')||'', countries:new Set((P.get('country')||'').split(',').filter(Boolean)), city:P.get('city')||'', developer:P.get('developer')||'',
    types:new Set((P.get('type')||'').split(',').filter(Boolean)), band:P.get('price')||'', avail:P.get('status')||'all', priced:P.get('priced')==='1', sort:P.get('sort')||'relevance', shown:24};
  const TYPES = ['Apartments','Villas','Townhouses','Penthouses','Mansions','Branded residences','Plots','Houses','Mixed-use','Hotel'];
  const typeMatch = (p,t) => t==='Villas' ? p.types.some(x=>/Villa|Chalet/.test(x)) : t==='Apartments' ? p.types.some(x=>/Apartment|Duplex/.test(x)) : p.types.includes(t);
  // stats
  $('#stat-projects').textContent = projects.length;
  $('#stat-dev').textContent = new Set(projects.map(p=>p.developer)).size;
  $('#stat-price').textContent = projects.filter(p=>p.price_from).length;
  // country cards
  const cc=$('#country-cards');
  if(cc){ cc.innerHTML = GP.COUNTRIES.map(c=>{const l=projects.filter(p=>p.country===c); const cities=[...new Set(l.map(p=>p.city))];
    return `<button class="country" data-c="${c}"><div class="flagbar" style="background:linear-gradient(90deg,${GP.CC[c][0]},${GP.CC[c][1]})"></div><b>${l.length}</b><span>${c}</span><small>${GP.esc(cities.slice(0,3).join(' · '))}${cities.length>3?' …':''}</small></button>`}).join('');
    cc.addEventListener('click',e=>{const b=e.target.closest('.country'); if(!b) return; state.countries=new Set([b.dataset.c]); state.city=''; sync(); document.getElementById('directory').scrollIntoView({behavior:'smooth'});}); }
  // hero search + chips
  const hs=$('#hero-search');
  if(hs){ $('#hero-q').value=state.q; hs.addEventListener('submit',e=>{e.preventDefault(); state.q=$('#hero-q').value.trim(); $('#f-q').value=state.q; sync(); document.getElementById('directory').scrollIntoView({behavior:'smooth'});}); }
  document.querySelectorAll('[data-chip]').forEach(ch=>ch.addEventListener('click',e=>{e.preventDefault(); const [k,v]=ch.dataset.chip.split(':');
    if(k==='country'){state.countries=new Set([v]); state.city='';} if(k==='status') state.avail=v; if(k==='type') state.types=new Set([v]); if(k==='priced') state.priced=true;
    sync(); document.getElementById('directory').scrollIntoView({behavior:'smooth'});}));
  // filters UI
  const cnt = f => projects.filter(f).length;
  $('#f-country').innerHTML = GP.COUNTRIES.map(c=>`<label><input type="checkbox" value="${c}"> ${c}<small>${cnt(p=>p.country===c)}</small></label>`).join('');
  $('#f-type').innerHTML = TYPES.map(t=>`<label><input type="checkbox" value="${t}"> ${t}<small>${cnt(p=>typeMatch(p,t))}</small></label>`).join('');
  $('#f-price').innerHTML = `<option value="">Any price</option>`+Object.entries(GP.BANDS).filter(([k])=>k!=='np').map(([k,v])=>`<option value="${k}">${v}</option>`).join('');
  function fillCity(){ const pool=projects.filter(p=>!state.countries.size||state.countries.has(p.country)); const cities=[...new Set(pool.map(p=>p.city))].sort();
    if(state.city && !cities.includes(state.city)) state.city='';
    $('#f-city').innerHTML=`<option value="">All cities</option>`+cities.map(c=>`<option ${c===state.city?'selected':''}>${GP.esc(c)}</option>`).join(''); }
  function fillDev(){ const pool=projects.filter(p=>(!state.countries.size||state.countries.has(p.country))&&(!state.city||p.city===state.city)); const devs=[...new Set(pool.map(p=>p.developer))].sort();
    if(state.developer && !devs.includes(state.developer)) state.developer='';
    $('#f-dev').innerHTML=`<option value="">All developers</option>`+devs.map(d=>`<option ${d===state.developer?'selected':''}>${GP.esc(d)}</option>`).join(''); }
  $('#f-q').value=state.q;
  $('#f-q').addEventListener('input',e=>{state.q=e.target.value; sync(false)});
  $('#f-country').addEventListener('change',e=>{ e.target.checked?state.countries.add(e.target.value):state.countries.delete(e.target.value); sync(); });
  $('#f-type').addEventListener('change',e=>{ e.target.checked?state.types.add(e.target.value):state.types.delete(e.target.value); sync(); });
  $('#f-city').addEventListener('change',e=>{state.city=e.target.value; sync()});
  $('#f-dev').addEventListener('change',e=>{state.developer=e.target.value; sync()});
  $('#f-price').addEventListener('change',e=>{state.band=e.target.value; sync()});
  $('#f-priced').addEventListener('change',e=>{state.priced=e.target.checked; sync()});
  $('#f-status').addEventListener('click',e=>{const b=e.target.closest('button'); if(!b) return; state.avail=b.dataset.v; sync()});
  $('#sort').addEventListener('change',e=>{state.sort=e.target.value; sync()});
  $('#reset').addEventListener('click',()=>{Object.assign(state,{q:'',countries:new Set(),city:'',developer:'',types:new Set(),band:'',avail:'all',priced:false,sort:'relevance'}); $('#f-q').value=''; if($('#hero-q')) $('#hero-q').value=''; sync();});
  $('#more').addEventListener('click',()=>{state.shown+=24; render()});
  const norm = s => String(s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
  function hv(p){ const m=String(p.handover).match(/(20\d\d)/); if(!m) return 9999; const q=String(p.handover).match(/Q([1-4])/); const mo=/December/i.test(p.handover)?4:/June|Mid/i.test(p.handover)?2:q?+q[1]:2.5; return +m[1]+mo/10; }
  function filtered(){
    const words = norm(state.q).split(/\s+/).filter(Boolean);
    let l = projects.filter(p=>{
      if(state.countries.size && !state.countries.has(p.country)) return false;
      if(state.city && p.city!==state.city) return false;
      if(state.developer && p.developer!==state.developer) return false;
      if(state.types.size && ![...state.types].some(t=>typeMatch(p,t))) return false;
      if(state.band && p.band!==state.band) return false;
      if(state.priced && !p.price_from) return false;
      if(state.avail==='offplan' && !GP.isOffplan(p)) return false;
      if(state.avail==='ready' && !GP.isReady(p)) return false;
      if(words.length){ const hay=norm([p.name,p.city,p.area,p.developer,p.country,p.types.join(' '),p.status,p.note].join(' ')); if(!words.every(w=>hay.includes(w))) return false; }
      return true; });
    const s=state.sort;
    if(s==='price-asc') l.sort((a,b)=>(a.price_usd??1e12)-(b.price_usd??1e12));
    else if(s==='price-desc') l.sort((a,b)=>(b.price_usd??-1)-(a.price_usd??-1));
    else if(s==='handover') l.sort((a,b)=>hv(a)-hv(b));
    else if(s==='name') l.sort((a,b)=>a.name.localeCompare(b.name));
    else if(words.length) l.sort((a,b)=>(norm(b.name).includes(words[0])?1:0)-(norm(a.name).includes(words[0])?1:0));
    else l.sort((a,b)=>((b.price_from?1:0)+(b.handover?1:0))-((a.price_from?1:0)+(a.handover?1:0)));
    return l;
  }
  function sync(resetShown=true){
    if(resetShown) state.shown=24;
    const q=new URLSearchParams();
    if(state.q) q.set('q',state.q); if(state.countries.size) q.set('country',[...state.countries].join(','));
    if(state.city) q.set('city',state.city); if(state.developer) q.set('developer',state.developer);
    if(state.types.size) q.set('type',[...state.types].join(',')); if(state.band) q.set('price',state.band);
    if(state.avail!=='all') q.set('status',state.avail); if(state.priced) q.set('priced','1'); if(state.sort!=='relevance') q.set('sort',state.sort);
    history.replaceState(null,'',(q.toString()?'?'+q:location.pathname.split('/').pop()||'index.html')+'#directory');
    render();
  }
  function render(){
    fillCity(); fillDev();
    document.querySelectorAll('#f-country input').forEach(i=>i.checked=state.countries.has(i.value));
    document.querySelectorAll('#f-type input').forEach(i=>i.checked=state.types.has(i.value));
    $('#f-price').value=state.band; $('#f-priced').checked=state.priced; $('#sort').value=state.sort;
    document.querySelectorAll('#f-status button').forEach(b=>b.classList.toggle('on',b.dataset.v===state.avail));
    const l=filtered();
    $('#count').innerHTML=`<b>${l.length}</b> ${l.length===1?'project':'projects'}`;
    const af=[]; if(state.q) af.push(['q',`“${state.q}”`]); state.countries.forEach(c=>af.push(['country:'+c,c])); if(state.city) af.push(['city',state.city]); if(state.developer) af.push(['developer',state.developer]);
    state.types.forEach(t=>af.push(['type:'+t,t])); if(state.band) af.push(['band',GP.BANDS[state.band]]); if(state.avail!=='all') af.push(['avail',state.avail==='offplan'?'Off-plan & under construction':'Ready to move']); if(state.priced) af.push(['priced','Price published']);
    $('#active').innerHTML=af.map(([k,v])=>`<button class="af" data-k="${GP.esc(k)}">${GP.esc(v)}</button>`).join('');
    $('#results').innerHTML = l.length ? l.slice(0,state.shown).map(GP.card).join('') : `<div class="empty">No projects match these filters. Try removing one.</div>`;
    $('#more').style.display = l.length>state.shown ? '' : 'none';
    tray();
  }
  $('#active').addEventListener('click',e=>{const b=e.target.closest('.af'); if(!b) return; const k=b.dataset.k;
    if(k==='q'){state.q=''; $('#f-q').value='';} else if(k.startsWith('country:')) state.countries.delete(k.slice(8)); else if(k==='city') state.city=''; else if(k==='developer') state.developer='';
    else if(k.startsWith('type:')) state.types.delete(k.slice(5)); else if(k==='band') state.band=''; else if(k==='avail') state.avail='all'; else if(k==='priced') state.priced=false; sync();});
  $('#results').addEventListener('change',e=>{const c=e.target.closest('[data-cmp]'); if(!c) return; if(!GP.toggleCompare(c.dataset.cmp,c.checked)) c.checked=false; tray();});
  function tray(){ const t=$('#tray'); const ids=GP.compareList(); const items=ids.map(id=>projects.find(p=>p.id===id)).filter(Boolean);
    t.classList.toggle('show',items.length>0);
    t.querySelector('.slots').innerHTML=items.map(p=>`<div class="slot"><span>${GP.esc(p.name)}</span><button data-rm="${p.id}" aria-label="Remove">×</button></div>`).join('');
    t.querySelector('.go').textContent = `Compare ${items.length} →`; }
  $('#tray').addEventListener('click',e=>{const b=e.target.closest('[data-rm]'); if(!b) return; GP.toggleCompare(b.dataset.rm,false); render();});
  render();
})();
