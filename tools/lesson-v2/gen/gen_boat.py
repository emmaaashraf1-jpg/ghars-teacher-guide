# -*- coding: utf-8 -*-
# قالب «القارب»: فهرس جانبيّ + شعار شفّاف + لوحة OKLCH مطفأة لكل مادّة + صفحة لكل درس في وحدة أنا مؤمن
import sys, os, json, math, re
ROOT, DATA, DAYSF = sys.argv[1], sys.argv[2], sys.argv[3]
DAYS = json.load(open(DAYSF, encoding='utf-8'))
OUTDIR = os.path.join(ROOT, '_boat'); os.makedirs(OUTDIR, exist_ok=True)
L = json.load(open(DATA, encoding='utf-8'))

# ---------- OKLCH → sRGB
def oklch(Lc, C, h):
    a, b = C*math.cos(math.radians(h)), C*math.sin(math.radians(h))
    l_ = Lc + 0.3963377774*a + 0.2158037573*b
    m_ = Lc - 0.1055613458*a - 0.0638541728*b
    s_ = Lc - 0.0894841775*a - 1.2914855480*b
    l, m, s = l_**3, m_**3, s_**3
    r = 4.0767416621*l - 3.3077115913*m + 0.2309699292*s
    g = -1.2684380046*l + 2.6097574011*m - 0.3413193965*s
    bb = -0.0041960863*l - 0.7034186147*m + 1.7076147010*s
    def f(x):
        x = max(0, min(1, x)); x = 12.92*x if x <= 0.0031308 else 1.055*x**(1/2.4) - 0.055
        return round(x*255)
    return '#%02X%02X%02X' % (f(r), f(g), f(bb))

# درجات القارب: حبر ورقيّ بارد بصبغة خضراء-رماديّة خفيفة (h≈190) — كلّ المواد على نفس الإضاءة والتشبّع، يتغيّر اللون (hue) فقط
SUBJ = {  # key: (الاسم، اسم اللون، hue)
 'kitabi':      ('كتابي المنير',  'صنوبر',        155),
 'allamni':     ('علّمني ربي',    'بحيرة',        195),
 'rasuli':      ('قال رسولي',     'برونز',         62),
 'ohb':         ('أحبّك ربّي',    'قمح الغسق',     95),
 'adab':        ('أدب واقتداء',   'زيتون الضباب', 115),
 'lisani':      ('لساني عربي',    'مضيق',          252),
 'maharati':    ('مهاراتي',       'طين محروق',     35),
 'markaz-lugha':('مركز اللغة',    'أردواز',        222),
 'markaz-math': ('مركز الرياضيات','وردة الطين',    12),
}
NEUTRAL = dict(paper=oklch(.955,.006,190), paper2=oklch(.93,.008,190), ink=oklch(.27,.018,190), ink2=oklch(.40,.016,190),
               mut=oklch(.55,.014,190), line=oklch(.87,.008,190), night=oklch(.30,.02,190))
PAL = {}
for k,(nm,cn,h) in SUBJ.items():
    PAL[k] = dict(name=nm, cname=cn, h=h,
                  sc=oklch(.50,.050,h), deep=oklch(.34,.040,h), soft=oklch(.935,.016,h), tint=oklch(.965,.008,h), line=oklch(.85,.020,h))

AR = '٠١٢٣٤٥٦٧٨٩'
def an(n): return ''.join(AR[int(c)] if c.isdigit() else c for c in str(n))
def ar_digits(s): return re.sub(r'\d', lambda m: AR[int(m.group(0))], s)

UNIT = dict(name=os.environ.get('GH_UNIT', 'أنا مؤمن'), video='https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261029_082855_33e4e0ed-977a-4046-8463-3e4e2a1d12ce.mp4')
ORDER = ['kitabi','allamni','rasuli','ohb','adab','lisani','maharati','markaz-lugha','markaz-math']
L.sort(key=lambda d: (ORDER.index(d['subj']), d['n']))
BYS = {k: [d for d in L if d['subj']==k] for k in ORDER}
TABS = ['التحضير والخلفية','دليل الدرس كامل','التكامل اليومي','التقويم','العلاج والإثراء','الآداب الصفية','تحضيرات ولي الأمر','القيم والمفاهيم والاستراتيجيات','الحصيلة اللغوية','مراجع المعلمة','الأركان التطبيقية']
def pname(d): return f"{d['subj']}-{d['n']}.html"
DAYOF = {}
for _d in DAYS:
    for _it in _d['items']:
        if _it['src'] and _it['src'] not in DAYOF: DAYOF[_it['src']] = _d['n']
def day_of(d): return DAYOF.get(d['file'])
BYFILE = {d['file']: d for d in L}
def short(t):
    for sep in [' (', ' —', ' ·']:
        if sep in t: return t.split(sep)[0]
    return t

FONTS = """@font-face{font-family:'AlAwwal';src:url('../assets/fonts/AlAwwal-Regular.woff2') format('woff2');font-weight:400;font-display:swap}
@font-face{font-family:'AlAwwal';src:url('../assets/fonts/AlAwwal-Bold.woff2') format('woff2');font-weight:700;font-display:swap}
@font-face{font-family:'Saudi';src:url('../assets/fonts/Saudi-Regular.woff2') format('woff2');font-weight:400;font-display:swap}
@font-face{font-family:'Saudi';src:url('../assets/fonts/Saudi-Bold.woff2') format('woff2');font-weight:700;font-display:swap}"""

