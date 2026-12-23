# -*- coding: utf-8 -*-
"""بطاقات مركز الرياضيات الخمسة في «أنا مخلوق» وأوراقها: python -X utf8 tools/lesson-v2/am/markaz_math_cards.py
الأدوات والجمل من صفحات المركز نفسها (tools/lesson-v2/src/am-markaz-math-lesson*.html). عدّلي هنا لا في الناتج."""
import sys, math
sys.path.insert(0, 'tools/lesson-v2/am')
import cardkit
from mathkit import *
subject('markaz-math', 'am-markaz-math-lesson', 'مركز الرياضيات')
cardkit.CSS += (('print-mh', 'h1'), ('print-mm', 'q1')); cardkit.WSX = (('print-mh', 'h1'), ('print-mm', 'q1'))
page = lambda b, k='': sheet_('fs ' + k, f'<svg viewBox="0 0 210 297">{b}</svg>')
sq = lambda L_, k: sheet_('sq9 ' + k, ''.join(f'<b>{num(n)}</b>' for n in L_))   # بطاقات أرقام صغيرة
T = lambda n, x, y, s, f=None: f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="middle" fill="{f or CO[0]}">{num(n)}</text>'
def rasd(cols, note, lv='مستقلًّا · بمساعدة · لم يتعرّف'):   # جدول رصد المعلمة
    return sheet_('rsd', f'<h2>جدول الرصد</h2><p>{lv}</p><table style="--n:{len(cols)}"><tr><th>اسم الطفل</th>{"".join(f"<th>{c}</th>" for c in cols)}</tr>' + ('<tr>' + '<td></td>'*(len(cols)+1) + '</tr>')*15 + f'</table><p>{note}</p>')
def cube():   # مكعّب أرقام ١–٦ يُقصّ ويُطوى، والوجهان المتقابلان مجموعهما ٧
    s, x0, y0 = 54, 78, 30; F = {(0, 0): 1, (0, 1): 2, (0, 2): 6, (0, 3): 5, (-1, 1): 3, (1, 1): 4}
    tab = lambda a, b, c_, d: f'<path d="M{a} {b}L{c_} {d}" stroke-width="0"/>'
    t = [(-1, 1, 't'), (-1, 1, 'b'), (-1, 1, 'l'), (1, 1, 't'), (1, 1, 'b'), (1, 1, 'r'), (0, 3, 'b')]; o = ''
    for i, j, e in t:
        x, y = x0 + i*s, y0 + j*s; h = 10
        o += {'t': f'<path d="M{x} {y}l6-{h}h{s-12}l6 {h}Z"/>', 'b': f'<path d="M{x} {y+s}l6 {h}h{s-12}l6-{h}Z"/>', 'l': f'<path d="M{x} {y}l-{h} 6v{s-12}l{h} 6Z"/>', 'r': f'<path d="M{x+s} {y}l{h} 6v{s-12}l-{h} 6Z"/>'}[e]
    f = ''.join(f'<rect x="{x0+i*s}" y="{y0+j*s}" width="{s}" height="{s}" fill="#fff" stroke="{CO[0]}" stroke-width=".6"/>' + T(n, x0+i*s+s/2, y0+j*s+s/2+13, 44) for (i, j), n in F.items())
    return page(f'<g fill="#F1ECE6" stroke="#B9AEA1" stroke-width=".4" stroke-dasharray="2 1.4">{o}</g>{f}<text x="105" y="272" font-size="7.5" text-anchor="middle" class="tl">يُقصّ الشكل، وتُطوى الأوجه، وتُلصق الأطراف الرماديّة</text>')

