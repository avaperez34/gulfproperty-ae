#!/usr/bin/env python3
"""Universal Infinitle network redesign transformer (GitHub Actions Pages build step).
Applies the approved white square-tile design + shared Ghost logo to any of the
19 Infinitle network sites while preserving all URLs, SEO, GA4, Web3Forms, AR RTL,
interactive directory scripts, and real content.
"""
import hashlib, html, json, os, re, glob
from html.parser import HTMLParser

E = html.escape
ROOT = os.getcwd()
CSS_PATH = os.path.join(ROOT, ".github", "scripts", "infinitle_design.css")
CSS = open(CSS_PATH, encoding="utf-8").read()

WEB3_KEY = "cd554eef-a021-4449-85c1-b8b4f5ebd660"

EXTRA_CSS = """
/* Ghost logo (Perez) — black/silver/white, light float animation */
@keyframes ghostFloat{0%,100%{transform:translateY(0) rotate(-2deg)}50%{transform:translateY(-3px) rotate(2deg)}}
.brand-logo,.iaw-logo-svg,.ghost-logo,.brand img[src*="logo.svg"],.brand img[src*="ghost"],img[src*="mark.svg"]{animation:ghostFloat 3.2s ease-in-out infinite;will-change:transform}
.brand-logo{display:none!important}
.ghost-logo{width:44px!important;height:36px!important;object-fit:cover;border-radius:10px;background:#000;flex:none}
@media (prefers-reduced-motion:reduce){.brand-logo,.iaw-logo-svg,.ghost-logo,.brand img{animation:none!important}}

.nl-sec{padding:40px 0;background:var(--accent-soft,#F4F7FA);border-top:1px solid var(--line,#E6E8EC);border-bottom:1px solid var(--line,#E6E8EC)}
.nl-box{background:#fff;border:1px solid var(--line,#E6E8EC);border-top:3px solid var(--accent);border-radius:14px;padding:24px 26px;display:grid;grid-template-columns:1.1fr 1fr;gap:22px;align-items:center}
.nl-box h2{margin:4px 0 8px;font-size:clamp(20px,2.6vw,26px);line-height:1.25}
.nl-box p{margin:0;color:var(--muted,#525A66);font-size:14.5px;line-height:1.55}
.nl-form{display:flex;flex-direction:column;gap:9px}
.nl-row{display:flex;gap:8px}
.nl-row input[type=email]{flex:1;min-width:0;padding:10px 14px;border:1px solid #CBD2DC;border-radius:999px;font:inherit;font-size:14.5px;background:#fff;color:#111827}
.nl-row button{padding:10px 20px;border:0;border-radius:999px;background:var(--accent);color:#fff;font:inherit;font-weight:700;font-size:14px;cursor:pointer;white-space:nowrap}
.nl-row button:hover{filter:brightness(1.07)}
.nl-consent{display:flex;align-items:flex-start;gap:8px;font-size:12.5px;color:var(--muted,#525A66);line-height:1.45}
.nl-consent input{margin-top:3px;flex:none}
.nl-status{font-size:13px;min-height:18px;color:var(--accent-ink,var(--accent));font-weight:600}
.nl-honey{position:absolute;left:-9999px;opacity:0;pointer-events:none;height:0;overflow:hidden}
.f-nl{margin:18px 0;padding:16px 18px;border:1px solid var(--line,#E6E8EC);border-radius:12px;background:#FAFBFC;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px}
.f-nl-copy{font-size:13.5px;color:var(--muted,#525A66);max-width:420px}
.f-nl-copy strong{color:var(--ink,#111827);display:block;font-size:14.5px;margin-bottom:2px}
.f-nl form{display:flex;flex-wrap:wrap;align-items:center;gap:8px;flex:1;justify-content:flex-end}
.f-nl input[type=email]{padding:8px 13px;border:1px solid #CBD2DC;border-radius:999px;font:inherit;font-size:13.5px;min-width:210px;background:#fff;color:#111827}
.f-nl button{padding:8px 16px;border:0;border-radius:999px;background:var(--accent);color:#fff;font:inherit;font-weight:700;font-size:13px;cursor:pointer}
.f-nl .nl-consent{flex-basis:100%;font-size:11.5px;justify-content:flex-end}
.f-nl .nl-status{flex-basis:100%;text-align:end;font-size:12px}
.data-callout{margin:18px 0 0;padding:16px 20px;background:#fff;border:1px solid var(--line,#E6E8EC);border-inline-start:4px solid var(--accent);border-radius:12px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:14px}
.data-callout strong{display:block;font-size:15.5px;color:var(--ink,#111827);margin-bottom:2px}
.data-callout span{font-size:13.5px;color:var(--muted,#525A66)}
.data-callout a{display:inline-flex;align-items:center;padding:9px 18px;border-radius:999px;background:var(--accent);color:#fff;text-decoration:none;font-weight:700;font-size:13.5px;white-space:nowrap}
.data-callout a:hover{filter:brightness(1.07)}
.data-hero{padding:34px 0 24px;background:var(--accent-soft,#F4F7FA);border-bottom:1px solid var(--line,#E6E8EC)}
.data-hero h1{margin:8px 0 10px;font-size:clamp(26px,3.8vw,40px);line-height:1.18}
.data-hero .lead{max-width:760px;color:var(--muted,#4B5563);margin:0 0 14px;font-size:16px;line-height:1.55}
.data-meta{display:flex;flex-wrap:wrap;gap:10px;font-size:13px;color:var(--muted,#4B5563)}
.data-meta span{background:#fff;border:1px solid var(--line,#E6E8EC);border-radius:999px;padding:4px 12px}
.data-kpis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:22px 0}
.data-kpi{background:#fff;border:1px solid var(--line,#E6E8EC);border-top:3px solid var(--accent);border-radius:12px;padding:14px 16px}
.data-kpi b{display:block;font-size:clamp(20px,2.4vw,28px);color:var(--ink,#111827)}
.data-kpi span{font-size:12.5px;color:var(--muted,#525A66)}
.data-tools{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;margin:16px 0 12px}
.data-tools input[type=search]{padding:9px 14px;border:1px solid #CBD2DC;border-radius:999px;font:inherit;font-size:14px;min-width:240px;max-width:100%}
.data-count{font-size:13px;color:var(--muted,#525A66)}
.data-table-wrap{overflow-x:auto;border:1px solid var(--line,#E6E8EC);border-radius:12px;background:#fff}
.data-table{width:100%;border-collapse:collapse;font-size:14px;text-align:start}
.data-table th,.data-table td{padding:11px 13px;border-bottom:1px solid var(--line,#E6E8EC);vertical-align:top}
.data-table thead th{background:#F8FAFC;font-size:12px;text-transform:uppercase;letter-spacing:.04em;color:var(--ink,#111827);white-space:nowrap;user-select:none}
.data-table thead th[data-sort]{cursor:pointer}
.data-table thead th[data-sort]:hover{color:var(--accent)}
.data-table thead th[aria-sort="ascending"]::after{content:" ▲";color:var(--accent)}
.data-table thead th[aria-sort="descending"]::after{content:" ▼";color:var(--accent)}
.data-table tbody tr:hover{background:#FAFBFC}
.data-table tbody tr:last-child td{border-bottom:0}
.data-table a{color:var(--accent-ink,var(--accent));font-weight:600;text-decoration:none}
.data-table a:hover{text-decoration:underline}
.data-grid2{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin:28px 0}
.data-card{background:#fff;border:1px solid var(--line,#E6E8EC);border-radius:12px;padding:20px 22px}
.data-card h2{margin:0 0 10px;font-size:18px}
.data-card p,.data-card li{font-size:14px;color:var(--muted,#4B5563);line-height:1.6}
.data-card ul{margin:0;padding-inline-start:18px}
.data-card a{color:var(--accent-ink,var(--accent))}
@media(max-width:820px){.nl-box,.data-grid2{grid-template-columns:1fr}.data-kpis{grid-template-columns:repeat(2,minmax(0,1fr))}.nl-row{flex-direction:column}.f-nl form{justify-content:flex-start}.f-nl .nl-consent,.f-nl .nl-status{justify-content:flex-start;text-align:start}}

.f-founder{margin:18px 0 0;padding:16px 18px;border:1px solid var(--line,#E6E8EC);border-radius:12px;background:#FAFBFC;display:flex;align-items:center;gap:16px}
.f-founder picture{flex:none}
.f-founder img{width:76px;height:76px;border-radius:14px;object-fit:cover;border:1px solid var(--line,#E6E8EC);display:block}
.f-founder-body{min-width:0}
.f-founder-eyebrow{font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--accent-ink,var(--accent));margin:0 0 3px}
.f-founder-name{font-size:15.5px;font-weight:700;color:var(--ink,#111827);margin:0 0 2px;line-height:1.3}
.f-founder-role{font-size:13px;font-weight:600;color:var(--muted,#525A66);margin:0 0 5px}
.f-founder-bio{font-size:13px;color:var(--muted,#525A66);margin:0 0 4px;line-height:1.5}
.f-founder-team{font-size:12.5px;color:var(--muted,#525A66);margin:0;font-style:italic}
.founder-about{margin:28px 0 0;padding:24px;border:1px solid var(--line,#E6E8EC);border-top:3px solid var(--accent);border-radius:14px;background:#fff;display:flex;align-items:center;gap:22px}
.founder-about picture{flex:none}
.founder-about img{width:120px;height:120px;border-radius:18px;object-fit:cover;border:1px solid var(--line,#E6E8EC);display:block}
@media(max-width:600px){.f-founder,.founder-about{flex-direction:column;align-items:flex-start}.founder-about img{width:96px;height:96px}}

.f-stats{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:6px 10px;margin:14px 0 0;padding:10px 14px;border:1px solid var(--line,#E6E8EC);border-radius:10px;background:#FAFBFC;color:var(--muted,#525A66);font-size:12.5px;line-height:1.5;text-align:center}
.f-stats[hidden]{display:none}
.f-stats strong{color:var(--ink,#111827);font-weight:600;font-variant-numeric:tabular-nums}
.f-stats .f-stats-dot{width:7px;height:7px;border-radius:50%;background:var(--accent,#0D9488);flex:none;display:inline-block}

.langs{display:inline-flex;align-items:center;gap:4px;flex-wrap:wrap;flex:none}
.langs a{display:inline-flex;align-items:center;height:30px;padding:0 9px;border:1px solid var(--line-strong,#D5D9DF);border-radius:999px;font-size:12.5px;font-weight:600;white-space:nowrap;color:#2B3138;background:#fff;text-decoration:none}
.langs a:hover{border-color:var(--accent);color:var(--accent)}
.langs a[aria-current="page"]{background:var(--accent);border-color:var(--accent);color:#fff}
.menu-langs{display:flex;flex-wrap:wrap;gap:6px;padding:8px 6px 4px;border-top:1px solid var(--line,#E6E8EC);margin-top:6px}
.menu-langs a{padding:5px 9px;border:1px solid var(--line-strong,#D5D9DF);border-radius:999px;font-size:12.5px;font-weight:600}
.menu-langs a[aria-current="page"]{background:var(--accent);border-color:var(--accent);color:#fff}
@media(max-width:720px){.hd{flex-wrap:wrap;padding-block:8px;row-gap:6px}.langs{order:3;width:100%;justify-content:flex-start}}
"""

NET_STATS_JS = r"""<script>
(function(){
  if(window.__infStatsBound)return;window.__infStatsBound=true;
  var els=document.querySelectorAll('[data-inf-stats]');
  if(!els.length||!window.fetch)return;
  var d=new Date().toISOString().slice(0,10);
  var lang=(document.documentElement.lang||'en').toLowerCase().split('-')[0];
  var M={
    en:['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],
    ar:['يناير','فبراير','مارس','أبريل','مايو','يونيو','يوليو','أغسطس','سبتمبر','أكتوبر','نوفمبر','ديسمبر'],
    fr:['janv.','févr.','mars','avr.','mai','juin','juil.','août','sept.','oct.','nov.','déc.'],
    tr:['Oca','Şub','Mar','Nis','May','Haz','Tem','Ağu','Eyl','Eki','Kas','Ara'],
    ckb:['کانوونی دووەم','شوبات','ئازار','نیسان','ئایار','حوزەیران','تەممووز','ئاب','ئەیلوول','تشرینی یەکەم','تشرینی دووەم','کانوونی یەکەم']
  };
  function fmtNum(n,l){
    var loc=(l==='fr')?'fr-FR':(l==='tr')?'tr-TR':'en-US';
    try{return new Intl.NumberFormat(loc).format(n);}catch(e){return String(n).replace(/\B(?=(\d{3})+(?!\d))/g,',');}
  }
  function fmtDate(iso,l){
    var p=(iso||'').split('-');
    if(p.length!==3)return iso||'';
    var y=p[0],m=parseInt(p[1],10)-1,day=parseInt(p[2],10);
    var ms=M[l]||M.en;
    if(m<0||m>11||isNaN(day))return iso;
    return day+' '+ms[m]+' '+y;
  }
  function buildText(pv,vs,upd,l){
    var p=fmtNum(pv,l),v=fmtNum(vs,l),dt=fmtDate(upd,l);
    if(l==='ar')return 'شبكة Infinitle · <strong>'+p+'</strong> مشاهدة صفحة · <strong>'+v+'</strong> زيارة · تحديث '+dt;
    if(l==='fr')return 'Réseau Infinitle · <strong>'+p+'</strong> pages vues · <strong>'+v+'</strong> visites · mis à jour le '+dt;
    if(l==='tr')return 'Infinitle ağı · <strong>'+p+'</strong> sayfa görüntüleme · <strong>'+v+'</strong> ziyaret · güncelleme '+dt;
    if(l==='ckb')return 'تۆڕی Infinitle · <strong>'+p+'</strong> بینینی پەڕە · <strong>'+v+'</strong> سەردان · نوێکراوە '+dt;
    return 'Infinitle network · <strong>'+p+'</strong> page views · <strong>'+v+'</strong> visits · updated '+dt;
  }
  fetch('https://infinitle.com/assets/network-stats.json?d='+encodeURIComponent(d))
    .then(function(r){if(!r.ok)throw 0;return r.json();})
    .then(function(data){
      if(!data||!data.total||typeof data.total.pageviews!=='number'||typeof data.total.visits!=='number')return;
      var h='<span class="f-stats-dot" aria-hidden="true"></span><span>'+buildText(data.total.pageviews,data.total.visits,data.updated,lang)+'</span>';
      var rtl=(lang==='ar'||lang==='ckb');
      els.forEach(function(el){
        el.setAttribute('dir',rtl?'rtl':'ltr');
        el.innerHTML=h;
        el.hidden=false;
      });
    })
    .catch(function(){});
})();
</script>
"""

NL_SUBMIT_JS = """<script>
(function(){
  if(window.__infNlBound)return;window.__infNlBound=true;
  document.querySelectorAll('form[data-inf-nl]').forEach(function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var st=f.querySelector('.nl-status');
      var l=(document.documentElement.lang||'en').toLowerCase().split('-')[0];
      var MSG={
        en:['Subscribing…','Subscribed to the Infinitle network newsletter.','Could not subscribe right now. Please try again.','Network error. Please try again.'],
        ar:['جارٍ التسجيل…','تم تسجيلك في النشرة البريدية لشبكة Infinitle.','تعذّر التسجيل حالياً. حاول مرة أخرى.','تعذّر الاتصال. حاول مرة أخرى.'],
        fr:['Inscription…','Inscrit à la newsletter du réseau Infinitle.','Impossible de vous inscrire pour le moment. Veuillez réessayer.','Erreur réseau. Veuillez réessayer.'],
        tr:['Kaydediliyor…','Infinitle ağı bültenine abone oldunuz.','Şu anda abone olunamadı. Lütfen tekrar deneyin.','Ağ hatası. Lütfen tekrar deneyin.'],
        ckb:['تۆمارکردن…','تۆمارکرای لە هەواڵنامەی تۆڕی Infinitle.','ئێستا نەتوانرا تۆمار بکرێت. تکایە دووبارە هەوڵبدەوە.','هەڵەی تۆڕ. تکایە دووبارە هەوڵبدەوە.']
      }[l]||['Subscribing…','Subscribed to the Infinitle network newsletter.','Could not subscribe right now. Please try again.','Network error. Please try again.'];
      if(!f.checkValidity()){f.reportValidity();return;}
      var btn=f.querySelector('button[type=submit]');if(btn)btn.disabled=true;
      if(st)st.textContent=MSG[0];
      fetch('https://api.web3forms.com/submit',{method:'POST',body:new FormData(f)})
        .then(function(r){return r.json();})
        .then(function(d){
          if(d&&d.success){
            f.reset();
            if(st)st.textContent=MSG[1];
          }else{
            if(st)st.textContent=MSG[2];
          }
        })
        .catch(function(){if(st)st.textContent=MSG[3];})
        .finally(function(){if(btn)btn.disabled=false;});
    });
  });
})();
</script>
"""

NL_COPY = {
    "en": dict(
        ey="Infinitle Network Newsletter",
        h2="Get the shared Infinitle briefing",
        p="Verified updates from {domain} and all 19 Infinitle network publications: new datasets, updated guides, and key regional shifts.",
        ph="Your email address", btn="Subscribe",
        consent="I agree to receive the Infinitle network newsletter and can unsubscribe anytime.",
        f_t1="Infinitle Network Newsletter",
        f_t2="Verified updates & new guides across all 19 Infinitle publications.",
        f_ph="Your email", f_btn="Subscribe",
        f_consent="I agree to receive the newsletter and can unsubscribe anytime.",
        data_t="Data & Methodology",
        data_d="Structured reference data, methodology & source-cited indicators for {domain}.",
        data_b="Open data hub →",
    ),
    "ar": dict(
        ey="النشرة البريدية الموحّدة",
        h2="اشترك في ملخص شبكة Infinitle",
        p="تحديثات أسبوعية موثّقة من {domain} وبقية مواقع شبكة Infinitle الـ 19: بيانات جديدة، أدلة محدّثة، وأبرز التحولات في الإمارات.",
        ph="أدخل بريدك الإلكتروني", btn="اشترك",
        consent="أوافق على استلام النشرة البريدية لشبكة Infinitle ويمكنني إلغاء الاشتراك في أي وقت.",
        f_t1="النشرة البريدية لشبكة Infinitle",
        f_t2="تحديثات وأدلة موثّقة من مواقع شبكة Infinitle الـ 19.",
        f_ph="البريد الإلكتروني", f_btn="اشترك",
        f_consent="أوافق على استلام النشرة ويمكنني إلغاء الاشتراك في أي وقت.",
        data_t="البيانات والمنهجية",
        data_d="بيانات مرجعية منظّمة ومنهجية ومؤشرات موثّقة المصادر لـ {domain}.",
        data_b="افتح صفحة البيانات ←",
    ),
    "fr": dict(
        ey="Newsletter du réseau Infinitle",
        h2="Recevez le briefing partagé Infinitle",
        p="Mises à jour vérifiées de {domain} et des 19 publications du réseau Infinitle : nouvelles données, guides actualisés et tendances régionales.",
        ph="Votre adresse e-mail", btn="S'inscrire",
        consent="J'accepte de recevoir la newsletter du réseau Infinitle et je peux me désinscrire à tout moment.",
        f_t1="Newsletter du réseau Infinitle",
        f_t2="Guides et données vérifiées des 19 publications du réseau Infinitle.",
        f_ph="Adresse e-mail", f_btn="S'inscrire",
        f_consent="J'accepte de recevoir la newsletter et je peux me désinscrire à tout moment.",
        data_t="Données et méthodologie",
        data_d="Chiffres vérifiés, indicateurs structurés et indicateurs structurés et méthodologie pour {domain}.",
        data_b="Ouvrir l'espace données →",
    ),
    "tr": dict(
        ey="Infinitle Ağı Bülteni",
        h2="Ortak Infinitle özetini alın",
        p="{domain} ve Infinitle ağındaki 19 yayından doğrulanmış güncellemeler: yeni veri setleri, güncel rehberler ve bölgesel gelişmeler.",
        ph="E-posta adresiniz", btn="Abone ol",
        consent="Infinitle ağı bültenini almayı kabul ediyorum ve istediğim zaman abonelikten çıkabilirim.",
        f_t1="Infinitle Ağı Bülteni",
        f_t2="Infinitle ağındaki 19 yayından doğrulanmış rehberler ve veriler.",
        f_ph="E-posta adresi", f_btn="Abone ol",
        f_consent="Bülteni almayı kabul ediyorum ve istediğim zaman çıkabilirim.",
        data_t="Veriler ve Metodoloji",
        data_d="{domain} için doğrulanmış rakamlar, yapılandırılmış göstergeler ve yapılandırılmış göstergeler ve metodoloji.",
        data_b="Veri merkezini aç →",
    ),
    "ckb": dict(
        ey="هەواڵنامەی تۆڕی Infinitle",
        h2="پوختەی هاوبەشی Infinitle وەربگرە",
        p="نوێکارییە پشتڕاستکراوەکان لە {domain} و هەموو ١٩ ماڵپەڕی تۆڕی Infinitle: داتای نوێ، ڕێنمایی نوێکراو و گۆڕانکارییە گرنگەکانی هەرێم.",
        ph="ناونیشانی ئیمەیڵەکەت", btn="بەشداربە",
        consent="ڕازیم بە وەرگرتنی هەواڵنامەی تۆڕی Infinitle و هەر کاتێک دەتوانم هەڵیبوەشێنمەوە.",
        f_t1="هەواڵنامەی تۆڕی Infinitle",
        f_t2="ڕێنمایی و داتای پشتڕاستکراو لە هەموو ١٩ ماڵپەڕی تۆڕی Infinitle.",
        f_ph="ئیمەیڵ", f_btn="بەشداربە",
        f_consent="ڕازیم بە وەرگرتنی هەواڵنامە و هەر کاتێک دەتوانم هەڵیبوەشێنمەوە.",
        data_t="داتا و میتۆدۆلۆژی",
        data_d="ژمارە پشتڕاستکراوەکان، نیشاندەرە ڕێکخراوەکان و داتاسێتە دابەزێنراوەکان بۆ {domain}.",
        data_b="کردنەوەی ناوەندی داتا ←",
    ),
}