N = NEUTRAL
BASE_CSS = f"""
html,body{{background:{N['paper']}}}
*{{box-sizing:border-box;margin:0;padding:0}}
:root{{--paper:{N['paper']};--paper2:{N['paper2']};--ink:{N['ink']};--ink2:{N['ink2']};--mut:{N['mut']};--line:{N['line']};--night:{N['night']}}}
body{{font-family:'Saudi',system-ui,sans-serif;color:var(--ink);font-size:18px;line-height:1.85;-webkit-font-smoothing:antialiased}}
a{{color:inherit}}
.tg{{display:inline-flex;align-items:center;gap:12px;font-size:13px;font-weight:700;letter-spacing:.03em;color:var(--mut)}}
.tg i{{width:22px;height:1px;background:var(--sc)}}
/* ── الغلاف */
.hero{{position:relative;height:92svh;min-height:600px;overflow:hidden;isolation:isolate}}
.hero video{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2}}
.hero:after{{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(237,240,239,.94) 0%,rgba(237,240,239,.78) 30%,rgba(237,240,239,.35) 48%,rgba(237,240,239,0) 64%),linear-gradient(0deg,var(--paper) 0%,rgba(237,240,239,0) 18%)}}
.top{{position:absolute;top:0;inset-inline:0;display:flex;justify-content:space-between;align-items:center;padding:18px 4%}}
.logo{{display:flex;align-items:center;gap:12px;text-decoration:none}}
.logo img{{width:64px;height:64px;object-fit:contain;filter:drop-shadow(0 4px 14px rgba(30,45,44,.12))}}
.logo span{{font-size:12.5px;line-height:1.35;color:var(--mut);border-inline-start:1px solid var(--line);padding-inline-start:12px}}
.logo b{{display:block;color:var(--ink);font-size:14px}}
.crumb{{font-size:13px;color:var(--mut);display:flex;gap:10px;align-items:center}}
.crumb a{{text-decoration:none}}.crumb a:hover{{color:var(--ink)}}
.hc{{position:absolute;top:17%;inset-inline:6%;text-align:center}}
.hc h1{{font-family:'AlAwwal';font-weight:700;font-size:clamp(44px,6.4vw,92px);line-height:1.1;margin:16px auto 12px;max-width:1000px;animation:up 1.1s cubic-bezier(.2,.7,.2,1) both}}
.hc p{{font-size:clamp(17px,1.5vw,20px);color:var(--ink2);max-width:640px;margin:auto;animation:up 1.1s .12s both}}
.series{{display:flex;justify-content:center;gap:6px;margin-top:22px;animation:up 1.1s .24s both}}
.series a{{width:26px;height:4px;border-radius:2px;background:rgba(29,43,42,.16)}}
.series a.on{{background:var(--sc);width:44px}}.series a:hover{{background:var(--deep)}}
.hmeta{{display:flex;justify-content:center;flex-wrap:wrap;gap:0;margin:26px auto 0;animation:up 1.1s .24s both}}.hmeta div{{display:flex;align-items:baseline;gap:8px;padding:0 18px;border-inline-start:1px solid rgba(29,43,42,.18)}}.hmeta div:first-child{{border:0}}.hmeta dt{{font-size:12.5px;color:var(--mut);letter-spacing:.02em}}.hmeta dd{{font-family:'AlAwwal';font-weight:700;font-size:15.5px;color:var(--ink)}}
.facts{{position:absolute;bottom:92px;inset-inline:0;display:flex;justify-content:center;gap:10px;flex-wrap:wrap;padding:0 4%}}
.fact{{background:rgba(255,255,255,.55);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.7);border-radius:14px;padding:11px 18px;min-width:150px}}
.fact small{{display:block;font-size:12px;color:var(--mut)}}.fact b{{font-family:'AlAwwal';font-size:18px;color:var(--ink)}}
@keyframes up{{from{{transform:translateY(22px)}}}}
/* ── الهيكل: فهرس جانبيّ */
.shell{{display:grid;grid-template-columns:250px minmax(0,1fr);gap:64px;max-width:1260px;margin:auto;padding:0 4%}}
.side{{position:sticky;top:0;align-self:start;padding:44px 0 30px;max-height:100svh;overflow:auto;scrollbar-width:none}}.side::-webkit-scrollbar{{display:none}}
.side .lbl{{display:block;font-size:12px;color:var(--mut);letter-spacing:.06em;margin:0 12px 10px}}
.tab{{display:flex;align-items:center;gap:10px;width:100%;font:inherit;font-size:15px;text-align:start;background:none;border:0;border-radius:8px;padding:8px 12px;color:var(--ink2);cursor:pointer}}
.tab:before{{content:"";width:6px;height:6px;border-radius:50%;background:var(--line);flex:none}}
.tab:hover{{background:var(--paper2);color:var(--ink)}}
.tab.on{{background:var(--deep);color:#fff;font-weight:700}}.tab.on:before{{background:var(--soft)}}
.tab:focus-visible{{outline:2px solid var(--sc);outline-offset:2px}}
.sub{{margin:4px 30px 12px 0;border-inline-start:1px solid var(--line)}}
.sub a{{display:block;font-size:13.5px;color:var(--mut);text-decoration:none;padding:4px 14px;margin-inline-start:-1px;border-inline-start:2px solid transparent}}
.sub a.cur{{color:var(--deep);border-color:var(--sc);font-weight:700}}
.side .nav2{{margin:22px 12px 0;padding-top:16px;border-top:1px solid var(--line);font-size:13px;color:var(--mut)}}
.side .nav2 a{{display:block;text-decoration:none;padding:3px 0}}.side .nav2 a:hover{{color:var(--ink)}}
main{{min-width:0;padding-bottom:40px}}
.tabs-m{{display:none}}
/* ── البدن */
.manifesto{{padding:72px 0 10px}}
.manifesto h2{{font-family:'AlAwwal';font-weight:700;font-size:clamp(32px,4.2vw,58px);line-height:1.32;margin-top:16px}}
.w{{color:rgba(29,43,42,.14);transition:color .5s}}.w.lit{{color:var(--ink)}}
.sec{{padding-top:84px;scroll-margin-top:20px}}
.sh{{display:flex;justify-content:space-between;align-items:end;gap:28px;flex-wrap:wrap;padding-bottom:18px;margin-bottom:26px;border-bottom:1px solid var(--line)}}
.sh h2{{font-family:'AlAwwal';font-weight:700;font-size:clamp(28px,3vw,40px);line-height:1.2;margin-top:10px}}
.lead{{color:var(--mut);max-width:430px;font-size:16px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:0 44px}}
.card{{border-top:1px solid var(--ink);padding:20px 0 26px}}

.num{{display:block;font-family:'AlAwwal';font-size:34px;line-height:1;color:var(--line);margin-bottom:14px}}
.card h3{{font-family:'AlAwwal';font-size:20px;margin:0 0 10px;color:var(--ink)}}
.card ul{{list-style:none}}.card li{{position:relative;padding:7px 18px 7px 0;font-size:15.5px;color:var(--ink2);border-bottom:1px solid var(--line)}}.card li:last-child{{border:0}}
.card li:before{{content:"";position:absolute;right:0;top:20px;width:8px;height:1px;background:var(--sc)}}
/* الآية: ثابتة توقيرًا — لا تتلوّن بالمادّة */
.ayah{{position:relative;overflow:hidden;border-radius:24px;padding:46px 7%;text-align:center;background:var(--night);color:#EEF1EF}}
.ayah:before{{content:"";position:absolute;inset:12px;border:1px solid rgba(238,241,239,.14);border-radius:16px;pointer-events:none}}
.ayah:after{{content:"";position:absolute;width:460px;height:460px;border-radius:50%;background:radial-gradient(rgba(214,196,150,.16),transparent 65%);top:-180px;left:-120px}}
.q{{position:relative;font-family:'Amiri','Noto Naskh Arabic',serif;font-size:clamp(23px,2.4vw,32px);line-height:2.05}}
.ref{{position:relative;display:inline-block;margin-top:12px;font-size:13px;color:#D6C496;letter-spacing:.04em}}
.meta{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:0 32px;border-top:1px solid var(--ink);border-bottom:1px solid var(--line)}}
.meta div{{padding:18px 0}}
.meta small{{display:block;color:var(--mut);font-size:12.5px}}.meta b{{font-family:'AlAwwal';font-size:17px}}
.pager{{display:grid;grid-template-columns:1fr 1fr;gap:0 40px;margin-top:90px;border-top:1px solid var(--ink)}}
.pager a{{display:block;text-decoration:none;padding:20px 0}}
.pager a:hover b{{color:var(--sc)}}
.pager small{{color:var(--mut);font-size:12.5px;display:block}}.pager b{{font-family:'AlAwwal';font-size:17px}}
.pager .nx{{text-align:end}}
.foot{{text-align:center;color:var(--mut);font-size:13px;padding:70px 0 40px}}
.rv{{opacity:0;transform:translateY(20px);transition:opacity .8s,transform .8s cubic-bezier(.2,.7,.2,1)}}.rv.in{{opacity:1;transform:none}}
@media (prefers-reduced-motion: reduce){{*{{animation:none!important;transition:none!important}}.rv{{opacity:1!important;transform:none!important}}}}
@media (max-width:900px){{
 .shell{{grid-template-columns:1fr;gap:0}}.side{{display:none}}
 .tabs-m{{display:block;position:sticky;top:0;z-index:20;background:rgba(237,240,239,.92);backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}}
 .tabs-m .in{{display:flex;gap:4px;overflow-x:auto;padding:10px 4%;scrollbar-width:none}}.tabs-m .tab{{width:auto;flex:none;white-space:nowrap}}
 .logo span,.crumb{{display:none}}.logo img{{width:52px;height:52px}}.hc{{top:15%}}.facts{{bottom:22px}}.hmeta div{{padding:0 10px}}.hmeta dt{{display:none}}.fact{{min-width:0;padding:9px 14px}}
 .meta div{{border-inline-start:0;border-top:1px solid var(--line)}}
}}
"""

