"""Publish verified entity coordinates and links to the Infinitle spatial map."""
import html, json, os, re, urllib.parse
from pathlib import Path

LABELS = {
 "en":"Neighbourhood map","ar":"خريطة الأحياء","fr":"Carte des quartiers",
 "tr":"Semt haritası","ckb":"نەخشەی گەڕەکەکان"
}
COVERAGE = {
 "en":"{x} of {y} entities located from official sources, checked {date}",
 "ar":"تم تحديد موقع {x} من أصل {y} من مصادر رسمية، تاريخ التحقق: {date}",
 "fr":"{x} entités sur {y} localisées à partir de sources officielles, vérifié le {date}",
 "tr":"{y} kayıttan {x} tanesinin konumu resmî kaynaklardan belirlendi, kontrol tarihi: {date}",
 "ckb":"شوێنی {x} لە {y} تۆمار لە سەرچاوە فەرمییەکانەوە دیاریکراوە، بەرواری پشکنین: {date}"
}
SCRIPT=re.compile(r'(<script\b[^>]*type=["\']application/ld\+json["\'][^>]*>)(.*?)(</script>)',re.S|re.I)

def encode(d):
 return json.dumps(d,ensure_ascii=False,separators=(',',':'),allow_nan=False).replace('<',chr(92)+'u003c')

def apply_geo(root, domain):
 root=Path(root)
 gp=root/'assets/data/geo.json'
 geo=json.loads(gp.read_text(encoding='utf-8')) if gp.exists() else None
 entities={}
 if geo and domain!='dubaimesh.com':
  for r in geo['locations']:
   if r.get('url'):
    rel=urllib.parse.urlsplit(r['url']).path.lstrip('/')
    entities.setdefault(rel,[]).append(r)

 for base,dirs,files in os.walk(root):
  dirs[:]=[d for d in dirs if d not in ('.git','.github','notrack','node_modules','assets')]
  for f in files:
   if not f.endswith('.html') or f=='404.html' or f.startswith('google'):continue
   p=Path(base)/f
   rel=p.relative_to(root).as_posix()
   lang='en'
   sub=rel
   if rel.split('/')[0] in ('ar','fr','tr','ckb'):
    lang,sub=rel.split('/',1)
   h=p.read_text(encoding='utf-8')
   original=h
   prefix='' if lang=='en' else '/'+lang
   mapbase='https://infinitle.com'+prefix+'/map.html'
   default=mapbase+('' if domain=='dubaimesh.com' else '?view=uae')

   if sub in entities:
    records=entities[sub]
    if domain=='dubaiboutiques.com':
     h=re.sub(r'<script type="application/ld\+json" id="inf-geo-boutiques">.*?</script>','',h,flags=re.S)
     items=[]
     for r in records:
      items.append({"@context":"https://schema.org","@type":"Store","name":r['name'],
                    "url":r['url'],"geo":{"@type":"GeoCoordinates","latitude":r['lat'],"longitude":r['lon']}})
     block='<script type="application/ld+json" id="inf-geo-boutiques">'+encode(items)+'</script>'
     h=h.replace('</head>',block+'</head>',1)
    else:
     r=records[0]
     found=[False]
     def update(m):
      d=json.loads(m.group(2))
      if isinstance(d,dict):
       typ=d.get('@type')
       u=str(d.get('url') or '')
       path=urllib.parse.urlsplit(u).path.lstrip('/')
       if path.split('/')[0] in ('ar','fr','tr','ckb'):
        path=path.split('/',1)[1]
       if typ not in ('WebSite','WebPage','BreadcrumbList','Dataset','CollectionPage') and path==sub:
        d['geo']={"@type":"GeoCoordinates","latitude":r['lat'],"longitude":r['lon']}
        found[0]=True
        return m.group(1)+encode(d)+m.group(3)
      return m.group(0)
     h=SCRIPT.sub(update,h)
     if not found[0]:
      raise SystemExit('BUILD CHECK FAILED: no entity JSON-LD for '+domain+'/'+rel)

   # Remove previously published invalid coordinates when no verified point exists.
   if domain=='internationalschools.ae' and sub.startswith('school/') and sub not in entities:
    def clean_invalid(m):
     d=json.loads(m.group(2))
     if isinstance(d,dict) and d.get('@type')=='School' and isinstance(d.get('geo'),dict):
      try:
       la=float(d['geo'].get('latitude'));lo=float(d['geo'].get('longitude'))
      except (TypeError,ValueError):la=lo=0
      if not (22<la<27 and 51<lo<57):
       del d['geo']
       return m.group(1)+encode(d)+m.group(3)
     return m.group(0)
    h=SCRIPT.sub(clean_invalid,h)

   target=default
   if sub in entities:
    r=entities[sub][0]
    view='downtown' if domain=='dubaiboutiques.com' else 'uae'
    target=mapbase+'?'+urllib.parse.urlencode({'view':view,'entity':domain+':'+r['id']})
   a='<a href="'+html.escape(target,quote=True)+'" data-spatial-footer="1" translate="no">'+html.escape(LABELS[lang])+'</a>'
   fm=re.search(r'<footer\b.*?</footer>',h,re.S|re.I)
   if fm and 'data-spatial-footer' not in fm.group(0):
    foot=fm.group(0)
    if '<nav class="f-links"' in foot:
     foot=re.sub(r'(<nav class="f-links"[^>]*>)',lambda m:m.group(1)+a,foot,count=1)
    else:
     foot=re.sub(r'</footer>',lambda m:a+'</footer>',foot,count=1,flags=re.I)
    h=h[:fm.start()]+foot+h[fm.end():]

   if domain=='dubaimesh.com':
    hm=re.search(r'<header\b.*?</header>',h,re.S|re.I)
    if hm and 'data-spatial-nav' not in hm.group(0):
     head=hm.group(0)
     nm=re.search(r'<nav\b.*?</nav>',head,re.S|re.I)
     if nm:
      nav=nm.group(0)
      link='<a href="'+html.escape(mapbase,quote=True)+'" data-spatial-nav="1" translate="no">'+html.escape(LABELS[lang])+'</a>'
      if '</ul>' in nav:
       nav=nav.replace('</ul>','<li>'+link+'</li></ul>',1)
      else:
       nav=nav[:-6]+link+'</nav>'
      head=head[:nm.start()]+nav+head[nm.end():]
      h=h[:hm.start()]+head+h[hm.end():]
    if sub=='neighborhood/downtown-dubai.html' and geo:
     h=re.sub(r'<aside id="inf-spatial-summary".*?</aside>','',h,flags=re.S)
     text=COVERAGE[lang].format(x=geo['located'],y=geo['total'],date=geo['checked'])
     block=('<aside id="inf-spatial-summary" translate="no" style="margin:16px 0;padding:14px;border:1px solid rgba(127,127,127,.35);border-radius:8px">'
            '<a href="'+html.escape(mapbase,quote=True)+'"><strong>'+html.escape(LABELS[lang])+'</strong></a><br>'
            '<a href="https://infinitle.com'+prefix+'/editorial-policy.html#location-method">'+html.escape(text)+'</a></aside>')
     if '</h1>' in h:
      h=h.replace('</h1>','</h1>'+block,1)
   if h!=original:p.write_text(h,encoding='utf-8')