# ───── ١ · ترتيب البطاقات والبالونات
def balloon(n, x, y, f='#fff', s=1): return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 24C-16 14-18-20 0-20S16 14 0 24ZM0 24l-3 5h6Z" fill="{f}" stroke="{CO[0]}" stroke-width=".9" stroke-linejoin="round"/><text y="8" font-size="19" text-anchor="middle" fill="{K}">{num(n)}</text></g>'
cards('1', 'بطاقات الترتيب والبالونات والمواقف', ['بطاقتا المواقف للمثير، ثمّ ثلاث صورٍ كلٌّ منها ستّ قطعٍ مرقّمة تُرتَّب حتى تكتمل الصورة، ثمّ بطاقات ١–٦، ثمّ بطاقاتٌ صغيرة من ٧ إلى ١٥ توضع داخل البالونات، ثمّ جدول الرصد.', 'في ورقة البالونات مجموعتان كاملتان تكفيان مجموعتين من الأطفال. ' + CUT],
  sheet_('mwq', f'<div class="fc"><article><img src="{W}masjid.jpg" alt="مسجد"><h2>ركعاتُ المغرب <b>٣</b></h2></article><article><img src="{W}mukaabat.jpg" alt="لعبة مكعّبات"><h2>ثمنُ لعبةٍ <b>١٥</b> ريالًا</h2></article></div>') +
  sheet_('s2', strips('kookh', 'كوخ') + strips('manara', 'منارة')) + sheet_('s2', strips('nakhla', 'نخلة')) +
  grid(3, 'pw mh nx n3', [f'<article class="c">{D1(n)}</article>' for n in range(1, 7)]) + sq([*range(7, 16)]*2, 'sm') +
  rasd(('العدّ', 'الترتيب', 'قراءة الرقم'), 'يرتّب البطاقاتِ ١–٦، ويقرأ رقمَ بالونته (٧–١٥) بنفسه.'))
BP = {9: (18, 23), 12: (56, 23), 8: (94, 23), 11: (132, 23), 13: (170, 23), 7: (37, 70), 15: (75, 70), 14: (113, 70), 10: (151, 70)}
def seq2(S_, O): return '<div class="nms"><div>' + ''.join('<b class="q">؟</b>' if x == '؟' else f'<b>{num(x)}</b>' for x in S_) + '</div><div class="op">' + ''.join(f'<span><b>{num(x)}</b><i></i></span>' for x in O) + '</div></div>'
ws('1', 'الأرقام من ٧ إلى ١٥', 'ورقة مركز الرياضيات ١: ترتيب البطاقات والبالونات. تُستعمل بعد فرقعة البالونات وقراءة الأرقام.', [
  ('ما الرقم الناقص؟', 'أعدّ مع المعلمة، ثمّ ألوّن الدائرة بجانب الرقم الناقص.', seq2((7, 8, '؟', 10, 11), (12, 9)) + seq2((11, 12, 13, '؟', 15), (14, 8))),
  ('ألوّن البالونة', 'تذكر المعلمة رقمًا، فأبحث عن بالونته وألوّنها.', '<svg class="wd1" viewBox="0 0 188 101">' + ''.join(balloon(n, x, y) for n, (x, y) in BP.items()) + '</svg>'),
  ('أعدّ وأختار', 'أعدّ النقط، ثمّ ألوّن الدائرة بجانب عددها.', '<div class="dc">' + ''.join(f'<div>{dots(n, CO[1])}<span class="op">' + ''.join(f'<span><b>{num(x)}</b><i></i></span>' for x in o) + '</span></div>' for n, o in ((7, (9, 7)), (11, (11, 13)), (10, (15, 10)))) + '</div>')])

# ───── ٢ · الساعة والمعدودات
pos = lambda n, R_, cx, cy: (cx + R_*math.sin(n*math.pi/6), cy - R_*math.cos(n*math.pi/6))
def clock(cx, cy, R_, slot, inner):
    q = [pos(n, R_*.76, cx, cy) for n in range(1, 13)]; sx, sy = pos(1, R_*.76 + slot + R_*.045, cx, cy)
    return f'<circle cx="{cx}" cy="{cy}" r="{R_}" fill="{B}"/><circle cx="{cx}" cy="{cy}" r="{R_*.94}" fill="#fff"/>' + ''.join(inner(n, x, y) for n, (x, y) in enumerate(q, 1)) + f'<path d="M{cx} {cy}V{cy-R_*.46}M{cx} {cy}L{cx+R_*.28} {cy-R_*.16}" stroke="{CO[0]}" stroke-width="{R_*.035}" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="{R_*.05}" fill="{K}"/><circle cx="{sx}" cy="{sy}" r="{R_*.035}" fill="{G}"/>'