LNAV_CSS = '''
.back{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:700;text-decoration:none;color:var(--ink);background:rgba(255,255,255,.6);backdrop-filter:blur(10px);border:1px solid rgba(255,255,255,.75);border-radius:999px;padding:8px 16px}
.back:before{content:"→";color:var(--sc)}.back:hover{background:#fff}
.lnav{position:relative;z-index:5;max-width:1260px;margin:-64px auto 0;padding:0 4%}
.lnav-in{display:grid;grid-template-columns:minmax(0,230px) 1fr minmax(0,230px);gap:18px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:22px;padding:14px;box-shadow:0 26px 50px -34px rgba(29,43,42,.45)}
.pn{display:flex;align-items:center;gap:12px;text-decoration:none;border-radius:16px;padding:10px 12px;background:var(--tint);border:1px solid transparent;min-width:0;transition:border-color .25s,background .25s}
.pn:hover{border-color:var(--sc);background:#fff}
.pn.nx{justify-content:flex-end;text-align:end}
.pn .ar{flex:none;width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:var(--deep);color:#fff;font-size:18px}
.pn small{display:block;font-size:12px;color:var(--mut)}
.pn b{display:block;font-size:14.5px;line-height:1.45;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;max-width:150px}
.pn.off{opacity:.45}.pn.off .ar{background:var(--line)}
.mid{text-align:center;min-width:0}
.ctx{display:inline-block;font-family:'AlAwwal';font-weight:700;font-size:17px;color:var(--deep)}
.hint{font-size:13px;color:var(--mut);margin-top:2px}
.lnav-in{display:block!important}
.rail{display:flex;align-items:center;gap:14px;padding:4px 6px 14px;margin-bottom:14px;border-bottom:1px solid var(--line)}
.rl{flex:none;font-size:12px;color:var(--mut);letter-spacing:.04em}
.rail-in{position:relative;flex:1;display:flex;justify-content:space-between;gap:4px;overflow-x:auto;scrollbar-width:none;padding:10px 2px 4px}
.rail-in:before{content:"";position:absolute;top:24px;inset-inline:20px;height:1px;background:var(--line)}
.dy{position:relative;flex:1 0 74px;display:flex;flex-direction:column;align-items:center;gap:4px;text-decoration:none;text-align:center}
.dy .c{width:28px;height:28px;border-radius:50%;display:grid;place-items:center;font-family:'AlAwwal';font-weight:700;font-size:13px;background:var(--paper);color:var(--ink2);border:1px solid var(--line);transition:all .25s}
.dy .t small{display:block;font-size:10.5px;color:var(--mut)}.dy .t b{display:block;font-size:11.5px;font-weight:400;line-height:1.3;color:var(--ink2);max-width:92px}
.dy.past .c{background:var(--paper2)}
.dy:hover .c{border-color:var(--ink);color:var(--ink);transform:translateY(-2px)}
.dy.on .c{width:34px;height:34px;margin-top:-3px;background:var(--night);border-color:var(--night);color:#fff;box-shadow:0 0 0 4px var(--paper2)}
.dy.on .t b{font-weight:700;color:var(--ink)}.dy.on .t small{color:var(--ink)}
.dy:focus-visible{outline:2px solid var(--sc);outline-offset:3px;border-radius:8px}
.row{display:grid;grid-template-columns:minmax(0,260px) 1fr minmax(0,260px);gap:16px;align-items:center}
.pn .ar{background:var(--pc,var(--deep))!important}
.path{position:relative;display:flex;justify-content:space-between;gap:2px;margin-top:14px;padding:14px 6px 2px;border-top:1px solid var(--line);overflow-x:auto;scrollbar-width:none}
.path:before{content:"";position:absolute;top:33px;inset-inline:34px;height:2px;background:repeating-linear-gradient(90deg,var(--line) 0 6px,transparent 6px 10px)}
.st{position:relative;flex:1 0 58px;display:flex;flex-direction:column;align-items:center;gap:5px;text-decoration:none;text-align:center}
.st .c{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;font-family:'AlAwwal';font-weight:700;font-size:15px;background:#fff;color:var(--c);border:2px solid var(--c);transition:all .25s}
.st small{font-size:11.5px;line-height:1.35;color:var(--ink2);max-width:76px}
.st.ls:hover .c{background:var(--c);color:#fff;transform:translateY(-2px)}
.st.on .c{width:46px;height:46px;margin-top:-4px;background:var(--c);color:#fff;box-shadow:0 0 0 5px var(--soft)}
.st.on small{font-weight:700;color:var(--deep)}
.st.rt .c{width:12px;height:12px;margin:13px 0;border:0;background:var(--line)}
.st.rt small{color:var(--mut)}
.st.off{opacity:.5}.st.off .c{--c:var(--mut)}
.st:focus-visible{outline:2px solid var(--sc);outline-offset:3px;border-radius:8px}
.pn:focus-visible,.back:focus-visible{outline:2px solid var(--sc);outline-offset:2px}
.today{margin:20px 12px 0;padding-top:16px;border-top:1px solid var(--line)}
.today .lbl{margin:0 0 8px}
.today a{display:flex;align-items:center;gap:10px;font-size:14px;text-decoration:none;color:var(--ink2);padding:5px 0}
.today a:hover{color:var(--ink)}
.today i{width:8px;height:8px;border-radius:2px;background:var(--dc);flex:none}
@media (max-width:900px){
 .lnav{margin-top:-40px}.lnav-in{grid-template-columns:1fr 1fr;gap:10px}
 .rail{flex-direction:column;align-items:stretch;gap:8px}.rail-in{justify-content:flex-start}.dy{flex-basis:70px}.row{grid-template-columns:1fr;gap:8px}.mid{grid-row:1}.pn,.pn.nx{justify-content:space-between;text-align:start}.pn.nx{flex-direction:row}.pn b{max-width:230px}.path{justify-content:flex-start}
 .pn b{max-width:110px}.back{font-size:13px;padding:7px 12px}.facts{display:none}
}
'''