def build_newsletter_section(domain, lang):
    c = NL_COPY.get(lang, NL_COPY["en"])
    p = c["p"].format(domain=domain)
    return (
        f'<section class="nl-sec" id="newsletter">\n<div class="wrap">\n<div class="nl-box">\n'
        f'<div><p class="eyebrow">{c["ey"]}</p><h2>{c["h2"]}</h2><p>{E(p)}</p></div>\n'
        f'<form class="nl-form" method="POST" action="https://api.web3forms.com/submit" data-inf-nl="1">\n'
        f'<input type="hidden" name="access_key" value="{WEB3_KEY}">\n'
        f'<input type="hidden" name="subject" value="Newsletter signup – {E(domain)}">\n'
        f'<input type="hidden" name="from_name" value="Infinitle Newsletter">\n'
        f'<input type="hidden" name="source_site" value="{E(domain)}">\n'
        f'<input type="hidden" name="language" value="{lang}">\n'
        f'<div class="nl-honey" aria-hidden="true"><label>Website <input type="checkbox" name="botcheck" tabindex="-1" autocomplete="off"></label></div>\n'
        f'<label class="inf-not-robot" style="display:flex;gap:8px;align-items:center;font-size:14px;margin:10px 0;cursor:pointer"><input type="checkbox" name="not_robot" value="yes" required> <span>I\'m not a robot</span></label><div class="h-captcha" data-captcha="true"></div>\n'
        f'<div class="nl-row"><input type="email" name="email" required autocomplete="email" placeholder="{E(c["ph"])}" aria-label="{E(c["ph"])}"><button type="submit">{c["btn"]}</button></div>\n'
        f'<label class="nl-consent"><input type="checkbox" name="consent" value="yes" required><span>{c["consent"]}</span></label>\n'
        f'<div class="nl-status" role="status" aria-live="polite"></div>\n'
        f'</form>\n</div>\n</div>\n</section>\n'
    )

FOUNDER_COPY = {
    "en": {
        "eyebrow": "Founder & Team",
        "name": "Charles Damien",
        "role": "CEO & Founder · Infinitle",
        "bio": "Serial entrepreneur · Philosophy & finance background · 48 years old.",
        "team": "Team: to be announced after the pre-seed round.",
        "alt": "Charles Damien — CEO & Founder, Infinitle",
        "dir": "ltr",
    },
    "ar": {
        "eyebrow": "المؤسس والفريق",
        "name": "Charles Damien",
        "role": "الرئيس التنفيذي والمؤسس · Infinitle",
        "bio": "رائد أعمال متسلسل · خلفية في الفلسفة والمالية · 48 عاماً.",
        "team": "الفريق: سيتم الإعلان عنه بعد جولة التمويل التمهيدي (Pre-seed).",
        "alt": "Charles Damien — الرئيس التنفيذي والمؤسس، Infinitle",
        "dir": "rtl",
    },
    "fr": {
        "eyebrow": "Fondateur et équipe",
        "name": "Charles Damien",
        "role": "PDG et Fondateur · Infinitle",
        "bio": "Entrepreneur en série · Parcours en philosophie et finance · 48 ans.",
        "team": "Équipe : à annoncer après la levée de fonds pré-amorçage (pre-seed).",
        "alt": "Charles Damien — PDG et Fondateur, Infinitle",
        "dir": "ltr",
    },
    "tr": {
        "eyebrow": "Kurucu ve Ekip",
        "name": "Charles Damien",
        "role": "CEO ve Kurucu · Infinitle",
        "bio": "Seri girişimci · Felsefe ve finans geçmişi · 48 yaşında.",
        "team": "Ekip: ön tohum (pre-seed) yatırım turunun ardından duyurulacaktır.",
        "alt": "Charles Damien — CEO ve Kurucu, Infinitle",
        "dir": "ltr",
    },
    "ckb": {
        "eyebrow": "دامەزرێنەر و تیم",
        "name": "Charles Damien",
        "role": "بەڕێوەبەری جێبەجێکار و دامەزرێنەر · Infinitle",
        "bio": "خاوەنکارێکی زنجیرەیی · پاشخانی فەلسەفە و دارایی · 48 ساڵان.",
        "team": "تیم: دوای قۆناغی وەبەرهێنانی پێش-تۆو (pre-seed) ڕادەگەیەنرێت.",
        "alt": "Charles Damien — بەڕێوەبەری جێبەجێکار و دامەزرێنەر، Infinitle",
        "dir": "rtl",
    },
}

def build_founder_block(lang, variant="footer"):
    c = FOUNDER_COPY.get(lang, FOUNDER_COPY["en"])
    cls = "founder-about" if variant == "about" else "f-founder"
    sz = 120 if variant == "about" else 76
    pic = (
        "<picture>"
        f'<source type="image/webp" srcset="https://infinitle.com/assets/team/charles-damien-320.webp 320w, https://infinitle.com/assets/team/charles-damien-640.webp 640w" sizes="{sz}px">'
        f'<img src="https://infinitle.com/assets/team/charles-damien-320.jpg" srcset="https://infinitle.com/assets/team/charles-damien-320.jpg 320w, https://infinitle.com/assets/team/charles-damien-640.jpg 640w" sizes="{sz}px" alt="{E(c['alt'])}" width="{sz}" height="{sz}" loading="lazy" decoding="async">'
        "</picture>"
    )
    inner = (
        f'<div class="{cls}" dir="{c['dir']}">\n'
        f'{pic}\n'
        '<div class="f-founder-body">\n'
        f'<div class="f-founder-eyebrow">{E(c["eyebrow"])}</div>\n'
        f'<div class="f-founder-name">{E(c["name"])}</div>\n'
        f'<div class="f-founder-role">{E(c["role"])}</div>\n'
        f'<p class="f-founder-bio">{E(c["bio"])}</p>\n'
        f'<p class="f-founder-team">{E(c["team"])}</p>\n'
        '</div>\n</div>\n'
    )
    if variant == "about":
        return f'<section class="section" id="founder"><div class="wrap">{inner}</div></section>\n'
    return inner

def build_footer_newsletter(domain, lang):
    c = NL_COPY.get(lang, NL_COPY["en"])
    return (
        f'<div class="f-nl">\n'
        f'<div class="f-nl-copy"><strong>{c["f_t1"]}</strong>{c["f_t2"]}</div>\n'
        f'<form method="POST" action="https://api.web3forms.com/submit" data-inf-nl="1">\n'
        f'<input type="hidden" name="access_key" value="{WEB3_KEY}">\n'
        f'<input type="hidden" name="subject" value="Newsletter signup (footer) – {E(domain)}">\n'
        f'<input type="hidden" name="from_name" value="Infinitle Newsletter">\n'
        f'<input type="hidden" name="source_site" value="{E(domain)}">\n'
        f'<input type="hidden" name="language" value="{lang}">\n'
        f'<div class="nl-honey" aria-hidden="true"><label>Website <input type="checkbox" name="botcheck" tabindex="-1" autocomplete="off"></label></div>\n'
        f'<label class="inf-not-robot" style="display:flex;gap:8px;align-items:center;font-size:14px;margin:10px 0;cursor:pointer"><input type="checkbox" name="not_robot" value="yes" required> <span>I\'m not a robot</span></label><div class="h-captcha" data-captcha="true"></div>\n'
        f'<input type="email" name="email" required autocomplete="email" placeholder="{E(c["f_ph"])}" aria-label="{E(c["f_ph"])}">\n'
        f'<button type="submit">{c["f_btn"]}</button>\n'
        f'<label class="nl-consent"><input type="checkbox" name="consent" value="yes" required><span>{c["f_consent"]}</span></label>\n'
        f'<div class="nl-status" role="status" aria-live="polite"></div>\n'
        f'</form>\n</div>\n'
    )

def build_data_callout(domain, lang):
    sub = (f"{lang}/data.html" if lang != "en" else "data.html")
    if not os.path.exists(os.path.join(ROOT, sub)):
        return ""
    c = NL_COPY.get(lang, NL_COPY["en"])
    return (
        f'<div class="data-callout"><div><strong>{c["data_t"]}</strong><span>{E(c["data_d"].format(domain=domain))}</span></div>'
        f'<a href="data.html">{c["data_b"]}</a></div>\n'
    )


GHOST_FINAL_CSS = """
/* Ghost final layer (ghost-black-20261231): wins over EXTRA_CSS + per-site accent tokens */
html:root{color-scheme:dark;--accent:#c9ced6!important;--accent-ink:#eef1f5!important;--accent-soft:#171b21!important;--bg:#000!important;--bg-soft:#0d0f12!important;--ink:#f5f7fa!important;--muted:#b4bdc9!important;--line:#2a303b!important;--line-strong:#454f5f!important}
body,main{background:#000!important;color:#eef1f5!important}
.site-header,header{background:rgba(0,0,0,.94)!important;color:#f5f7fa!important}
.site-footer,footer{background:#050607!important;color:#d5dbe4!important}
.nl-box,.f-nl,.data-callout,.data-kpi,.data-card,.founder-about,.f-stats,.tile,.net-tile,.card,.card-item,.box,.inf-trust-bar,.inf-vledger{background:#101318!important;color:#eef1f5!important;border-color:#2a303b!important}
.data-hero,.nl-sec,.hero,.page-hero{background:linear-gradient(180deg,#14181f,#000)!important}
input,select,textarea{background:#0d0f12!important;color:#f5f7fa!important;border-color:#454f5f!important}
button,.btn-primary,.nl-row button,.f-nl button,.data-callout a{background:linear-gradient(180deg,#f5f7fa,#c9ced6)!important;color:#000!important}
.langs a,.menu-langs a{background:#0d0f12!important;color:#e8ecf1!important;border-color:#454f5f!important}
.langs a[aria-current="page"],.menu-langs a[aria-current="page"]{background:#d7dbe0!important;color:#000!important}
.inf-vledger span[style]{background:#232933!important;color:#eef1f5!important}
.inf-trust-bar a,.inf-vledger a{color:#fff!important}
:focus-visible{outline:2px solid #fff!important;outline-offset:2px!important}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
"""
CSS = CSS + "\n" + EXTRA_CSS + GHOST_FINAL_CSS
GHOST_CONTRAST_CSS = """
/* Ghost contrast fix (ghost-contrast-20261231b): pills/chips/badges/tags/meta were too
   bright/light on black. Strong dark pills, dark table buttons, readable muted text,
   dark inputs. Design only, appended last, !important beats inline pill styles. */
html:root{color-scheme:dark;--muted:#aeb8c2!important;--muted-2:#aeb8c2!important;--mutedd:#aeb8c2!important;--ink-3:#c3ccd6!important;--ink3:#c3ccd6!important;--line:#3a4249!important;--line-strong:#4a545f!important;--accent-soft:#161a1f!important}
/* --- pills / chips / badges / tags / meta: dark, never light --- */
.pill,.chip,.badge,.tag,.meta-pill,.card-tag,.chip-tag,.pill-btn,.chip-btn,.filter-pill,.tab,.seg button,.status,.cmp-count,.count-badge,.label-chip,.active-tags span,.meta span,.data-meta span,.f-net li a,.f-net li span,.langs a,.menu-langs a,.lang,.lang-switch span,.lang-switch a,
[class*="pill"],[class*="chip"],[class*="badge"],[class*="-tag"],[class*="tag-"],[class*="-meta"],[class*="meta-"]{
background:#161a1f!important;background-image:none!important;color:#e8edf2!important;border:1px solid #3a4249!important;box-shadow:none!important;opacity:1!important;text-shadow:none!important}
.pill a,.chip a,.badge a,.tag a,.meta a,.data-meta a,[class*="pill"] a,[class*="chip"] a,[class*="badge"] a{color:#e8edf2!important}
.pill:hover,.chip:hover,.badge:hover,.tag:hover,.pill-btn:hover,.chip-btn:hover,.filter-pill:hover,.tab:hover,.seg button:hover,.langs a:hover,.menu-langs a:hover{
background:#20262e!important;color:#fff!important;border-color:#5a6572!important}
/* active/selected pill states: dark raised, light border — no bright silver fill */
.pill.active,.chip.active,.pill-btn.active,.chip-btn.active,.filter-pill.active,.tab.active,.seg button.active,.seg button[aria-pressed="true"],
.pill[aria-pressed="true"],.chip[aria-pressed="true"],.filter-pill[aria-pressed="true"],.tab[aria-selected="true"],
.langs a[aria-current="page"],.menu-langs a[aria-current="page"],.lang-switch [aria-current],.f-net li span[aria-current],
[class*="pill"].active,[class*="chip"].active,[class*="pill"][aria-pressed="true"],[class*="chip"][aria-pressed="true"]{
background:#232a33!important;background-image:none!important;color:#fff!important;border:1px solid #8b95a5!important;box-shadow:none!important}
/* --- buttons: dark (incl. table buttons + CTA pills), no bright silver gradient --- */
button,.btn,.btn-primary,.btn-cta,.btn-ghost,.btn-line,button.ghost,.search button,.form button,.contact-form button,.nl-row button,.f-nl button,.data-callout a,
td button,td .btn,td a[class*="btn"],th button,.tbl button,.tbl .btn,.cmp button,.cmp .btn,.cmp-table button,.stable button,table.t button,table button,table .btn{
background:#1c2128!important;background-image:none!important;color:#e8edf2!important;border:1px solid #3a4249!important;box-shadow:none!important}
button:hover,.btn:hover,.btn-primary:hover,.btn-cta:hover,td button:hover,td .btn:hover,table button:hover,table .btn:hover{
background:#28303a!important;color:#fff!important;border-color:#8b95a5!important;filter:none!important}
.menu-btn,.menu summary{background:#0d1014!important;color:#e8edf2!important;border-color:#3a4249!important}
.skip{background:#232a33!important;color:#fff!important;border:1px solid #8b95a5!important}
/* --- muted / secondary text: at least #aeb8c2 on black, no opacity dimming --- */
.muted,.small,small,.meta,.data-meta,.lead,.hero-lead,.crumbs,.breadcrumb,.f-bottom,.f-about p,.sec-head p,.tile p,.card-item p,.about p,.net-tile small,.nl-box p,.nl-consent,.f-nl-copy,figcaption,time,.sub,.subtitle,.desc,.note,.hint,.caption,td small,.prose small{
color:#b8c2cd!important;opacity:1!important}
p,li,td,dd{color:#dbe2ea}
td{color:#dbe2ea!important}
.eyebrow{color:#c3ccd6!important}
/* --- inputs: dark --- */
input,select,textarea,.search input,.form input,.form textarea,.form select,.contact-form input,.contact-form textarea,.contact-form select,.nl-row input[type=email],.f-nl input[type=email],.data-tools input[type=search]{
background:#0d1014!important;color:#e8edf2!important;border:1px solid #3a4249!important;color-scheme:dark;box-shadow:none!important}
input::placeholder,textarea::placeholder{color:#aeb8c2!important;opacity:1!important}
option{background:#0d1014!important;color:#e8edf2!important}
input:focus,select:focus,textarea:focus{border-color:#8b95a5!important;outline:2px solid rgba(232,237,242,.55)!important;outline-offset:1px}
:focus-visible{outline:2px solid #e8edf2!important;outline-offset:2px!important}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
/* specificity armour: deployed inline Ghost uses body main .pill-btn.active (bright #f5f5f7) */
html body main .pill,html body main .chip,html body main .badge,html body main .tag,html body main .pill-btn,html body main .chip-btn,html body main .filter-pill,html body main .tab,html body main .seg button,html body main .status,html body main .meta span,html body main .data-meta span,html body .pill,html body .chip,html body .badge,html body .tag,html body .pill-btn,html body .chip-btn,html body .filter-pill,html body .tab,html body [class*="pill"],html body [class*="chip"],html body [class*="badge"],html body main [class*="pill"],html body main [class*="chip"],html body main [class*="badge"]{
background:#161a1f!important;background-image:none!important;color:#e8edf2!important;border:1px solid #3a4249!important;box-shadow:none!important;opacity:1!important}
html body main .pill-btn.active,html body main .chip-btn.active,html body main .filter-pill.active,html body main .tab.active,html body main .seg button.active,html body main .pill.active,html body main .chip.active,html body .pill-btn.active,html body .chip-btn.active,html body .tab.active,html body .seg button.active,html body main [class*="pill"].active,html body main [class*="chip"].active,html body [class*="pill"].active,html body [class*="chip"].active,html body main .langs a[aria-current="page"],html body .langs a[aria-current="page"],html body .menu-langs a[aria-current="page"]{
background:#232a33!important;background-image:none!important;color:#fff!important;border:1px solid #8b95a5!important;box-shadow:none!important}
html body main button,html body main .btn,html body main .btn-primary,html body main .btn-cta,html body main td button,html body main td .btn,html body main table button,html body main table .btn,html body button.btn,html body .btn-primary,html body .btn-cta,html body td button,html body td .btn{
background:#1c2128!important;background-image:none!important;color:#e8edf2!important;border:1px solid #3a4249!important;box-shadow:none!important}
html body main button:hover,html body main .btn:hover,html body main td button:hover,html body .btn-primary:hover,html body .btn-cta:hover{
background:#28303a!important;color:#fff!important;border-color:#8b95a5!important}
html body main .muted,html body main .small,html body main small,html body main .meta,html body main .lead,html body .muted,html body .small,html body small,html body .meta,html body .data-meta{
color:#b8c2cd!important;opacity:1!important}
html body main input,html body main select,html body main textarea,html body input,html body select,html body textarea{
background:#0d1014!important;color:#e8edf2!important;border:1px solid #3a4249!important}
html body .skip{background:#232a33!important;color:#fff!important;border:1px solid #8b95a5!important}

/* Ghost white-card sweep 2026-12-31 (Perez): Agent Majlis white box + every
   remaining white/light card or container network-wide goes dark with light
   readable text. Design-only, appended after the contrast block. */
html body .majlis,html body [class*="majlis"],html body .turn,html body .consensus,
html body .challenge,html body .callout,html body [class*="callout"],html body .dir,
html body .empty,html body .band,html body .look,html body .note,html body .pc,
html body .place,html body .shop,html body .toc,html body .filters,
html body .disclaimer,html body .f-nl,html body .form,html body .contact-form,
html body .mk-form,html body form.mk-form,html body .sp-layer,html body .msg,
html body .facts>div,html body .kv>div,html body .combos>div,html body .value>div,
html body .svc-list a,html body .retail a,
html body [class*="white-card"],html body [class*="light-card"],html body [class*="cream"],
html body div[style*="background:#fff"],html body div[style*="background: #fff"],
html body div[style*="background:white"],html body div[style*="background: white"],
html body div[style*="background-color:#fff"],html body div[style*="background-color: #fff"],
html body section[style*="background:#fff"],html body section[style*="background: #fff"],
html body section[style*="background:white"],html body article[style*="background:#fff"],
html body article[style*="background: #fff"],html body article[style*="background:white"],
html body aside[style*="background:#fff"],html body aside[style*="background:white"],
html body li[style*="background:#fff"],html body li[style*="background:white"]{background:#12161a!important;background-image:none!important;color:#e8edf2!important;border-color:#3a4249!important;box-shadow:none!important}
html body .majlis .q,html body .majlis h2,html body .majlis h3,html body .turn b,
html body .consensus b,html body .challenge b,html body .callout h2,html body .callout h3,
html body .band h2,html body .band h3,html body .place h3,html body .shop h3,
html body .look h3,html body .note h3,html body .toc h2,html body .toc h3{color:#ffffff!important}
html body .majlis p,html body .majlis li,html body .turn p,html body .callout p,
html body .callout li,html body .band p,html body .band li,html body .place p,
html body .shop p,html body .look p,html body .note p,html body .empty,
html body .disclaimer,html body .dir p,html body .dir li,html body .f-nl p,
html body .form p,html body .contact-form p,html body .msg{color:#dfe5ea!important}
html body .majlis .p-sub,html body .turn .cite,html body .majlis small,
html body .turn small,html body .callout small,html body .place small,
html body .shop small{color:#aeb8c2!important}
html body .majlis a,html body .turn a,html body .callout a,html body .band a,
html body .place a,html body .shop a,html body .toc a,html body .dir a{color:#ffffff!important}
html body .af,html body .bd,html body .ei,html body .nb-count,
html body .r-Good,html body .r-Outstanding,html body .r-VeryGood,html body .r-Weak,
html body .r-VeryWeak,html body .r-none,html body .s-mixed,html body .s-np,html body .s-offplan,
html body .s-planned,html body .key i{background:#161a1f!important;background-image:none!important;color:#e8edf2!important;border:1px solid #3a4249!important}
html body .skip,html body .skip:focus{background:#161a1f!important;color:#ffffff!important}
html body .eyebrow::before{background:#c0c6ce!important}

/* Ghost pill/inline sweep 2026-12-31 (Perez): advertise white pills (.tags li,
   .lead-cats li) + every remaining tag/chip/pill list and inline white/light
   background network-wide goes dark with light readable text. Design-only,
   appended after the white-card sweep. */
html body .tags li,html body .tags a,html body ul.tags>*,html body [class*="tags"] li,
html body [class*="tags"] a,html body .lead-cats li,html body .lead-cats a,
html body [class*="lead-cat"] li,html body .segments li,html body [class*="segment"] li,
html body .choices label,html body .mk .tags li,html body .mk .lead-cats li,
html body .mk .choices label,html body .chips>*,html body [class*="chips"]>*,
html body .pills>*,html body [class*="pills"]>*,html body .badges>*,
html body [class*="badges"]>*,html body .mk .kpi,html body .mk .status,html body .mk .label,
html body .mk form.mk-form,html body .mk .msg.err{background:#161a1f!important;background-image:none!important;color:#e8edf2!important;border:1px solid #3a4249!important;box-shadow:none!important}
html body .tags li *,html body .lead-cats li *,html body .choices label *,
html body .chips>* *,html body .pills>* *,html body .mk .kpi *,
html body .mk .status *{color:#e8edf2!important}
html body .mk .kpi b,html body .mk .status h2{color:#ffffff!important}
html body .mk .kpi>span,html body .mk .kpi b.pending{color:#aeb8c2!important}
html body .tags a:hover,html body .lead-cats a:hover,html body .chips a:hover,
html body .pills a:hover{background:#232a31!important;color:#ffffff!important;border-color:#5a6570!important}
/* Inline white/light backgrounds on any element (span/a/li/p/td/button/pre/code
   included, not only div/section): dark bg + light text. Images, iframes,
   canvas, svg and the gold vault CTA keep their own colours. */
html body [style*="background:#fff"]:not(img):not(iframe):not(canvas):not(svg):not([href*="#vault"]),
html body [style*="background: #fff"]:not(img):not(iframe):not(canvas):not(svg):not([href*="#vault"]),
html body [style*="background:#ffffff"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background: #ffffff"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background:white"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background: white"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background-color:#fff"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background-color: #fff"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background-color:white"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background-color: white"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background:#f8fafc"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background: #f8fafc"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background:#f1f5f9"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background:#f5f5f5"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background:#fafafa"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background:#fef"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background-color:#f8fafc"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background-color:#f1f5f9"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background-color:#f5f5f5"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background:rgb(255"]:not(img):not(iframe):not(canvas):not(svg),
html body [style*="background-color:rgb(255"]:not(img):not(iframe):not(canvas):not(svg){background:#161a1f!important;background-image:none!important;color:#e8edf2!important;border-color:#3a4249!important;box-shadow:none!important}
html body [style*="background:#fff"] *,html body [style*="background:white"] *,
html body [style*="background:#f8fafc"] *{color:#e8edf2!important}
"""
CSS = CSS + GHOST_CONTRAST_CSS




