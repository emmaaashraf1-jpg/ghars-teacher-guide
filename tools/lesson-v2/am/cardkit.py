# -*- coding: utf-8 -*-
"""أدوات بطاقات الطباعة وأوراق العمل في «أنا مخلوق» و«أنا مؤمن»، تشترك فيها ملفّات *_cards.py."""
import sys, re
sys.path.insert(0, 'tools/lesson-v2'); sys.path.insert(0, 'tools/lesson-v2/am'); import palette
from lisani_shapes import *
CO = {}; NOW = {'unit': 'أنا مخلوق كرّمني الله'}; WSX = ()   # WSX: أنماطٌ تزيدها مادّةٌ على أوراقها
def subject(key, pre, name):   # تُنادى أوّل كلّ مولّد: لون المادّة، وبادئة ملفّاتها، واسمها
    CO.update(enumerate({s[0]: (s[5], s[6]) for s in palette.SUB}[key])); NOW.update(pre=pre, name=name)
W = 'units-art/ws-am/'; FELT = 'assets/lesson-v2/cards/'; M = 'units-art/makhluq-activities/'
CSS = (('print', 'n1'), ('print-ln', 'n1'), ('print-fam', 'f2'), ('print-mk', 'm2'), ('print-am', 'a1'), ('print-ls', 's1'))
HEAD = lambda t, css: f'''<!DOCTYPE html>
<html lang="ar" dir="rtl" style="--act:{CO[0]};--leaf:{CO[1]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t} · {NOW["unit"]}</title><link rel="icon" href="brand/logo-ghars.webp">
''' + ''.join(f'<link rel="stylesheet" href="assets/lesson-v2/{x}.css?v={v}">' for x, v in css) + '</head>'
JPG = {'بيت': 'bayt', 'باب': 'bab', 'تفّاح': 'tuffah', 'قلم': 'qalam', 'بنت': 'felt-ukht', 'عصفور': 'taer', 'أمواج البحر': 'bahr', 'ماء': 'maa', 'لبن': 'haleeb', 'شجرة': 'shajara', 'كتاب': 'kitab', 'حقيبة': 'haqiba', 'ملعقة': 'milaaqa', 'ساعة': 'saa3a', 'شمس': 'shams', 'مال': 'nuqud',
       'عسل': 'asal', 'فرشاة': 'furshah', 'سرير': 'sareer', 'دفتر': 'daftar', 'نملة': 'namla', 'نخلة': 'nakhla'}
WEB = {'يد': FELT + 'yad.webp', 'قدم': FELT + 'qadam.webp', 'عين': M + 'sura-ayn.jpg', 'أذن': M + 'sura-udhun.jpg', 'واقف': W + 'felt-akh.jpg', 'جالس': W + 'felt-tafakkur.jpg'}
SCENE = ('بيت', 'عصفور', 'أمواج البحر', 'شجرة', 'شمس', 'نملة', 'نخلة', 'جالس', 'باب', 'بنت')
svg = lambda b, k='', a='': f'<svg class="sh {k}" viewBox="0 0 100 100" role="img" aria-label="{a}">{b}</svg>'
def pic(n, k=''):
    if n in PIC: return svg(PIC[n], k, n)
    return f'<img class="{k}{"" if n in SCENE else " fit"}" src="{WEB.get(n) or W + JPG[n] + ".jpg"}" alt="{n}">'
sheet_ = lambda k, b: f'<div class="a4"><div class="p {k}">{b}</div></div>'
grid = lambda n, k, C: sheet_(k, f'<div class="grid g{n}" style="--r:{n}">{"".join(C)}</div>')
def wc(C, n=3, k='pw hh'):   # بطاقات صورة وكلمة: (صورة، كلمة)؛ الخانة الفارغة بالشعار
    o = ''
    for i in range(0, len(C), n*2):
        X = [f'<article class="c wd{"" if w else " no"}">{pic(a) if isinstance(a, str) else "".join(pic(z, "tw2") for z in a)}{f"<h2>{w}</h2>" if w else ""}</article>' for a, w in C[i:i+n*2]]
        o += grid(n, k, X + ['<div class="c e"><img src="brand/logo-ghars.webp" alt=""></div>']*(n*2 - len(X)))
    return o
