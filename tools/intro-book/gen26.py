# -*- coding: utf-8 -*-
"""نماذج غلاف الدليل التعريفيّ وفهرسه — _intro-ideas1.html (أربعة نماذج من مراجع motionsites)."""
import sys, os, json
ROOT = sys.argv[1]
TABS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ig_tabs.json'), encoding='utf-8'))

ORDER = ['start','vision','components','subjects','annual-plan','dayflow','fitness','lesson','ask','signals','corners','songs','manners','assessment','scope','unit','nutrition','rules']
IMG = {'start':'ch01-start','vision':'ch02-vision','components':'ch03-components','subjects':'ch04-subjects','annual-plan':'ch05-plan','dayflow':'ch06-dayflow','fitness':'ch07-fitness','lesson':'ch08-lesson','ask':'ch02-vision','signals':'ch09-signals','corners':'ch10-corners','songs':'ch11-songs','manners':'ch12-manners','assessment':'ch13-assessment','scope':'ch14-scope','unit':'ch15-unit','nutrition':'ch16-nutrition','rules':'ch01-start'}
PH = [('تأسيسٌ ورؤية', ORDER[0:5], '#1A9488', '#0F5F57'), ('تنفيذٌ يوميّ', ORDER[5:11], '#C98A23', '#7A4E10'), ('محتوًى ومراجع', ORDER[11:18], '#6C3418', '#4E240F')]
AR = '٠١٢٣٤٥٦٧٨٩'
def an(n): return ''.join(AR[int(c)] for c in f'{n:02d}')

CH = []
for pi, (pn, ids, c, cd) in enumerate(PH):
    for pid in ids:
        t = TABS.get(pid, {})
        n = ORDER.index(pid) + 1
        if pid == 'start':
            short, title, desc = 'ابدئي من هنا', 'ابدئي من هنا', 'كيف تنتقل المعلمة من التخطيط إلى التنفيذ بثقةٍ ووضوح.'
        else:
            short = t['tab'].split(' ', 1)[1]; title = t['h']; desc = t['p']
        CH.append(dict(id=pid, n=n, num=an(n), short=short, title=title, desc=desc, img=f'assets/chapters/{IMG[pid]}.jpg?v=3', ph=pi, c=c, cd=cd))

EYEBROW = 'نادي غرس القيم للطفولة · إصدار المعلّمة'
TITLE1, TITLE2 = 'الدليل التعريفيّ', 'والتشغيليّ للمنهج'
LEAD = 'منظومةٌ تربويّة متكاملة تبدأ من الوحي، وتصل إلى المعرفة والمهارة والسلوك عبر لقاءاتٍ قصيرة، وأركانٍ تطبيقيّة، وآدابٍ صفّيّة حيّة.'
CHIPS = ['مرجعيّة الوحي', 'تكامل المواد', 'التعلّم باللعب', 'التربية بالموقف']
STATS = ['١٧ فصلًا', '٣ مراحل', 'تمهيدي ٤–٦ سنوات']

def label(k, name, ref, refimg, note):
    return f'''<header class="lab"><div class="labt"><span class="k">النموذج {k}</span><b>{name}</b><span class="rn">المرجع: {ref}</span><p>{note}</p></div>
<figure class="ref"><img src="_refs-intro/{refimg}" alt="مرجع {ref}"><figcaption>المرجع · {ref}</figcaption></figure></header>'''

phase_pills = ''.join(f'<button class="pp" data-ph="{i}" style="--c:{c}"><i></i>{pn}</button>' for i, (pn, _, c, _) in enumerate(PH))

# ===== أ: Folio — أغلفة الفصول حول العنوان =====
import math
pos = []
for i in range(18):
    a = math.pi/2 - i * 2*math.pi/18
    x = 50 + 43*math.cos(a); y = 50 - 39*math.sin(a)
    pos.append((x, y, ((i*37) % 13) - 6))