JS = """<script>
(function(){
 var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
 document.querySelectorAll('.rv').forEach(function(el){io.observe(el)});
 document.querySelectorAll('.tab').forEach(function(t){t.addEventListener('click',function(){var i=t.dataset.i;document.querySelectorAll('.tab').forEach(function(x){x.classList.toggle('on',x.dataset.i===i)})})});
 var ws=document.querySelectorAll('.manifesto .w'),m=document.querySelector('.manifesto');
 var secs=[].slice.call(document.querySelectorAll('.sec')),subs=document.querySelectorAll('.sub a');
 function f(){
  if(m){var r=m.getBoundingClientRect(),vh=innerHeight;var p=Math.min(1,Math.max(0,(vh*.85-r.top)/(r.height+vh*.3)));var k=Math.round(p*ws.length);ws.forEach(function(w,i){w.classList.toggle('lit',i<k)})}
  var cur=0;secs.forEach(function(s,i){if(s.getBoundingClientRect().top<innerHeight*.4)cur=i});
  subs.forEach(function(a,i){a.classList.toggle('cur',i===cur)});
 }
 addEventListener('scroll',f,{passive:true});f();
 ['.path .st.on','.rail-in .dy.on'].forEach(function(q){var on=document.querySelector(q);if(on){var c=on.parentNode;c.scrollLeft=on.offsetLeft-c.clientWidth/2+on.offsetWidth/2}})
 var v=document.querySelector('video');if(v&&matchMedia('(prefers-reduced-motion: reduce)').matches){v.removeAttribute('autoplay');v.pause()}
})();
</script>"""

def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')