def apply_ghost_icons_sweep(root):
    """Perez 2026-12-31: Google icons = Ghost everywhere — favicon,
    apple-touch-icon, og:image/twitter:image and schema logo point to the
    central Ghost assets (versioned URL so Google/browsers drop the old
    infinity icon on recrawl). Generator-surviving, runs at deploy."""
    import os as _os, re as _re
    _fav = "https://gulfproperty.ae/favicon.png"
    _og = "https://gulfproperty.ae/favicon.png"
    _apple = "https://gulfproperty.ae/apple-touch-icon.png"
    import base64 as _b64
    for _src, _dst in (("favicon.png.b64", "favicon.png"), ("apple-touch-icon.png.b64", "apple-touch-icon.png")):
        _p = _os.path.join(root, _src)
        if _os.path.exists(_p):
            open(_os.path.join(root, _dst), "wb").write(_b64.b64decode(open(_p).read()))
            _os.remove(_p)
    for _base, _dirs, _files in _os.walk(root):
        _dirs[:] = [d for d in _dirs if d not in (".git", ".github", "notrack", "node_modules")]
        for _name in _files:
            if not _name.endswith(".html"):
                continue
            _fp = _os.path.join(_base, _name)
            _h = open(_fp, encoding="utf-8", errors="replace").read()
            _nh = _h
            # Google favicon: square PNG first (SVG not accepted by Google
            # Search), SVG second, apple-touch 180. Strip + reinsert = idempotent.
            _nh = _re.sub(r'<link[^>]+rel="(?:shortcut )?icon"[^>]*>', '', _nh, flags=_re.I)
            _nh = _re.sub(r'<link[^>]+rel="apple-touch-icon"[^>]*>', '', _nh, flags=_re.I)
            if "</head>" in _nh:
                _icons = ('<link rel="icon" type="image/png" sizes="512x512" href="/favicon.png">'
                          '<link rel="icon" href="/favicon.svg" type="image/svg+xml">'
                          '<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">')
                _m = _re.search(r'<meta charset="[^"]*">', _nh, flags=_re.I)
                if _m:
                    _nh = _nh[:_m.end()] + _icons + _nh[_m.end():]
                else:
                    _nh = _re.sub(r'(<head[^>]*>)', r'\g<1>' + _icons, _nh, count=1, flags=_re.I)
            _nh = _re.sub(r'(<meta[^>]+(?:property="og:image"|name="twitter:image")[^>]+content=")[^"]*(")',
                          lambda m: m.group(1) + _og + m.group(2), _nh, flags=_re.I)
            _nh = _re.sub(r'(<meta[^>]+content=")[^"]*("[^>]+(?:property="og:image"|name="twitter:image"))',
                          lambda m: m.group(1) + _og + m.group(2), _nh, flags=_re.I)
            _nh = _re.sub(r'(<meta[^>]+property="og:image:width"[^>]+content=")\d+(")', r'\g<1>512\g<2>', _nh, flags=_re.I)
            _nh = _re.sub(r'(<meta[^>]+property="og:image:height"[^>]+content=")\d+(")', r'\g<1>512\g<2>', _nh, flags=_re.I)
            if 'property="og:image"' not in _nh and "</head>" in _nh:
                _nh = _nh.replace("</head>", '<meta property="og:image" content="' + _og + '">\n'
                                  '<meta property="og:image:width" content="512">\n'
                                  '<meta property="og:image:height" content="512">\n</head>', 1)
            if 'name="twitter:image"' not in _nh and "</head>" in _nh:
                _card = '' if 'name="twitter:card"' in _nh else '<meta name="twitter:card" content="summary_large_image">\n'
                _nh = _nh.replace("</head>", _card + '<meta name="twitter:image" content="' + _og + '">\n</head>', 1)
            _nh = _re.sub(r'("logo"\s*:\s*")[^"]+(")', lambda m: m.group(1) + _fav + m.group(2), _nh)
            if '"logo"' not in _nh and "</head>" in _nh:
                _nh = _nh.replace("</head>", '<script type="application/ld+json">{"@context":"https://schema.org",'
                                  '"@type":"Organization","name":"Infinitle","url":"https://infinitle.com/",'
                                  '"logo":"' + _fav + '"}</script>\n</head>', 1)
            if _nh != _h:
                open(_fp, "w", encoding="utf-8").write(_nh)


def apply_logo_removal_sweep(root):
    """Perez 2026-12-31: simply remove the old top-left header logo everywhere
    (text brand remains), strip badger srcset/source residuals from static
    pages the generator does not rebuild, Ghost in footer network heading,
    and bump the agent widget version so phones drop the cached infinity
    floating button. Runs last at deploy; Analytics untouched."""
    import os as _os, re as _re
    _ghost = ('<img class="ghost-logo" src="https://infinitle.com/assets/img/ghost-logo.svg?v=20261231" '
              'alt="" width="44" height="36" style="width:44px;height:36px;object-fit:cover;'
              'border-radius:10px;background:#000;vertical-align:middle">')
    for _base, _dirs, _files in _os.walk(root):
        _dirs[:] = [d for d in _dirs if d not in (".git", ".github", "notrack", "node_modules")]
        for _name in _files:
            if not _name.endswith(".html"):
                continue
            _fp = _os.path.join(_base, _name)
            _h = open(_fp, encoding="utf-8", errors="replace").read()
            _nh = _re.sub(r'<picture>(?:(?!</picture>).)*?(?:brand-logo|infinitle-badger)(?:(?!</picture>).)*?</picture>', '', _h, flags=_re.S | _re.I)
            _nh = _re.sub(r'<img[^>]*class="[^"]*brand-logo[^"]*"[^>]*>', '', _nh, flags=_re.I)
            _nh = _re.sub(r'<img[^>]*infinitle-badger[^>]*>', '', _nh, flags=_re.I)
            _nh = _re.sub(r'<source[^>]*infinitle-badger[^>]*>', '', _nh, flags=_re.I)
            _nh = _re.sub(r'(<div class="f-net-h">)<svg.*?</svg>', lambda m: m.group(1) + _ghost, _nh, flags=_re.S | _re.I)
            _nh = _nh.replace('infinitle-agent-widget.css?v=20261227-mobile1', 'infinitle-agent-widget.css?v=20261231-ghost2')
            _nh = _nh.replace('infinitle-agent-widget.css?v=20261231-ghost&', 'infinitle-agent-widget.css?v=20261231-ghost2&')
            _nh = _nh.replace('infinitle-agent-widget.js?v=20261227-r6', 'infinitle-agent-widget.js?v=20261231-ghost2')
            _nh = _nh.replace('infinitle-agent-widget.js?v=20261231-ghost"', 'infinitle-agent-widget.js?v=20261231-ghost2"')
            if _nh != _h:
                open(_fp, "w", encoding="utf-8").write(_nh)

LOGO_PICTURE = ""  # Perez 2026-12-31: old top-left logo simply removed; text brand remains

INF_LOGO = ('<img class="ghost-logo" src="https://infinitle.com/assets/img/ghost-logo.svg?v=20261231" alt="" width="44" height="36" style="width:44px;height:36px;object-fit:cover;border-radius:10px;background:#000;vertical-align:middle">')  # Ghost replaces old infinity mark

NETWORK = [
    ("infinitle.com", "The network hub", "مركز الشبكة"),
    ("dubaiite.com", "UAE heritage, identity & future (flagship)", "تراث الإمارات وهويتها ومستقبلها (الموقع الرائد)"),
    ("internationalschools.ae", "International schools", "المدارس الدولية"),
    ("gulfproperty.ae", "Property & communities", "العقارات والمجمعات"),
    ("finedining.ae", "Fine dining & lounges", "المطاعم الفاخرة"),
    ("uaefz.ae", "UAE free zones", "المناطق الحرة"),
    ("antiaging.ae", "Aesthetic & longevity clinics", "عيادات التجميل وطول العمر"),
    ("surgeons.ae", "Hospitals & health insurance", "المستشفيات والتأمين الصحي"),
    ("oldmoney.ae", "Old money & quiet luxury style", "أناقة الفخامة الهادئة"),
    ("elites.ae", "Private & luxury services", "الخدمات الخاصة والفاخرة"),
    ("dubaimesh.com", "Dubai neighbourhoods", "أحياء دبي"),
    ("dubaiboutiques.com", "Dubai boutiques", "بوتيكات دبي"),
    ("dubaiguidelines.com", "Dubai rules & etiquette", "قواعد دبي وآدابها"),
    ("robos.ae", "Robotics in the UAE", "الروبوتات في الإمارات"),
    ("embodied.ae", "Embodied AI & humanoids", "الذكاء الاصطناعي المجسّد"),
    ("synth.ae", "Lab-grown diamonds", "الألماس المزروع مخبرياً"),
    ("ai1.ae", "UAE AI index", "مؤشر الذكاء الاصطناعي"),
    ("arabcamelracing.com", "Camel racing", "سباقات الهجن"),
    ("middleeastagent.com", "Middle East country guides", "أدلة دول الشرق الأوسط"),
]

SITES = {
    "dubaiite.com": dict(id="dubaiite", brand="Dubaiite<span>.com</span>", accent="#7C1D1D", ink="#591414", soft="#F9EBEB", en="Flagship independent publication of the Infinitle network on UAE heritage, multicultural Dubaiite identity, and Dubai's future vision.", ar="الموقع الرائد المستقل في شبكة Infinitle حول تراث الإمارات والهوية متعددة الثقافات ورؤية دبي المستقبلية."),
    "internationalschools.ae": dict(id="internationalschools", brand="InternationalSchools<span>.ae</span>", accent="#1F4E8C", ink="#163A6B", soft="#E8EFF8", en="Independent directory of international schools across the UAE, with official inspection ratings, curricula and fee ranges.", ar="دليل مستقل للمدارس الدولية في الإمارات مع التقييمات الرسمية والمناهج ونطاقات الرسوم."),
    "gulfproperty.ae": dict(id="gulfproperty", brand="GulfProperty<span>.ae</span>", accent="#2E6E73", ink="#215357", soft="#E6F1F1", en="Independent directory of new property developments and master communities across the GCC.", ar="دليل مستقل للمشاريع العقارية الجديدة والمجمعات السكنية في دول الخليج."),
    "finedining.ae": dict(id="finedining", brand="FineDining<span>.ae</span>", accent="#8A5A2B", ink="#6B441F", soft="#F6EEE4", en="Independent, sourced guide to fine dining restaurants, lounges and culinary destinations across the UAE.", ar="دليل مستقل وموثّق لأرقى المطاعم الفاخرة والصالات في دولة الإمارات."),
    "uaefz.ae": dict(id="uaefz", brand="UAEFZ<span>.ae</span>", accent="#0F6F78", ink="#0B565D", soft="#E4F2F3", en="Independent guide comparing UAE free zones, setup costs, visas and licensing authorities.", ar="دليل مستقل لمقارنة المناطق الحرة في الإمارات وتكاليف التأسيس والتأشيرات والجهات المرخّصة."),
    "antiaging.ae": dict(id="antiaging", brand="AntiAging<span>.ae</span>", accent="#A85A62", ink="#834249", soft="#F8EBEC", en="Independent directory of licensed aesthetic, dermatology and longevity clinics across the UAE.", ar="دليل مستقل لعيادات التجميل والأمراض الجلدية وطول العمر المرخّصة في الإمارات."),
    "surgeons.ae": dict(id="surgeons", brand="Surgeons<span>.ae</span>", accent="#0B7285", ink="#085665", soft="#E3F2F5", en="Independent directory of licensed hospitals, surgical centres and health insurance guides in the UAE.", ar="دليل مستقل للمستشفيات والمراكز الجراحية المرخّصة ودليل التأمين الصحي في الإمارات."),
    "oldmoney.ae": dict(id="oldmoney", brand="OldMoney<span>.ae</span>", accent="#4F5D3A", ink="#3B462B", soft="#EEF1E8", en="Independent guide to quiet luxury, refined tailoring, fabrics and timeless style in the UAE.", ar="دليل مستقل لأناقة الفخامة الهادئة والأقمشة والتنسيق الكلاسيكي في دولة الإمارات."),
    "elites.ae": dict(id="elites", brand="Elites<span>.ae</span>", accent="#8A6A2F", ink="#6A5021", soft="#F5EFE2", en="Independent guide to private aviation, superyachts, wealth management, prime property and luxury services in the UAE.", ar="دليل مستقل للطيران الخاص واليخوت الفاخرة وإدارة الثروات والعقارات الفاخرة في الإمارات."),
    "dubaimesh.com": dict(id="dubaimesh", brand="DubaiMesh<span>.com</span>", accent="#B8501F", ink="#8F3C16", soft="#F9ECE5", en="Independent Dubai neighbourhood guide covering districts, Metro connectivity, livability and the 20-minute city. Not official or government-affiliated.", ar="دليل مستقل لأحياء دبي يغطي المناطق والربط بالمترو وجودة الحياة ومفهوم مدينة الـ20 دقيقة. غير رسمي وغير تابع لأي جهة حكومية."),
    "dubaiboutiques.com": dict(id="dubaiboutiques", brand="DubaiBoutiques<span>.com</span>", accent="#96344B", ink="#752639", soft="#F7E9ED", en="Independent curated guide to Dubai's independent fashion, fragrance, homeware and concept boutiques.", ar="دليل مستقل ومنتقى للبوتيكات المستقلة والمصممين في دبي."),
    "dubaiguidelines.com": dict(id="dubaiguidelines", brand="DubaiGuidelines<span>.com</span>", accent="#0F6E8C", ink="#0B5870", soft="#E6F2F6", en="Independent, source-cited guide to everyday rules, laws and etiquette in Dubai.", ar="دليل مستقل وموثّق المصادر للقواعد اليومية والقوانين والآداب في دبي."),
    "robos.ae": dict(id="robos", brand="Robos<span>.ae</span>", accent="#B35C0A", ink="#8A4506", soft="#FBEFDF", en="Independent UAE robotics and autonomous systems intelligence hub covering companies, research, policy and events.", ar="منصة مستقلة لمتابعة قطاع الروبوتات والأنظمة ذاتية القيادة في الإمارات."),
    "embodied.ae": dict(id="embodied", brand="Embodied<span>.ae</span>", accent="#A61E55", ink="#801641", soft="#F8E8EF", en="Independent UAE embodied AI and humanoid robotics hub tracking companies, deployments and research.", ar="منصة مستقلة للذكاء الاصطناعي المجسّد والروبوتات البشرية في دولة الإمارات."),
    "synth.ae": dict(id="synth", brand="Synth<span>.ae</span>", accent="#0E7490", ink="#0A5970", soft="#E4F2F6", en="Independent UAE guide to lab-grown diamonds, certification standards and vetted jewellers.", ar="دليل مستقل للألماس المزروع مخبرياً ومعايير الشهادات والمتاجر الموثّقة في الإمارات."),
    "ai1.ae": dict(id="ai1", brand="AI1<span>.ae</span>", accent="#4338CA", ink="#332A9E", soft="#ECEBFA", en="Independent UAE Artificial Intelligence index covering companies, models, national strategy, regulation and events.", ar="مؤشر مستقل للذكاء الاصطناعي في الإمارات يغطي الشركات والنماذج والاستراتيجية والتنظيم والفعاليات."),
    "arabcamelracing.com": dict(id="arabcamelracing", brand="ArabCamelRacing<span>.com</span>", accent="#8C6239", ink="#6B4A2A", soft="#F5EEE6", en="Independent guide to Middle East camel racing festivals, tracks, rules, countries and heritage.", ar="دليل مستقل لمهرجانات ومضامير وقواعد وتراث سباقات الهجن في الشرق الأوسط."),
}