C12 = clock(105, 138, 96, 15, lambda n, x, y: f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="#fff" stroke="{CO[1]}" stroke-width=".7" stroke-dasharray="2.4 1.8"/>')
disc = lambda n, x, y: f'<circle cx="{x}" cy="{y}" r="14.5" fill="#fff" stroke="{CO[0]}" stroke-width=".7"/>' + T(n, x, y+7, 21)
PIC.update({
 'ساعة حائط': PIC['ساعة ثالثة'] if 'ساعة ثالثة' in PIC else c(50, 50, 42, B) + c(50, 50, 35, '#fff') + ''.join(f'<path d="M50 19V24" stroke="{K}" stroke-width="2.4" transform="rotate({i*30} 50 50)"/>' for i in range(12)) + ln('M50 50V29M50 50H65', K, 3.4) + c(50, 50, 3, K),
 'ساعة يد': r(38, 4, 24, 92, D, 6) + c(50, 50, 27, '#9AA9AE') + c(50, 50, 22, '#fff') + ''.join(f'<path d="M50 30V33" stroke="{K}" stroke-width="1.8" transform="rotate({i*30} 50 50)"/>' for i in range(12)) + ln('M50 50V37M50 50H59', K, 2.6) + r(76, 46, 5, 8, '#7F979F', 1),
 'ساعة جوّال': r(27, 4, 46, 92, K, 8) + r(31, 12, 38, 74, '#CFE3E8', 2) + '<text x="50" y="52" font-size="17" text-anchor="middle" font-weight="700" fill="#241C18" direction="ltr">٣:٠٠</text>',
 'ساعة منبّه': c(26, 22, 13, D) + c(74, 22, 13, D) + ln('M28 82 20 92M72 82 80 92', D, 6) + c(50, 54, 36, R) + c(50, 54, 29, '#fff') + ''.join(f'<path d="M50 28V32" stroke="{K}" stroke-width="2.2" transform="rotate({i*30} 50 54)"/>' for i in range(12)) + ln('M50 54V37M50 54H62', K, 3)})
cards('2', 'نموذج الساعة وبطاقات الأعداد', ['أشكال الساعات للعرض، ثمّ نموذج الساعة الفارغ، والنقطة الخضراء موضع الرقم ١، ثمّ أقراص الأرقام ١–١٢ بمقاس خانات النموذج، ثمّ بطاقات الأعداد لنشاط الملقاط، ثمّ جدول الرصد.', 'ورقة الأقراص تكفي نموذجين. ' + CUT],
  grid(2, 'pw mh ob o2', [f'<article class="c">{pic(a)}<h2>{w}</h2></article>' for a, w in (('ساعة حائط', 'ساعة حائط'), ('ساعة يد', 'ساعة يد'), ('ساعة جوّال', 'ساعة الجوّال'), ('ساعة منبّه', 'منبّه'))]) +
  page(C12 + '<text x="105" y="268" font-size="9" text-anchor="middle" class="tl">أرتّب أرقام الساعة من ١ إلى ١٢، وأبدأ من النقطة</text>') +
  page(''.join(disc(i % 12 + 1, 180 - 50*(i % 4), 26 + 46*(i//4) + 14*(i//12)) for i in range(24)) + '<path d="M8 150H202" stroke="#B9AEA1" stroke-width=".4" stroke-dasharray="2 1.4"/>') + sq(range(1, 13), 'md') +
  rasd(('الترتيب بالتسلسل', 'الرقم والمعدود'), 'المعيار: ثمانيةُ أرقامٍ صحيحة من اثني عشر.'))
DT = lambda n, x, y, s: f'<text x="{x:.1f}" y="{y+s*.33:.1f}" font-size="{s}" text-anchor="middle" fill="#fff" stroke="{CO[0]}" stroke-width=".45" stroke-dasharray="1.1 .9">{num(n)}</text>'
plate = lambda n: f'<div><svg class="bk" viewBox="0 0 120 84"><ellipse cx="60" cy="42" rx="56" ry="38" fill="#fff" stroke="{D}" stroke-width="2.4"/><ellipse cx="60" cy="42" rx="42" ry="27" fill="none" stroke="#E3D3BD" stroke-width="1.6"/></svg><b class="bn">{num(n)}</b></div>'
ws('2', 'أرقام الساعة', 'ورقة مركز الرياضيات ٢: ترتيب أرقام الساعة والمعدودات. تُستعمل بعد ترتيب النموذج.', [
  ('أتتبّع أرقام الساعة بالترتيب', 'أبدأ من النقطة الخضراء، وأعدّ من ١ إلى ١٢.', f'<svg class="wd1 ck" viewBox="0 0 150 150">{clock(75, 75, 72, 8, lambda n, x, y: DT(n, x, y, 21))}</svg>'),
  ('أضع في الطبق بقدر الرقم', 'ملصقاتٌ دائريّة أو بصمة إصبع.', '<div class="k3">' + ''.join(plate(n) for n in (5, 8, 6)) + '</div>')])

# ───── ٣ · قفّاز العدّ والبحث عن الرقم
def hand(n):   # كفّ القفّاز، والمرفوع من أصابعه بعدد الرقم
    f = lambda i: (lambda h: f'<rect x="{33+i*11.4:.1f}" y="{52-h}" width="10.2" height="{h+10}" rx="5.1"/>')([36, 42, 37, 28][i] if i < n else 6)
    th = '<path d="M35 86C28 80 20 66 14 54A5.6 5.6 0 0 1 24 49C28 56 32 61 38 65Z"/>' if n >= 5 else '<rect x="24" y="58" width="22" height="11" rx="5.5" transform="rotate(12 34 64)"/>'
    a = f'fill="{B}" stroke="{D}" stroke-width="1.4"'
    return f'<g {a}>{"".join(f(i) for i in range(4))}' + (th if n >= 5 else '') + f'<path d="M33 56H78V76Q78 88 68 90H44Q33 88 33 76Z"/>' + ('' if n >= 5 else th) + f'</g><rect x="40" y="88" width="32" height="9" rx="2" fill="{R}"/>'
hands = lambda n: f'<svg class="hd" viewBox="0 0 {100 if n < 6 else 184} 100" role="img" aria-label="{num(n)} أصابع مرفوعة">' + (hand(n) if n < 6 else f'<g transform="translate(88 0)">{hand(5)}</g>{hand(n-5)}') + '</svg>'
SH = (2, 5, 1, 4, 6, 3, 2, 5, 3, 1, 4, 6, 1, 6, 3, 5, 4, 2, 5, 3, 6, 2, 1, 4); INK = (G, U, D, R)
nsheet = lambda S_, k: f'<div class="nsh {k}">' + ''.join(f'<b style="color:{INK[(i*3+i//4) % 4]}">{num(n)}</b>' for i, n in enumerate(S_)) + '</div>'
cards('3', 'ورقة الأرقام ومكعّب الأرقام', ['ورقة الأرقام: تُغلَّف ليضع الطفل عليها العلامة بقلم السبورة ثمّ تُمسَح، ثمّ مكعّب الأرقام يُقصّ ويُطوى، ثمّ بطاقات ١–٦، ثمّ بطاقات أصابع القفّاز لمطابقة الرقم بعدد الأصابع، ثمّ جدول الرصد.', 'المكعّب على ورقٍ مقوّى أمتن. ' + CUT],
  sheet_('', nsheet(SH, 'a')) + cube() + grid(3, 'pw mh nx n3', [f'<article class="c">{D1(n)}</article>' for n in range(1, 7)]) +
  grid(3, 'pw mh hc', [f'<article class="c">{hands(n)}</article>' for n in range(1, 7)]) +
  rasd(('محاكاة العدّ', 'تمييز الرقم'), 'المعيار: تمثيلٌ صحيحٌ لثلاثة أرقامٍ من أربعٍ على القفاز، وإيجادُ الرقم نفسه في الورقة.', 'مستقلًّا · بمساعدة'))
ws('3', 'أبحث عن الرقم', 'ورقة مركز الرياضيات ٣: قفّاز العدّ والبحث عن الرقم. تُستعمل بعد لعبة المكعّب.', [
  ('أبحث عن الرقم ٣', 'أضع دائرةً حول كلّ ٣ أجده.', nsheet((2, 3, 5, 1, 6, 4, 1, 3, 2, 6, 5, 3, 4, 6, 1, 3), 'w')),
  ('أبحث عن الرقم ٥', 'أضع دائرةً حول كلّ ٥ أجده.', nsheet((5, 2, 4, 6, 5, 3, 1, 2, 4, 6, 1, 5, 3, 2, 5, 4), 'w')),
  ('أصل الرقم بعدد الأصابع', 'أعدّ الأصابع المرفوعة، ثمّ أصل.', link((1, 2, 3, 4, 5), (3, 1, 5, 2, 4), hands))])

# ───── ٤ · عدسة الأشكال
def scat(S_, cw, ch, cols, sz):   # أشكالٌ متفرّقة: (الشكل، اللون، الحجم)
    o = ''
    for i, (n, f, z) in enumerate(S_):
        s = sz*z/100; x = (cols - 1 - i % cols)*cw + cw/2 + (3 if i//cols % 2 else -3)*cw/50; y = i//cols*ch + ch/2 + (2 if i % 2 else -2)*ch/50
        o += f'<g transform="translate({x-50*s:.1f} {y-50*s:.1f}) scale({s:.3f})">{shp(n, f)}</g>'
    return o
a4, b4, c4, d4 = G4   # دائرة، مربّع، مثلّث، مستطيل
MIX = [(a4, Y, 1), (b4, U, .8), (c4, G, 1), (d4, R, 1), (d4, G, 1.05), (c4, R, .8), (a4, U, .75), (b4, Y, .95), (b4, R, 1), (a4, R, .7), (d4, U, 1), (c4, Y, .9), (c4, U, 1), (d4, Y, .8), (b4, G, .75), (a4, G, 1), (a4, U, .9), (b4, R, .7), (d4, G, .85), (c4, G, .75)]
LEN = f'<g fill="{B}" stroke="{D}" stroke-width=".6"><path fill-rule="evenodd" d="M105 20a72 72 0 1 0 .01 0ZM105 34a58 58 0 1 1-.01 0Z"/><rect x="95" y="163" width="20" height="112" rx="9"/></g><text x="105" y="88" font-size="8" text-anchor="middle" class="tl">يُفرَّغ هذا الجزء</text><text x="105" y="100" font-size="8" text-anchor="middle" class="tl">وتُلصق مكانه شفافيّة</text>'
cards('4', 'ورقة الأشكال وعدسة الأشكال', ['ورقة الأشكال المتعدّدة تُغلَّف لكلّ طفلٍ أو للمجموعة، ثمّ إطار العدسة يُقصّ ويُفرَّغ وسطه، ثمّ بطاقات الأشكال الأربعة تُعرض لتسمية الشكل المطلوب، ثمّ جدول الرصد.', 'ألوان الأشكال في الورقة متبدّلة، والبطاقات بلونٍ واحد، ليبحث الطفل بالشكل لا باللون. إطار العدسة على ورقٍ مقوّى. ' + CUT],
  page(f'<g transform="translate(5 8)">{scat(MIX, 50, 56, 4, 44)}</g>') + page(LEN) + grid(2, 'pw mh sc', [f'<article class="c">{svg(shp(n, CO[0]), "", n)}<h2>{n}</h2></article>' for n in G4]) +
  rasd((*G4, 'ما يخلط بينه'), 'المعيار: ثلاثةُ أشكالٍ من أربعة، مع رصد الأشكال التي يخلط بينها.', 'مستقلًّا · بمساعدة · لم يميّزه'))
WH = lambda S_: [(n, '#fff', z) for n, z in S_]
out = lambda S_, cols, h: f'<svg class="wd1 ol" viewBox="0 0 180 {h}">' + scat(WH(S_), 180/cols, h/-(-len(S_)//cols), cols, 27) + '</svg>'
ws('4', 'أبحث عن الشكل', 'ورقة مركز الرياضيات ٤: عدسة الأشكال. تُستعمل بعد البحث بالعدسة.', [
  ('ألوّن كلّ مثلّث', 'أبحث كالمحقّق، ولا ألوّن غير المثلّثات.', out([(a4, 1), (c4, 1), (d4, 1), (c4, .8), (b4, .9), (c4, 1.05), (b4, .8), (a4, .8), (c4, .9), (d4, .9)], 5, 72)),
  ('ألوّن المربّعات بالأخضر والمستطيلات بالأزرق', 'أنظر إلى الأضلاع أوّلًا: أضلاع المربّع الأربعة متساوية.', f'<div class="k6 kq"><div class="ky6">' + ''.join(f'<span>{svg(shp(n), "", n)}{n}</span>' for n in (b4, d4)) + '</div>' + out([(b4, 1), (d4, 1), (d4, .8), (b4, .8), (d4, .95), (b4, .9), (b4, .75), (d4, 1)], 4, 72) + '</div>'),
  ('كم دائرةً هنا؟', 'أعدّ الدوائر، ثمّ ألوّن الدائرة بجانب عددها.', out([(a4, 1), (b4, .8), (a4, .8), (c4, .9), (a4, .9), (d4, .9), (a4, .75)], 7, 34) + '<div class="nms"><div class="op">' + ''.join(f'<span><b>{num(x)}</b><i></i></span>' for x in (3, 4, 5)) + '</div></div>')])

# ───── ٥ · أكواب تصنيف الأرقام
def stick(n, x, y, h, w=18): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w/2}" fill="#F0DDBB" stroke="{D}" stroke-width=".5"/>' + ''.join(f'<circle cx="{x+w/2}" cy="{y+w*.62+i*w*.62}" r="{w*.21:.2f}" fill="{CO[0]}"/>' for i in range(n))
cup = lambda n: f'<svg class="cp" viewBox="0 0 60 70"><path d="M4 6H56L49 68H11Z" fill="#fff" stroke="{D}" stroke-width="2"/><path d="M2 6H58" stroke="{D}" stroke-width="4" stroke-linecap="round"/><text x="30" y="50" font-size="36" text-anchor="middle" fill="{CO[0]}">{num(n)}</text></svg>'
stk = lambda n: f'<svg class="sk" viewBox="0 0 19 128">{stick(n, .5, .5, 127)}</svg>'
cards('5', 'ملصقات الأكواب وأعواد النقاط', ['ملصقات الأرقام ١–١٠ تُلصق على الأكواب، ثمّ أعواد النقاط من نقطةٍ إلى عشر، عودان لكلّ رقم، ثمّ بطاقاتٌ صغيرة تُلصق على أوجه المكعّب، ثمّ جدول الرصد.', 'الأعواد الورقيّة تُلصق على أعواد الآيس كريم، أو تُطبع على ورقٍ مقوّى. ' + CUT],
  sheet_('cpl', ''.join(f'<b>{num(n)}</b>' for n in range(1, 11))) + page(''.join(stick(i % 10 + 1, 187.5 - 20.1*(i % 10), 9 + 143*(i//10), 136) for i in range(20))) + sq(range(1, 11), 'cu') +
  rasd(('عدد الأعواد المصنّفة صحيحًا', 'الأرقام التي أخطأ فيها'), 'المعيار: سبعةُ أعوادٍ صحيحة من عشرة دون مساعدة.', 'مستقلًّا · بمساعدة'))
ws('5', 'الرقم وعدد النقاط', 'ورقة مركز الرياضيات ٥: أكواب تصنيف الأرقام. تُستعمل بعد تصنيف الأعواد.', [
  ('أصل العود بكوبه', 'أعدّ نقاط العود بإصبعي واحدةً واحدة، ثمّ أصله بكوبه.', '<div class="zz cz" style="--n:5"><div>' + ''.join(f'<span>{stk(n)}<i></i></span>' for n in (3, 6, 2, 8, 5)) + '</div><div>' + ''.join(f'<span><i></i>{cup(n)}</span>' for n in (2, 5, 8, 3, 6)) + '</div></div>'),
  ('ألوّن من النقاط بقدر رقم الكوب', 'الرقم المكتوب يساوي عدد النقاط أمامه.', '<div class="cb">' + ''.join(f'<div>{cup(n)}{dots(10, CO[0], "", 10, True)}</div>' for n in (4, 9, 7)) + '</div>')])