def page(d):
    k = d['subj']; P = PAL[k]; series = BYS[k]; i = series.index(d)
    prev = series[i-1] if i > 0 else None; nxt = series[i+1] if i+1 < len(series) else None
    central = d['central'] or (d['title'] + '.')
    words = ' '.join(f'<span class="w">{w}</span>' for w in esc(central).split())
    mt = d['meta'].replace('المرحلة: ','')
    parts = [p.strip() for p in mt.split('·')]
    stage = parts[0] if parts else ''
    place = next((p.split(':',1)[1].strip() for p in parts[1:] if ':' in p and ('الركن' in p or 'المجلس' in p or 'الدرس المرتبط' in p)), '')
    dur = d['dur'].replace('المدة: ','').replace('المدّة: ','')
    secs = []; subs = []
    secs.append(('lqa', 'بطاقة اللقاء', f'''<div class="meta rv"><div><small>المادّة</small><b>{P['name']}</b></div><div><small>اللقاء</small><b>{an(d['n'])} من {an(len(series))}</b></div><div><small>المرحلة</small><b>{esc(stage)}</b></div><div><small>المدّة</small><b>{esc(dur)}</b></div>{f'<div><small>المجلس / الركن</small><b>{esc(place)}</b></div>' if place else ''}</div>''', 'التبويب الأوّل · التحضير والخلفية', 'ما تحتاجه المعلمة قبل أن تدخل الحلقة: تُقرأ ليلةَ أمس، وسبعُ دقائق تكفي.'))
    if d['prep']:
        cards = ''.join(f'<article class="card rv"><span class="num">{an(j).rjust(2,"٠")}</span><h3>{esc(h)}</h3><ul>{"".join(f"<li>{esc(x)}</li>" for x in it)}</ul></article>' for j,(h,it) in enumerate(d['prep'],1))
        secs.append(('prep', 'قائمة تجهيز اللقاء', f'<div class="grid">{cards}</div>', 'ما يُجهَّز باليد', ''))
    if d['ayah'] and d['ref']:
        secs.append(('ayah', 'الآية التي يُبنى عليها اللقاء', f'<div class="ayah rv"><p class="q">{d["ayah"]}</p><span class="ref">{ar_digits(d["ref"])}</span></div>', 'ما تحتاجين معرفته', ''))
    body = ''
    for sid, title, inner, kick, lead in secs:
        subs.append(f'<a href="#{sid}">{title}</a>')
        l = f'<p class="lead">{lead}</p>' if lead else ''
        body += f'<section class="sec" id="{sid}"><header class="sh rv"><div><span class="tg"><i></i>{kick}</span><h2>{title}</h2></div>{l}</header>{inner}</section>'
    tabs = ''.join(f'<button class="tab{" on" if j==0 else ""}" data-i="{j}" type="button">{t}</button>' + (f'<nav class="sub" aria-label="أقسام التبويب">{"".join(subs)}</nav>' if j==0 else '') for j,t in enumerate(TABS))
    tabsm = ''.join(f'<button class="tab{" on" if j==0 else ""}" data-i="{j}" type="button">{t}</button>' for j,t in enumerate(TABS))
    dn = day_of(d)
    ORDN = ['الأولى','الثانية','الثالثة','الرابعة','الخامسة','السادسة','السابعة','الثامنة','التاسعة','العاشرة','الحادية عشرة','الثانية عشرة','الثالثة عشرة','الرابعة عشرة','الخامسة عشرة']
    DORD = ['الأوّل','الثاني','الثالث','الرابع','الخامس','السادس','السابع','الثامن','التاسع','العاشر','الحادي عشر','الثاني عشر','الثالث عشر','الرابع عشر']
    today = ''; pos = None
    if dn:
        items = DAYS[dn-1]['items']; seq = []
        j = 0
        for it in items:
            j += not it.get('same')   # لقاءان في فترة واحدة (الحاء ومواضعه · الذال ومواضعه)
            o = BYFILE.get(it['src'])
            if o: seq.append(o)
            if o is d: pos = j
            if o is d:
                stp = f'<span class="st on" aria-current="page" style="--c:{P["sc"]}"><span class="c">{an(j)}</span><small>{P["name"]}</small></span>'
            elif o:
                op = PAL[o['subj']]
                stp = f'<a class="st ls" href="{pname(o)}" title="{esc(o["title"])}" style="--c:{op["sc"]}"><span class="c">{an(j)}</span><small>{op["name"]}</small></a>'
            elif it['kind']=='lesson':
                stp = f'<span class="st ls off"><span class="c">{an(j)}</span><small>{esc(it["label"])}</small></span>'
            else:
                stp = f'<span class="st rt"><span class="c"></span><small>{esc(it["label"])}</small></span>'
            today += stp
        k2 = seq.index(d); prev = seq[k2-1] if k2>0 else None; nxt = seq[k2+1] if k2+1<len(seq) else None
        ctx = f'اليوم {DORD[dn-1]} · الفترة {ORDN[pos-1]}'; hint = 'مسار اليوم بالترتيب — اضغطي أيّ لقاء للانتقال إليه'
    else:
        ctx = f'{P["name"]} · اللقاء {an(d["n"])}'; hint = 'هذا اللقاء خارج جدول الأيّام'
    def pnb(o, lab, cls):
        if not o: return f'<span class="pn {cls} off"><span class="ar">{"→" if cls=="pv" else "←"}</span><span><small>{lab}</small><b>{"بداية اليوم" if cls=="pv" else "نهاية لقاءات اليوم"}</b></span></span>'
        op = PAL[o['subj']]; a = f'<span class="ar">{"→" if cls=="pv" else "←"}</span>'; t = f'<span><small>{lab} · {op["name"]}</small><b>{esc(o["title"])}</b></span>'
        return f'<a class="pn {cls}" href="{pname(o)}" style="--pc:{op["sc"]}">' + (a+t if cls=="pv" else t+a) + '</a>'
    pv = pnb(prev, 'اللقاء السابق', 'pv'); nx = pnb(nxt, 'اللقاء التالي', 'nx')
    rail = ''
    for dd in DAYS:
        first = next((BYFILE[it['src']] for it in dd['items'] if it['src'] in BYFILE), None)
        if not first: continue
        on = dd['n'] == dn
        inner = f'<span class="c">{an(dd["n"])}</span><span class="t"><small>اليوم {DORD[dd["n"]-1]}</small><b>{esc(short(dd["title"]))}</b></span>'
        rail += (f'<span class="dy on" aria-current="step">{inner}</span>' if on else f'<a class="dy{" past" if dn and dd["n"]<dn else ""}" href="{pname(first)}" title="الانتقال إلى فترات اليوم {DORD[dd["n"]-1]}">{inner}</a>')
    rail = f'<nav class="rail" aria-label="أيّام الوحدة"><span class="rl">أيّام الوحدة</span><div class="rail-in">{rail}</div></nav>'
    lnav = f'<section class="lnav" aria-label="التنقّل بين فترات اليوم"><div class="lnav-in">{rail}<div class="row">{pv}<div class="mid"><span class="ctx">{ctx}</span><p class="hint">{hint}</p></div>{nx}</div>' + (f'<nav class="path" aria-label="فترات اليوم">{today}</nav>' if today else '') + '</div></section>'
    today = ''
    pager = '<div class="pager">' + (f'<a href="{pname(prev)}"><small>اللقاء السابق</small><b>{esc(prev["title"])}</b></a>' if prev else '<span></span>') + (f'<a class="nx" href="{pname(nxt)}"><small>اللقاء التالي</small><b>{esc(nxt["title"])}</b></a>' if nxt else '') + '</div>'
    css = f":root{{--sc:{P['sc']};--deep:{P['deep']};--soft:{P['soft']};--tint:{P['tint']}}}" + BASE_CSS + LNAV_CSS
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(d['title'])} · {P['name']} · وحدة {UNIT['name']}</title>
<style>{FONTS}{css}</style></head><body>
<header class="hero">
 <video autoplay muted loop playsinline preload="auto" aria-hidden="true" src="{UNIT['video']}"></video>
 <div class="top"><a class="logo" href="unit.html"><img src="../brand/logo-ghars.webp" alt="نادي غرس القيم للطفولة"><span><b>دليل المعلمة</b>وحدة {UNIT['name']}</span></a>
  <a class="back" href="unit.html#d{dn or 1}" onclick="event.preventDefault();var h=this.href;window.close();setTimeout(function(){{location.href=h}},250)">العودة إلى جدول الوحدة</a></div>
 <div class="hc"><span class="tg"><i></i>{P['name']} · اللقاء {an(d['n'])}</span>
  <h1>{esc(d['title'])}</h1>
  <p>{esc(central)}</p>
  <dl class="hmeta"><div><dt>المرحلة</dt><dd>{esc(stage.split('(')[0].strip()) or 'تمهيدي'}</dd></div><div><dt>المدّة</dt><dd>{esc(dur)}</dd></div><div><dt>موضعه</dt><dd>{ctx}</dd></div></dl>
  </div>
</header>
{lnav}
<nav class="tabs-m" aria-label="تبويبات الدرس"><div class="in">{tabsm}</div></nav>
<div class="shell">
 <aside class="side" aria-label="فهرس الدرس"><span class="lbl">فهرس الدرس</span>{tabs}{today}
  <div class="nav2">{f'<a href="{pname(prev)}">→ {esc(prev["title"])}</a>' if prev else ''}{f'<a href="{pname(nxt)}">{esc(nxt["title"])} ←</a>' if nxt else ''}<a href="unit.html">كلّ لقاءات الوحدة</a></div></aside>
 <main>
  <section class="manifesto"><span class="tg"><i></i>الفكرة المركزية</span><h2>{words}</h2></section>
  {body}
  {pager}
  <footer class="foot">نموذج تجريبيّ — قالب «القارب» · غرس القيم</footer>
 </main>