TILE_ICONS = [
    '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2L2 7l10 5 10-5-10-5z"/><path d="M2 17l10 5 10-5M2 12l10 5 10-5"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z"/><path d="M9 12l2 2 4-4"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
]
PILLAR_ICONS = [
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z"/><path d="M9 12l2 2 4-4"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
]

UI = {
    "en": dict(
        lang="en", dir="ltr", other="ar", other_label="العربية", other_hreflang="ar",
        skip="Skip to content", menu="Menu",
        eyebrow="Independent guide · Infinitle network",
        search_ph="Filter sections & guides on this site…", search_btn="Search",
        cat_eyebrow="Explore", cat_h="Main sections & categories", cat_p="Browse structured sections and reference pages.",
        feat_eyebrow="Highlights", feat_h="Featured guides & pages", feat_p="Direct access to key pages and guides.",
        about_eyebrow="About this site", about_h="Independent, source-cited & part of Infinitle",
        pillars=[("Source-cited", "Compiled from public registries, official portals and named references — see About & Data for scope."),
                 ("Independent editorial", "Not official, not government-affiliated, and no paid rankings."),
                 ("Connected network", "Part of the 19-site Infinitle network, searchable with Infinitle Agent.")],
        about_link="About & sources",
        net_eyebrow="Infinitle network", net_h="Explore the Infinitle network", net_p="Independent guides across the UAE and the Gulf, all searchable with Infinitle Agent.",
        foot_net="Part of the Infinitle network",
        foot_links=[("About", "about.html"), ("Privacy", "privacy.html"), ("Sitemap", "sitemap.html"), ("Contact", "contact.html")],
    ),
    "ar": dict(
        lang="ar", dir="rtl", other="en", other_label="English", other_hreflang="en",
        skip="تخطَّ إلى المحتوى", menu="القائمة",
        eyebrow="دليل مستقل · شبكة Infinitle",
        search_ph="ابحث في أقسام وأدلة هذا الموقع…", search_btn="بحث",
        cat_eyebrow="استكشف", cat_h="الأقسام والتصنيفات الرئيسية", cat_p="تصفّح الأقسام الموثّقة والأدلة المنظّمة.",
        feat_eyebrow="مختارات", feat_h="أبرز الأدلة والصفحات", feat_p="وصول مباشر إلى أهم الصفحات والموضوعات الموثّقة.",
        about_eyebrow="عن هذا الموقع", about_h="مستقل وموثّق المصادر ضمن شبكة Infinitle",
        pillars=[("موثّق المصادر", "مبني على السجلات العامة والبوابات الرسمية والمراجع المذكورة — راجع صفحة البيانات للنطاق والمنهجية."),
                 ("استقلالية تحريرية", "غير رسمي وغير تابع لأي جهة حكومية ودون تصنيفات مدفوعة."),
                 ("شبكة متكاملة", "جزء من شبكة Infinitle المكوّنة من 19 موقعاً، قابلة للبحث عبر Infinitle Agent.")],
        about_link="عن الموقع والمصادر",
        net_eyebrow="شبكة Infinitle", net_h="استكشف شبكة Infinitle", net_p="أدلة مستقلة في الإمارات والخليج، يمكن البحث فيها جميعاً عبر Infinitle Agent.",
        foot_net="جزء من شبكة Infinitle",
        foot_links=[("عن الموقع", "about.html"), ("الخصوصية", "privacy.html"), ("خريطة الموقع", "sitemap.html"), ("اتصل بنا", "contact.html")],
    ),
    "fr": dict(
        lang="fr", dir="ltr", other="en", other_label="English", other_hreflang="en",
        skip="Aller au contenu", menu="Menu",
        eyebrow="Guide indépendant · Réseau Infinitle",
        flagship="Publication phare · Réseau Infinitle",
        search_ph="Rechercher des guides et catégories sur ce site…", search_btn="Rechercher",
        cat_eyebrow="Explorer", cat_h="Catégories et sections", cat_p="Parcourez les catégories vérifiées et les guides structurés.",
        feat_eyebrow="Sélection", feat_h="Guides et pages clés", feat_p="Accès direct aux pages et références les plus consultées.",
        about_eyebrow="À propos de ce site", about_h="Indépendant et sourcé au sein du réseau Infinitle",
        pillars=[("Sources primaires", "Fondé sur les portails officiels, registres et sources directes."),
                 ("Indépendance éditoriale", "Non officiel, sans affiliation gouvernementale et sans classements payants."),
                 ("Réseau intégré", "Membre du réseau Infinitle de 19 sites, consultable via Infinitle Agent.")],
        about_link="À propos & sources",
        net_eyebrow="Réseau Infinitle", net_h="Explorer le réseau Infinitle", net_p="Guides indépendants aux Émirats et dans le Golfe, tous consultables via Infinitle Agent.",
        foot_net="Membre du réseau Infinitle",
        foot_links=[("À propos", "about.html"), ("Confidentialité", "privacy.html"), ("Plan du site", "sitemap.html"), ("Contact", "contact.html")],
        pc_label="Crédits photo", adv_label="Annoncer avec nous",
        data_nav="Données",
    ),
    "tr": dict(
        lang="tr", dir="ltr", other="en", other_label="English", other_hreflang="en",
        skip="İçeriğe geç", menu="Menü",
        eyebrow="Bağımsız rehber · Infinitle ağı",
        flagship="Amiral gemisi yayın · Infinitle ağı",
        search_ph="Bu sitedeki rehber ve kategorilerde ara…", search_btn="Ara",
        cat_eyebrow="Keşfet", cat_h="Kategoriler ve bölümler", cat_p="Doğrulanmış kategorilere ve yapılandırılmış rehberlere göz atın.",
        feat_eyebrow="Öne çıkanlar", feat_h="Temel rehberler ve sayfalar", feat_p="En çok okunan doğrulanmış sayfalara doğrudan erişim.",
        about_eyebrow="Bu site hakkında", about_h="Infinitle ağı içinde bağımsız ve kaynaklı",
        pillars=[("Birincil kaynaklar", "Resmi portallar, siciller ve doğrudan birincil kaynaklara dayanır."),
                 ("Editoryal bağımsızlık", "Resmi değildir, devlet bağlantısı yoktur ve ücretli sıralama içermez."),
                 ("Birleşik ağ", "Infinitle Agent ile aranabilen 19 sitelik Infinitle ağının parçasıdır.")],
        about_link="Hakkında ve kaynaklar",
        net_eyebrow="Infinitle Ağı", net_h="Infinitle ağını keşfedin", net_p="BAE ve Körfez genelinde bağımsız rehberler; tümü Infinitle Agent üzerinden aranabilir.",
        foot_net="Infinitle ağının parçası",
        foot_links=[("Hakkında", "about.html"), ("Gizlilik", "privacy.html"), ("Site Haritası", "sitemap.html"), ("İletişim", "contact.html")],
        pc_label="Fotoğraf kaynakları", adv_label="Reklam verin",
        data_nav="Veriler",
    ),
    "ckb": dict(
        lang="ckb", dir="rtl", other="en", other_label="English", other_hreflang="en",
        skip="بازدان بۆ ناوەڕۆک", menu="پێڕست",
        eyebrow="ڕێنمایی سەربەخۆ · تۆڕی Infinitle",
        flagship="بڵاوکراوەی سەرەکی · تۆڕی Infinitle",
        search_ph="لە ڕێنمایی و پۆلێنەکانی ئەم ماڵپەڕە بگەڕێ…", search_btn="گەڕان",
        cat_eyebrow="گەڕان", cat_h="پۆلێن و بەشەکان", cat_p="پۆلێنە پشتڕاستکراوەکان و ڕێنماییە ڕێکخراوەکان ببینە.",
        feat_eyebrow="هەڵبژێردراو", feat_h="ڕێنمایی و پەڕە سەرەکییەکان", feat_p="گەیشتنی ڕاستەوخۆ بە گرنگترین پەڕە پشتڕاستکراوەکان.",
        about_eyebrow="دەربارەی ئەم ماڵپەڕە", about_h="سەربەخۆ و پشتبەستوو بە سەرچاوە لە تۆڕی Infinitle",
        pillars=[("سەرچاوەی فەرمی", "بنیادنراو لەسەر دەروازە فەرمییەکان، تۆمارەکان و سەرچاوە سەرەکییەکان."),
                 ("سەربەخۆیی سەرنووسەری", "نافەرمی، بێ پەیوەندی بە حکومەت و بێ ڕیزبەندی پارەدار."),
                 ("تۆڕی یەکگرتوو", "بەشێک لە تۆڕی ١٩ ماڵپەڕی Infinitle، گەڕانی تێدا دەکرێت لە ڕێگەی Infinitle Agent.")],
        about_link="دەربارە و سەرچاوەکان",
        net_eyebrow="تۆڕی Infinitle", net_h="تۆڕی Infinitle بدۆزەرەوە", net_p="ڕێنمایی سەربەخۆ لە ئیمارات و کەنداو، هەموویان لە ڕێگەی Infinitle Agent دەگەڕێن.",
        foot_net="بەشێک لە تۆڕی Infinitle",
        foot_links=[("دەربارە", "about.html"), ("تایبەتمەندی", "privacy.html"), ("نەخشەی ماڵپەڕ", "sitemap.html"), ("پەیوەندی", "contact.html")],
        pc_label="سەرچاوەی وێنەکان", adv_label="ڕیکلاممان لەگەڵ بکە",
        data_nav="داتا",
    ),
}

LANGS_ORDER = [
    ("en", "EN", "English"),
    ("ar", "عربي", "العربية"),
    ("fr", "FR", "Français"),
    ("tr", "TR", "Türkçe"),
    ("ckb", "کوردی", "کوردی (سۆرانی)"),
]

NET_SUBTITLES = {
    "fr": {
        "infinitle.com": "Portail du réseau Infinitle",
        "dubaiite.com": "Culture & vie à Dubaï",
        "elites.ae": "Services privés & luxe aux Émirats",
        "internationalschools.ae": "Écoles internationales aux Émirats",
        "gulfproperty.ae": "Immobilier dans le Golfe",
        "finedining.ae": "Haute gastronomie aux Émirats",
        "uaefz.ae": "Zones franches des Émirats",
        "antiaging.ae": "Longévité & bien-être",
        "surgeons.ae": "Chirurgie & spécialistes",
        "oldmoney.ae": "Patrimoine & art de vivre",
        "dubaimesh.com": "Réseaux & infrastructure Dubaï",
        "dubaiboutiques.com": "Boutiques indépendantes à Dubaï",
        "dubaiguidelines.com": "Règles & démarches à Dubaï",
        "robos.ae": "Robotique aux Émirats",
        "embodied.ae": "IA incarnée & systèmes autonomes",
        "synth.ae": "Médias synthétiques & IA",
        "ai1.ae": "Intelligence artificielle aux Émirats",
        "arabcamelracing.com": "Courses de chameaux du Golfe",
        "middleeastagent.com": "Guides vérifiés de 12 pays MENA",
    },
    "tr": {
        "infinitle.com": "Infinitle ağı merkezi",
        "dubaiite.com": "Dubai kültürü ve yaşamı",
        "elites.ae": "BAE özel ve lüks hizmetler",
        "internationalschools.ae": "BAE uluslararası okullar",
        "gulfproperty.ae": "Körfez gayrimenkul rehberi",
        "finedining.ae": "BAE fine dining rehberi",
        "uaefz.ae": "BAE serbest bölgeleri",
        "antiaging.ae": "Uzun yaşam ve sağlık",
        "surgeons.ae": "Cerrahi ve uzmanlar",
        "oldmoney.ae": "Miras ve yaşam tarzı",
        "dubaimesh.com": "Dubai ağ ve altyapı",
        "dubaiboutiques.com": "Dubai bağımsız butikler",
        "dubaiguidelines.com": "Dubai kurallar ve rehberler",
        "robos.ae": "BAE robotik rehberi",
        "embodied.ae": "Fiziksel yapay zeka",
        "synth.ae": "Sentetik medya ve yapay zeka",
        "ai1.ae": "BAE yapay zeka ekosistemi",
        "arabcamelracing.com": "Arap deve yarışları",
        "middleeastagent.com": "12 Orta Doğu ülkesi rehberi",
    },
    "ckb": {
        "infinitle.com": "ناوەندی تۆڕی Infinitle",
        "dubaiite.com": "کولتوور و ژیانی دوبەی",
        "elites.ae": "خزمەتگوزاری تایبەت و لوکس لە ئیمارات",
        "internationalschools.ae": "قوتابخانە نێودەوڵەتییەکان لە ئیمارات",
        "gulfproperty.ae": "خانووبەرە لە کەنداو",
        "finedining.ae": "چێشتخانە بەناوبانگەکان لە ئیمارات",
        "uaefz.ae": "ناوچە ئازادەکانی ئیمارات",
        "antiaging.ae": "تەندروستی و درێژکردنەوەی تەمەن",
        "surgeons.ae": "نەشتەرگەری و پسپۆڕان",
        "oldmoney.ae": "میرات و شێوازی ژیان",
        "dubaimesh.com": "تۆڕ و ژێرخانی دوبەی",
        "dubaiboutiques.com": "فرۆشگا سەربەخۆکانی دوبەی",
        "dubaiguidelines.com": "ڕێسا و ڕێنماییەکانی دوبەی",
        "robos.ae": "ڕۆبۆتیک لە ئیمارات",
        "embodied.ae": "زیرەکی دەستکردی جەستەیی",
        "synth.ae": "میدیای دەستکرد و AI",
        "ai1.ae": "زیرەکی دەستکرد لە ئیمارات",
        "arabcamelracing.com": "پێشبڕکێی وشتر لە کەنداو",
        "middleeastagent.com": "ڕێنمایی ١٢ وڵاتی ڕۆژهەڵاتی ناوەڕاست",
    },
}


def detect_domain():
    cname = os.path.join(ROOT, "CNAME")
    if os.path.exists(cname):
        d = open(cname, encoding="utf-8").read().strip().lower().replace("www.", "")
        if d in SITES:
            return d
    env = os.environ.get("SITE_DOMAIN", "").strip().lower()
    if env in SITES:
        return env
    raise SystemExit("Could not detect site domain from CNAME or SITE_DOMAIN")

def dom_html(dom):
    i = dom.rfind(".")
    return E(dom[:i]) + "<wbr>" + E(dom[i:])


TILE_BASE = "https://infinitle.com/assets/tiles/"

SITE_POOLS = {
    "dubaiite.com": [
        "dubaiite-windtower", "dubaiite-abra", "dubaiite-motf", "dubaiite-etihad", "dubaiite-fort",
        "dubaiite-skyline", "dubaiite-creek", "dubaiite-dhow", "dubaiite-bastakiya", "dubaiite-motf2",
        "dxb-expo", "dxb-jumeirah-mosque", "dxb-al-fahidi", "dxb-burj-khalifa", "dxb-metro", "dxb-frame",
    ],
    "elites.ae": [
        "lux-u01", "lux-u13", "lux-u12", "lux-u16", "lux-u03", "lux-u14", "lux-u04", "lux-u18",
        "lux-u07", "lux-u09", "lux-u10", "lux-hotel-lobby", "lux-resort", "lux-u11", "lux-u08",
        "lux-u02", "lux-u17", "lux-private-jet", "lux-yacht-dubai", "dxb-u03", "lux-u05", "lux-u06",
        "lux-u15", "lux-u20",
    ],
    "oldmoney.ae": [
        "lux-u18", "lux-u16", "lux-u17", "lux-tailoring", "lux-u15", "lux-u04", "lux-u09", "lux-u10",
        "lux-u11", "lux-hotel-lobby", "lux-u07", "lux-u08", "lux-u03", "lux-u01", "lux-u13", "lux-u12",
        "lux-resort", "lux-u05", "lux-u06", "lux-u20", "btq-u02", "btq-u09", "btq-u10", "btq-u12",
    ],
    "finedining.ae": [
        "dine-u08", "dine-u09", "dine-u11", "dine-u15", "dine-u16", "dine-u01", "dine-u07", "dine-u06",
        "dine-u02", "dine-u14", "dine-u12", "dine-u13", "dine-steak", "dine-arabic-feast", "dine-dessert",
        "dine-u04", "dine-u03", "dine-coffee",
    ],
    "gulfproperty.ae": [
        "prop-u01", "prop-u03", "prop-u05", "prop-u02", "prop-u04", "prop-doha", "prop-riyadh",
        "dxb-u02", "dxb-u03", "dxb-u04", "lux-u01", "lux-u02", "lux-u04", "fz-difc", "fz-adgm", "fz-u01",
    ],
    "internationalschools.ae": [
        "edu-campus", "edu-u08", "edu-u02", "edu-classroom", "edu-u01", "edu-u03", "edu-u04", "edu-u06",
        "edu-u07", "edu-sports", "edu-u05", "edu-u09", "edu-u10", "edu-u11", "edu-u12", "edu-u13", "edu-u14",
    ],
    "antiaging.ae": [
        "med-u04", "med-u07", "med-lab", "med-u06", "med-u05", "med-u08", "med-u09", "med-u10",
        "lux-u03", "lux-u04", "lux-u05", "lux-u07", "lux-u08", "lux-u10", "lux-u11", "lux-hotel-lobby",
        "fz-office", "fz-u02", "fz-u05", "btq-u01", "btq-u03", "btq-u10", "lux-resort", "dxb-u01",
    ],
    "surgeons.ae": [
        "med-u06", "med-u09", "med-u07", "med-lab", "med-u04", "med-u05", "med-u10", "med-u08",
        "fz-office", "fz-u01", "fz-u02", "fz-u03", "fz-u05", "lux-u03", "lux-u04", "lux-u08",
        "lux-u10", "lux-u11", "dxb-u01", "dxb-u02", "prop-u02", "fz-adgm", "fz-difc", "lux-hotel-lobby",
    ],
    "robos.ae": [
        "tech-robot-arm", "tech-u01", "tech-drone", "tech-autonomous", "tech-u03", "tech-circuit",
        "tech-datacenter", "fz-u01", "fz-u03", "fz-u05", "dxb-u03", "dxb-u08", "edu-u06",
    ],
    "embodied.ae": [
        "tech-u01", "tech-u03", "tech-robot-arm", "tech-autonomous", "tech-drone", "tech-datacenter",
        "tech-circuit", "fz-u01", "fz-u03", "fz-u05", "dxb-u03", "dxb-u08", "edu-u06",
    ],
    "synth.ae": [
        "dia-u02", "dia-ring", "dia-u01", "dia-u04", "dia-u05", "dia-u08", "dia-u03", "dia-u07", "dia-gold-souk",
    ],
    "ai1.ae": [
        "tech-datacenter", "tech-circuit", "tech-u01", "tech-autonomous", "tech-robot-arm", "tech-drone",
        "tech-u03", "fz-u01", "fz-u03", "fz-u05", "dxb-u03", "edu-u06",
    ],
    "arabcamelracing.com": [
        "cam-racing", "cam-portrait", "cam-dunes", "cam-u02", "lux-resort", "dxb-al-fahidi",
        "dxb-u05", "dxb-u06", "dxb-creek", "dxb-burj-khalifa",
    ],
    "uaefz.ae": [
        "fz-difc", "fz-u01", "fz-skyscrapers", "fz-adgm", "fz-port", "fz-office", "fz-airport",
        "fz-u02", "fz-u03", "fz-u04", "fz-u05", "prop-u02", "prop-u03", "dxb-u02", "dxb-u04",
    ],
    "dubaiboutiques.com": [
        "btq-u07", "btq-u02", "btq-u03", "btq-mall-dubai", "btq-u10", "btq-u09", "btq-u12",
        "btq-u01", "btq-u04", "btq-u05", "btq-u06", "btq-u11", "btq-u13", "btq-abaya-fabric",
    ],
    "dubaimesh.com": [
        "dxb-u02", "dxb-u03", "dxb-jbr", "dxb-creek", "dxb-al-fahidi", "dxb-canal", "dxb-kite-beach",
        "dxb-u01", "dxb-u04", "dxb-frame", "dxb-expo", "dxb-metro", "dxb-jumeirah-mosque",
        "dxb-burj-khalifa", "dxb-u05", "dxb-u06", "dxb-u07", "dxb-u08", "dxb-u09",
        "prop-u01", "prop-u03", "prop-u05", "fz-difc", "btq-mall-dubai",
    ],
    "dubaiguidelines.com": [
        "dxb-u01", "dxb-metro", "dxb-u02", "dxb-kite-beach", "dxb-jumeirah-mosque", "dxb-al-fahidi",
        "dxb-creek", "dxb-jbr", "dxb-frame", "dxb-canal", "dxb-expo", "dxb-burj-khalifa",
        "dxb-u03", "dxb-u04", "dxb-u05", "dxb-u06", "dxb-u07", "dxb-u08", "dxb-u09",
        "prop-u01", "prop-u03", "fz-difc", "fz-airport", "btq-mall-dubai",
    ],
}

