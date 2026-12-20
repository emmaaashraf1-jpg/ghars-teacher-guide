# -*- coding: utf-8 -*-
"""غلاف الدليل التعريفيّ وفهرسه — نموذج «الكرّاسة المفتوحة» (مرجع Casebook) كاملًا: _intro-v2.html"""
import sys, os, json
ROOT = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'gen26.py'), encoding='utf-8').read()
ns = {'__file__': os.path.join(HERE, 'gen26.py'), 'sys': sys}
exec(src[:src.index("def label(")], ns)
CH, PH, EYEBROW, TITLE1, TITLE2, LEAD, CHIPS, STATS = (ns[k] for k in ('CH','PH','EYEBROW','TITLE1','TITLE2','LEAD','CHIPS','STATS'))
ORD = 'الأولى الثانية الثالثة'.split()

def toc(pi):
    pn, ids, c, cd = PH[pi]
    rows = ''.join(f'<a class="tl" href="intro-guide.html#{ch["id"]}" data-img="{ch["img"]}" data-d="{ch["desc"]}"><i>{ch["num"]}</i><b>{ch["title"]}</b><span class="dots"></span></a>' for ch in CH if ch['ph'] == pi)
    return f'<div class="tp{" on" if pi==0 else ""}" data-ph="{pi}" style="--c:{c}"><span class="tph">المرحلة {ORD[pi]}</span><h3>{pn}</h3><div class="tls">{rows}</div></div>'

RIBS = ''.join(f'<button class="rb{" on" if i==0 else ""}" data-ph="{i}" style="--c:{c}">{pn}</button>' for i, (pn, _, c, _) in enumerate(PH))
CHIP = ''.join(f'<li>{x}</li>' for x in CHIPS)
STAT = ''.join(f'<span>{x}</span>' for x in STATS)

BODY = f'''<header class="nav"><div class="in"><a class="brand" href="index.html"><img src="brand/logo-ghars.webp" alt="غرس القيم"><div><b>دليل المعلمة</b><small>نادي غرس القيم للطفولة</small></div></a>
<a class="btn" href="index.html">الصفحة الرئيسيّة</a></div></header>
<main class="desk" id="desk">
<div class="book" id="book">
  <div class="half left">
    <div class="pg pl">{''.join(toc(i) for i in range(3))}<div class="lens" id="lens" style="background-image:url({CH[0]['img']})"></div><p class="ld" id="ld">{CH[0]['desc']}</p></div>
    <div class="ribs">{RIBS}</div>
    <div class="leaf" id="leaf">
      <div class="face front"><div class="frame"><img class="logo" src="brand/logo-ghars.webp" alt=""><span class="eb">{EYEBROW}</span><h2>{TITLE1}<br>{TITLE2}</h2></div></div>
      <div class="face back pg pr"><span class="eb">{EYEBROW}</span><h1>{TITLE1}<br>{TITLE2}</h1><p class="lead">{LEAD}</p><ul class="chips">{CHIP}</ul><div class="stats">{STAT}</div>
        <a class="go" href="intro-guide.html#start">ابدئي من هنا <span>←</span></a></div>
    </div>
  </div>
  <div class="half right"></div>
</div>
<div class="mob">
  <section class="mpr"><span class="eb">{EYEBROW}</span><h1>{TITLE1}<br>{TITLE2}</h1><p class="lead">{LEAD}</p><ul class="chips">{CHIP}</ul><div class="stats">{STAT}</div><a class="go" href="intro-guide.html#start">ابدئي من هنا <span>←</span></a></section>
  <section class="mtoc">{''.join(toc(i).replace(' on"','"') for i in range(3))}</section>
</div>
</main>'''