A_COV = ''.join(f'''<a class="cv" data-ph="{ch['ph']}" style="--x:{pos[i][0]:.1f}%;--y:{pos[i][1]:.1f}%;--r:{pos[i][2]}deg;--c:{ch['c']};--d:{i*.05:.2f}s" href="intro-guide.html#{ch['id']}">
<span class="im" style="background-image:url({ch['img']})"></span><span class="nm"><i>{ch['num']}</i>{ch['short']}</span></a>''' for i, ch in enumerate(CH))
A = f'''<section class="m mA" id="A">{label('أ','أغلفة الفصول حول العنوان','Folio','1-Folio.jpg','الفصول الثمانية عشر أغلفةً صغيرة تحوم حول العنوان. أزرار المراحل الثلاث تحت العنوان تُبرز فصول كلّ مرحلة.')}
<div class="st"><div class="covs">{A_COV}</div>
<div class="ctr"><span class="eb">{EYEBROW}</span><h1>{TITLE1}<br>{TITLE2}</h1><p>{LEAD}</p><div class="pps">{phase_pills}</div></div></div></section>'''

# ===== ب: Casebook — كرّاسة مفتوحة، فهرس بثلاث صفحات =====
def toc_page(pi):
    pn, ids, c, cd = PH[pi]
    rows = ''.join(f'<a class="tl" href="intro-guide.html#{ch["id"]}" data-img="{ch["img"]}"><i>{ch["num"]}</i><b>{ch["title"]}</b><span class="dots"></span></a>' for ch in CH if ch['ph'] == pi)
    return f'<div class="tp{" on" if pi==0 else ""}" data-ph="{pi}" style="--c:{c}"><span class="tph">المرحلة {"الأولى الثانية الثالثة".split()[pi]}</span><h3>{pn}</h3>{rows}</div>'
B_RIB = ''.join(f'<button class="rb{" on" if i==0 else ""}" data-ph="{i}" style="--c:{c}">{pn}</button>' for i, (pn, _, c, _) in enumerate(PH))
B = f'''<section class="m mB" id="B">{label('ب','كرّاسة مفتوحة','Casebook','3-Casebook.jpg','الدليل كرّاسة مفتوحة على المكتب: الصفحة اليمنى غلافها، واليسرى فهرسها. شرائط المراحل الثلاث على حافّة الكرّاسة تقلب صفحة الفهرس، وعند المرور على فصل تظهر صورته في الزاوية.')}
<div class="st"><div class="book"><div class="pg pr"><span class="eb">{EYEBROW}</span><h1>{TITLE1}<br>{TITLE2}</h1><p>{LEAD}</p>
<ul class="chips">{''.join(f'<li>{x}</li>' for x in CHIPS)}</ul><div class="stats">{''.join(f'<span>{x}</span>' for x in STATS)}</div></div>
<div class="pg pl">{''.join(toc_page(i) for i in range(3))}<div class="lens" style="background-image:url({CH[0]['img']})"></div></div><div class="ribs">{B_RIB}</div></div></div></section>'''

# ===== ج: Hollow — رفّ في غرفة مضيئة =====
def spines(cls):
    return ''.join(f'<button class="sp{" on" if i==0 else ""}" data-i="{i}" style="--c:{ch["c"]};--cd:{ch["cd"]};--h:{88+((i*29)%12)}%"><i>{ch["num"]}</i><b>{ch["short"]}</b></button>' for i, ch in enumerate(CH))
DATA = json.dumps([{k: ch[k] for k in ('id','num','title','desc','img','c')} | {'pn': PH[ch['ph']][0]} for ch in CH], ensure_ascii=False)
C = f'''<section class="m mC" id="C">{label('ج','رفّ في غرفةٍ مضيئة','Hollow','4-Hollow.jpg','الفصول كعوبُ كتبٍ على رفٍّ خشبيّ في غرفة يدخلها الضوء، بلون مرحلتها. الفصل المختار يخرج من الرفّ ويستدير بغلافه، وتحته اسمه ووصفه.')}
<div class="st"><div class="bgp" style="background-image:url(assets/unit-photo/maskan-card.webp)"></div>
<div class="hd"><span class="eb">{EYEBROW}</span><h1>{TITLE1} {TITLE2}</h1><p>{LEAD}</p></div>
<div class="shelf"><div class="row" id="cRow">{spines('c')}</div><div class="board"></div></div>
<div class="pull" id="cPull"><span class="ph"></span><h3></h3><p></p></div></div></section>'''

