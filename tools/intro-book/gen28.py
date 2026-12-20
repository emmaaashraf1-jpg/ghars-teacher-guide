# -*- coding: utf-8 -*-
"""شكل الفصل من الداخل — عيّنة «بنية اللقاء التعليمي» بثلاثة نماذج: _intro-ideas2.html"""
import sys, os
ROOT = sys.argv[1]

NUM, KICK = '٠٨', 'الفصل ٠٨'
TITLE = 'بنية اللقاء التعليمي'
DESC = 'قالب موحد يضمن وضوح الهدف وفاعلية النشاط والتقويم — سبع محطات متتابعة في كل لقاء.'
IMG = 'assets/chapters/ch08-lesson.jpg?v=3'
STATS = [('٧', 'خطوات متتابعة'), ('٣٠ د', 'لكل لقاء'), ('٣', 'أسئلة الدورة')]
ST_K, ST_H, ST_P = 'خطوات اللقاء', 'سبع محطات متتابعة', 'من التحية إلى الخاتمة، يسير كل لقاء على المسار نفسه فيألفه الطفل.'
STEPS = [('التحية والقوانين', 'السلام عليكم، ثم تذكير مختصر بقوانين مكان العلم.'),
 ('إشارة المادة', 'آية أو نشيد أو أبيات يعرف الطفل من خلالها نوع اللقاء.'),
 ('استدعاء السابق', 'سؤال قصير يربط الدرس الجديد بما تعلمه الطفل.'),
 ('بناء المعنى', 'شرح موجز، وأسئلة، ونص شرعي، ومحسوس أو صورة.'),
 ('النشاط التطبيقي', 'لعب، تصنيف، ترتيب، تمثيل، تجربة، أو بناء.'),
 ('التغذية الراجعة', 'تطبيق فردي أو سؤال يوضح مدى الفهم.'),
 ('الخاتمة', 'تلخيص المعنى، الدعاء، ثم كفارة المجلس.')]
PG_K, PG_H = 'قالب الصفحة', 'ماذا تحوي صفحة الدرس'
PAGE = [('سير اللقاء', 'ما تقوله المعلمة وما تعرضه وتسأل عنه خطوة بخطوة.'), ('النشاط', 'تفاصيل التنفيذ، توزيع الأدوار، وكيفية استخدام الأدوات.'),
 ('التغذية الراجعة', 'تطبيق فردي أو جماعي قصير يبين الفهم.'), ('الربط القيمي', 'كيف ينتقل المفهوم إلى عبادة أو خلق أو اختيار.'),
 ('الهدف', 'سلوك قابل للملاحظة.'), ('النص', 'آية أو حديث أو اعتقاد.'), ('الأدوات', 'ما يلزم فقط.'), ('المؤشر', 'كيف أعرف أنه تعلم؟')]
DUR_B, DUR = 'مدة كل لقاء:', '30 دقيقة (نصف ساعة) قاعدة ثابتة في المنهج كله. يبدأ اللقاء بتهيئة وإشارة قصيرة، ثم بناء معنى مركز، ثم نشاط تطبيقي أو تعلم باللعب، ثم تغذية راجعة وخاتمة.'
CY_K, CY_H = 'دورة المعلّمة', 'في كل لقاء'
CYC = [('ماذا أقول؟', 'لغة واضحة، وأسئلة قصيرة، ونص صحيح.'), ('ماذا أفعل؟', 'أعرض، وأمثل، وأدع الطفل يجرب.'), ('ماذا ألاحظ؟', 'الفهم، واللغة، والمهارة، والسلوك.')]
NT_K, NT_H = 'للمعلّمة', 'ملاحظتان'
NOTES = [('زمن الشرح', 'الأقصر أفضل', 'كلما قصرت المقدمة ووضحت، اتسع وقت الطفل للتجريب والتعبير والحركة.'), ('هدف النشاط', 'ليس للزينة', 'لا يُنفذ النشاط لأنه جميل فقط؛ بل لأنه يكشف الفهم ويثبت المعنى.')]
KAFF = 'سبحانك اللهم وبحمدك، أشهد أن لا إله إلا أنت، أستغفرك وأتوب إليك.'
AR = '٠١٢٣٤٥٦٧٨٩'; an = lambda n: ''.join(AR[int(c)] for c in str(n))
C = '#C98A23'; CD = '#7A4E10'   # لون مرحلة «تنفيذٌ يوميّ»