NET_SITE_PHOTO = {
    "infinitle.com": "dxb-u03",
    "dubaiite.com": "dubaiite-motf",
    "internationalschools.ae": "edu-campus",
    "gulfproperty.ae": "prop-u01",
    "finedining.ae": "dine-u08",
    "uaefz.ae": "fz-difc",
    "antiaging.ae": "med-u04",
    "surgeons.ae": "med-u06",
    "oldmoney.ae": "lux-u18",
    "elites.ae": "lux-u01",
    "dubaimesh.com": "dxb-u02",
    "dubaiboutiques.com": "btq-u07",
    "dubaiguidelines.com": "dxb-u01",
    "robos.ae": "tech-robot-arm",
    "embodied.ae": "tech-u01",
    "synth.ae": "dia-u02",
    "ai1.ae": "tech-datacenter",
    "arabcamelracing.com": "cam-racing",
    "middleeastagent.com": "dxb-u03",
}

KW_PHOTOS = [
    (("yacht", "marina", "يخت", "مارينا"), ("lux-u01", "lux-yacht-dubai", "prop-u03")),
    (("aviation", "jet", "flight", "airport", "طيران", "مطار"), ("lux-u13", "lux-private-jet", "fz-airport")),
    (("supercar", "car", "auto", "vehicle", "سيار"), ("lux-u12", "lux-u14", "tech-autonomous")),
    (("watch", "horolog", "timepiece", "ساع"), ("lux-u16", "lux-u15", "lux-u20")),
    (("tailor", "suit", "menswear", "fabric", "outfit", "style", "بدل", "أقمش"), ("lux-u18", "lux-u17", "lux-tailoring", "btq-u09")),
    (("penthouse", "villa", "estate", "property", "عقار", "فلل"), ("prop-u01", "lux-u04", "prop-u05")),
    (("hotel", "concierge", "resort", "hospitality", "فندق", "منتجع"), ("lux-u07", "lux-u09", "lux-hotel-lobby", "lux-resort")),
    (("steak", "grill", "meat", "wagyu", "ستيك"), ("dine-u11", "dine-u15", "dine-steak", "dine-u12")),
    (("coffee", "cafe", "tea", "قهو", "شاي"), ("dine-u01", "dine-u03", "dine-coffee")),
    (("dessert", "pastry", "sweet", "حلو"), ("dine-dessert", "dine-u04", "dine-u09")),
    (("arabic", "mezze", "emirate", "middle east", "عرب"), ("dine-arabic-feast", "dine-u01", "dine-u06")),
    (("seafood", "oyster", "sushi", "fish", "بحر"), ("dine-u07", "dine-u14", "dine-u16")),
    (("metro", "transit", "road", "drive", "مترو", "مرور"), ("dxb-metro", "fz-skyscrapers")),
    (("creek", "abra", "old dubai", "خور"), ("dxb-creek", "dxb-al-fahidi")),
    (("beach", "jbr", "palm", "coast", "شاطئ", "نخلة"), ("dxb-jbr", "dxb-kite-beach", "prop-u01")),
    (("mosque", "ramadan", "culture", "etiquette", "heritage", "رمضان", "تراث", "ثقاف"), ("dxb-jumeirah-mosque", "dxb-al-fahidi")),
    (("difc", "finance", "wealth", "family office", "common-law", "مالي"), ("fz-difc", "fz-u01", "fz-adgm")),
    (("port", "warehouse", "logistic", "jebel ali", "ميناء", "مستودع"), ("fz-port", "fz-airport")),
    (("doha", "qatar", "قطر", "الدوح"), ("prop-doha",)),
    (("riyadh", "saudi", "السعود", "الرياض"), ("prop-riyadh",)),
    (("abu dhabi", "أبوظبي"), ("fz-adgm", "prop-u02")),
    (("library", "book", "مكتب"), ("edu-u02", "edu-u01", "edu-u04")),
    (("classroom", "curriculum", "course", "فصل", "منهج"), ("edu-classroom", "edu-u03", "edu-u06")),
    (("sport", "track", "رياض"), ("edu-sports",)),
    (("hospital", "emergency", "surgery", "surgeon", "مستشف", "جراح"), ("med-u06", "med-u09", "med-u05")),
    (("clinic", "dental", "procedure", "عياد", "إجراء"), ("med-u07", "med-u04", "med-lab")),
    (("lab", "research", "مختبر", "أبحاث"), ("med-lab", "tech-datacenter")),
    (("humanoid", "embodied", "بشر", "مجسد"), ("tech-u01", "tech-u03")),
    (("drone", "delivery", "طائرة مسيرة", "توصيل"), ("tech-drone",)),
    (("robot", "روبوت"), ("tech-robot-arm", "tech-u01", "tech-u03")),
    (("model", "index", "data", "compute", "بيانات", "مؤشر"), ("tech-datacenter", "tech-circuit")),
    (("diamond", "jewel", "ring", "gem", "ألماس", "مجوهرات"), ("dia-u02", "dia-ring", "dia-u01", "dia-u05", "dia-gold-souk")),
    (("perfume", "oud", "fragrance", "عطر", "عود"), ("btq-u03", "btq-u01", "btq-u04", "btq-u06")),
    (("handbag", "leather", "bag", "حقيب", "جلد"), ("btq-u02", "btq-u05")),
    (("mall", "shopping", "مول", "تسوق"), ("btq-mall-dubai", "btq-u13")),
    (("abaya", "modest", "fashion", "designer", "عباي", "أزياء"), ("btq-u07", "btq-u10", "btq-abaya-fabric", "btq-u12")),
    (("camel", "race", "festival", "track", "هجن", "سباق"), ("cam-racing", "cam-portrait", "cam-u02", "cam-dunes")),
    (("desert", "dune", "صحراء"), ("cam-dunes", "lux-resort")),
]

def pick_photo(domain, text, used):
    pool = SITE_POOLS.get(domain) or SITE_POOLS["dubaiguidelines.com"]
    pool_set = set(pool)
    low = (text or "").lower()
    # 1. Try keyword match strictly within this site's curated pool
    for kws, slugs in KW_PHOTOS:
        if any(k in low for k in kws):
            for sl in slugs:
                if sl in pool_set and sl not in used:
                    used.add(sl)
                    return sl
    # 2. Next unused slug in the site's own curated pool
    for sl in pool:
        if sl not in used:
            used.add(sl)
            return sl
    # 3. Wrap around deterministically if page has more tiles than pool
    idx = len(used) % len(pool)
    return pool[idx]

def build_directory_photo_js(domain, lang):
    pool = SITE_POOLS.get(domain) or SITE_POOLS["dubaiguidelines.com"]
    import json
    pool_js = json.dumps(pool)
    alt_prefix = "صورة توضيحية — " if lang == "ar" else "Editorial photo — "
    return (
        "<script>(function(){"
        f"var P={pool_js},B={json.dumps(TILE_BASE)},AP={json.dumps(alt_prefix)};"
        "function dec(){"
        "var root=document.getElementById('directory')||document.querySelector('main');"
        "if(!root)return;"
        "var cards=root.querySelectorAll('.card,.pcard,.gcard,.card-item,.dir-card,.venue-card,.school-card,.project-card,.clinic-card,.zone-card');"
        "for(var i=0;i<cards.length;i++){"
        "var el=cards[i];"
        "if(el.querySelector('img')||el.dataset.infPhoto)continue;"
        "el.dataset.infPhoto='1';"
        "var h=el.querySelector('h2,h3,h4,.name,.title');"
        "var alt=AP+(h?h.textContent.trim().slice(0,80):document.title.slice(0,60));"
        "var sp=document.createElement('span');sp.className='card-media';"
        "var im=document.createElement('img');im.src=B+P[i%P.length]+'.webp';im.alt=alt;im.width=600;im.height=400;im.loading='lazy';im.decoding='async';"
        "sp.appendChild(im);el.insertBefore(sp,el.firstChild);"
        "}}"
        "if(document.readyState==='loading'){document.addEventListener('DOMContentLoaded',dec);}else{dec();}"
        "setTimeout(dec,400);setTimeout(dec,1500);"
        "var d=document.getElementById('directory');if(d&&window.MutationObserver){new MutationObserver(dec).observe(d,{childList:true,subtree:true});}"
        "})();</script>\n"
    )

def strip_tags(s):
    _s = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip()
    return re.sub(r"\s+([.,;:!?])", r"\1", _s)

def extract_head_seo(orig_html):
    m = re.search(r"<head[^>]*>(.*?)</head>", orig_html, re.S | re.I)
    if not m:
        return ""
    hd = m.group(1)
    hd = re.sub(r"<meta[^>]+charset=[^>]+>", "", hd, flags=re.I)
    hd = re.sub(r'<meta[^>]+name=["\']viewport["\'][^>]*>', "", hd, flags=re.I)
    hd = re.sub(r'<meta[^>]+name=["\']theme-color["\'][^>]*>', "", hd, flags=re.I)
    hd = re.sub(r"<title>.*?</title>", "", hd, flags=re.S | re.I)
    hd = re.sub(r'<link[^>]+fonts\.google[^>]*>', "", hd, flags=re.I)
    hd = re.sub(r'<link[^>]+fonts\.gstatic[^>]*>', "", hd, flags=re.I)
    hd = re.sub(r'<link[^>]+rel=["\']stylesheet["\'][^>]*>', "", hd, flags=re.I)
    hd = re.sub(r'<link[^>]+rel=["\'](?:icon|apple-touch-icon|shortcut icon)["\'][^>]*>', "", hd, flags=re.I)
    hd = re.sub(r"<style[^>]*>.*?</style>", "", hd, flags=re.S | re.I)
    # Remove any stray polybeing.com entry from JSON-LD
    hd = re.sub(r',?\s*\{\s*"@type"\s*:\s*"Organization"[^}]*polybeing\.com[^}]*\}', "", hd, flags=re.I)
    hd = re.sub(r'\[\s*,', '[', hd)
    return hd.strip()

def extract_nav(orig_html, lang):
    hm = re.search(r"<header[^>]*>(.*?)</header>", orig_html, re.S | re.I)
    if not hm:
        return []
    links = []
    seen = set()
    for m in re.finditer(r'<a\s+([^>]+)>(.*?)</a>', hm.group(1), re.S | re.I):
        attrs, inner = m.groups()
        hm2 = re.search(r'href=["\']([^"\']+)["\']', attrs, re.I)
        if not hm2:
            continue
        href = hm2.group(1).strip()
        if "brand" in attrs.lower() or "lang" in attrs.lower() or "skip" in attrs.lower():
            continue
        if href in ("/", "index.html", "./", "/ar/", "ar/", "ar/index.html", "../", "../index.html", "#main"):
            continue
        if href.startswith("http") or href.startswith("mailto:"):
            continue
        label = strip_tags(inner)
        label = re.sub(r"\s*0$", "", label).strip()  # clean Compare0 badge
        if not label or label in ("EN", "AR", "FR", "TR", "KU", "العربية", "عربي", "English", "Français", "Türkçe", "کوردی") or len(label) > 32:
            continue
        if href not in seen:
            seen.add(href)
            links.append((label, href))
        if len(links) >= 6:
            break
    return links

def extract_home_tiles(orig_html, lang):
    """Extract real category/section tiles and featured item tiles from the existing home page."""
    main_m = re.search(r"<main[^>]*>(.*?)</main>", orig_html, re.S | re.I)
    body = main_m.group(1) if main_m else orig_html
    # Remove any embedded network section / footer
    body = re.sub(r'<nav[^>]+class="[^"]*inf-net[^"]*"[^>]*>.*?</nav>', "", body, flags=re.S | re.I)

    h1_m = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S | re.I)
    h1 = strip_tags(h1_m.group(1)) if h1_m else ""
    lead_m = re.search(r'<p[^>]+class="[^"]*(?:lead|subtitle|hero-sub|intro)[^"]*"[^>]*>(.*?)</p>', body, re.S | re.I)
    if not lead_m:
        # First <p> inside hero or after h1
        hero_m = re.search(r"<h1[^>]*>.*?</h1>(.*?)</section>", body, re.S | re.I)
        if hero_m:
            lead_m = re.search(r"<p[^>]*>(.*?)</p>", hero_m.group(1), re.S | re.I)
    lead = strip_tags(lead_m.group(1)) if lead_m else ""
    if len(lead) > 260:
        lead = lead[:257].rsplit(" ", 1)[0] + "…"

    # Collect structured links/cards: <a class="tile|card|..." href="..."> or <article class="card">...<a href="...">
    items = []
    seen = set()

    def add_item(href, title, blurb="", tag="", count=""):
        href = href.strip()
        if not href or href.startswith(("#", "http", "mailto:", "javascript:")):
            return
        if href.lower().split("#")[0].split("?")[0].lstrip("./") in ("privacy.html", "disclaimer.html", "sitemap.html", "advertise.html", "notrack/", "contact.html", "about.html") or "notrack" in href.lower():
            return
        title = strip_tags(title)
        if not title or len(title) < 2 or len(title) > 95:
            return
        if href in seen:
            return
        seen.add(href)
        blurb = strip_tags(blurb)
        if len(blurb) > 160:
            blurb = blurb[:157].rsplit(" ", 1)[0] + "…"
        items.append(dict(href=href, title=title, blurb=blurb, tag=strip_tags(tag)[:36], count=strip_tags(count)[:12]))

    # Pattern 1: <a ... href="..."> containing <h3> or <h2>
    for m in re.finditer(r'<a\s+[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', body, re.S | re.I):
        href, inner = m.groups()
        hm = re.search(r"<h[234][^>]*>(.*?)</h[234]>", inner, re.S | re.I)
        if hm:
            pm = re.search(r"<p[^>]*>(.*?)</p>", inner, re.S | re.I)
            sm = re.search(r"<small[^>]*>(.*?)</small>", inner, re.S | re.I)
            cm = re.search(r'class="[^"]*count[^"]*"[^>]*>(.*?)<', inner, re.S | re.I)
            add_item(href, hm.group(1), (pm.group(1) if pm else (sm.group(1) if sm else "")), "", cm.group(1) if cm else "")

    # Pattern 2a: <article ...>...</article> (safe against nested divs)
    for m in re.finditer(r'<article\b[^>]*>(.*?)</article>', body, re.S | re.I):
        inner = m.group(1)
        am = re.search(r'<a\s+[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', inner, re.S | re.I)
        if not am:
            continue
        href = am.group(1)
        hm = re.search(r"<h[234][^>]*>(.*?)</h[234]>", inner, re.S | re.I)
        title = hm.group(1) if hm else am.group(2)
        pm = re.search(r"<p[^>]*>(.*?)</p>", inner, re.S | re.I)
        tm = re.search(r'class="[^"]*(?:tag|badge|pill|eyebrow|cat)[^"]*"[^>]*>(.*?)<', inner, re.S | re.I)
        add_item(href, title, pm.group(1) if pm else "", tm.group(1) if tm else "")

    # Pattern 2b: directory filter links like index.html?emirate=...#directory or index.html?country=...
    for m in re.finditer(r'<a\s+[^>]*href=["\'](index\.html\?[^"\']+)["\'][^>]*>(.*?)</a>', body, re.S | re.I):
        href, inner = m.groups()
        hm = re.search(r"<h[234][^>]*>(.*?)</h[234]>", inner, re.S | re.I)
        sm = re.search(r"<strong[^>]*>(.*?)</strong>", inner, re.S | re.I)
        title = hm.group(1) if hm else (sm.group(1) if sm else inner)
        pm = re.search(r"<p[^>]*>(.*?)</p>", inner, re.S | re.I)
        add_item(href, title, pm.group(1) if pm else "")

    # Pattern 2c: <div|li class="...card|tile...">
    for m in re.finditer(r'<(?:div|li)[^>]+class="[^"]*(?:card|tile|item|box|cat|sector|cluster|feature|guide|entry)[^"]*"[^>]*>(.*?)</(?:div|li)>', body, re.S | re.I):
        inner = m.group(1)
        am = re.search(r'<a\s+[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', inner, re.S | re.I)
        if not am:
            continue
        href = am.group(1)
        hm = re.search(r"<h[234][^>]*>(.*?)</h[234]>", inner, re.S | re.I)
        title = hm.group(1) if hm else am.group(2)
        pm = re.search(r"<p[^>]*>(.*?)</p>", inner, re.S | re.I)
        tm = re.search(r'class="[^"]*(?:tag|badge|pill|eyebrow|cat)[^"]*"[^>]*>(.*?)<', inner, re.S | re.I)
        add_item(href, title, pm.group(1) if pm else "", tm.group(1) if tm else "")

    # Fallback: any internal .html links in main if fewer than 4 items
    if len(items) < 6:
        for m in re.finditer(r'<a\s+[^>]*href=["\']([^"\']+\.html[^"\']*)["\'][^>]*>(.*?)</a>', orig_html, re.S | re.I):
            if m.group(1) not in ("index.html", "ar/index.html"):
                add_item(m.group(1), m.group(2))

    # Split into categories and featured/items without dropping any items (up to 24)
    if len(items) >= 10:
        cats = [x for x in items if x["href"].endswith("/index.html") or "/" not in x["href"]][:16]
        if len(cats) < 4:
            cats = items[:6]
        cat_hrefs = {x["href"] for x in cats}
        feats = [x for x in items if x["href"] not in cat_hrefs][:24]
    elif len(items) >= 4:
        cats = items if len(items) <= 6 else items[:6]
        feats = [] if len(items) <= 6 else items[6:24]
    else:
        cats = items
        feats = []

    return h1, lead, cats, feats

def strip_lang_prefix(rel_path):
    for lp in ("ar/", "fr/", "tr/", "ckb/"):
        if rel_path.startswith(lp):
            return rel_path[len(lp):]
    return rel_path

def lang_url_for(rel_path, target_lang):
    sub = strip_lang_prefix(rel_path)
    sub_url = "" if sub == "index.html" else sub
    if target_lang == "en":
        if os.path.exists(os.path.join(ROOT, sub)):
            return "/" + sub_url
        return "/"
    cand = f"{target_lang}/{sub}"
    if os.path.exists(os.path.join(ROOT, cand)):
        return f"/{target_lang}/" + sub_url
    return f"/{target_lang}/"

def build_hreflang_tags(domain, rel_path):
    sub = strip_lang_prefix(rel_path)
    sub_url = "" if sub == "index.html" else sub
    tags = []
    for lc, _, _ in LANGS_ORDER:
        href = f"https://{domain}/" + ("" if lc == "en" else f"{lc}/") + sub_url
        if lc == "en" or os.path.exists(os.path.join(ROOT, f"{lc}/{sub}")):
            tags.append(f'<link rel="alternate" hreflang="{lc}" href="{href}">')
    tags.append(f'<link rel="alternate" hreflang="x-default" href="https://{domain}/{sub_url}">')
    return "\n".join(tags)