CSS = r'''
@font-face{font-family:'AlAwwal';src:url('assets/fonts/AlAwwal-Regular.woff2') format('woff2');font-weight:400}
@font-face{font-family:'AlAwwal';src:url('assets/fonts/AlAwwal-Bold.woff2') format('woff2');font-weight:700}
@font-face{font-family:'Saudi';src:url('assets/fonts/Saudi-Regular.woff2') format('woff2');font-weight:400}
@font-face{font-family:'Saudi';src:url('assets/fonts/Saudi-Bold.woff2') format('woff2');font-weight:700}
:root{--teal:#0F6B64;--teal-d:#0A4A45;--ink:#26403D;--ink2:#4B433E;--hair:#E3DDD4;--paper:#FBF6EC;--gold:#C9A25A;--ease:cubic-bezier(.22,.8,.24,1)}
*{box-sizing:border-box;margin:0}
body{font-family:'Saudi',sans-serif;color:var(--ink2);direction:rtl;background:#C8955A}
h1,h2,h3{font-family:'AlAwwal',serif;font-weight:700}
a{color:inherit;text-decoration:none}
.nav{position:fixed;top:0;inset-inline:0;z-index:60;background:rgba(250,248,244,.9);backdrop-filter:blur(14px);border-bottom:1px solid var(--hair)}
.nav .in{max-width:1280px;margin:0 auto;padding:0 32px;display:flex;align-items:center;justify-content:space-between;height:76px}
.brand{display:flex;align-items:center;gap:12px}.brand img{width:46px;height:46px}.brand b{display:block;font-family:'AlAwwal';font-size:17px;color:var(--ink)}.brand small{font-size:12px;color:#7a716b}
.btn{display:inline-flex;padding:11px 20px;border-radius:999px;font-weight:700;font-size:14px;background:var(--teal);color:#fff;transition:background .3s}.btn:hover{background:var(--teal-d)}
/* المكتب: صورة حقيقيّة */
.desk{min-height:100vh;padding:110px 0 50px;display:grid;place-items:center;position:relative;overflow:hidden;background:#C8955A url(assets/intro/desk.webp) center/cover no-repeat}
@media(max-width:860px){.desk{background-image:url(assets/intro/desk-m.webp)}}
.book{direction:ltr;position:relative;z-index:2;width:min(1180px,90vw);aspect-ratio:1.6;display:grid;grid-template-columns:1fr 1fr;perspective:2600px;transform:translateX(25%);transition:transform 1.3s var(--ease) .25s}
.book.open{transform:none}
.half{position:relative;transform-style:preserve-3d}.pg,.face,.ribs{direction:rtl}
.pg{background:var(--paper);padding:7% 8%;position:relative;overflow:hidden;height:100%}
.pl{border-radius:14px 0 0 14px;background:linear-gradient(270deg,#E9DEC8,var(--paper) 10%);box-shadow:0 30px 50px rgba(40,22,8,.4);opacity:0;transition:opacity .4s .5s}
.book.open .pl{opacity:1}
/* الورقة الأولى: وجهها الغلاف، وظهرها الصفحة اليمنى */
.leaf{position:absolute;inset:0;transform-origin:left center;transform-style:preserve-3d;transition:transform 1.4s cubic-bezier(.6,.05,.25,1) .3s;z-index:5}
.book.open .leaf{transform:rotateY(180deg)}
.face{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden}
.front{border-radius:14px 4px 4px 14px;background:radial-gradient(90% 70% at 30% 25%,#147A72,#0A4A45 70%);box-shadow:inset -10px 0 18px rgba(0,0,0,.25),0 30px 50px rgba(20,10,4,.45);display:grid;place-items:center;transform:rotateY(180deg)}
.front:before{content:"";position:absolute;inset:0;border-radius:inherit;background:repeating-linear-gradient(35deg,rgba(255,255,255,.025) 0 2px,transparent 2px 5px)}
.frame{position:relative;width:82%;height:84%;border:1.5px solid rgba(201,162,90,.7);border-radius:8px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:14px;padding:0 8%}
.frame:after{content:"";position:absolute;inset:8px;border:1px solid rgba(201,162,90,.35);border-radius:5px}
.frame .logo{width:96px;height:96px;background:#FBF6EC;border-radius:50%;padding:10px}
.frame .eb{color:#E9D3A4}.frame h2{color:var(--gold);font-size:clamp(24px,2.6vw,40px);line-height:1.35}
.back{border-radius:0 14px 14px 0;background:linear-gradient(90deg,#E9DEC8,var(--paper) 10%);box-shadow:0 30px 50px rgba(40,22,8,.4);transform:none;padding:7% 8%}
/* الترتيب: الورقة في النصف الأيسر، ولما تنقلب تستقرّ على الأيمن */
.half.left .leaf{transform-origin:right center;transform:rotateY(0)}
.book.open .half.left .leaf{transform:rotateY(-180deg)}
.half.left .front{transform:none}
.half.left .back{transform:rotateY(180deg)}
.eb{font-size:13px;color:#9a6a2a;font-weight:700}
.pr h1,.mpr h1{font-size:clamp(28px,3vw,46px);line-height:1.3;color:var(--ink);margin:16px 0}
.lead{font-size:15.5px;line-height:2;color:#55605a}
.chips{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:8px;margin:20px 0}
.chips li{font-size:13px;border:1px solid #D9CDB8;border-radius:999px;padding:5px 12px;color:#5b4a33}
.stats{display:flex;gap:18px;border-top:1px dashed #D6C8B0;padding-top:16px}.stats span{font:700 14px 'Saudi';color:var(--ink)}
.go{display:inline-flex;gap:10px;margin-top:26px;padding:12px 24px;border-radius:999px;background:var(--teal);color:#fff;font-weight:700;font-size:15px;transition:background .3s,gap .3s}.go:hover{background:var(--teal-d);gap:16px}
/* الفهرس */
.tp{position:absolute;inset:7% 9% 7% 8%;opacity:0;transform:translateX(-18px);transition:opacity .5s,transform .7s var(--ease);pointer-events:none}
.tp.on{opacity:1;transform:none;pointer-events:auto}
.tph{font:700 12px 'Saudi';color:var(--c)}.tp h3{font-size:28px;color:var(--ink);margin:4px 0 16px}
.tl{display:flex;align-items:baseline;gap:12px;padding:10px 0;color:#2e3733;border-bottom:1px solid #EDE3D1;transition:padding .3s var(--ease),color .3s}
.tl i{font:700 15px 'AlAwwal';font-style:normal;color:var(--c);width:28px}.tl b{font-size:16.5px}
.tl .dots{flex:1;border-bottom:2px dotted #D8CBB4;margin-inline-start:8px}
.tl:hover,.tl.cur{padding-inline-start:10px;color:var(--c)}
.lens{position:absolute;left:6%;bottom:6%;width:27%;aspect-ratio:1;border-radius:50%;background:center/cover;border:6px solid #fff;box-shadow:0 12px 26px rgba(40,25,10,.3)}
.ld{position:absolute;left:37%;right:9%;bottom:8%;font-size:13.5px;line-height:1.85;color:#6a6258;min-height:3.7em}
.lens.sw,.ld.sw{animation:fd .45s}@keyframes fd{from{opacity:.2}}
.ribs{position:absolute;left:-40px;top:9%;display:flex;flex-direction:column;gap:10px;z-index:1;opacity:0;transition:opacity .5s 1.4s}
.book.open .ribs{opacity:1}
.rb{width:40px;height:132px;border:0;background:var(--c);color:#fff;font:700 13px 'Saudi';writing-mode:vertical-rl;cursor:pointer;border-radius:6px 0 0 6px;box-shadow:-3px 3px 8px rgba(0,0,0,.22);transition:transform .3s,opacity .3s;opacity:.7;transform:translateX(9px)}
.rb.on,.rb:hover{opacity:1;transform:none}
.mob{display:none}
@media (prefers-reduced-motion:reduce){.book,.leaf{transition:none}}
@media(max-width:860px){.book{display:none}.mob{display:block;width:92vw;position:relative;z-index:2}
 .mpr,.mtoc{background:var(--paper);border-radius:18px;padding:28px 24px;box-shadow:0 20px 40px rgba(40,22,8,.35)}
 .mtoc{margin-top:18px}.mtoc .tp{position:static;opacity:1;transform:none;pointer-events:auto;margin-bottom:22px}
 .nav .brand div{display:none}}
'''

JS = r'''
const book=document.getElementById('book');setTimeout(()=>book.classList.add('open'),350);
document.querySelectorAll('.rb').forEach(b=>b.onclick=()=>{document.querySelectorAll('.book .rb,.book .tp').forEach(x=>x.classList.toggle('on',x.dataset.ph===b.dataset.ph))});
const lens=document.getElementById('lens'),ld=document.getElementById('ld');
document.querySelectorAll('.book .tl').forEach(a=>a.onmouseenter=()=>{document.querySelectorAll('.book .tl').forEach(x=>x.classList.toggle('cur',x===a));lens.style.backgroundImage='url('+a.dataset.img+')';ld.textContent=a.dataset.d;[lens,ld].forEach(e=>{e.classList.remove('sw');void e.offsetWidth;e.classList.add('sw')})});
if(location.search.includes('open'))book.classList.add('open');
'''

html = f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>الدليل التعريفيّ — نموذج الكرّاسة</title><link rel="icon" href="favicon.ico"><style>{CSS}</style></head><body>{BODY}<script>{JS}</script></body></html>'''
open(os.path.join(HERE, '_base.html'), 'w', encoding='utf-8').write(html)
print('ok', len(html))