def label(k, name, ref, refimg, note):
    return f'''<header class="lab"><div class="labt"><span class="k">النموذج {k}</span><b>{name}</b><span class="rn">المرجع: {ref}</span><p>{note}</p></div>
<figure class="ref"><img src="_refs-intro/{refimg}" alt="مرجع {ref}"><figcaption>المرجع · {ref}</figcaption></figure></header>'''

stats = ''.join(f'<div class="sx"><b>{a}</b><span>{b}</span></div>' for a, b in STATS)
head = f'<span class="kk">{KICK} · تنفيذٌ يوميّ</span><h1>{TITLE}</h1><p class="dd">{DESC}</p><div class="sts">{stats}</div>'
steps_ol = ''.join(f'<li><i>{an(i+1)}</i><div><b>{t}</b><p>{p}</p></div></li>' for i, (t, p) in enumerate(STEPS))
page_g = ''.join(f'<div class="pi"><b>{t}</b><p>{p}</p></div>' for t, p in PAGE)
cyc = ''.join(f'<div class="cy"><b>{t}</b><p>{p}</p></div>' for t, p in CYC)
notes = ''.join(f'<div class="nt"><span>{k}</span><b>{t}</b><p>{p}</p></div>' for k, t, p in NOTES)

# ===== أ: Casebook — صفحات الكرّاسة =====
SPREADS = [
 (f'<div class="pg R">{head}<div class="ph" style="background-image:url({IMG})"></div></div>',
  f'<div class="pg L"><span class="sk">{ST_K}</span><h2>{ST_H}</h2><p class="sp">{ST_P}</p><ol class="stp">{steps_ol}</ol></div>'),
 (f'<div class="pg R"><span class="sk">{PG_K}</span><h2>{PG_H}</h2><div class="pgg">{page_g}</div></div>',
  f'<div class="pg L"><div class="dur"><b>{DUR_B}</b> {DUR}</div><span class="sk">{CY_K}</span><h2>{CY_H}</h2><div class="cys">{cyc}</div></div>'),
 (f'<div class="pg R"><span class="sk">{NT_K}</span><h2>{NT_H}</h2><div class="nts">{notes}</div></div>',
  f'<div class="pg L end"><p class="kf">{KAFF}</p><span class="ft">الدليل التعريفي والتشغيلي للمنهج<br>08 · بنية اللقاء التعليمي</span></div>')]
A_SP = ''.join(f'<div class="spr{" on" if i==0 else ""}" data-i="{i}">{r}{l}</div>' for i, (r, l) in enumerate(SPREADS))
A = f'''<section class="m mA" id="A">{label('أ','صفحات الكرّاسة','Casebook','3-Casebook.jpg','الفصل يكمّل شكل الغلاف: كرّاسة مفتوحة على نفس المكتب، وكلّ فقرة من الفصل صفحتان. السهمان ورقم الصفحة تحت يقلّبان الصفحات، والشريط على الحافّة يرجع للفهرس.')}
<div class="st desk"><div class="bk">{A_SP}<button class="toc">الفهرس</button></div>
<div class="pn"><button id="aN">‹</button><span id="aC">١ / ٣</span><button id="aP">›</button></div></div></section>'''

# ===== ب: Groundbreak — محطّات متتابعة على مسار مضيء =====
B_ST = ''.join(f'<article class="gc" style="--d:{i*.09:.2f}s"><span class="tg"><i></i>{an(i+1)} · {t}</span><p>{p}</p></article>' for i, (t, p) in enumerate(STEPS))
B = f'''<section class="m mB" id="B">{label('ب','محطّات على مسارٍ مضيء','Groundbreak','6-Groundbreak.jpg','صفحة طويلة هادئة: رأس الفصل بصورته وأرقامه، ثمّ المحطّات السبع بطاقاتٍ تطلع واحدة بعد واحدة تحت ضوءٍ دافئ، ثمّ بقيّة الفقرات تحتها بنفس الإيقاع.')}
<div class="st cream"><div class="hero"><div class="ht">{head}</div><div class="hi" style="background-image:url({IMG})"></div></div>
<div class="glow"><span class="sk">{ST_K}</span><h2>{ST_H}</h2><p class="sp">{ST_P}</p></div><div class="gcs">{B_ST}</div>
<div class="more"><div><span class="sk">{CY_K}</span><h2>{CY_H}</h2><div class="cys">{cyc}</div></div><div><span class="sk">{NT_K}</span><h2>{NT_H}</h2><div class="nts">{notes}</div></div></div></div></section>'''