def build_head(domain, cfg, lang, depth_root, title, seo_extra, rel_path="index.html"):
    t = UI[lang]
    r = "../" * depth_root
    tokens = f":root{{--accent:{cfg['accent']};--accent-ink:{cfg['ink']};--accent-soft:{cfg['soft']}}}"
    seo_clean = re.sub(r'<link[^>]+rel=["\']alternate["\'][^>]+hreflang=[^>]*>\s*', "", seo_extra, flags=re.I)
    seo_clean = re.sub(r'<script[^>]*infinitle-agent-widget[^>]*>.*?</script>\s*', "", seo_clean, flags=re.I | re.S)
    seo_clean = re.sub(r'<link[^>]*infinitle-agent-widget[^>]*>\s*', "", seo_clean, flags=re.I)
    sub = strip_lang_prefix(rel_path)
    sub_url = "" if sub == "index.html" else sub
    canon_url = f"https://{domain}/" + ("" if lang == "en" else f"{lang}/") + sub_url
    seo_clean = re.sub(r'<link[^>]+rel=["\']canonical["\'][^>]*>', f'<link rel="canonical" href="{canon_url}">', seo_clean, flags=re.I)
    seo_clean = re.sub(r'<meta[^>]+property=["\']og:url["\'][^>]*>', f'<meta property="og:url" content="{canon_url}">', seo_clean, flags=re.I)
    hreflangs = build_hreflang_tags(domain, rel_path)
    font_html = (
        '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
        '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Arabic:wght@400;500;600;700&display=swap" rel="stylesheet">\n'
        if lang in ("ar", "ckb") else ""
    )
    return (
        f'<!doctype html>\n<html lang="{t["lang"]}" dir="{t["dir"]}">\n<head>\n'
        f'<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        f'<title>{E(title)}</title>\n'
        f'<meta name="theme-color" content="#000000">\n'
        f'<link rel="icon" type="image/png" sizes="512x512" href="{r}favicon.png">\n'
        f'<link rel="icon" href="{r}favicon.svg" type="image/svg+xml">\n'
        f'<link rel="apple-touch-icon" sizes="180x180" href="{r}apple-touch-icon.png">\n'
        f'{font_html}'
        f'<link rel="stylesheet" href="https://infinitle.com/assets/css/infinitle-agent-widget.css?v=20261231-ghost2">\n'
        f'{seo_clean}\n{hreflangs}\n'
        f'<style>{CSS}\n{tokens}</style>\n'
        f'</head>\n<body>\n'
    )

def build_lang_links(rel_path, cur_lang):
    out = []
    for lc, label, title in LANGS_ORDER:
        href = lang_url_for(rel_path, lc)
        cur = ' aria-current="page"' if lc == cur_lang else ""
        out.append(f'<a href="{href}" hreflang="{lc}" lang="{lc}" title="{title}"{cur}>{label}</a>')
    return "".join(out)

def build_header(domain, cfg, lang, depth_lang, nav_items, rel_path):
    t = UI[lang]
    r = "../" * depth_lang
    home = r + "index.html"
    links = []
    for label, href in nav_items:
        h = href if href.startswith(("/", "http", "#")) else (r + href)
        links.append(f'<a href="{h}">{E(label)}</a>')
    nav_html = "".join(links)
    lang_html = build_lang_links(rel_path, lang)
    return (
        f'<a class="skip" href="#main">{t["skip"]}</a>\n'
        f'<header class="site-header">\n<div class="wrap hd">\n'
        f'<a class="brand" href="{home}" aria-label="{E(domain)}">'
        f'{LOGO_PICTURE}<span class="brand-name">{cfg["brand"]}</span></a>\n'
        f'<nav class="nav" aria-label="Main">{nav_html}</nav>\n'
        f'<nav class="langs" aria-label="Languages">{lang_html}</nav>\n'
        f'<details class="menu"><summary aria-label="{t["menu"]}"><span></span></summary>'
        f'<nav class="menu-panel" aria-label="{t["menu"]}">{nav_html}<div class="menu-langs">{lang_html}</div></nav></details>\n'
        f'</div>\n</header>\n'
    )

def build_footer(domain, cfg, lang, depth_lang, extra_scripts=""):
    t = UI[lang]
    r = "../" * depth_lang
    foot_links = []
    for label, href in t["foot_links"]:
        check_p = os.path.join(ROOT, (f"{lang}/" if lang != "en" else "") + href)
        if os.path.exists(check_p):
            foot_links.append(f'<a href="{r}{href}">{E(label)}</a>')
    net_items = []
    for dom, en_l, ar_l in NETWORK:
        if dom == domain:
            net_items.append(f'<li><span aria-current="page" dir="ltr">{dom_html(dom)}</span></li>')
        else:
            url = f"https://{dom}/" + (f"{lang}/" if lang != "en" else "")
            net_items.append(f'<li><a href="{url}" dir="ltr">{dom_html(dom)}</a></li>')
    desc = cfg.get(lang) or NET_SUBTITLES.get(lang, {}).get(domain) or cfg["en"]
    pc_label = t.get("pc_label", "مصادر الصور" if lang == "ar" else "Photo credits")
    adv_url = f"https://infinitle.com/{lang}/advertise.html" if lang != "en" else "https://infinitle.com/advertise.html"
    adv_label = t.get("adv_label", "أعلن معنا" if lang == "ar" else "Advertise with us")
    foot_links.append(f'<a href="{adv_url}">{adv_label}</a>')
    foot_links.append(f'<a href="https://infinitle.com/photo-credits.html">{pc_label}</a>')
    return (
        f'<footer class="site-footer">\n<div class="wrap">\n'
        f'<div class="f-top">\n'
        f'<div class="f-about"><div class="f-brand">{LOGO_PICTURE}<span class="brand-name">{cfg["brand"]}</span></div><p>{E(desc)}</p></div>\n'
        f'<nav class="f-links" aria-label="Footer">{"".join(foot_links)}</nav>\n'
        f'</div>\n'
        f'{build_founder_block(lang, "footer")}'
        f'{build_footer_newsletter(domain, lang)}'
        f'<nav class="f-net" aria-label="Infinitle network">\n'
        f'<div class="f-net-h">{INF_LOGO}<span>{t["foot_net"]}</span></div>\n'
        f'<ul>{"".join(net_items)}</ul>\n</nav>\n'
        f'<div class="f-stats" data-inf-stats="1" hidden></div>\n'
        f'<div class="f-bottom"><span>© 2026 {E(domain)} · Infinitle</span><span>{t["foot_net"]}</span></div>\n'
        f'</div>\n</footer>\n'
        f'<script defer src="https://infinitle.com/assets/js/infinitle-agent-widget.js?v=20261231-ghost2" data-site="{cfg["id"]}" data-lang="{t["lang"]}"></script>\n'
        f'{NL_SUBMIT_JS}{NET_STATS_JS}{extra_scripts}</body>\n</html>\n'
    )

def build_network_section(domain, lang):
    t = UI[lang]
    lis = []
    k = 0
    for dom, en_l, ar_l in NETWORK:
        if dom == domain:
            continue
        label = ar_l if lang == "ar" else (NET_SUBTITLES.get(lang, {}).get(dom, en_l) if lang != "en" else en_l)
        hub = " hub" if dom == "infinitle.com" else ""
        c = f"c{k % 4 + 1}"
        k += 1
        url = f"https://{dom}/" + (f"{lang}/" if lang != "en" else "")
        nslug = NET_SITE_PHOTO.get(dom, "dxb-u03")
        lis.append(f'<li><a class="net-tile has-img {c}{hub}" href="{url}"><span class="net-media"><img src="{TILE_BASE}{nslug}.webp" alt="{E(dom + " — " + label)}" width="600" height="400" loading="lazy" decoding="async"></span><span class="net-body"><b dir="ltr">{dom_html(dom)}</b><small>{E(label)}</small></span></a></li>')
    return (
        f'<section class="section soft" id="network">\n<div class="wrap">\n'
        f'<div class="sec-head"><div><p class="eyebrow">{t["net_eyebrow"]}</p><h2>{t["net_h"]}</h2></div><p>{t["net_p"]}</p></div>\n'
        f'<ul class="net-tiles">{"".join(lis)}</ul>\n</div>\n</section>\n'
    )

HOME_SEARCH_JS = """<script>
(function(){
  var f=document.getElementById('site-search');if(!f)return;
  var q=f.querySelector('input'),items=[].slice.call(document.querySelectorAll('[data-search]'));
  function run(){var v=q.value.trim().toLowerCase();items.forEach(function(el){var li=el.parentNode;li.hidden=!!v&&(el.getAttribute('data-search')||'').indexOf(v)===-1;});}
  f.addEventListener('submit',function(e){
    e.preventDefault();
    var dir=document.getElementById('directory');
    if(dir && !items.length){dir.scrollIntoView({behavior:'smooth'});return;}
    run();
    var g=document.getElementById('featured')||document.getElementById('categories');
    if(g)g.scrollIntoView({behavior:'smooth'});
  });
  q.addEventListener('input',run);
})();
</script>
"""

def extract_body_scripts(orig_html):
    """Preserve all local/inline scripts (directory.js, compare.js, web3forms submit, etc.),
    excluding gtag, infinitle-agent-widget, and legacy infinitle.js mask badge."""
    body_m = re.search(r"<body[^>]*>(.*?)</body>", orig_html, re.S | re.I)
    if not body_m:
        return ""
    out = []
    for m in re.finditer(r"<script\b[^>]*>.*?</script>", body_m.group(1), re.S | re.I):
        sc = m.group(0)
        low = sc.lower()
        if "googletagmanager" in low or "infinitle-agent-widget" in low or "application/ld+json" in low:
            continue
        if 'src="assets/js/infinitle.js"' in low or "src='../assets/js/infinitle.js'" in low or 'src="../assets/js/infinitle.js"' in low:
            continue
        out.append(sc)
    return "\n".join(out) + ("\n" if out else "")

def extract_directory_section(orig_html):
    """If a Family B home page has a live interactive #directory section, preserve it cleanly."""
    if 'id="directory"' not in orig_html and "directory.js" not in orig_html:
        return ""
    m = re.search(r'(<section[^>]+id="directory"[^>]*>.*?</section>)', orig_html, re.S | re.I)
    if m:
        return m.group(1) + "\n"
    return ""

def alt_for(rel_path, lang):
    if lang == "en":
        cand = "ar/" + rel_path
        if os.path.exists(os.path.join(ROOT, cand)):
            return "/ar/" + ("" if rel_path == "index.html" else rel_path)
        return "/ar/"
    else:
        sub = rel_path[3:] if rel_path.startswith("ar/") else rel_path
        if os.path.exists(os.path.join(ROOT, sub)):
            return "/" + ("" if sub == "index.html" else sub)
        return "/"

def transform_home(domain, cfg, rel_path, lang, nav_items):
    orig = open(os.path.join(ROOT, rel_path), encoding="utf-8", errors="replace").read()
    t = UI[lang]
    depth_root = 0 if lang == "en" else 1
    tm = re.search(r"<title>(.*?)</title>", orig, re.S | re.I)
    title = strip_tags(tm.group(1)) if tm else domain
    h1, lead, cats, feats = extract_home_tiles(orig, lang)
    if not h1:
        h1 = domain
    if not lead:
        lead = cfg.get(lang) or NET_SUBTITLES.get(lang, {}).get(domain) or cfg["en"]

    used_photos = set()
    cat_tiles = []
    for i, c in enumerate(cats):
        cls = f"c{i % 4 + 1}"
        slug = pick_photo(domain, c["title"] + " " + c["tag"], used_photos)
        tag_html = f'<span class="tag">{E(c["count"])}</span>' if c["count"] else (f'<span class="tag">{E(c["tag"])}</span>' if c["tag"] else "")
        blurb_html = f"<p>{E(c['blurb'])}</p>" if c["blurb"] else ""
        alt_txt = f"{c['title']} — {domain}"
        cat_tiles.append(
            f'<li><a class="tile cat has-img {cls}" href="{E(c["href"])}" data-search="{E((c["title"] + " " + c["blurb"]).lower())}">'
            f'<span class="tile-media"><img src="{TILE_BASE}{slug}.webp" alt="{E(alt_txt)}" width="600" height="400" loading="lazy" decoding="async"><span class="tile-badge">{i+1:02d}</span></span>'
            f'<span class="tile-body">{tag_html}<h3>{E(c["title"])}</h3>{blurb_html}</span></a></li>'
        )

    feat_tiles = []
    for i, c in enumerate(feats):
        cls = f"c{i % 4 + 1}"
        slug = pick_photo(domain, c["title"] + " " + c["tag"], used_photos)
        tag_html = f'<span class="tag">{E(c["tag"])}</span>' if c["tag"] else ""
        blurb_html = f"<p>{E(c['blurb'])}</p>" if c["blurb"] else ""
        alt_txt = f"{c['title']} — {domain}"
        feat_tiles.append(
            f'<li><a class="tile has-img {cls}" href="{E(c["href"])}" data-search="{E((c["title"] + " " + c["blurb"] + " " + c["tag"]).lower())}">'
            f'<span class="tile-media"><img src="{TILE_BASE}{slug}.webp" alt="{E(alt_txt)}" width="600" height="400" loading="lazy" decoding="async"><span class="tile-badge">{i+1:02d}</span></span>'
            f'<span class="tile-body">{tag_html}<h3>{E(c["title"])}</h3>{blurb_html}</span></a></li>'
        )

    chips = "".join(f'<a class="chip c{i % 4 + 1}" href="{E(c["href"])}"><i></i>{E(c["title"][:34])}</a>' for i, c in enumerate(cats[:6]))
    pillars = "".join(f'<li><span class="ico c{i+1}">{PILLAR_ICONS[i]}</span><div><b>{E(a)}</b><span>{E(b)}</span></div></li>' for i, (a, b) in enumerate(t["pillars"]))
    about_href = "about.html" if os.path.exists(os.path.join(ROOT, (f"{lang}/" if lang != "en" else "") + "about.html")) else "#network"
    desc = cfg.get(lang) or NET_SUBTITLES.get(lang, {}).get(domain) or cfg["en"]
    dir_sec = extract_directory_section(orig)
    body_scripts = extract_body_scripts(orig)

    h = build_head(domain, cfg, lang, depth_root, title, extract_head_seo(orig), rel_path)
    h += build_header(domain, cfg, lang, 0, nav_items, rel_path)
    h += (
        f'<main id="main">\n<section class="hero">\n<div class="wrap">\n'
        f'<p class="eyebrow">{t.get("flagship", "الموقع الرائد · شبكة Infinitle" if lang == "ar" else "Flagship publication · Infinitle network") if domain == "dubaiite.com" else t["eyebrow"]}</p>\n<h1>{E(h1)}</h1>\n<p class="lead">{E(lead)}</p>\n'
        f'<form class="search" id="site-search" role="search"><input type="search" placeholder="{E(t["search_ph"])}" aria-label="{E(t["search_ph"])}"><button type="submit">{t["search_btn"]}</button></form>\n'
        f'{f"<div class='chips'>{chips}</div>" if chips else ""}\n'
        f'{build_data_callout(domain, lang)}'
        f'</div>\n</section>\n'
    )
    if cat_tiles:
        h += (
            f'<section class="section" id="categories">\n<div class="wrap">\n'
            f'<div class="sec-head"><div><p class="eyebrow">{t["cat_eyebrow"]}</p><h2>{t["cat_h"]}</h2></div><p>{t["cat_p"]}</p></div>\n'
            f'<ul class="tiles">{"".join(cat_tiles)}</ul>\n</div>\n</section>\n'
        )
    if feat_tiles:
        h += (
            f'<section class="section soft" id="featured">\n<div class="wrap">\n'
            f'<div class="sec-head"><div><p class="eyebrow">{t["feat_eyebrow"]}</p><h2>{t["feat_h"]}</h2></div><p>{t["feat_p"]}</p></div>\n'
            f'<ul class="tiles guides">{"".join(feat_tiles)}</ul>\n</div>\n</section>\n'
        )
    if dir_sec:
        compat_map = [
            ("hero-search", '<form id="hero-search"><input type="search"></form>'),
            ("hero-q", '<input id="hero-q" type="search">'), ("q", '<input id="q" type="search">'),
            ("hero-emirate", '<select id="hero-emirate"></select>'),
            ("stat-schools", '<span id="stat-schools"></span>'),
            ("stat-curr", '<span id="stat-curr"></span>'),
            ("stat-fees", '<span id="stat-fees"></span>'),
            ("emirate-cards", '<div id="emirate-cards"></div>'),
            ("curr-chips", '<div id="curr-chips"></div>'),
            ("cmp-n", '<div class="compare-bar"><span id="cmp-n"></span><a id="cmp-go"></a><button id="cmp-clear"></button></div>'),
            ("stat-projects", '<span id="stat-projects"></span>'),
            ("stat-dev", '<span id="stat-dev"></span>'),
            ("stat-price", '<span id="stat-price"></span>'),
            ("country-cards", '<div id="country-cards"></div>'),
            ("em-cards", '<div id="em-cards"></div>'),
            ("tray", '<div id="tray"><div class="slots"></div><a class="go"></a></div>'),
        ]
        compat_els = [frag for cid, frag in compat_map if f'id="{cid}"' not in dir_sec and f"id='{cid}'" not in dir_sec]
        if 'filters-toggle' not in dir_sec:
            compat_els.append('<button class="filters-toggle" type="button"></button>')
        h += dir_sec + f'<div hidden aria-hidden="true" style="display:none">{"".join(compat_els)}</div>\n'
    h += (
        f'<section class="section">\n<div class="wrap">\n<div class="about">\n'
        f'<div><p class="eyebrow">{t["about_eyebrow"]}</p><h2>{t["about_h"]}</h2><p>{E(desc)}</p>'
        f'<p style="margin-top:14px"><a class="more" href="{about_href}">{t["about_link"]}</a></p></div>\n'
        f'<ul class="pillars">{pillars}</ul>\n</div>\n</div>\n</section>\n'
        f'{build_newsletter_section(domain, lang)}'
        '<div id="wa-neighbourhood-map"></div><script src="https://infinitle.com/assets/js/wa-map-widget.js" defer></script>'
        f'{build_network_section(domain, lang)}</main>\n'
    )
    dir_photo_js = build_directory_photo_js(domain, lang) if dir_sec else ""
    h += build_footer(domain, cfg, lang, 0, HOME_SEARCH_JS + dir_photo_js + body_scripts)
    open(os.path.join(ROOT, rel_path), "w", encoding="utf-8").write(h)

def transform_inner(domain, cfg, rel_path, lang, nav_items):
    orig = open(os.path.join(ROOT, rel_path), encoding="utf-8", errors="replace").read()
    parts = rel_path.split("/")
    depth_root = len(parts) - 1
    depth_lang = (depth_root - 1) if lang != "en" else depth_root
    tm = re.search(r"<title>(.*?)</title>", orig, re.S | re.I)
    title = strip_tags(tm.group(1)) if tm else domain

    # Extract <main>...</main> (or body minus header/footer/scripts)
    mm = re.search(r"<main[^>]*>(.*?)</main>", orig, re.S | re.I)
    if mm:
        main_inner = mm.group(1)
    else:
        bm = re.search(r"<body[^>]*>(.*?)</body>", orig, re.S | re.I)
        main_inner = bm.group(1) if bm else orig
        main_inner = re.sub(r"<header[^>]*>.*?</header>", "", main_inner, flags=re.S | re.I)
        main_inner = re.sub(r"<footer[^>]*>.*?</footer>", "", main_inner, flags=re.S | re.I)
        main_inner = re.sub(r"<script\b[^>]*>.*?</script>", "", main_inner, flags=re.S | re.I)

    # Strip any duplicate network bar inside main
    main_inner = re.sub(r'<nav[^>]+class="[^"]*inf-net[^"]*"[^>]*>.*?</nav>', "", main_inner, flags=re.S | re.I)
    # Strip scripts that were inside <main> so we don't duplicate them (extract_body_scripts preserves all body scripts)
    main_inner = re.sub(r"<script\b[^>]*>.*?</script>", "", main_inner, flags=re.S | re.I)
    body_scripts = extract_body_scripts(orig)

    # Inject real photos into static card/tile elements on inner pages that do not already have an <img>
    inner_used = set()
    CARD_RE = re.compile(
        r'(<(?:a|div|article|li)\b[^>]*\bclass="[^"]*\b(?:tile|card-item|gcard|pcard|guide-card|district-card|cat-card|zone-card|venue-card|school-card|clinic-card|project-card)\b[^"]*"[^>]*>)(.*?)(</(?:a|div|article|li)>)',
        re.S | re.I,
    )
    def _add_inner_photo(m):
        open_tag, body, close_tag = m.group(1), m.group(2), m.group(3)
        if "<img" in body.lower() or "tile-media" in body or "card-media" in body:
            return m.group(0)
        txt = strip_tags(body)[:120]
        sl = pick_photo(domain, txt, inner_used)
        alt = (txt[:70] + " — " + domain) if txt else domain
        media = f'<span class="card-media"><img src="{TILE_BASE}{sl}.webp" alt="{E(alt)}" width="600" height="400" loading="lazy" decoding="async"></span>'
        return open_tag + media + body + close_tag
    main_inner = CARD_RE.sub(_add_inner_photo, main_inner)

    h = build_head(domain, cfg, lang, depth_root, title, extract_head_seo(orig), rel_path)
    h += build_header(domain, cfg, lang, depth_lang, nav_items, rel_path)
    orig_main_id = re.search(r'<main\b[^>]*\bid="([^"]+)"', orig, re.I)
    main_id = orig_main_id.group(1) if orig_main_id else "main"
    founder_about = build_founder_block(lang, "about") if os.path.basename(rel_path) == "about.html" else ""
    h += f'<main id="{main_id}">\n{main_inner.strip()}\n{founder_about}</main>\n'
    h += build_footer(domain, cfg, lang, depth_lang, build_directory_photo_js(domain, lang) + body_scripts)
    open(os.path.join(ROOT, rel_path), "w", encoding="utf-8").write(h)