# ===== د: Leon — صفّ الكعوب ومرشّح المراحل =====
D = f'''<section class="m mD" id="D">{label('د','صفّ الكعوب ومرشّح المراحل','Leon','5-Leon.jpg','الفصول صفٌّ من الكعوب على ورقٍ كريميّ، يتوسّطه الفصل المفتوح بغلافه. فوق الصفّ أزرار المراحل الثلاث، والسهمان يقلّبان بين الفصول.')}
<div class="st"><div class="hd"><span class="eb">{EYEBROW}</span><h1>{TITLE1} {TITLE2}</h1></div><div class="pps"><button class="pp on" data-ph="-1" style="--c:#26403D"><i></i>كلّ الفصول</button>{phase_pills}</div>
<div class="lane" id="dLane"></div><div class="cap" id="dCap"><span class="n"></span><h3></h3><p></p></div>
<button class="ar nx" id="dN" aria-label="التالي">‹</button><button class="ar pv" id="dP" aria-label="السابق">›</button></div></section>'''

CSS = r'''
@font-face{font-family:'AlAwwal';src:url('assets/fonts/AlAwwal-Regular.woff2') format('woff2');font-weight:400}
@font-face{font-family:'AlAwwal';src:url('assets/fonts/AlAwwal-Bold.woff2') format('woff2');font-weight:700}
@font-face{font-family:'Saudi';src:url('assets/fonts/Saudi-Regular.woff2') format('woff2');font-weight:400}
@font-face{font-family:'Saudi';src:url('assets/fonts/Saudi-Bold.woff2') format('woff2');font-weight:700}
*{box-sizing:border-box;margin:0}
body{font-family:'Saudi',sans-serif;background:#F2EEE8;color:#26332F;direction:rtl}
h1,h3,.lab b{font-family:'AlAwwal',serif;font-weight:700}
.m{padding:40px 4vw 70px;border-bottom:1px solid #E3DBD0}
.lab{display:flex;gap:28px;align-items:flex-start;justify-content:space-between;margin-bottom:22px}
.labt .k{display:inline-block;background:#26403D;color:#fff;border-radius:999px;padding:4px 14px;font-size:13px;margin-inline-end:10px}
.labt b{font-size:26px;color:#26403D}.labt .rn{display:block;margin-top:6px;font-size:14px;color:#9a6a2a;font-weight:700}
.labt p{margin-top:8px;max-width:640px;font-size:15px;line-height:1.9;color:#5d665f}
.ref{width:300px;flex:none;background:#fff;border-radius:12px;padding:6px;box-shadow:0 6px 18px rgba(40,30,20,.12)}
.ref img{width:100%;display:block;border-radius:8px}.ref figcaption{font-size:12px;color:#8a7f70;padding:6px 4px 2px}
.st{position:relative;height:min(860px,92vh);min-height:640px;border-radius:26px;overflow:hidden}
.eb{font-size:13px;letter-spacing:.02em;color:#9a6a2a;font-weight:700}
/* أ */
.mA .st{background:radial-gradient(120% 90% at 50% 50%,#FFFDF9,#F4EFE6)}
.mA .ctr{position:absolute;inset:0;margin:auto;width:46%;height:max-content;text-align:center;z-index:3}
.mA h1{font-size:clamp(34px,4.2vw,62px);line-height:1.25;color:#26403D;margin:14px 0 14px}
.mA .ctr p{font-size:16px;line-height:1.95;color:#56605a;max-width:520px;margin:0 auto 22px}
.pps{display:flex;gap:10px;justify-content:center;flex-wrap:wrap}
.pp{font:700 14px 'Saudi';border:1px solid #E1D8CB;background:#fff;color:#33403c;border-radius:999px;padding:9px 16px;cursor:pointer;display:flex;align-items:center;gap:8px;transition:.3s}
.pp i{width:9px;height:9px;border-radius:50%;background:var(--c)}
.pp:hover,.pp.on{background:var(--c);color:#fff;border-color:var(--c)}.pp:hover i,.pp.on i{background:#fff}
.cv{position:absolute;left:var(--x);top:var(--y);width:104px;transform:translate(-50%,-50%) rotate(var(--r));background:#fff;border-radius:10px;padding:6px 6px 9px;box-shadow:0 10px 24px rgba(50,40,25,.14);text-decoration:none;color:#2c3532;transition:transform .5s cubic-bezier(.2,.8,.2,1),opacity .4s,box-shadow .4s;animation:fl 7s ease-in-out var(--d) infinite alternate;z-index:2;border-top:4px solid var(--c)}
.cv .im{display:block;aspect-ratio:5/3;border-radius:6px;background:center/cover}
.cv .nm{display:block;font:700 12.5px/1.4 'Saudi';margin-top:7px}.cv .nm i{font-style:normal;color:var(--c);margin-inline-end:5px}
.cv:hover{transform:translate(-50%,-56%) rotate(0) scale(1.12);z-index:5;box-shadow:0 18px 36px rgba(50,40,25,.22)}
@keyframes fl{to{translate:0 -8px}}
.mA.f .cv{opacity:.25}.mA.f .cv.hl{opacity:1;transform:translate(-50%,-50%) rotate(0) scale(1.08)}
/* ب */
.mB .st{background:radial-gradient(70% 60% at 30% 20%,rgba(255,240,210,.9),transparent 60%),linear-gradient(160deg,#C9A57A,#8E6A45);display:grid;place-items:center}
.mB .st:after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(95deg,rgba(80,50,20,.05) 0 2px,transparent 2px 22px);pointer-events:none}
.book{position:relative;width:min(1120px,88%);aspect-ratio:1.62;display:grid;grid-template-columns:1fr 1fr;z-index:2;filter:drop-shadow(0 30px 40px rgba(40,22,8,.45));transform:perspective(1800px) rotateX(9deg)}
.pg{background:#FBF6EC;padding:7% 7.5%;position:relative;overflow:hidden}
.pr{border-radius:0 14px 14px 0;background:linear-gradient(90deg,#efe6d4,#FBF6EC 9%)}
.pl{border-radius:14px 0 0 14px;background:linear-gradient(270deg,#efe6d4,#FBF6EC 9%)}
.pr h1{font-size:clamp(28px,3vw,46px);line-height:1.3;color:#26403D;margin:16px 0}
.pr p{font-size:15.5px;line-height:2;color:#55605a}
.chips{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:8px;margin:20px 0}
.chips li{font-size:13px;border:1px solid #D9CDB8;border-radius:999px;padding:5px 12px;color:#5b4a33}
.stats{display:flex;gap:18px;border-top:1px dashed #D6C8B0;padding-top:16px}.stats span{font:700 14px 'Saudi';color:#26403D}
.tp{position:absolute;inset:7% 8%;opacity:0;transform:rotateY(-14deg) translateX(-20px);transform-origin:right;transition:.7s cubic-bezier(.2,.8,.2,1);pointer-events:none}
.tp.on{opacity:1;transform:none;pointer-events:auto}
.tph{font:700 12px 'Saudi';color:var(--c)}.tp h3{font-size:28px;color:#26403D;margin:4px 0 18px}
.tl{display:flex;align-items:baseline;gap:12px;padding:10px 0;text-decoration:none;color:#2e3733;border-bottom:1px solid #EDE3D1;transition:.25s}
.tl i{font-style:normal;font:700 15px 'AlAwwal';color:var(--c);width:28px}.tl b{font-size:16.5px}
.tl .dots{flex:1;border-bottom:2px dotted #D8CBB4;margin-inline-start:8px}
.tl:hover{padding-inline-start:8px;color:var(--c)}
.lens{position:absolute;left:5%;bottom:5%;width:30%;aspect-ratio:1;border-radius:50%;background:center/cover;border:6px solid #fff;box-shadow:0 12px 26px rgba(40,25,10,.3);transition:background-image .3s}
.ribs{position:absolute;left:-40px;top:8%;display:flex;flex-direction:column;gap:10px}
.rb{width:40px;height:130px;border:0;background:var(--c);color:#fff;font:700 13px 'Saudi';writing-mode:vertical-rl;cursor:pointer;border-radius:6px 0 0 6px;box-shadow:-3px 3px 8px rgba(0,0,0,.2);transition:.3s;opacity:.75;transform:translateX(8px)}
.rb.on{opacity:1;transform:none}
/* ج */
.mC .bgp{position:absolute;inset:-20px;background:center 30%/cover;filter:blur(7px) saturate(.9) brightness(1.06);transform:scale(1.05)}
.mC .st:before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(250,244,232,.9) 0%,rgba(250,244,232,.55) 40%,rgba(60,38,20,.25) 100%);z-index:1}
.mC .hd{position:absolute;top:6%;inset-inline:0;text-align:center;z-index:3;padding:0 8%}
.mC h1,.mD h1{font-size:clamp(30px,3.6vw,54px);color:#26403D;margin:10px 0}
.mC .hd p{font-size:16px;line-height:1.9;color:#4d5853;max-width:720px;margin:0 auto}
.shelf{position:absolute;inset-inline:6%;bottom:17%;z-index:3}
.row{display:flex;justify-content:center;align-items:flex-end;gap:5px;height:290px;padding:0 3%}
.sp{width:44px;height:var(--h);border:0;border-radius:4px 4px 2px 2px;background:linear-gradient(90deg,var(--cd),var(--c) 30%,var(--c) 70%,var(--cd));color:#fff;cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:10px;padding:14px 0;box-shadow:inset 0 0 0 1px rgba(255,255,255,.12),0 6px 10px rgba(0,0,0,.18);transition:transform .5s cubic-bezier(.2,.8,.2,1),opacity .4s,width .5s}
.sp i{font:700 13px 'AlAwwal';font-style:normal;opacity:.85}
.sp b{writing-mode:vertical-rl;font:700 14px 'Saudi';letter-spacing:.02em}
.sp:hover{transform:translateY(-14px)}
.board{height:22px;background:linear-gradient(180deg,#B58A5C,#8A6037);border-radius:3px;box-shadow:0 14px 24px rgba(40,22,8,.4)}
.pull{position:absolute;z-index:4;bottom:3%;inset-inline:0;text-align:center}
.pull .ph{font:700 13px 'Saudi';color:var(--c)}.pull h3{font-size:26px;color:#fff;margin:2px 0 4px;text-shadow:0 2px 12px rgba(30,15,5,.5)}.pull p{font-size:15px;line-height:1.8;color:#fff;max-width:640px;margin:0 auto;text-shadow:0 1px 8px rgba(30,15,5,.6)}
.pull .ph{background:#fff;border-radius:999px;padding:3px 12px;display:inline-block}
.sp.on{width:190px;height:96%;transform:none;opacity:1;background:#fff center/cover;border:7px solid #fff;border-top:7px solid var(--c);box-shadow:0 18px 30px rgba(30,15,5,.35)}
.sp.on i,.sp.on b{display:none}
.pull.sw h3,.pull.sw p{animation:sw .6s cubic-bezier(.2,.8,.2,1)}@keyframes sw{from{opacity:0;transform:translateY(12px)}}
/* د */
.mD .st{background:#F6F2EA}
.mD .hd{text-align:center;padding-top:5%}
.mD .pps{margin-top:14px}
.lane{position:absolute;right:50%;top:33%;height:360px;display:flex;transition:transform .7s cubic-bezier(.2,.8,.2,1);align-items:center;gap:8px;perspective:1600px}
.ds{width:52px;height:330px;flex:none;border-radius:5px;background:linear-gradient(90deg,var(--cd),var(--c) 25%,var(--c) 75%,var(--cd));color:#fff;display:flex;flex-direction:column;align-items:center;gap:12px;padding:16px 0;cursor:pointer;box-shadow:0 10px 18px rgba(40,30,20,.18);transition:all .6s cubic-bezier(.2,.8,.2,1);border:0}
.ds i{font:700 14px 'AlAwwal';font-style:normal}.ds b{writing-mode:vertical-rl;font:700 15px 'Saudi'}
.ds.op{width:250px;height:350px;padding:0;background:#fff center/cover;border:8px solid #fff;box-shadow:0 26px 50px rgba(40,30,20,.3);border-top:8px solid var(--c)}
.ds.op i,.ds.op b{display:none}
.ds.dim{opacity:.18;filter:grayscale(1)}
.cap{position:absolute;bottom:6%;inset-inline:0;text-align:center}
.cap .n{font:700 13px 'Saudi';color:#9a6a2a}.cap h3{font-size:26px;color:#26403D;margin:4px 0}.cap p{font-size:15px;color:#5a645e;max-width:620px;margin:0 auto;line-height:1.9}
.ar{position:absolute;bottom:8%;width:50px;height:50px;border-radius:50%;border:1px solid #DCD3C6;background:#fff;font-size:26px;color:#26403D;cursor:pointer}
.ar.nx{left:calc(50% - 400px)}.ar.pv{right:calc(50% - 400px)}
@media(max-width:820px){.lab{flex-direction:column}.ref{width:100%}
.mA .ctr{width:86%;position:relative;padding:40px 0}.mA .st{height:auto}.covs{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;padding:16px}.cv{position:static;transform:none;width:auto;animation:none}
.book{grid-template-columns:1fr;aspect-ratio:auto;transform:none;width:94%}.mB .st{height:auto;padding:30px 0}.pl{min-height:620px}.ribs{display:none}
.row{overflow-x:auto;justify-content:flex-start}.sp{flex:none}.pull{top:auto;bottom:40%}}
'''