</div>
{JS}
</body></html>"""

for d in L:
    open(os.path.join(OUTDIR, pname(d)), 'w', encoding='utf-8').write(page(d))

# ---------- صفحة الوحدة + لوحة الألوان
sw = ''
for k in ORDER:
    P = PAL[k]
    chips = ''.join(f'<span style="background:{P[x]}" title="{x} {P[x]}"></span>' for x in ['tint','soft','line','sc','deep'])
    sw += f'<div class="sw"><div class="chips">{chips}</div><b>{P["name"]}</b><small>{P["cname"]} · {P["sc"]}</small></div>'
groups = ''
for k in ORDER:
    P = PAL[k]
    items = ''.join(f'<a class="ls" href="{pname(d)}" style="--sc:{P["sc"]};--deep:{P["deep"]};--soft:{P["soft"]}"><span class="n">{an(d["n"]).rjust(2,"٠")}</span><b>{esc(d["title"])}</b><small>{esc(d["central"] or "")}</small></a>' for d in BYS[k])
    groups += f'<section class="grp"><header style="--sc:{P["sc"]};--deep:{P["deep"]};--soft:{P["soft"]}"><span class="dot"></span><h2>{P["name"]}</h2><small>{an(len(BYS[k]))} لقاءات · {P["cname"]}</small></header><div class="list">{items}</div></section>'
idx = f"""<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>وحدة أنا مؤمن · قالب القارب · كلّ اللقاءات</title><style>{FONTS}
html,body{{background:{N['paper']}}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'Saudi',system-ui,sans-serif;color:{N['ink']};-webkit-font-smoothing:antialiased}}
.hero{{position:relative;height:62svh;min-height:440px;overflow:hidden;isolation:isolate}}
.hero video{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2}}
.hero:after{{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(237,240,239,.9),rgba(237,240,239,.35) 45%,rgba(237,240,239,0) 70%),linear-gradient(0deg,{N['paper']} 0%,rgba(237,240,239,0) 30%)}}
.hero img{{position:absolute;top:18px;right:4%;width:66px}}
.hero .hc{{position:absolute;top:22%;inset-inline:6%;text-align:center}}
.hero h1{{font-family:'AlAwwal';font-size:clamp(44px,6vw,84px);line-height:1.1}}.hero p{{color:{N['ink2']};margin-top:8px}}
main{{max-width:1180px;margin:auto;padding:0 4% 80px}}
.k{{font-size:13px;font-weight:700;color:{N['mut']};letter-spacing:.06em}}
h3.t{{font-family:'AlAwwal';font-size:30px;margin:6px 0 6px}}
.why{{color:{N['ink2']};max-width:820px;line-height:1.9;margin-bottom:26px}}
.pal{{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:12px;margin-bottom:70px}}
.sw{{background:#fff;border:1px solid {N['line']};border-radius:16px;padding:14px}}
.chips{{display:flex;height:46px;border-radius:10px;overflow:hidden;margin-bottom:10px}}.chips span{{flex:1}}
.sw b{{font-family:'AlAwwal';display:block}}.sw small{{color:{N['mut']};font-size:12.5px}}
.grp{{margin-top:46px}}
.grp header{{display:flex;align-items:center;gap:12px;padding-bottom:12px;border-bottom:1px solid {N['line']};margin-bottom:14px}}
.grp .dot{{width:12px;height:12px;border-radius:50%;background:var(--sc)}}
.grp h2{{font-family:'AlAwwal';font-size:26px;color:var(--deep)}}.grp header small{{color:{N['mut']};margin-inline-start:auto}}
.list{{display:grid;grid-template-columns:repeat(auto-fill,minmax(400px,1fr));gap:0 48px;border-top:1px solid {N['ink']}}}
.ls{{display:grid;grid-template-columns:52px 1fr 20px;gap:2px 12px;align-items:baseline;text-decoration:none;color:inherit;border-bottom:1px solid {N['line']};padding:16px 4px;transition:background .3s}}
.ls:hover{{background:rgba(255,255,255,.55)}}.ls:after{{content:"←";grid-row:1;grid-column:3;color:{N['mut']};transition:transform .3s}}.ls:hover:after{{transform:translateX(-4px);color:var(--sc)}}
.ls .n{{grid-row:span 2;font-family:'AlAwwal';font-size:26px;color:{N['line']};line-height:1.2;transition:color .3s}}.ls:hover .n{{color:var(--sc)}}
.ls small{{grid-column:2}}
.ls b{{font-size:15.5px;line-height:1.5}}.ls small{{color:{N['mut']};font-size:13px;line-height:1.6}}
</style></head><body>
<header class="hero"><video autoplay muted loop playsinline aria-hidden="true" src="{UNIT['video']}"></video><img src="../brand/logo-ghars.webp" alt="نادي غرس القيم للطفولة">
<div class="hc"><span class="k">الوحدة · قالب «القارب»</span><h1>أنا مؤمن</h1><p>{an(len(L))} لقاءً في {an(len(ORDER))} مواد — اضغطي أيّ لقاء لتري القالب مطبّقًا عليه.</p></div></header>
<main>
<span class="k">لوحة الألوان</span><h3 class="t">لونٌ مطفأ لكلّ مادّة، من عائلةٍ واحدة</h3>
<p class="why">بُنيت اللوحة في فضاء OKLCH: كلّ المواد على <b>الإضاءة نفسها والتشبّع نفسه</b>، ولا يختلف بينها إلّا اللون (hue)؛ فتتناسق كأنّها من قلم مصمّمٍ واحد ولا يعلو لونٌ على لون. والأرضيّة والحبر رماديّ-أخضر بارد مأخوذ من ضباب «القارب». لكلّ مادّة خمس درجات (من اليمين): خلفيّة خفيفة · ناعمة · خطّ · أساس · غامق. وصندوق الآية ثابتٌ لا يتلوّن بالمادّة توقيرًا.</p>
<div class="pal">{sw}</div>
{groups}
</main></body></html>"""
open(os.path.join(OUTDIR, 'index.html'), 'w', encoding='utf-8').write(idx)
print('ok', len(L))
for k in ORDER: print(k, PAL[k]['sc'], PAL[k]['deep'], PAL[k]['soft'])
print(NEUTRAL)


# ================= صفحة الوحدة: شريط الأيّام + عمود فترات اليوم؛ الدرس يُفتح في تبويب جديد
KIND = {'dhikr':('أذكار وتربية بدنية','#8A7A55'),'meal':('وجبة','#7C8A6E'),'corner':('أركان','#7A6A78'),'yard':('ساحة','#5F7A86'),'manzoom':('المنظومة','#6E6A86')}
ORD_AR = ['الأوّل','الثاني','الثالث','الرابع','الخامس','السادس','السابع','الثامن','التاسع','العاشر','الحادي عشر','الثاني عشر','الثالث عشر','الرابع عشر']
def day_html(dd):
    col=''; cards=''; k=0
    j = 0
    for it in dd['items']:
        j += not it.get('same')
        o = BYFILE.get(it['src'])
        if o:
            k+=1; P=PAL[o['subj']]
            col += f'<a class="per ls" href="{pname(o)}" target="_blank" style="--c:{P["sc"]};--cd:{P["deep"]};--cs:{P["soft"]}"><i></i><span><b>{P["name"]}</b><small>{esc(o["title"])}</small></span><em aria-hidden="true">↗</em></a>'
            dur=o['dur'].replace('المدة: ','').replace('المدّة: ','')
            cards += f"""<a class="lr" href="{pname(o)}" target="_blank" style="--c:{P['sc']};--cd:{P['deep']}">
<span class="no">{an(j).rjust(2,'٠')}</span><span class="bd"><span class="sj"><i></i>{P['name']}<em>اللقاء {an(o['n'])}</em></span><b>{esc(o['title'])}</b><span class="ci">{esc(o['central'] or '')}</span></span>
<span class="du">{esc(dur)}</span><span class="ar" aria-label="يُفتح في تبويب جديد">↗</span></a>"""
        elif it['kind']=='lesson':
            col += f'<div class="per ls off"><i></i><span><b>{esc(it["label"])}</b><small>مراجعة — لم تُولَّد لها عيّنة</small></span></div>'
        else:
            nm,c = KIND.get(it['kind'],(it['label'],'#777'))
            col += f'<div class="per rt" style="--c:{c}"><i></i><span><b>{esc(it["label"])}</b>{f"<small>{esc(it["time"])}</small>" if it["time"] else ""}</span></div>'
    return col, cards
strip=''; panels=''
for dd in DAYS:
    n=dd['n']; t=dd['title']; col,cards=day_html(dd)
    strip += f'<button class="day" role="tab" data-d="{n}" id="t{n}" aria-controls="d{n}"><span class="dn">{an(n)}</span><span class="dl"><small>اليوم {ORD_AR[n-1]}</small><b>{esc(short(t))}</b></span></button>'
    panels += f"""<section class="dp" id="d{n}" role="tabpanel" aria-labelledby="t{n}" hidden>
<div class="dgrid"><aside class="col"><span class="lbl">مسار اليوم {ORD_AR[n-1]}</span>{col}</aside>
<div class="dmain"><header class="dh"><span class="k">اليوم {an(n)} من {an(len(DAYS))}</span><h2>{esc(t)}</h2>
<p>اضغطي أيّ لقاء ليُفتح الدرس كاملًا في <b>تبويبٍ جديد</b> — ويبقى هذا الجدول مفتوحًا لتعودي إليه.</p></header>
<div class="cards">{cards}</div>
<div class="dnav">{f'<button class="dbtn" data-go="{n-1}">→ اليوم {ORD_AR[n-2]}</button>' if n>1 else '<span></span>'}{f'<button class="dbtn nx" data-go="{n+1}">اليوم {ORD_AR[n]} ←</button>' if n<len(DAYS) else ''}</div>
</div></div></section>"""
UCSS = f"""
html,body{{background:{N['paper']}}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'Saudi',system-ui,sans-serif;color:{N['ink']};font-size:17px;-webkit-font-smoothing:antialiased}}
a{{color:inherit;text-decoration:none}}button{{font:inherit;color:inherit}}
.hero{{position:relative;height:56svh;min-height:420px;overflow:hidden;isolation:isolate}}
.hero video{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2}}
.hero:after{{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(237,240,239,.94),rgba(237,240,239,.55) 40%,rgba(237,240,239,0) 68%),linear-gradient(0deg,{N['paper']} 0%,rgba(237,240,239,0) 34%)}}
.top{{position:absolute;top:0;inset-inline:0;display:flex;justify-content:space-between;align-items:center;padding:18px 4%}}
.logo{{display:flex;align-items:center;gap:12px}}.logo img{{width:64px;height:64px;object-fit:contain}}
.logo span{{font-size:12.5px;line-height:1.35;color:{N['mut']};border-inline-start:1px solid {N['line']};padding-inline-start:12px}}.logo b{{display:block;color:{N['ink']};font-size:14px}}
.top .pal{{font-size:13px;color:{N['mut']}}}.top .pal:hover{{color:{N['ink']}}}
.hc{{position:absolute;top:24%;inset-inline:6%;text-align:center}}
.hc .k{{font-size:13px;font-weight:700;color:{N['mut']};letter-spacing:.06em}}
.hc h1{{font-family:'AlAwwal';font-size:clamp(46px,6vw,86px);line-height:1.1;margin-top:8px}}
.hc p{{color:{N['ink2']};margin-top:8px}}
/* شريط الأيّام: كبير وواضح */
.days{{position:sticky;top:0;z-index:30;background:rgba(236,241,241,.9);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-bottom:1px solid {N['line']}}}
.days-in{{max-width:1320px;margin:auto;padding:12px 4% 10px}}
.days .hint{{display:flex;justify-content:space-between;font-size:13px;color:{N['mut']};margin-bottom:8px}}
.strip{{display:flex;gap:22px;overflow-x:auto;scrollbar-width:none;padding:4px 2px}}
.day{{position:relative}}
.day+.day:before{{content:"";position:absolute;top:50%;inset-inline-end:calc(100% + 1.5px);width:22px;height:1.5px;background:{N['mut']};opacity:.55}}
.day+.day:after{{content:"";position:absolute;top:calc(50% - 3px);inset-inline-end:calc(100% + 8px);width:7px;height:7px;border-radius:50%;background:{N['paper']};border:1.5px solid {N['mut']}}}
.day[aria-selected=true]+.day:before{{background:{N['night']};opacity:1}}
.day{{flex:1 0 132px;display:flex;align-items:center;gap:10px;text-align:start;cursor:pointer;background:#fff;border:1.5px solid {N['line']};border-radius:16px;padding:9px 12px;transition:border-color .25s,transform .25s,box-shadow .25s}}
.day:hover{{border-color:{N['mut']};transform:translateY(-2px)}}
.day .dn{{flex:none;width:38px;height:38px;border-radius:50%;display:grid;place-items:center;font-family:'AlAwwal';font-weight:700;font-size:18px;background:{N['paper2']};color:{N['ink2']}}}
.day .dl{{min-width:0}}.day small{{display:block;font-size:11.5px;color:{N['mut']}}}
.day b{{display:block;font-size:13.5px;line-height:1.35;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.day[aria-selected=true]{{background:{N['night']};border-color:{N['night']};color:#fff;box-shadow:0 14px 28px -18px rgba(29,43,42,.7)}}
.day[aria-selected=true] .dn{{background:#fff;color:{N['night']}}}.day[aria-selected=true] small{{color:rgba(255,255,255,.7)}}
.day:focus-visible,.dbtn:focus-visible,.lc:focus-visible,.per:focus-visible{{outline:2px solid {N['ink']};outline-offset:2px}}
/* اليوم */
.dp{{max-width:1320px;margin:auto;padding:34px 4% 80px}}
.dgrid{{display:grid;grid-template-columns:270px minmax(0,1fr);gap:48px}}
.col{{position:sticky;top:118px;align-self:start}}
.lbl{{display:block;font-size:12px;color:{N['mut']};letter-spacing:.06em;margin:0 0 10px 10px}}
.per{{position:relative;display:flex;align-items:center;gap:12px;padding:8px 10px;border-radius:12px}}
.per:before{{content:"";position:absolute;inset-inline-start:15px;top:-8px;bottom:-8px;width:1px;background:{N['line']};z-index:-1}}
.per i{{flex:none;width:11px;height:11px;border-radius:50%;background:var(--c);box-shadow:0 0 0 4px {N['paper']};margin-inline-start:0}}
.per.rt i{{width:9px;height:9px;border-radius:3px;margin-inline:1px}}
.per span{{min-width:0;flex:1}}.per b{{display:block;font-size:14.5px}}.per small{{display:block;font-size:12.5px;color:{N['mut']};white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.per.rt b{{font-weight:400;color:{N['mut']}}}
.per.ls b{{color:var(--cd)}}.per.ls:hover{{background:#fff}}
.per em{{font-style:normal;font-size:13px;color:var(--c);opacity:0;transition:opacity .2s}}.per.ls:hover em{{opacity:1}}
.per.off{{opacity:.5}}.per.off i{{background:{N['mut']}}}
.dh{{padding-bottom:18px;border-bottom:1px solid {N['line']};margin-bottom:22px}}
.dh .k{{font-size:13px;font-weight:700;color:{N['mut']}}}
.dh h2{{font-family:'AlAwwal';font-size:clamp(30px,3.4vw,46px);line-height:1.2;margin:6px 0 8px}}
.dh p{{color:{N['ink2']};font-size:15.5px}}
.cards{{border-top:1px solid {N['ink']}}}
.lr{{display:grid;grid-template-columns:76px minmax(0,1fr) auto 46px;gap:20px;align-items:center;padding:24px 6px;border-bottom:1px solid {N['line']};transition:background .35s}}
.lr:hover{{background:rgba(255,255,255,.6)}}
.lr .no{{font-family:'AlAwwal';font-weight:700;font-size:40px;line-height:1;color:{N['line']};transition:color .35s}}
.lr:hover .no{{color:var(--c)}}
.lr .sj{{display:flex;align-items:center;gap:8px;font-size:13px;font-weight:700;color:var(--cd)}}
.lr .sj i{{width:7px;height:7px;border-radius:50%;background:var(--c)}}
.lr .sj em{{font-style:normal;font-weight:400;color:{N['mut']};padding-inline-start:8px;border-inline-start:1px solid {N['line']}}}
.lr b{{display:block;font-family:'AlAwwal';font-size:clamp(20px,1.9vw,25px);line-height:1.35;margin:6px 0 4px}}
.lr .ci{{display:block;font-size:15px;color:{N['ink2']};line-height:1.7}}
.lr .du{{font-size:13px;color:{N['mut']};white-space:nowrap}}
.lr .ar{{width:46px;height:46px;border-radius:50%;display:grid;place-items:center;border:1px solid {N['line']};font-size:16px;color:{N['ink']};transition:all .35s}}
.lr:hover .ar{{background:{N['night']};border-color:{N['night']};color:#fff;transform:translate(-3px,-3px)}}
.dnav{{display:flex;justify-content:space-between;margin-top:34px}}
.dbtn{{cursor:pointer;background:#fff;border:1px solid {N['line']};border-radius:999px;padding:10px 20px;font-weight:700}}.dbtn:hover{{border-color:{N['ink']}}}
@media (prefers-reduced-motion: reduce){{*{{transition:none!important}}}}
@media (max-width:900px){{.lr{{grid-template-columns:44px minmax(0,1fr) 38px;gap:12px}}.lr .no{{font-size:26px}}.lr .du{{display:none}}.lr .ar{{width:38px;height:38px}}.dgrid{{grid-template-columns:1fr;gap:24px}}.col{{position:static}}.logo span{{display:none}}.day{{flex-basis:150px}}}}
"""
UJS = """<script>
(function(){
 var days=[].slice.call(document.querySelectorAll('.day'));
 function show(n,scroll){n=Math.max(1,Math.min(days.length,n));
  days.forEach(function(b){var on=+b.dataset.d===n;b.setAttribute('aria-selected',on);b.tabIndex=on?0:-1;if(on&&b.scrollIntoView)b.scrollIntoView({block:'nearest',inline:'nearest'})});
  document.querySelectorAll('.dp').forEach(function(p){p.hidden=p.id!=='d'+n});
  history.replaceState(null,'','#d'+n);
  if(scroll){var s=document.querySelector('.days');scrollTo({top:s.offsetTop,behavior:'smooth'})}}
 days.forEach(function(b){b.addEventListener('click',function(){show(+b.dataset.d,true)});
  b.addEventListener('keydown',function(e){var n=+b.dataset.d;if(e.key==='ArrowLeft'){show(n+1);days[n]&&days[n].focus()}if(e.key==='ArrowRight'){show(n-1);days[n-2]&&days[n-2].focus()}})});
 document.querySelectorAll('.dbtn').forEach(function(b){b.addEventListener('click',function(){show(+b.dataset.go,true)})});
 var m=location.hash.match(/^#d(\\d+)/);show(m?+m[1]:1,false);
 addEventListener('hashchange',function(){var m=location.hash.match(/^#d(\\d+)/);if(m)show(+m[1],false)});
})();
</script>"""
uhtml = f"""<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>دروس الوحدة · أنا مؤمن · قالب القارب</title><style>{FONTS}{UCSS}</style></head><body>
<header class="hero"><video autoplay muted loop playsinline aria-hidden="true" src="{UNIT['video']}"></video>
<div class="top"><a class="logo" href="unit.html"><img src="../brand/logo-ghars.webp" alt="نادي غرس القيم للطفولة"><span><b>دليل المعلمة</b>وحدة {UNIT['name']}</span></a><a class="pal" href="index.html">لوحة الألوان وكلّ اللقاءات</a></div>
<div class="hc"><span class="k">دروس الوحدة</span><h1>أنا مؤمن</h1><p>{an(len(DAYS))} أيّام · اختاري اليوم، ثم اللقاء</p></div></header>
<nav class="days" aria-label="أيّام الوحدة"><div class="days-in"><div class="hint"><span>أيّام الوحدة — اضغطي اليوم لعرض لقاءاته</span><span>{an(len(DAYS))} أيّام</span></div><div class="strip" role="tablist">{strip}</div></div></nav>
{panels}
{UJS}</body></html>"""
open(os.path.join(OUTDIR,'unit.html'),'w',encoding='utf-8').write(uhtml)
print('unit ok')