# ---- Infinitle network site 19: update legacy lists and counts at build time ----
def sync_site18(h, lang):
    import json as _json
    ar = lang == "ar"
    replacements = [
        ("and all 17 Infinitle UAE publications", "and all 19 Infinitle network publications"),
        ("and all 18 Infinitle network publications", "and all 19 Infinitle network publications"),
        ("across all 18 Infinitle publications", "across all 19 Infinitle publications"),
        ("from 17 UAE sites in one briefing", "from 19 Infinitle network sites in one briefing"),
        ("from 18 Infinitle network sites in one briefing", "from 19 Infinitle network sites in one briefing"),
        ("من 17 موقعاً إماراتياً في رسالة واحدة", "من 19 موقعاً في شبكة Infinitle في رسالة واحدة"),
        ("من 18 موقعاً في شبكة Infinitle في رسالة واحدة", "من 19 موقعاً في شبكة Infinitle في رسالة واحدة"),
        ("14-site Infinitle network", "19-site Infinitle network"),
        ("15-site Infinitle network", "19-site Infinitle network"),
        ("16-site Infinitle network", "19-site Infinitle network"),
        ("17-site Infinitle network", "19-site Infinitle network"),
        ("18-site Infinitle network", "19-site Infinitle network"),
        ("16 site Infinitle network", "19-site Infinitle network"),
        ("18 site Infinitle network", "19-site Infinitle network"),
        ("16-site network", "19-site network"),
        ("18-site network", "19-site network"),
        ("16 sites", "19 sites"),
        ("17 sites", "19 sites"),
        ("18 sites", "19 sites"),
        ("17-site <strong>Infinitle</strong> network", "19-site <strong>Infinitle</strong> network"),
        ("18-site <strong>Infinitle</strong> network", "19-site <strong>Infinitle</strong> network"),
        ("17 Independent UAE &amp; Gulf Guides", "19 Independent UAE, Gulf &amp; Middle East Guides"),
        ("18 Independent UAE, Gulf &amp; Middle East Guides", "19 Independent UAE, Gulf &amp; Middle East Guides"),
        ("17 Independent UAE & Gulf Guides", "19 Independent UAE, Gulf & Middle East Guides"),
        ("18 Independent UAE, Gulf & Middle East Guides", "19 Independent UAE, Gulf & Middle East Guides"),
        ("17 independent UAE &amp; Gulf publications", "19 independent UAE, Gulf &amp; Middle East publications"),
        ("18 independent UAE, Gulf &amp; Middle East publications", "19 independent UAE, Gulf &amp; Middle East publications"),
        ("17 independent uae &amp; gulf publications", "19 independent uae, gulf &amp; middle east publications"),
        ("18 independent uae, gulf &amp; middle east publications", "19 independent uae, gulf &amp; middle east publications"),
        ("17 independent UAE & Gulf publications", "19 independent UAE, Gulf & Middle East publications"),
        ("18 independent UAE, Gulf & Middle East publications", "19 independent UAE, Gulf & Middle East publications"),
        ("17 independent uae & gulf publications", "19 independent uae, gulf & middle east publications"),
        ("18 independent uae, gulf & middle east publications", "19 independent uae, gulf & middle east publications"),
        ("مواقع شبكة Infinitle الـ 17", "مواقع شبكة Infinitle الـ 19"),
        ("مواقع شبكة Infinitle الـ 18", "مواقع شبكة Infinitle الـ 19"),
        ("المكوّنة من 17 موقعاً", "المكوّنة من 19 موقعاً"),
        ("المكوّنة من 18 موقعاً", "المكوّنة من 19 موقعاً"),
        ("المواقع الـ 17 المستقلة في شبكة", "المواقع الـ 19 المستقلة في شبكة"),
        ("المواقع الـ 17 المستقلة في شبكة", "المواقع الـ 19 المستقلة في شبكة"),
        ("شبكة Infinitle — 17 موقعاً مستقلاً في الإمارات والخليج", "شبكة Infinitle — 19 موقعاً مستقلاً في الإمارات والخليج والشرق الأوسط"),
        ("شبكة Infinitle — 18 موقعاً مستقلاً في الإمارات والخليج والشرق الأوسط", "شبكة Infinitle — 19 موقعاً مستقلاً في الإمارات والخليج والشرق الأوسط"),
        ("المواقع الـ 18 المستقلة في شبكة", "المواقع الـ 19 المستقلة في شبكة"),
        ("شبكة Infinitle: 17 دليلاً مستقلاً في الإمارات والخليج", "شبكة Infinitle: 19 دليلاً مستقلاً في الإمارات والخليج والشرق الأوسط"),
        ("شبكة Infinitle: 18 دليلاً مستقلاً في الإمارات والخليج والشرق الأوسط", "شبكة Infinitle: 19 دليلاً مستقلاً في الإمارات والخليج والشرق الأوسط"),
    ]
    for old, new in replacements:
        h = h.replace(old, new)

    def add_list(m):
        block = m.group(0)
        if "middleeastagent.com" in block:
            return block
        # Only complete network lists; leave partial lists such as data sources alone.
        domains = [d for d, _, _ in NETWORK if d not in ("infinitle.com", "middleeastagent.com")]
        low = block.lower()
        if sum(1 for d in domains if d in low) < 15:
            return block
        item = re.search(r'<li\b[^>]*>(?:(?!</li>).)*?href="https://arabcamelracing\.com/(?:ar/)?"(?:(?!</li>).)*?</li>', block, re.S)
        if not item:
            return block
        old = item.group(0)
        # Copy the existing item structure, replacing its domain and topic.
        new = old.replace("https://arabcamelracing.com/", "https://middleeastagent.com/")
        new = new.replace("arabcamelracing<wbr>.com", "middleeastagent<wbr>.com").replace("arabcamelracing.com", "middleeastagent.com")
        label = "أدلة دول الشرق الأوسط" if ar else "Middle East country guides"
        if " — " in new:
            new = new.split(" — ", 1)[0] + " — " + label + "</li>"
        else:
            return block
        return block[:item.end()] + new + block[item.end():]

    h = re.sub(r"<ul\b[^>]*>.*?</ul>", add_list, h, flags=re.S)

    def schema(m):
        try:
            data = _json.loads(m.group(2))
        except Exception:
            return m.group(0)
        changed = [False]
        def walk(o):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k in ("subOrganization", "sameAs", "hasPart") and isinstance(v, list):
                        txt = _json.dumps(v, ensure_ascii=False)
                        domains = [d for d, _, _ in NETWORK if d not in ("infinitle.com", "middleeastagent.com")]
                        if sum(1 for d in domains if d in txt.lower()) >= 10 and "middleeastagent.com" not in txt:
                            last = next((x for x in v if "arabcamelracing.com" in _json.dumps(x).lower()), None)
                            if isinstance(last, str):
                                v.append("https://middleeastagent.com/")
                                changed[0] = True
                            elif isinstance(last, dict):
                                v.append({"@type": "Organization", "@id": "https://middleeastagent.com/#organization",
                                          "name": "middleeastagent.com", "url": "https://middleeastagent.com/"})
                                changed[0] = True
                    walk(v)
            elif isinstance(o, list):
                for x in o:
                    walk(x)
        walk(data)
        if not changed[0]:
            return m.group(0)
        return m.group(1) + _json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c") + m.group(3)

    return re.sub(r'(<script[^>]*type=["\']application/ld\+json["\'][^>]*>)(.*?)(</script>)', schema, h, flags=re.S | re.I)



# ---- Build-time multilingual mirror generator (fr, tr, ckb from EN source + committed i18n/*.json) ----
_I18N_SKIP_TAGS = {"script", "style", "svg", "noscript", "code", "pre"}
_I18N_VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
_I18N_TRANS_ATTRS = {"title", "alt", "placeholder", "aria-label"}
_ASSET_PREFIXES = ("assets/", "../assets/", "../../assets/", "favicon", "../favicon", "img/", "../img/", "css/", "../css/", "js/", "../js/", "images/", "../images/", "fonts/", "../fonts/", "data/", "../data/")

def _i18n_key(s):
    return hashlib.md5(re.sub(r"\s+", " ", s).strip().encode("utf-8")).hexdigest()[:12]

def _tr_text(s, tr_map):
    if not s or not s.strip():
        return s
    m = re.match(r"^(\s*)(.*?)(\s*)$", s, re.S)
    lead, core, trail = m.group(1), m.group(2), m.group(3)
    k = _i18n_key(core)
    if k in tr_map:
        return lead + tr_map[k] + trail
    return s

def _rewrite_url_for_lang(val, lang):
    if not val:
        return val
    v = val.strip()
    if v.startswith(("http://", "https://", "mailto:", "tel:", "javascript:", "data:", "#")):
        return val
    if v.startswith(_ASSET_PREFIXES):
        return "../" + v
    if v.startswith("/") and not v.startswith(("//", "/assets/", "/ar/", "/fr/", "/tr/", "/ckb/", "/favicon", "/notrack/")):
        return f"/{lang}" + v
    return val

class _HTMLTranslator(HTMLParser):
    def __init__(self, tr_map, lang, domain):
        super().__init__(convert_charrefs=True)
        self.tr_map = tr_map
        self.lang = lang
        self.domain = domain
        self.skip_depth = 0
        self.out = []

    def _fmt_attrs(self, tag, attrs):
        t = tag.lower()
        d = {k.lower(): (v if v is not None else "") for k, v in attrs}
        is_trans_meta = (
            t == "meta" and (
                d.get("name", "").lower() in ("description", "keywords")
                or d.get("property", "").lower() in ("og:title", "og:description", "twitter:title", "twitter:description")
            )
        )
        parts = []
        for k, v in attrs:
            kl = k.lower()
            if v is None:
                parts.append(k)
                continue
            val = html.unescape(v)
            if t == "html" and kl == "lang":
                val = self.lang
            elif t == "html" and kl == "dir":
                val = "rtl" if self.lang in ("ar", "ckb") else "ltr"
            elif is_trans_meta and kl == "content":
                val = _tr_text(val, self.tr_map)
            elif kl in _I18N_TRANS_ATTRS:
                val = _tr_text(val, self.tr_map)
            elif kl in ("href", "src", "poster"):
                val = _rewrite_url_for_lang(val, self.lang)
            parts.append(f'{k}="{html.escape(val, quote=True)}"')
        return (" " + " ".join(parts)) if parts else ""

    def handle_starttag(self, tag, attrs):
        t = tag.lower()
        if t in _I18N_SKIP_TAGS:
            self.skip_depth += 1
        self.out.append(f"<{tag}{self._fmt_attrs(tag, attrs)}>")

    def handle_startendtag(self, tag, attrs):
        self.out.append(f"<{tag}{self._fmt_attrs(tag, attrs)}/>")

    def handle_endtag(self, tag):
        t = tag.lower()
        if t in _I18N_SKIP_TAGS and self.skip_depth > 0:
            self.skip_depth -= 1
        if t not in _I18N_VOID_TAGS:
            self.out.append(f"</{tag}>")

    def handle_data(self, data):
        if self.skip_depth > 0:
            self.out.append(data)
        else:
            self.out.append(html.escape(_tr_text(data, self.tr_map), quote=False))

    def handle_entityref(self, name):
        ch = html.unescape(f"&{name};")
        self.out.append(html.escape(ch, quote=False) if self.skip_depth == 0 else f"&{name};")

    def handle_charref(self, name):
        ch = html.unescape(f"&#{name};")
        self.out.append(html.escape(ch, quote=False) if self.skip_depth == 0 else f"&#{name};")

    def handle_comment(self, data):
        self.out.append(f"<!--{data}-->")

    def handle_decl(self, decl):
        self.out.append(f"<!{decl}>")

def generate_extra_languages(domain):
    i18n_dir = os.path.join(ROOT, ".github", "scripts", "i18n")
    if not os.path.isdir(i18n_dir):
        return []
    en_files = []
    for root, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in (".git", ".github", "ar", "fr", "tr", "ckb", "notrack", "node_modules")]
        for f in files:
            if not f.endswith(".html") or f == "404.html" or (f.startswith("google") and len(f) < 35):
                continue
            rel = os.path.relpath(os.path.join(root, f), ROOT).replace("\\", "/")
            en_files.append(rel)

    generated_langs = []
    for lang in ("fr", "tr", "ckb"):
        jp = os.path.join(i18n_dir, f"{lang}.json")
        if not os.path.exists(jp):
            continue
        tr_map = json.load(open(jp, encoding="utf-8"))
        for rel in en_files:
            raw = open(os.path.join(ROOT, rel), encoding="utf-8", errors="replace").read()
            tr = _HTMLTranslator(tr_map, lang, domain)
            tr.feed(raw)
            tr.close()
            out_p = os.path.join(ROOT, lang, rel)
            os.makedirs(os.path.dirname(out_p), exist_ok=True)
            open(out_p, "w", encoding="utf-8").write("".join(tr.out))
        generated_langs.append(lang)
    return generated_langs

def update_sitemap_langs(domain, langs):
    sm_p = os.path.join(ROOT, "sitemap.xml")
    if not os.path.exists(sm_p) or not langs:
        return
    sm = open(sm_p, encoding="utf-8", errors="replace").read()
    existing = set(re.findall(r"<loc>(.*?)</loc>", sm))
    extra = []
    for lang in langs:
        lroot = os.path.join(ROOT, lang)
        if not os.path.isdir(lroot):
            continue
        for root, dirs, files in os.walk(lroot):
            for f in sorted(files):
                if not f.endswith(".html"):
                    continue
                rel = os.path.relpath(os.path.join(root, f), ROOT).replace("\\", "/")
                url = f"https://{domain}/" + (rel[:-10] if rel.endswith("/index.html") else rel)
                if url not in existing:
                    existing.add(url)
                    extra.append(f"  <url><loc>{url}</loc></url>")
    if extra and "</urlset>" in sm:
        sm = sm.replace("</urlset>", "\n".join(extra) + "\n</urlset>", 1)
        open(sm_p, "w", encoding="utf-8").write(sm)

def apply_dataset_licenses(root):
    """Apply the approved CC BY-NC 4.0 license to Dataset markup and add a visible notice."""
    import hashlib as _hashlib, html as _html, json as _json, os as _os, re as _re, sys as _sys

    license_url = "https://creativecommons.org/licenses/by-nc/4.0/"
    en_notice = "Data compilation licensed {license}: free to reuse with credit and a link for non-commercial use; commercial use requires permission. Third-party sources cited remain under their own terms."
    en_business = "For commercial use, contact us through our {partners}."
    en_partners = "partners page"
    ar_values = {
        en_notice: "مجموعة البيانات مرخّصة بموجب {license}: يمكن إعادة استخدامها مجاناً لأغراض غير تجارية مع ذكر المصدر وإضافة رابط؛ ويتطلب الاستخدام التجاري الحصول على إذن. تبقى مصادر الأطراف الثالثة المذكورة خاضعة لشروطها الخاصة.",
        en_business: "للاستخدام التجاري، تواصلوا معنا عبر {partners}.",
        en_partners: "صفحة الشركاء",
    }
    cache = {}

    def translated(text, lang):
        if lang == "en":
            return text
        if lang == "ar":
            return ar_values[text]
        if lang not in cache:
            script_dir = _os.path.join(root, ".github", "scripts")
            path = _os.path.join(script_dir, "i18n", lang + ".json")
            if _os.path.isfile(path):
                with open(path, encoding="utf-8") as f:
                    cache[lang] = _json.load(f)
            elif _os.path.isfile(_os.path.join(script_dir, "mea_i18n.py")):
                if script_dir not in _sys.path:
                    _sys.path.insert(0, script_dir)
                from mea_i18n import DATA_LICENSE_I18N
                cache[lang] = DATA_LICENSE_I18N[lang]
            else:
                raise SystemExit("BUILD CHECK FAILED: missing dataset license translations for " + lang)
        key = _hashlib.md5(_re.sub(r"\s+", " ", text).strip().encode("utf-8")).hexdigest()[:12]
        if key not in cache[lang]:
            raise SystemExit("BUILD CHECK FAILED: missing dataset license translation for " + lang + ": " + text)
        return cache[lang][key]

    def reject_constant(value):
        raise ValueError("nonstandard JSON constant " + value)

    def add_license(obj):
        changed = False
        found = False
        if isinstance(obj, dict):
            kind = obj.get("@type")
            if kind == "Dataset" or (isinstance(kind, list) and "Dataset" in kind):
                found = True
                if obj.get("license") != license_url:
                    obj["license"] = license_url
                    changed = True
            children = obj.values()
        elif isinstance(obj, list):
            children = obj
        else:
            children = []
        for child in children:
            c, f = add_license(child)
            changed = changed or c
            found = found or f
        return changed, found

    script_re = _re.compile(r'(<script\b[^>]*\bld\+json[^>]*>)(.*?)(<\/script\s*>)', _re.I | _re.S)
    notice_re = _re.compile(r'<p class="inf-data-license"[^>]*>.*?</p>\n?', _re.S)

    for base, dirs, files in _os.walk(root):
        dirs[:] = [d for d in dirs if d not in (".git", ".github", "node_modules", "notrack")]
        for name in files:
            if not name.endswith(".html"):
                continue
            path = _os.path.join(base, name)
            rel = _os.path.relpath(path, root).replace(_os.sep, "/")
            with open(path, encoding="utf-8") as f:
                original = f.read()
            has_dataset = [False]

            def replace_script(m):
                try:
                    data = _json.loads(m.group(2), parse_constant=reject_constant)
                except ValueError as exc:
                    raise SystemExit("BUILD CHECK FAILED: invalid JSON-LD in " + rel + ": " + str(exc))
                changed, found = add_license(data)
                has_dataset[0] = has_dataset[0] or found
                if not changed:
                    return m.group(0)
                encoded = _json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
                _json.loads(encoded, parse_constant=reject_constant)
                return m.group(1) + encoded + m.group(3)

            h = script_re.sub(replace_script, original)
            sub = rel
            for lc in ("ar", "fr", "tr", "ckb"):
                if rel.startswith(lc + "/"):
                    sub = rel[len(lc) + 1:]
                    break
            cname = _os.path.join(root, "CNAME")
            domain = ""
            if _os.path.isfile(cname):
                with open(cname, encoding="utf-8") as f:
                    domain = f.read().strip()
            extra = (
                (domain == "middleeastagent.com" and sub == "data.html")
                or (domain == "infinitle.com" and sub in ("editorial-policy.html", "indices.html"))
            )
            if has_dataset[0] or extra:
                lm = _re.search(r'<html\b[^>]*\blang=["\']([^"\']+)', h, _re.I)
                lang = lm.group(1).lower().split("-")[0] if lm else "en"
                if lang not in ("en", "ar", "fr", "tr", "ckb"):
                    raise SystemExit("BUILD CHECK FAILED: unsupported language in " + rel)
                lic = '<a href="' + license_url + '" rel="license noopener" target="_blank" dir="ltr">CC BY-NC 4.0</a>'
                partner_url = "https://infinitle.com/" + ("" if lang == "en" else lang + "/") + "partners.html"
                partner = '<a href="' + partner_url + '">' + _html.escape(translated(en_partners, lang), quote=False) + "</a>"
                text = _html.escape(translated(en_notice, lang), quote=False).replace("{license}", lic)
                business = _html.escape(translated(en_business, lang), quote=False).replace("{partners}", partner)
                notice = '<p class="inf-data-license" style="margin:16px 0;font-size:14px;line-height:1.6">' + text + " " + business + "</p>\n"
                h = notice_re.sub("", h)
                if '<div class="data-grid2">' in h:
                    h = h.replace('<div class="data-grid2">', notice + '<div class="data-grid2">', 1)
                elif domain == "middleeastagent.com" and "</table></div>" in h:
                    h = h.replace("</table></div>", "</table></div>" + notice, 1)
                elif domain == "infinitle.com" and sub == "editorial-policy.html" and "</div>\n</div></main>" in h:
                    h = h.replace("</div>\n</div></main>", notice + "</div>\n</div></main>", 1)
                elif "</main>" in h:
                    if domain == "infinitle.com" and "</div></main>" in h:
                        h = h.replace("</div></main>", notice + "</div></main>", 1)
                    else:
                        h = h.replace("</main>", notice + "</main>", 1)
                else:
                    raise SystemExit("BUILD CHECK FAILED: no place for dataset license notice in " + rel)
            if h != original:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(h)


