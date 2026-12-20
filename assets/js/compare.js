(async function(){
  const {projects} = await GP.load();
  const root=document.getElementById('cmp'); const e=GP.esc;
  function render(){
    const items=GP.compareList().map(id=>projects.find(p=>p.id===id)).filter(Boolean);
    if(!items.length){ root.innerHTML=`<div class="empty"><h3>No projects selected</h3><p>Tick “Compare” on up to four projects in the <a href="index.html#directory">directory</a>, then come back here.</p></div>`; return; }
    const rows=[['Country',p=>e(p.country)],['City / area',p=>e([p.area,p.city].filter((v,i,a)=>v&&a.indexOf(v)===i).join(', '))],['Developer',p=>e(p.developer)],
      ['Property types',p=>p.types.map(t=>`<span class="pill">${e(t)}</span>`).join(' ')],['Status',p=>GP.statusBadge(p)],
      ['Starting price',p=>p.price_from?`<b>${e(GP.money(p))}</b><br><span class="price-usd">${GP.usd(p)}</span>`:'<span class="np">Not published</span>'],
      ['Handover',p=>GP.handoverHTML(p)],['Summary',p=>e(p.note)],['Source',p=>`<a href="${e(p.source)}" target="_blank" rel="noopener nofollow">${e(p.source_host)} ↗</a>`]];
    root.innerHTML=`<div class="cmp-wrap"><table class="cmp"><thead><tr><th></th>${items.map(p=>`<th><a href="${(/^ar\b/i.test(document.documentElement.lang||'')?'/ar/':'/')}project/${p.id}.html" style="display:block;border-radius:10px;overflow:hidden;height:70px;position:relative">${GP.art(p)}</a><h3><a href="${(/^ar\b/i.test(document.documentElement.lang||'')?'/ar/':'/')}project/${p.id}.html" style="color:var(--ink)">${e(p.name)}</a></h3><button class="rm" data-rm="${p.id}">Remove</button></th>`).join('')}</tr></thead>
      <tbody>${rows.map(([k,f])=>`<tr><th>${k}</th>${items.map(p=>`<td>${f(p)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>
      <p class="note" style="margin-top:14px">${items.length}/4 selected · <a href="index.html#directory">Add more projects</a> · US$ figures use the GCC currency pegs and are indicative only.</p>`;
  }
  root.addEventListener('click',ev=>{const b=ev.target.closest('[data-rm]'); if(!b) return; GP.toggleCompare(b.dataset.rm,false); render();});
  render();
})();
