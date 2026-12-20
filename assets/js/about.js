(async function(){
  const {projects, meta} = await GP.load();
  const by={}; projects.forEach(p=>{(by[p.source_host]=by[p.source_host]||[]).push(p)});
  const hosts=Object.keys(by).sort((a,b)=>by[b].length-by[a].length);
  document.getElementById('src').innerHTML = hosts.map(h=>{const l=by[h]; const root=new URL(l[0].source).origin;
    return `<li><a href="${GP.esc(root)}" target="_blank" rel="noopener nofollow">${GP.esc(h)}</a> <small>· ${l.length} project${l.length>1?'s':''}: ${l.slice(0,4).map(p=>`<a href="${(/^ar\b/i.test(document.documentElement.lang||'')?'/ar/':'/')}project/${p.id}.html">${GP.esc(p.name)}</a>`).join(', ')}${l.length>4?' …':''}</small></li>`}).join('');
  const c=meta.by_country;
  document.getElementById('cov').innerHTML = Object.entries(c).map(([k,v])=>`<li><b>${GP.esc(k)}</b>: ${v} projects</li>`).join('') + `<li><b>Published starting price</b>: ${meta.with_price} of ${meta.count}</li><li><b>Published handover date</b>: ${meta.with_handover} of ${meta.count}</li>`;
})();