def words(W_, n=4): return ''.join(grid(n, 'pw kw', [f'<article class="c"><h2>{w}</h2></article>' for w in W_[i:i+n*2]] + ['<div class="c e"><img src="brand/logo-ghars.webp" alt=""></div>']*(n*2 - len(W_[i:i+n*2]))) for i in range(0, len(W_), n*2))
two = lambda a, q, b, w: sheet_('', f'<div class="fc"><article>{pic(a)}<h2>{q}</h2></article><article>{pic(b)}<h2 class="na">{w}</h2></article></div>')
FAT = {'دَ': 'M-13-55 13-66', 'مَ': 'M-14-48 14-59'}  # الدال والميم: الفتحة تُرسم قريبةً من الحرف
big = lambda l: f'<svg class="bl" viewBox="-60 -78 120 132" role="img" aria-label="{l}"><text text-anchor="middle">{l[0]}</text><path d="{FAT[l]}"/></svg>' if l in FAT else f'<h2>{l}</h2>'
letter = lambda l, d, k: sheet_('big1 lt', f'{big(l)}<p class="ds">{d}</p><p class="ky">{k}</p>')
clay = lambda l, vb: sheet_('clay', f'<svg viewBox="{vb}" role="img" aria-label="الحرف مفرّغًا"><text text-anchor="middle">{l}</text></svg><p>أملأ الحرف بالصلصال، ثمّ أتتبّعه بإصبعي</p>')
house = lambda h: f'<article class="c hs"><svg viewBox="0 0 100 92"><path d="M50 5 95 40H86V87H14V40H5Z"/><text x="50" y="{61 if "ِ" in h else 69}" text-anchor="middle">{h}</text></svg></article>'
UP = 'ورقة الآية تُعلَّق أو تُرفع على حامل، ولا تُوضع على الأرض.'
TOOLS = 'بطاقات أدوات التعلّم (الأذن · العين · القلب) تُطبع من <a href="am-allamni-lesson3-cards.html">بطاقات مفاتيح التعلّم</a>.'
CUT = 'تُطبع وتُقصّ على الخطّ المتقطّع وتُغلَّف.'
def cards(n, t, P, body):
    open(f'{NOW["pre"]}{n}-cards.html', 'w', encoding='utf-8', newline='\n').write(HEAD(t + ' · ' + NOW['name'], CSS) + f'''<body class="cd ls">
<div class="bar"><h1>{t}</h1>{''.join(f'<p>{x}</p>' for x in P)}<button class="go" onclick="print()">طباعة البطاقات</button></div>
<main>{body}</main></body></html>''')
AR = '١٢٣٤'
def ws(n, t, use, acts):
    S = ''.join(f'<section class="act"><h2><i>{AR[k]}</i>{a[0]}</h2>' + (f'<p class="hint">{a[1]}</p>' if a[1] else '') + f'<div class="do">{a[2]}</div></section>' for k, a in enumerate(acts))
    open(f'{NOW["pre"]}{n}-print.html', 'w', encoding='utf-8', newline='\n').write(HEAD(f'ورقة عمل: {t} · {NOW["name"]}', (('ws', 'w1'), ('print-ls', 's1')) + WSX) + f'''<body class="ws">
<div class="bar"><p>{use}</p><button type="button" onclick="print()">طباعة الورقة</button></div>
<main class="sheet"><header><div><small>ورقة عمل · {NOW["name"]} · {NOW["unit"]}</small><h1>{t}</h1></div><img src="brand/logo-ghars.webp" alt="شعار نادي غرس القيم"></header>
<div class="nm"><span>الاسم:</span><span>التاريخ:</span></div><div class="acts">{S}</div></main></body></html>''')
opts = lambda P, k='': f'<div class="pcs {k}" style="--n:{len(P)}">' + ''.join(f'<span>{pic(x)}<i></i></span>' for x in P) + '</div>'
rows = lambda Q: '<div class="rws">' + ''.join(f'<div><b>{AR[i]}</b>{opts(q)}</div>' for i, q in enumerate(Q)) + '</div>'
def tr(l, box, w=42):
    x, y, bw, bh = box; return f'<svg class="tr" style="--w:{w};--h:{w*bh/bw:.1f}" viewBox="{x} {y} {bw} {bh}" role="img" aria-label="{l}"><text text-anchor="middle" style="stroke-width:{.55*bw/w:.1f};stroke-dasharray:{1.2*bw/w:.1f} {1.05*bw/w:.1f}">{l}</text></svg>'