# ===== ج: Serum — أعمدة تنفتح =====
PAL = ['#1A9488', '#2F7F76', '#9DAA1C', '#C98A23', '#D2441B', '#8A4A22', '#6C3418']
C_COL = ''.join(f'<div class="col{" on" if i==3 else ""}" style="--c:{PAL[i]}"><i>{an(i+1)}</i><b>{t}</b><p>{p}</p></div>' for i, (t, p) in enumerate(STEPS))
Cc = f'''<section class="m mC" id="C">{label('ج','أعمدة تنفتح','Serum','7-Serum.jpg','المحطّات السبع أعمدة طويلة باسمها رأسيًّا، وكلّ عمود بلون من ألوان الشعار. عند الوقوف على محطّة ينفتح عمودها ويظهر شرحها. (في المرجع صور داخل الأعمدة، وهنا ألوان فقط إلى أن نولّد صورًا).')}
<div class="st cream"><div class="hero sm"><div class="ht">{head}</div></div><div class="glow l"><span class="sk">{ST_K}</span><h2>{ST_H}</h2><p class="sp">{ST_P}</p></div><div class="cols">{C_COL}</div></div></section>'''

CSS = r'''
@font-face{font-family:'Amiri';src:url('assets/fonts/Amiri-Regular.woff2') format('woff2')}
@font-face{font-family:'AlAwwal';src:url('assets/fonts/AlAwwal-Bold.woff2') format('woff2');font-weight:700}
@font-face{font-family:'Saudi';src:url('assets/fonts/Saudi-Regular.woff2') format('woff2');font-weight:400}
@font-face{font-family:'Saudi';src:url('assets/fonts/Saudi-Bold.woff2') format('woff2');font-weight:700}
:root{--c:#C98A23;--cd:#7A4E10;--ink:#26403D;--paper:#FBF6EC;--teal:#0F6B64}
*{box-sizing:border-box;margin:0}body{font-family:'Saudi',sans-serif;background:#F2EEE8;color:#4B433E;direction:rtl}
h1,h2,.lab b{font-family:'AlAwwal',serif;font-weight:700;color:var(--ink)}
.m{padding:40px 4vw 70px;border-bottom:1px solid #E3DBD0}
.lab{display:flex;gap:28px;align-items:flex-start;justify-content:space-between;margin-bottom:22px}
.labt .k{display:inline-block;background:#26403D;color:#fff;border-radius:999px;padding:4px 14px;font-size:13px;margin-inline-end:10px}
.labt b{font-size:26px}.labt .rn{display:block;margin-top:6px;font-size:14px;color:#9a6a2a;font-weight:700}
.labt p{margin-top:8px;max-width:660px;font-size:15px;line-height:1.9;color:#5d665f}
.ref{width:300px;flex:none;background:#fff;border-radius:12px;padding:6px;box-shadow:0 6px 18px rgba(40,30,20,.12)}.ref img{width:100%;display:block;border-radius:8px}.ref figcaption{font-size:12px;color:#8a7f70;padding:6px 4px 2px}
.st{position:relative;border-radius:26px;overflow:hidden}
.kk{font:700 13px 'Saudi';color:var(--c)}.dd{font-size:16px;line-height:1.95;color:#55605a;margin:10px 0 18px;max-width:520px}
h1{font-size:clamp(30px,3.2vw,48px);margin-top:8px}
.sts{display:flex;gap:26px}.sx b{display:block;font:700 30px 'AlAwwal';color:var(--c)}.sx span{font-size:13px;color:#7a716b}
.sk{font:700 12px 'Saudi';color:var(--c)}h2{font-size:26px;margin:4px 0 6px}.sp{font-size:14.5px;line-height:1.85;color:#6a6258;margin-bottom:14px}
/* أ */
.desk{background:#C8955A url(assets/intro/desk.webp) center/cover;padding:60px 0 90px;display:grid;place-items:center}
.bk{direction:ltr;position:relative;width:min(1180px,90%);aspect-ratio:1.6;perspective:2400px}
.spr{position:absolute;inset:0;display:grid;grid-template-columns:1fr 1fr;opacity:0;pointer-events:none;transition:opacity .6s}
.spr.on{opacity:1;pointer-events:auto}
.spr.on .L{animation:flip .8s cubic-bezier(.4,.1,.2,1)}@keyframes flip{from{transform:rotateY(-35deg);transform-origin:right;filter:brightness(.85)}}
.pg{direction:rtl;background:var(--paper);padding:6% 7.5%;position:relative;overflow:hidden;box-shadow:0 30px 50px rgba(40,22,8,.4)}
.pg.R{order:2;border-radius:0 14px 14px 0;background:linear-gradient(90deg,#E9DEC8,var(--paper) 9%)}
.pg.L{order:1;border-radius:14px 0 0 14px;background:linear-gradient(270deg,#E9DEC8,var(--paper) 9%)}
.pg.R .ph{position:absolute;left:8%;bottom:7%;width:44%;aspect-ratio:4/3;border-radius:10px;background:center/cover;border:6px solid #fff;box-shadow:0 10px 22px rgba(40,25,10,.25);transform:rotate(-3deg)}
.stp{list-style:none;padding:0;display:grid;gap:2px}
.stp li{display:flex;gap:14px;align-items:flex-start;padding:7px 0;border-bottom:1px solid #EDE3D1}
.stp i{font:700 18px 'AlAwwal';font-style:normal;color:var(--c);width:24px;flex:none}.stp b{font-size:15.5px;color:var(--ink)}.stp p{font-size:13.5px;color:#6a6258;line-height:1.7}
.pgg{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:14px}
.pi{border:1px solid #E6DAC5;border-radius:10px;padding:11px 13px;background:#fffdf8}.pi b{color:var(--ink);font-size:15px}.pi p{font-size:13px;color:#6a6258;line-height:1.7;margin-top:3px}
.dur{background:#F6EBD6;border-inline-start:3px solid var(--c);border-radius:8px;padding:12px 14px;font-size:13.5px;line-height:1.85;margin-bottom:22px}.dur b{color:var(--cd)}
.cys{display:grid;gap:10px;margin-top:12px}.cy{display:flex;gap:12px;align-items:baseline;border-bottom:1px dashed #DCCDB4;padding-bottom:9px}.cy b{color:var(--c);font-size:16px;width:96px;flex:none}.cy p{font-size:14px}
.nts{display:grid;gap:16px;margin-top:16px}.nt{background:#fffdf8;border:1px solid #E6DAC5;border-radius:12px;padding:16px 18px}.nt span{font:700 12px 'Saudi';color:#9a6a2a}.nt b{display:block;font:700 22px 'AlAwwal';color:var(--ink);margin:2px 0 6px}.nt p{font-size:14.5px;line-height:1.85}
.end{display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:30px}.kf{font-family:'Amiri',serif;font-size:22px;line-height:2;color:var(--ink);max-width:80%}.ft{font-size:12px;color:#9a8f80;line-height:1.8}
.toc{position:absolute;left:-40px;top:9%;width:40px;height:110px;border:0;background:#1A9488;color:#fff;font:700 13px 'Saudi';writing-mode:vertical-rl;border-radius:6px 0 0 6px;cursor:pointer;box-shadow:-3px 3px 8px rgba(0,0,0,.2)}
.pn{position:absolute;bottom:26px;left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:16px;background:rgba(251,246,236,.94);border-radius:999px;padding:6px 10px;box-shadow:0 8px 18px rgba(40,22,8,.25)}
.pn button{width:40px;height:40px;border-radius:50%;border:0;background:var(--teal);color:#fff;font-size:22px;cursor:pointer}.pn span{font:700 14px 'Saudi';color:var(--ink);min-width:52px;text-align:center}
/* ب */
.cream{background:#FAF7F1;padding:56px 6% 70px}
.hero{display:grid;grid-template-columns:1.1fr 1fr;gap:56px;align-items:center}
.hi{aspect-ratio:4/3;border-radius:22px;background:center/cover;box-shadow:0 30px 60px rgba(60,40,20,.15)}
.glow{text-align:center;margin:80px auto 30px;position:relative;max-width:720px}
.glow:before{content:"";position:absolute;left:50%;top:60%;width:640px;height:340px;transform:translateX(-50%);background:radial-gradient(closest-side,rgba(227,154,46,.32),transparent);z-index:0;pointer-events:none}
.glow>*{position:relative}.glow h2{font-size:34px}
.gcs{display:grid;grid-template-columns:repeat(7,1fr);gap:12px;position:relative}
.gc{min-height:230px;border-radius:18px;background:linear-gradient(180deg,#fff,#FBF3E4);border:1px solid #EFE2CA;padding:16px;display:flex;flex-direction:column;justify-content:space-between;opacity:0;transform:translateY(40px);transition:opacity .7s var(--d),transform .9s cubic-bezier(.2,.8,.2,1) var(--d),box-shadow .3s}
.vis .gc{opacity:1;transform:none}.gc:hover{box-shadow:0 18px 34px rgba(201,138,35,.25);transform:translateY(-6px)}
.gc .tg{align-self:flex-start;font:700 12px 'Saudi';color:var(--cd);border:1px solid #E6D3AE;border-radius:999px;padding:5px 10px;display:flex;align-items:center;gap:6px;background:#fff}
.gc .tg i{width:7px;height:7px;border-radius:50%;background:var(--c)}.gc p{font-size:14px;line-height:1.75;color:#4b433e}
.more{display:grid;grid-template-columns:1fr 1fr;gap:56px;margin-top:80px}
/* ج */
.hero.sm{grid-template-columns:1fr}.glow.l{text-align:right;margin:46px 0 20px}.glow.l:before{display:none}
.cols{display:flex;gap:10px;height:480px}
.col{flex:1;border-radius:18px;background:var(--c);color:#fff;position:relative;overflow:hidden;cursor:pointer;transition:flex .7s cubic-bezier(.2,.8,.2,1)}
.col i{position:absolute;top:18px;right:18px;font:700 22px 'AlAwwal';font-style:normal;opacity:.8}
.col b{position:absolute;top:64px;right:50%;transform:translateX(50%);writing-mode:vertical-rl;font:700 30px 'AlAwwal';white-space:nowrap;transition:all .6s}
.col p{position:absolute;bottom:26px;inset-inline:26px;font-size:17px;line-height:1.8;opacity:0;transform:translateY(16px);transition:.5s}
.col.on{flex:3.4}.col.on b{writing-mode:horizontal-tb;right:26px;transform:none;top:70px;font-size:34px}.col.on p{opacity:1;transform:none;transition-delay:.25s}
'''