JS = r'''
const CH=__DATA__;
// أ
document.querySelectorAll('.mA .pp').forEach(b=>{b.onmouseenter=b.onclick=()=>{const m=b.closest('.mA');m.classList.add('f');m.querySelectorAll('.cv').forEach(c=>c.classList.toggle('hl',c.dataset.ph===b.dataset.ph))};b.onmouseleave=()=>b.closest('.mA').classList.remove('f')});
// ب
document.querySelectorAll('.mB .rb').forEach(b=>{b.onclick=()=>{document.querySelectorAll('.mB .rb,.mB .tp').forEach(x=>x.classList.toggle('on',x.dataset.ph===b.dataset.ph))}});
const lens=document.querySelector('.mB .lens');document.querySelectorAll('.mB .tl').forEach(a=>a.onmouseenter=()=>lens.style.backgroundImage='url('+a.dataset.img+')');
// ج
const pull=document.getElementById('cPull');function pick(i){const c=CH[i];document.querySelectorAll('.mC .sp').forEach((s,k)=>s.classList.toggle('on',k==i));pull.style.setProperty('--c',c.c);document.querySelectorAll('.mC .sp').forEach((s,k)=>s.style.backgroundImage=k==i?'url('+c.img+')':'');pull.querySelector('.ph').textContent='الفصل '+c.num+' · '+c.pn;pull.querySelector('h3').textContent=c.title;pull.querySelector('p').textContent=c.desc;pull.classList.remove('sw');void pull.offsetWidth;pull.classList.add('sw')}
document.querySelectorAll('.mC .sp').forEach(s=>s.onclick=()=>pick(+s.dataset.i));pick(0);
// د
const lane=document.getElementById('dLane'),cap=document.getElementById('dCap');let cur=0,flt=-1;
lane.innerHTML=CH.map((c,i)=>`<button class="ds" data-i="${i}" style="--c:${c.c};--cd:${c.cd||c.c}"><i>${c.num}</i><b>${c.title.length>18?c.title.slice(0,18)+'…':c.title}</b></button>`).join('');
const ph=i=>i<5?0:i<11?1:2;
function drawD(){lane.querySelectorAll('.ds').forEach((d,i)=>{d.classList.toggle('op',i==cur);d.style.backgroundImage=i==cur?'url('+CH[i].img+')':'';d.classList.toggle('dim',flt>=0&&ph(i)!=flt)});const c=CH[cur];cap.querySelector('.n').textContent='الفصل '+c.num+' · '+c.pn;cap.querySelector('h3').textContent=c.title;cap.querySelector('p').textContent=c.desc;lane.style.transform='translateX('+(cur*60+125)+'px)'}
lane.onclick=e=>{const d=e.target.closest('.ds');if(d){cur=+d.dataset.i;drawD()}};
document.getElementById('dN').onclick=()=>{cur=(cur+1)%18;drawD()};document.getElementById('dP').onclick=()=>{cur=(cur+17)%18;drawD()};
document.querySelectorAll('.mD .pp').forEach(b=>b.onclick=()=>{flt=+b.dataset.ph;document.querySelectorAll('.mD .pp').forEach(x=>x.classList.toggle('on',x===b));if(flt>=0){cur=[0,5,11][flt]}drawD()});drawD();
'''
DATA2 = json.dumps([{k: ch[k] for k in ('id','num','title','desc','img','c','cd')} | {'pn': PH[ch['ph']][0]} for ch in CH], ensure_ascii=False)
html = f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>نماذج غلاف الدليل التعريفيّ وفهرسه</title><style>{CSS}</style></head><body>
<div style="padding:34px 4vw 6px"><h1 style="font-size:30px;color:#26403D">غلاف الدليل التعريفيّ وفهرسه — أربعة نماذج</h1><p style="margin-top:8px;color:#5d665f;line-height:1.9">كلّ نموذج مكتوب فوقه اسمه واسم مرجعه من motionsites، وصورة المرجع جنبه. النصوص من الدليل الحاليّ حرفيًّا، والصور صور الفصول الموجودة.</p></div>
{A}{B}{C}{D}<script>{JS.replace('__DATA__', DATA2)}</script></body></html>'''
open(os.path.join(ROOT, '_intro-ideas1.html'), 'w', encoding='utf-8').write(html)
print('ok', len(html))