def main():
    domain = detect_domain()
    cfg = SITES[domain]
    gen_langs = generate_extra_languages(domain)

    nav_by_lang = {}
    for lc in ("en", "ar", "fr", "tr", "ckb"):
        hp = os.path.join(ROOT, "index.html" if lc == "en" else os.path.join(lc, "index.html"))
        if os.path.exists(hp):
            nv = extract_nav(open(hp, encoding="utf-8", errors="replace").read(), lc)
            dp = os.path.join(ROOT, "data.html" if lc == "en" else os.path.join(lc, "data.html"))
            if os.path.exists(dp) and not any(h == "data.html" for _, h in nv):
                nv.append((UI[lc].get("data_nav", "البيانات" if lc == "ar" else "Data"), "data.html"))
            nav_by_lang[lc] = nv
        else:
            nav_by_lang[lc] = []

    html_files = []
    for root, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in (".git", ".github", "notrack", "node_modules")]
        for f in files:
            if f.endswith(".html") and not (f.startswith("google") and len(f) < 35):
                rel = os.path.relpath(os.path.join(root, f), ROOT).replace("\\", "/")
                html_files.append(rel)

    count = 0
    for rel in sorted(html_files):
        lang = "en"
        for lc in ("ar", "fr", "tr", "ckb"):
            if rel == f"{lc}/index.html" or rel.startswith(f"{lc}/"):
                lang = lc
                break
        nav = nav_by_lang.get(lang, nav_by_lang.get("en", []))
        if rel in ("index.html", "ar/index.html", "fr/index.html", "tr/index.html", "ckb/index.html"):
            transform_home(domain, cfg, rel, lang, nav)
        else:
            transform_inner(domain, cfg, rel, lang, nav)
        _p = os.path.join(ROOT, rel)
        with open(_p, encoding="utf-8") as _f:
            _h = _f.read()
        _synced = sync_site18(_h, lang)
        if _synced != _h:
            with open(_p, "w", encoding="utf-8") as _f:
                _f.write(_synced)
        count += 1
    # Update sitemap first so footer counts match sitemap.xml and infinitle.com hub identically (Item 7)
    update_sitemap_langs(domain, gen_langs)
    sm_p = os.path.join(ROOT, "sitemap.xml")
    if os.path.exists(sm_p):
        _locs = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", open(sm_p, encoding="utf-8", errors="replace").read())
        en_n = ar_n = 0
        for _u in _locs:
            _path = re.sub(r"^https?://[^/]+", "", _u)
            if _path.startswith("/ar/") or _path == "/ar": ar_n += 1
            elif not _path.startswith(("/fr/", "/tr/", "/ckb/")) and _path not in ("/fr", "/tr", "/ckb"): en_n += 1
        tot_n = len(_locs)
    else:
        en_n = sum(1 for r in html_files if not r.startswith(("ar/", "fr/", "tr/", "ckb/")))
        ar_n = sum(1 for r in html_files if r.startswith("ar/"))
        tot_n = len(html_files)
    cov_en = f'<div class="f-coverage" style="font-size:12px;color:var(--muted,#64748b);margin-top:8px">Published sitemap pages: {en_n} EN · {ar_n} AR ({tot_n:,} across 5 languages) · Network: 10,971 sitemap pages · 11,091 pages in agent search · Measured 2026-12-31</div>'
    cov_ar = f'<div class="f-coverage" style="font-size:12px;color:var(--muted,#64748b);margin-top:8px">صفحات خريطة الموقع المنشورة: {en_n} بالإنجليزية · {ar_n} بالعربية ({tot_n:,} عبر 5 لغات) · الشبكة: 10,971 صفحة في خريطة الموقع · 11,091 صفحة في بحث الوكيل · قياس 2026-12-31</div>'
    for rel in html_files:
        _p = os.path.join(ROOT, rel)
        _h = open(_p, encoding="utf-8", errors="replace").read()
        if "f-coverage" not in _h and "</footer>" in _h:
            _cov = cov_ar if rel.startswith("ar/") else cov_en
            _h = _h.replace("</footer>", _cov + "</footer>", 1)
            open(_p, "w", encoding="utf-8").write(_h)


    # Phase 2 Proof Layer: Verification Ledger on entity/guide pages & Trust Score on data.html
    import sys as _sys
    _sys.path.insert(0, os.path.join(ROOT, ".github", "scripts"))
    import trust_rules as _trust

    _TRUST_BY_DOMAIN = {}
    _trust_site = next((k for k, v in _trust.DATASETS.items() if v[0] == domain.replace(".", "-")), None)
    if _trust_site:
        with open(os.path.join(ROOT, _trust.DATASETS[_trust_site][1]), encoding="utf-8") as _f:
            _TRUST_BY_DOMAIN[domain] = _trust.score_dataset(_trust_site, json.load(_f))
    elif domain == "dubaiguidelines.com":
        _trust_site = "dubaiguidelines"
        _TRUST_BY_DOMAIN[domain] = _trust.score_guidelines(ROOT)

    _TRUST_LABELS = {
        "en": ("Trust score", "official/primary", "checked ≤90d", "Checked", "Check date not recorded", "records", "secondary", "indicative", "Coverage & Trust", "Report correction"),
        "ar": ("درجة الثقة", "مصادر رسمية/أولية", "تم فحصها خلال 90 يوماً", "تم الفحص", "تاريخ الفحص غير مسجّل", "سجلات", "ثانوية", "استرشادية", "خريطة التغطية", "الإبلاغ عن تصحيح"),
        "fr": ("Score de confiance", "sources officielles/primaires", "vérifiés depuis ≤90 j", "Vérifié le", "Date de vérification non enregistrée", "entrées", "secondaires", "indicatives", "Couverture et confiance", "Signaler une correction"),
        "tr": ("Güven puanı", "resmî/birincil", "son 90 günde kontrol edildi", "Kontrol tarihi", "Kontrol tarihi kaydedilmemiş", "kayıt", "ikincil", "gösterge niteliğinde", "Kapsam ve güven", "Düzeltme bildir"),
        "ckb": ("نمرەی متمانە", "سەرچاوەی فەرمی/سەرەتایی", "لە ماوەی ٩٠ ڕۆژدا پشکنراو", "پشکنراو", "بەرواری پشکنین تۆمار نەکراوە", "تۆمار", "لاوەکی", "ڕێنمایی", "نەخشەی داپۆشین و متمانە", "ڕاپۆرتکردنی هەڵە"),
    }
    _GOV_DOMAINS = (
        ".gov.ae", "khda.gov.ae", "adek.gov.ae", "spea.shj.ae", "dha.gov.ae", "doh.gov.ae",
        "mohap.gov.ae", "sha.shj.ae", "dld.gov.ae", "dsc.gov.ae", "difc.ae", "dmcc.ae",
        "adgm.com", "jafza.ae", "dafz.ae", "dso.ae", "dic.ae", "tecomgroup.ae", "shams.ae",
        "rakez.com", "ifza.com", "meydanfz.ae", "masdar.ae", "hamriyahfreezone.ae",
        "saif-zone.com", "ajmanfreezone.ae", "fujairahfreezone.com", "uaqftz.com",
        "kizad.ae", "twofour54.com", "dubaisouth.ae", "rta.ae", "dewa.gov.ae", "u.ae",
    )
    _SEC_DOMAINS = ("wikipedia.org", "tripadvisor.", "timeout", "zomato.", "bayut.", "propertyfinder.", "whichschooladvisor.", "edsarabia.")
    _SKIP_DOMAINS = (
        "infinitle.com", "dubaiite.com", "elites.ae", "internationalschools.ae", "gulfproperty.ae",
        "finedining.ae", "uaefz.ae", "antiaging.ae", "surgeons.ae", "oldmoney.ae", "dubaimesh.com",
        "dubaiboutiques.com", "dubaiguidelines.com", "robos.ae", "embodied.ae", "synth.ae", "ai1.ae",
        "arabcamelracing.com", "middleeastagent.com", "fonts.googleapis.com", "fonts.gstatic.com",
        "googletagmanager.com", "google-analytics.com", "schema.org", "w3.org", "x.com", "twitter.com",
        "linkedin.com", "instagram.com", "facebook.com", "youtube.com", "api.web3forms.com",
    )
    _TOP_PAGES = {"index.html", "data.html", "about.html", "contact.html", "privacy.html", "terms.html", "methodology.html", "search.html", "404.html"}
    _ext_re = re.compile(r'href=["\'](https?://([^/"\']+)(/[^"\']*)?)["\']', re.I)

    def _classify_source(page_html):
        for m in _ext_re.finditer(page_html):
            url, host = m.group(1), m.group(2).lower()
            if host.startswith("www."):
                host = host[4:]
            if any(host == sd or host.endswith("." + sd) for sd in _SKIP_DOMAINS):
                continue
            _shared = _trust.classify_url(url, "Indicative", _trust_site)
            if _shared == "Secondary" or any(sd in host for sd in _SEC_DOMAINS):
                return host, url, "Secondary", "ثانوي", "#fef3c7", "#92400e"
            if any(host == gd or host.endswith(gd) for gd in _GOV_DOMAINS):
                return host, url, "Official", "رسمي", "#e6f4f1", "#0f766e"
            return host, url, "Official site", "الموقع الرسمي", "#e8f1f8", "#0f4c81"
        return domain, f"https://{domain}/data.html", "Indicative", "استرشادي", "#f1f5f9", "#475569"

    _ledger_dates = {}
    _ledger_default = None
    if _trust_site in _trust.DATASETS:
        with open(os.path.join(ROOT, _trust.DATASETS[_trust_site][1]), encoding="utf-8") as _f:
            _ld = json.load(_f)
        _lmta = _ld.get("meta", {}) if isinstance(_ld, dict) else {}
        _ledger_default = _trust.parse_date((_lmta or {}).get("checked")) or _trust.parse_date(_ld.get("checked") if isinstance(_ld, dict) else None)
        for _r in _trust.dataset_rows(_ld, _trust.DATASETS[_trust_site][2]):
            _id = _r.get("id") or _r.get("slug")
            if _id and _r.get("checked"):
                _ledger_dates[str(_id)] = _trust.parse_date(_r.get("checked"))

    def _ledger_date_text(sub, page_html, lc):
        d = _ledger_default
        slug = os.path.splitext(os.path.basename(sub))[0]
        if slug in _ledger_dates:
            d = _ledger_dates[slug]
        if domain == "dubaiguidelines.com":
            m = re.search(r"Last checked:\s*(\d{4}-\d{2}-\d{2})", page_html)
            if not m:
                en_p = os.path.join(ROOT, sub)
                if os.path.isfile(en_p):
                    m = re.search(r"Last checked:\s*(\d{4}-\d{2}-\d{2})", open(en_p, encoding="utf-8").read())
            d = _trust.parse_date(m.group(1)) if m else None
        labels = _TRUST_LABELS.get(lc, _TRUST_LABELS["en"])
        return f"{labels[3]} {d.isoformat()}" if d else labels[4]

    for rel in html_files:
        _p = os.path.join(ROOT, rel)
        _h = open(_p, encoding="utf-8", errors="replace").read()
        _parts = rel.replace("\\\\", "/").split("/")
        _is_lang_dir = _parts[0] in ("ar", "fr", "tr", "ckb")
        _lc = _parts[0] if _is_lang_dir else "en"
        _sub = "/".join(_parts[1:]) if _is_lang_dir else rel
        _is_ar = _lc == "ar"
        _base = _sub.split("/")[-1].lower()

        # 1. Trust Score banner on data.html
        if _sub.lower() == "data.html" and domain in _TRUST_BY_DOMAIN:
            _v = _TRUST_BY_DOMAIN[domain]
            _L = _TRUST_LABELS.get(_lc, _TRUST_LABELS["en"])
            _primary = _v["official_gov"] + _v["official_site"]
            _pct = f'{_v["pct_official_or_primary"]:g}% {_L[1]} ({_primary} / {_v["records"]})'
            if _v["pct_checked_90d"] is None:
                _fresh = _L[4]
            else:
                _fresh = f'{_v["pct_checked_90d"]:g}% {_L[2]} · {_L[3]} {_v["checked_date"]}'
            _note = f'{_v["records"]} {_L[5]}'
            if _v["secondary"]:
                _note += f' · {_v["secondary"]} {_L[6]}'
            if _v["indicative"]:
                _note += f' · {_v["indicative"]} {_L[7]}'
            _lang_prefix = "" if _lc == "en" else _lc + "/"
            _t_html = (
                f'<div class="inf-trust-bar" style="max-width:1120px;margin:14px auto;padding:12px 16px;'
                f'background:#f8fafc;border:1px solid #cbd5e1;border-radius:10px;font-size:13px;color:#334155;'
                f'display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between">'
                f'<span><strong>{_L[0]}:</strong> {_pct} · {_fresh} ({_note})</span>'
                f'<span><a href="https://infinitle.com/{_lang_prefix}coverage.html" style="color:#0f4c81;font-weight:600;text-decoration:none">'
                f'{_L[8]}</a> · '
                f'<a href="https://infinitle.com/{_lang_prefix}corrections.html" style="color:#0f4c81;text-decoration:none">'
                f'{_L[9]}</a></span></div>'
            )
            _existing = re.search(r'<div class="inf-trust-bar"[^>]*>.*?</div>', _h, re.S)
            if _existing:
                _h = _h[:_existing.start()] + _t_html + _h[_existing.end():]
                open(_p, "w", encoding="utf-8").write(_h)
            elif "</header>" in _h:
                _h = _h.replace("</header>", "</header>\n" + _t_html, 1)
                open(_p, "w", encoding="utf-8").write(_h)

        # 2. Verification Ledger on entity / detail pages
        elif ("/" in _sub or _base not in _TOP_PAGES) and "inf-vledger" in _h:
            _existing_ledger = re.search(r'<aside class="inf-vledger".*?</aside>', _h, re.S)
            if _existing_ledger:
                _ledger = _existing_ledger.group(0)
                _lm = re.search(r'<a href="([^"]+)"[^>]*>(.*?)</a>', _ledger, re.S)
                if _lm:
                    _lu = html.unescape(_lm.group(1))
                    _lt = _trust.classify_url(_lu, "Indicative", _trust_site)
                    if _lt == "Secondary":
                        _new_label = {"en": "Secondary", "ar": "ثانوي", "fr": "Secondaire", "tr": "İkincil", "ckb": "لاوەکی"}.get(_lc, "Secondary")
                        _ledger2 = re.sub(r'<span style="background:[^"]*;padding:2px 8px;border-radius:999px;font-weight:700;font-size:11px">.*?</span>',
                                          f'<span style="background:#fef3c7;color:#92400e;padding:2px 8px;border-radius:999px;font-weight:700;font-size:11px">{_new_label}</span>', _ledger, flags=re.S)
                        if _ledger2 != _ledger:
                            _h = _h[:_existing_ledger.start()] + _ledger2 + _h[_existing_ledger.end():]
                            open(_p, "w", encoding="utf-8").write(_h)

        elif ("/" in _sub or _base not in _TOP_PAGES) and "inf-vledger" not in _h:
            _host, _surl, _lbl_en, _lbl_ar, _bg, _fg = _classify_source(_h)
            _lbl = _lbl_ar if _is_ar else _lbl_en
            _ledger_tr = {
                "fr": {"Official": "Officiel", "Official site": "Site officiel", "Secondary": "Secondaire", "Indicative": "Indicatif"},
                "tr": {"Official": "Resmî", "Official site": "Resmî site", "Secondary": "İkincil", "Indicative": "Gösterge niteliğinde"},
                "ckb": {"Official": "فەرمی", "Official site": "ماڵپەڕی فەرمی", "Secondary": "لاوەکی", "Indicative": "ڕێنمایی"},
            }
            if _lc in _ledger_tr:
                _lbl = _ledger_tr[_lc].get(_lbl_en, _lbl_en)
            _v_html = (
                f'<aside class="inf-vledger" aria-label="Verification ledger" '
                f'style="max-width:1120px;margin:18px auto 12px;padding:10px 14px;background:#ffffff;'
                f'border:1px solid #e2e8f0;border-radius:10px;font-size:12.5px;color:#475569;'
                f'display:flex;flex-wrap:wrap;gap:8px;align-items:center">'
                f'<span><strong>{"سجل التحقق" if _is_ar else "Verification ledger"}:</strong> '
                f'{"المصدر" if _is_ar else "Source"}: <a href="{_surl}" target="_blank" rel="noopener" style="color:#0f4c81">{_host}</a></span>'
                f'<span>· {_ledger_date_text(_sub, _h, _lc)} ·</span>'
                f'<span style="background:{_bg};color:{_fg};padding:2px 8px;border-radius:999px;font-weight:700;font-size:11px">{_lbl}</span>'
                f'<span style="margin-inline-start:auto"><a href="https://infinitle.com/{"ar/" if _is_ar else ""}corrections.html" style="color:#64748b;text-decoration:none">'
                f'{"الإبلاغ عن تصحيح ↗" if _is_ar else "Report correction ↗"}</a></span></aside>'
            )
            if "</main>" in _h:
                _h = _h.replace("</main>", _v_html + "\n</main>", 1)
                open(_p, "w", encoding="utf-8").write(_h)
            elif "<footer" in _h:
                _h = _h.replace("<footer", _v_html + "\n<footer", 1)
                open(_p, "w", encoding="utf-8").write(_h)

    # Keep the uaefz.ae data-page authority count aligned with the computed trust score.
    if domain == "uaefz.ae":
        _uz = _TRUST_BY_DOMAIN[domain]
        for _lc2 in ("en", "ar", "fr", "tr", "ckb"):
            _dp = os.path.join(ROOT, "data.html" if _lc2 == "en" else os.path.join(_lc2, "data.html"))
            if not os.path.isfile(_dp):
                continue
            _dh = open(_dp, encoding="utf-8").read()
            _new, _n = re.subn(
                r'(<div class="data-kpi"><b>)\d+ / \d+(</b><span>[^<]*emaarmalls\.ae[^<]*</span></div>)',
                lambda m: m.group(1) + f'{_uz["official_gov"] + _uz["official_site"]} / {_uz["records"]}' + m.group(2),
                _dh, count=1)
            if _new != _dh:
                open(_dp, "w", encoding="utf-8").write(_new)

    apply_dataset_licenses(ROOT)
    import sys as _proof_sys
    _proof_dir = os.path.join(str(ROOT), ".github", "scripts")
    if _proof_dir not in _proof_sys.path:
        _proof_sys.path.insert(0, _proof_dir)
    from dataset_proof import apply_dataset_proof
    apply_dataset_proof(ROOT)
    from geo_build import apply_geo
    apply_geo(ROOT, domain)

    from mobile_nav import apply_mobile_nav
    apply_mobile_nav(ROOT, domain)

    import sys as _seo_sys
    _seo_dir = os.path.join(str(ROOT), ".github", "scripts")
    if _seo_dir not in _seo_sys.path:
        _seo_sys.path.insert(0, _seo_dir)
    from seo_indexing import apply_seo_indexing
    apply_seo_indexing(ROOT, domain)

    # Build-time safety checks (Items 1 & 9): fail if Python dict reprs or stale site counts exist
    bad_dict = []
    bad_stale = []
    stale_re = re.compile(r"\b(?:14|15|16|17|18)[\s-]site\b", re.I)
    for rel in html_files:
        _h = open(os.path.join(ROOT, rel), encoding="utf-8", errors="replace").read()
        if "{'" in _h or "{&#x27;" in _h:
            bad_dict.append(rel)
        if stale_re.search(_h):
            bad_stale.append(rel)
    if bad_dict:
        raise SystemExit(f"BUILD CHECK FAILED on {domain}: raw Python dict repr found in {bad_dict[:5]}")
    if bad_stale:
        raise SystemExit(f"BUILD CHECK FAILED on {domain}: stale site-count string found in {bad_stale[:5]}")

    apply_logo_removal_sweep(ROOT)
    apply_ghost_icons_sweep(ROOT)
    print(f"{domain}: redesigned {count} HTML pages cleanly (EN={en_n}, AR={ar_n}, total={tot_n}; langs: en, ar" + (", " + ", ".join(gen_langs) if gen_langs else "") + ").")

if __name__ == "__main__":
    main()