JS = r'''
// أ
let ai=0;const sp=[...document.querySelectorAll('.mA .spr')],ac=document.getElementById('aC'),AR='٠١٢٣٤٥٦٧٨٩',an=n=>String(n).replace(/\d/g,d=>AR[d]);
function ga(i){ai=(i+3)%3;sp.forEach((s,k)=>s.classList.toggle('on',k==ai));ac.textContent=an(ai+1)+' / ٣'}
document.getElementById('aN').onclick=()=>ga(ai+1);document.getElementById('aP').onclick=()=>ga(ai-1);
// ب
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)e.target.classList.add('vis')}),{threshold:.2});io.observe(document.querySelector('.gcs'));
if(location.search.includes('all'))document.querySelector('.gcs').classList.add('vis');
// ج
document.querySelectorAll('.col').forEach(c=>c.onmouseenter=c.onclick=()=>document.querySelectorAll('.col').forEach(x=>x.classList.toggle('on',x===c)));
'''
html = f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>شكل الفصل من الداخل — بنية اللقاء</title>
<style>{CSS}</style></head><body>
<div style="padding:34px 4vw 6px"><h1 style="font-size:30px">شكل الفصل من الداخل — عيّنة «بنية اللقاء التعليمي»</h1><p style="margin-top:8px;color:#5d665f;line-height:1.9">ثلاثة نماذج، فوق كلّ واحد اسمه واسم مرجعه من motionsites وصورة المرجع جنبه. النصّ نصّ التبويب الحاليّ حرفيًّا.</p></div>
{A}{B}{Cc}<script>{JS}</script></body></html>'''
open(os.path.join(ROOT, '_intro-ideas2.html'), 'w', encoding='utf-8').write(html)
print('ok', len(html))