lg = lambda L_: '<div class="lgrid">' + ''.join(f'<div class="lc">{x}</div>' for x in L_.split()) + '</div>'
pair = lambda n, k: f'<span class="{k}">{pic(n)}<i></i></span>'
def sizes(P, k): # زوجان: كبير وصغير، أو طويل وقصير، والترتيب يتبدّل
    return f'<div class="szs {k}" style="--n:{len(P)}">' + ''.join('<div>' + (pair(n, 'bg') + pair(n, 'sm') if i % 2 else pair(n, 'sm') + pair(n, 'bg')) + '</div>' for i, n in enumerate(P)) + '</div>'
def match(N, O): return '<div class="zz"><div>' + ''.join(f'<span>{pic(n)}<i></i></span>' for n in N) + '</div><div>' + ''.join(f'<span><i></i>{pic(n, "dk")}</span>' for n in O) + '</div></div>'
FING = 'أتتبّعه بإصبعي أوّلًا، ثمّ بقلمي.'; SAY = 'تنطق المعلمة اسم كلّ صورة، ويلوّن الطفل الدائرة التي تحتها.'
SENT = 'تقرأ المعلمة الجملة، ويلوّن الطفل الدائرة تحت الصورة المناسبة.'
# ───── للمراكز: صفحة رسمٍ كاملة، وجدول الرصد، وشبكة المكعّب (أنماطها في print-mm.css)
page = lambda b, k='': sheet_('fs ' + k, f'<svg viewBox="0 0 210 297">{b}</svg>')
def rasd(cols, note, lv='مستقلًّا · بمساعدة · لم يتعرّف'):   # جدول رصد المعلمة
    return sheet_('rsd', f'<h2>جدول الرصد</h2><p>{lv}</p><table style="--n:{len(cols)}"><tr><th>اسم الطفل</th>{"".join(f"<th>{c}</th>" for c in cols)}</tr>' + ('<tr>' + '<td></td>'*(len(cols)+1) + '</tr>')*15 + f'</table><p>{note}</p>')
def net(face):   # مكعّب يُقصّ ويُطوى؛ face(عمود، صفّ، مركز س، مركز ص، الضلع) محتوى الوجه
    s, x0, y0 = 54, 78, 30; F = ((0, 0), (0, 1), (0, 2), (0, 3), (-1, 1), (1, 1)); o = ''
    for i, j, e in ((-1, 1, 't'), (-1, 1, 'b'), (-1, 1, 'l'), (1, 1, 't'), (1, 1, 'b'), (1, 1, 'r'), (0, 3, 'b')):
        x, y = x0 + i*s, y0 + j*s; h = 10
        o += {'t': f'<path d="M{x} {y}l6-{h}h{s-12}l6 {h}Z"/>', 'b': f'<path d="M{x} {y+s}l6 {h}h{s-12}l6-{h}Z"/>', 'l': f'<path d="M{x} {y}l-{h} 6v{s-12}l{h} 6Z"/>', 'r': f'<path d="M{x+s} {y}l{h} 6v{s-12}l-{h} 6Z"/>'}[e]
    f = ''.join(f'<rect x="{x0+i*s}" y="{y0+j*s}" width="{s}" height="{s}" fill="#fff" stroke="{CO[0]}" stroke-width=".6"/>' + face(i, j, x0+i*s+s/2, y0+j*s+s/2, s) for i, j in F)
    return page(f'<g fill="#F1ECE6" stroke="#B9AEA1" stroke-width=".4" stroke-dasharray="2 1.4">{o}</g>{f}<text x="105" y="272" font-size="7.5" text-anchor="middle" class="tl">يُقصّ الشكل، وتُطوى الأوجه، وتُلصق الأطراف الرماديّة</text>')
