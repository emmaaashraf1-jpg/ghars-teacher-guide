# -*- coding: utf-8 -*-
"""بطاقات وأوراق عمل «مهاراتي» الستّة في «أنا مخلوق»: python -X utf8 tools/lesson-v2/am/maharati_cards.py
الكلمات والجمل من اللقاءات نفسها (tools/lesson-v2/src/am-maharati-lesson*.html). عدّلي هنا لا في الناتج."""
import sys
sys.path.insert(0, 'tools/lesson-v2/am')
import cardkit
from cardkit import *
subject('maharati', 'am-maharati-lesson', 'مهاراتي')
cardkit.CSS += (('print-mh', 'h1'),); cardkit.WSX = (('print-mh', 'h1'),)
N = '٠١٢٣٤٥٦٧٨٩'; num = lambda n: '١٠' if n == 10 else N[n]
CH = {'دائرة': Y, 'مربّع': G, 'مثلّث': R, 'مستطيل': U}   # لون كلّ شكل، ثابتٌ في اللقاءين ٤ و٦
def shp(n, f=None, s='none', w=0, x=''):
    a = f'fill="{f or CH[n]}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round"{x}'
    return {'دائرة': f'<circle cx="50" cy="50" r="40" {a}/>', 'مربّع': f'<rect x="12" y="12" width="76" height="76" {a}/>',
            'مثلّث': f'<path d="M50 10 94 86H6Z" {a}/>', 'مستطيل': f'<rect x="4" y="24" width="92" height="52" {a}/>'}[n]
G4 = tuple(CH)
PIC.update({
 'ساعة دائرة': c(50, 50, 42, B) + c(50, 50, 35, '#fff') + ''.join(f'<path d="M50 19V24" stroke="{K}" stroke-width="2.4" transform="rotate({i*30} 50 50)"/>' for i in range(12)) + ln('M50 50V29M50 50H65', K, 3.4) + c(50, 50, 3, K),
 'صحن': c(50, 50, 42, '#E4E9EA') + c(50, 50, 40, '#F4F7F7') + c(50, 50, 27, '#fff', ' stroke="#CBD5D7" stroke-width="1.6"'),
 'نافذة': r(10, 10, 80, 80, B, 2) + r(17, 17, 66, 66, '#BFDDE6') + r(47, 17, 6, 66, B) + r(17, 47, 66, 6, B),
 'وسادة': r(12, 12, 76, 76, U, 9) + r(20, 20, 60, 60, '#79AABD', 5),
 'شمّاعة': ln('M50 34V28Q58 26 58 19 57 11 49 11 43 12 42 18', '#7F979F', 3.6) + ln('M50 34 92 76H8Z', B, 6),
 'قطعة بيتزا': p('M8 24Q50 6 92 24L88 34Q50 17 12 34Z', D) + p('M13 35Q50 19 87 35L50 94Z', Y) + c(38, 41, 7, R) + c(62, 42, 7, R) + c(50, 62, 7, R),
 'سقف': r(20, 54, 60, 38, '#F0E3CF') + r(43, 68, 14, 24, D) + p('M50 10 94 55H6Z', R),
 'طاولة': r(4, 26, 92, 34, B, 2) + r(4, 26, 92, 8, A, 2) + r(9, 60, 8, 32, D) + r(83, 60, 8, 32, D),
 'شاشة': r(4, 18, 92, 56, K, 3) + r(9, 23, 82, 46, '#8DBBCB') + r(44, 74, 12, 9, '#7F979F') + r(30, 83, 40, 5, '#7F979F', 2),
 'حوض': r(3, 22, 94, 56, '#DDE4E5', 5) + r(10, 29, 80, 42, '#8DBBCB', 3) + ln('M20 44Q27 38 34 44T48 44M52 57Q59 51 66 57T80 57', '#fff', 2.4),
 'إشارة سلامة': p('M27 10H73L96 50 73 90H27L4 50Z', R) + p('M29.5 15H70.5L90.5 50 70.5 85H29.5L9.5 50Z', '#fff') + p('M32 19H68L86 50 68 81H32L14 50Z', R) + r(28, 45, 44, 10, '#fff', 1),
 'بيضة': p('M50 8C70 8 84 42 84 60A34 32 0 0 1 16 60C16 42 30 8 50 8Z', '#F3E6D0') + p('M34 30Q26 42 26 54 34 38 42 24Z', '#FBF5E9'),
 'لوحة': r(4, 18, 92, 64, D, 2) + r(11, 25, 78, 50, '#CFE3E8') + p('M11 75V60L34 44 54 62 68 50 89 66V75Z', G) + c(72, 37, 6, Y),
 'باب مستطيل': r(24, 4, 52, 92, D, 2) + r(29, 9, 42, 87, B) + r(35, 16, 30, 28, A, 1) + r(35, 52, 30, 34, A, 1) + c(66, 49, 3, K)})
W1 = lambda n: p('M50 6C62 6 71 27 71 38A21 20 0 0 1 29 38C29 27 38 6 50 6Z', '#F3E6D0') + p('M41 18Q36 26 36 34 41 24 46 14Z', '#FBF5E9')
def nest(n):   # عشّ من قشّ، فيه n بيضات
    back = '<ellipse cx="80" cy="66" rx="66" ry="24" fill="#8A6238"/><ellipse cx="80" cy="64" rx="52" ry="16" fill="#5E4022"/>'
    e = ''.join(f'<g transform="translate({x} 12) scale(.95)">{W1(0)}</g>' for x in ({0: (), 1: (32,), 2: (9, 55)}[n]))
    front = p('M14 66Q20 108 80 110 140 108 146 66 120 84 80 84 40 84 14 66Z', D) + ''.join(ln(d, s, 2.6) for d, s in (
      ('M18 74Q60 100 142 72', A), ('M22 84Q80 108 138 82', '#8A6238'), ('M30 94Q84 100 134 78', A), ('M40 101Q86 108 124 94', B), ('M12 68 4 60M146 70 155 62M26 92 16 98M134 92 145 97', B), ('M34 80 60 98M70 88 98 104M104 86 128 96', '#8A6238')))
    return f'<svg class="nest" viewBox="0 0 160 116" role="img" aria-label="عشّ فيه {num(n)}">{back}{e}{front}</svg>'
def dots(n, f=None, k='', per=5, o=False):   # صفوف خمسة تبدأ من اليمين؛ o: دوائر فارغة
    f = f or CO[0]; rw = -(-n//per)
    if not n: return ''
    w = 24*min(n, per); a = f'fill="#fff" stroke="{f}" stroke-width="1.8"' if o else f'fill="{f}"'
    return f'<svg class="dt {k}" style="--c:{min(n, per)};--l:{rw}" viewBox="0 0 {w} {24*rw}" role="img" aria-label="{num(n)}">' + ''.join(f'<circle cx="{w-12-24*(i%per)}" cy="{12+24*(i//per)}" r="9" {a}/>' for i in range(n)) + '</svg>'
def many(x, n, per=3):   # n نسخ من رسمٍ واحد
    per = min(n, per); rw = -(-n//per); return f'<svg class="mn" viewBox="0 0 {100*per} {100*rw}" role="img" aria-label="{num(n)}">' + ''.join(f'<g transform="translate({100*(per-1-i%per)+8} {100*(i//per)+8}) scale(.84)">{PIC[x]}</g>' for i in range(n)) + '</svg>'
D1 = lambda n: f'<h2 class="dg">{num(n)}</h2>'
numcards = lambda L_, rows: grid(rows, 'pw mh nc', [f'<article class="c">{D1(n)}{dots(n)}</article>' for n in L_])
def trd(n, w=30):
    q = {4: (-34, -72, 68, 84), 10: (-52, -78, 104, 92)}.get(n, (-32, -78, 64, 92)); return tr(num(n), q, w)
hollow = lambda n: f'<svg class="ho" viewBox="{"-26 -52 52 62" if n == 0 else "-42 -84 84 100"}" role="img" aria-label="{num(n)} مفرّغًا"><text text-anchor="middle">{num(n)}</text></svg>'
LS4 = '<a href="am-maharati-lesson4-cards.html">بطاقات مهاراتي ٤</a>'

# ───── ١ · الأرقام ١–٦
cone = p('M22 46H78L50 96Z', B) + ln('M31 47 58 82M45 47 65 69M59 47 72 56M69 47 42 82M55 47 35 69M41 47 28 56', D, 1.8) + r(19, 40, 62, 8, D, 3)
def strips(f, a): return f'<figure class="st6"><img src="{W}{f}.jpg" alt="{a}">' + ''.join(f'<b>{num(i)}</b>' for i in range(1, 7)) + '</figure>'
cards('1', 'بطاقات الأرقام من ١ إلى ٦', ['بطاقات الأرقام وتحت كلّ رقمٍ نقطه للعدّ باللمس، ثمّ بطاقات المعدود للمطابقة، ثمّ المثلجات: يضع الطفل على البسكويت من الكرات العدد المطلوب، ثمّ ثلاث صورٍ لكلٍّ منها ستّ قطعٍ مرقّمة تُرتَّب بالتسلسل.', 'صور الترتيب تُقصّ على الخطوط البيضاء. ' + CUT],
  numcards(range(1, 7), 3) + grid(3, 'pw mh qc', [f'<article class="c">{many("مكعّب", n)}</article>' for n in range(1, 7)]) +
  sheet_('ice', f'{svg(cone, "", "بسكويت المثلجات")}<div class="tag"></div><p>تكتب المعلمة الرقم في المربّع، وأضع على البسكويت كراتٍ بقدره</p>') +
  sheet_('scp', ''.join(f'<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="46" fill="{f}"/><path d="M22 38Q32 18 54 16 36 26 30 44Z" fill="#fff" opacity=".45"/></svg>' for f in ('#E9A9A0', '#F0DCA3', '#A9C79B')*4)) +
  sheet_('s2', strips('bayt', 'بيت') + strips('safina', 'سفينة')) + sheet_('s2', strips('shajara', 'شجرة')))
def seqn(S_, O): return '<div class="nms"><div>' + ''.join('<b class="q">؟</b>' if x == '؟' else f'<b>{x}</b>' for x in S_) + '</div><div class="op">' + ''.join(f'<span><b>{x}</b><i></i></span>' for x in O) + '</div></div>'
link = lambda L_, M_, pc: '<div class="zz nz" style="--n:%d"><div>' % len(L_) + ''.join(f'<span><b>{num(n)}</b><i></i></span>' for n in L_) + '</div><div>' + ''.join(f'<span><i></i>{pc(n)}</span>' for n in M_) + '</div></div>'
ws('1', 'الأرقام من ١ إلى ٦', 'ورقة مهاراتي ١: أنشطة استعداد، الأرقام والمعدودات من ١ إلى ٦. تُستعمل بعد العدّ بالمحسوس.', [
  ('أتتبّع الأرقام', FING, '<div class="trace nt">' + ''.join(trd(n, 22) for n in range(1, 7)) + '</div>'),
  ('أصل الرقم بمعدوده', 'أعدّ أوّلًا، ثمّ أصل.', link((1, 2, 3), (3, 1, 2), lambda n: many('كرة', n)) + link((4, 5, 6), (5, 6, 4), lambda n: many('مكعّب', n))),
  ('ما الرقم الناقص؟', 'أعدّ مع المعلمة، ثمّ ألوّن الدائرة بجانب الرقم الناقص.', seqn('١٢؟٤٥٦', '٦٣'))])

# ───── ٢ · الأرقام ٧–١٠
puz = lambda n: f'<svg class="pz" viewBox="0 0 190 64"><rect x="1" y="1" width="188" height="62" rx="6" fill="#fff" stroke="{CO[0]}" stroke-width="1"/><path d="M112 1V22a10 10 0 1 0 0 20V63" fill="none" stroke="{CO[0]}" stroke-width="1" stroke-dasharray="3 2"/><text x="152" y="49" text-anchor="middle">{num(n)}</text>' + ''.join(f'<circle cx="{88-17*(i%5)}" cy="{23+18*(i//5)}" r="6.6" fill="{CO[0]}"/>' for i in range(n)) + '</svg>'
KEYS = ''.join(f'<g transform="translate({28+i%3*52} {82+i//3*46})"><circle cx="25" cy="20" r="19.5" fill="#fff" stroke="#B9AEA1" stroke-width="1"/><text x="25" y="30" text-anchor="middle">{x}</text></g>' if x != ' ' else '' for i, x in enumerate('١٢٣٤٥٦٧٨٩ ٠'))
cards('2', 'بطاقات الأرقام من ٧ إلى ١٠', ['بطاقات الأرقام ونقطها، ثمّ بازل الرقم والمعدود للنشاط المصاحب، ثمّ لوحة الهاتف يضغط الطفل عليها الرقم ويقرؤه، ثمّ أرقام الكراسي.', 'لعبة الكراسي بلا تنافس: تُطبع أرقام الكراسي بما يكفي ليكون لكلّ طفلٍ كرسيّ. ' + CUT],
  numcards(range(7, 11), 2) + sheet_('pzs', ''.join(puz(n) for n in range(7, 11))) +
  sheet_('ph', f'<svg viewBox="0 0 210 297"><rect x="12" y="12" width="186" height="273" rx="22" fill="#F1ECE6" stroke="{K}" stroke-width="3"/><rect x="28" y="30" width="154" height="38" rx="7" fill="#fff" stroke="#B9AEA1"/><g>{KEYS}</g></svg>') +
  grid(2, 'pw mh nx', [f'<article class="c">{D1(n)}</article>' for n in range(7, 11)]))
ws('2', 'الأرقام من ٧ إلى ١٠', 'ورقة مهاراتي ٢: أنشطة استعداد، الأرقام والمعدودات من ٧ إلى ١٠. تُستعمل بعد جمع الكرات في السلّة.', [
  ('أتتبّع الأرقام', FING, '<div class="trace nt">' + ''.join(trd(n, 36 if n == 10 else 26) for n in range(7, 11)) + '</div>'),
  ('أصل الرقم بمعدوده', 'أعدّ أوّلًا، ثمّ أصل.', link((7, 8, 9, 10), (9, 7, 10, 8), lambda n: dots(n, G))),
  ('ألوّن من الكرات بقدر الرقم', 'لا أزيد ولا أنقص.', '<div class="cb">' + ''.join(f'<div><b>{num(n)}</b>{dots(10, G, "", 10, True)}</div>' for n in (8, 9, 7)) + '</div>')])

# ───── ٣ · الأرقام ٠ و١ و٢: لولوة والبيض
ST = (('العشّ الأول', 'عددُ البيضات صفر، لا شيء'), ('العشّ الثاني', 'وجدتُ بيضةً واحدة'), ('العشّ الثالث', 'وجدتُ بيضتين اثنتين، الحمد لله'))
cards('3', 'بطاقات قصّة «لولوة والبيض» والأرقام ٠ و١ و٢', ['مشاهد القصّة الثلاثة تُعرض أثناء السرد، ثمّ بطاقات الأرقام تُعرض مع كلّ سؤال، ثمّ بطاقات الأعشاش للمطابقة.', 'بطاقات الأرقام نفسها توضع أمام السلال الثلاث في لعبة السلال. ' + CUT],
  sheet_('nst', ''.join(f'<div>{nest(i)}<span><small>{a}</small><h2>{b}</h2></span></div>' for i, (a, b) in enumerate(ST))) +
  grid(3, 'pw mh nx n3', [f'<article class="c">{D1(n)}</article><article class="c">{nest(n)}</article>' for n in range(3)]))
KEY3 = ((0, 'أصفر', '#F2C230'), (1, 'أحمر', '#CF3B2B'), (2, 'أزرق', '#2F6FB5'))
ws('3', 'الأرقام ٠ و١ و٢', 'ورقة مهاراتي ٣: قصّة لولوة والبيض. وهي ورقة الأرقام للنشاط المصاحب.', [
  ('ألوّن كلّ رقمٍ بلونه', '', '<div class="k3">' + ''.join(f'<div>{hollow(n)}<span><i style="background:{f}"></i>{a}</span></div>' for n, a, f in KEY3) + '</div>'),
  ('كم بيضةً في العشّ؟', 'ألوّن الدائرة تحت الرقم المناسب.', '<div class="k3 ns3">' + ''.join(f'<div>{nest(n)}<span class="op3">' + ''.join(f'<u><b>{num(x)}</b><i></i></u>' for x in range(3)) + '</span></div>' for n in (2, 0, 1)) + '</div>'),
  ('أضع في السلّة بقدر الرقم', 'ملصقاتٌ دائريّة أو بصمة إصبع.', '<div class="k3">' + ''.join('<div><svg class="bk" viewBox="0 0 120 84">' + ln('M22 34Q60-26 98 34', D, 4) + p('M8 34H112L100 80H20Z', '#fff') + ln('M8 34H112L100 80H20Z', D, 3) + ln('M12 48H108M16 64H104', '#E3D3BD', 2) + f'</svg><b class="bn">{num(n)}</b></div>' for n in (1, 0, 2)) + '</div>')])

# ───── ٤ · مفهوم الأشكال
def shcards(L_, k='', sub=None): return grid(2, 'pw mh sc ' + k, [f'<article class="c">{svg(shp(n), "", n)}<h2>{n}{f"<small>{sub[n]}</small>" if sub else ""}</h2></article>' for n in L_])
objs = lambda L_: grid(3, 'pw mh ob', [f'<article class="c">{pic(a)}<h2>{w}</h2></article>' for a, w in L_])
board = lambda k: sheet_('bd4', ''.join(f'<div>{svg(shp(n, "#fff", CH[n], 2.4), "", n)}<b>{n}</b></div>' for n in G4))
cards('4', 'بطاقات الأشكال وما يشبهها من حولنا', ['بطاقات الأشكال الأربعة، ثمّ صور المجموعتين الأولى والثانية من حولنا، ثمّ لوحة الفرز يضع الطفل عليها كلّ صورةٍ عند شكلها.', 'إشارة السلامة سداسيّة والبيضة بيضاويّة: تُعرضان للملاحظة، ولا موضع لهما في لوحة الفرز. ' + CUT],
  shcards(G4) + objs((('ساعة دائرة', 'ساعة'), ('طاولة', 'طاولة'), ('نافذة', 'نافذة'), ('شمّاعة', 'شمّاعة'), ('صحن', 'صحن'), ('قطعة بيتزا', 'قطعة بيتزا'))) + objs((('سقف', 'سقف'), ('شاشة', 'شاشة'), ('حوض', 'حوض'), ('وسادة', 'وسادة'), ('إشارة سلامة', 'إشارة سلامة'), ('بيضة', 'بيضة'))) + board(4))
BEG = {'دائرة': (50, 10), 'مربّع': (88, 12), 'مثلّث': (50, 10), 'مستطيل': (96, 24)}
ws('4', 'أتتبّع الأشكال', 'ورقة مهاراتي ٤: مفهوم الأشكال الهندسية. وهي ورقة تتبّع الأشكال للنشاط المصاحب.', [
  ('أتتبّع الشكل', 'أبدأ من النقطة، ولا أخرج عن الخطّ، ثمّ أسمّي الشكل.', '<div class="k4">' + ''.join(svg(shp(n, 'none', K, 1.6, ' stroke-dasharray="4 3.4" stroke-linecap="round"') + c(*BEG[n], 3.6, CO[0]), '', n) for n in G4) + '</div>'),
  ('أصل كلّ شيءٍ بشكله', '', '<div class="zz"><div>' + ''.join(f'<span>{pic(x)}<i></i></span>' for x in ('نافذة', 'سقف', 'صحن', 'شاشة')) + '</div><div>' + ''.join(f'<span><i></i>{svg(shp(n), "", n)}</span>' for n in ('دائرة', 'مستطيل', 'مربّع', 'مثلّث')) + '</div></div>')])

# ───── ٥ · الرقمان ٣ و٤
ring = lambda n: f'<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="42" fill="#fff" stroke="{CO[1]}" stroke-width="7"/><text x="50" y="66" text-anchor="middle">{num(n)}</text></svg>'
cards('5', 'بطاقات الرقمين ٣ و٤', ['بطاقتا الرقمين ونقطهما، ثمّ ورقتا الرمل: يُرسم الغراء داخل الرقم ويغطّيه الطفل بالرمل، ثمّ بطاقات المعدود، ثمّ حلقات السلسلة على السبورة، ثمّ ورقة الكرات والملقاط.', 'ورقتا الرمل تُطبعان على ورقٍ مقوّى ولا تُغلَّفان ليثبت الغراء. وورقة الكرات تصلح لطفلٍ أو طفلين، وللمجموعة تُكبَّر على الرول. ' + CUT],
  grid(1, 'pw mh nc', [f'<article class="c">{D1(n)}{dots(n)}</article>' for n in (3, 4)]) + sheet_('snd', ''.join(f'<div>{hollow(n)}</div>' for n in (3, 4))) +
  grid(2, 'pw mh qc', [f'<article class="c">{many(x, n, 2)}</article>' for x, n in (('مكعّب', 3), ('كرة', 4), ('ليمون', 4), ('مفتاح', 3))]) +
  sheet_('rg', ''.join(ring(n) for n in range(5)) + '<img src="brand/logo-ghars.webp" alt="">') + sheet_('rl', ''.join(f'<div><b>{num(n)}</b>{dots(n, CO[1], "", 5, True)}</div>' for n in range(1, 5))))
ws('5', 'الرقمان ٣ و٤', 'ورقة مهاراتي ٥: الرقمان ٣ و٤. تُستعمل بعد اكتشاف الرقمين بالرمل.', [
  ('أتتبّع الرقمين', FING, '<div class="trace nt">' + ''.join(trd(n, 26) for n in (3, 3, 4, 4)) + '</div>'),
  ('ألوّن دائرة ما عدده ٣', '', '<div class="pcs" style="--n:3">' + ''.join(f'<span>{many("ليمون", n, 2)}<i></i></span>' for n in (2, 3, 4)) + '</div>'),
  ('ألوّن دائرة ما عدده ٤', '', '<div class="pcs" style="--n:3">' + ''.join(f'<span>{many("كرة", n, 2)}<i></i></span>' for n in (4, 2, 3)) + '</div>'),
  ('ألوّن من الدوائر بقدر الرقم', '', '<div class="cb c5">' + ''.join(f'<div><b>{num(n)}</b>{dots(5, CO[0], "", 5, True)}</div>' for n in (4, 3)) + '</div>')])

# ───── ٦ · الأشكال الأربعة
SUBT = {'دائرة': 'مستديرة لا زوايا لها', 'مربّع': 'أربعة أضلاعٍ متساوية', 'مستطيل': 'طولان وعرضان', 'مثلّث': 'ثلاثة أضلاعٍ وثلاث زوايا'}
lens = lambda n: f'<svg viewBox="0 0 100 140"><path d="M50 92V134" stroke="{D}" stroke-width="10" stroke-linecap="round"/><circle cx="50" cy="48" r="43" fill="#fff" stroke="{D}" stroke-width="6"/><g transform="translate(26 24) scale(.48)">{shp(n)}</g></svg>'
def castle(col):   # أبراجٌ مستطيلة، وأسقفٌ مثلّثة، ونوافذ مربّعة، وزينةٌ دائريّة
    f = (lambda n: CH[n]) if col else (lambda n: '#fff'); s = '#fff' if col else K
    q = lambda n, d: d.replace('/>', f' fill="{f(n)}" stroke="{s}" stroke-width="1" stroke-linejoin="round"/>')
    b = lambda x, y, w, h: f'<rect x="{x}" y="{y}" width="{w}" height="{h}"/>'
    return '<svg class="cs" viewBox="0 0 180 150">' + ''.join(q('مستطيل', b(*z)) for z in ((14, 56, 34, 84), (132, 56, 34, 84), (48, 84, 84, 56), (72, 48, 36, 36), (78, 106, 24, 34), (6, 140, 168, 8))) + ''.join(q('مثلّث', f'<path d="M{x} {y} {x+w} {y+h}H{x-w}Z"/>') for x, y, w, h in ((31, 22, 23, 34), (149, 22, 23, 34), (90, 8, 25, 40))) + ''.join(q('مربّع', b(x, y, 12, 12)) for x, y in ((25, 68), (143, 68), (84, 60), (25, 100), (143, 100))) + ''.join(q('دائرة', f'<circle cx="{x}" cy="95" r="6"/>') for x in (60, 75, 90, 105, 120)) + '</svg>'
def pieces():
    a = f'stroke="{K}" stroke-width=".4" stroke-dasharray="2 1.4"'
    R1 = ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{U}" {a}/>' for x, y, w, h in ((12, 12, 38, 96), (56, 12, 38, 96), (100, 12, 98, 64), (100, 84, 46, 44), (154, 84, 44, 24)))
    T = ''.join(f'<path d="M{x} 138 {x+27} 180H{x-27}Z" fill="{R}" {a}/>' for x in (40, 103, 166))
    S4 = ''.join(f'<rect x="{12+27*i}" y="192" width="20" height="20" fill="{G}" {a}/>' for i in range(7))
    C4 = ''.join(f'<circle cx="{22+27.6*(i%7)}" cy="{230+26*(i//7)}" r="10" fill="{Y}" {a}/>' for i in range(14))
    return f'<svg viewBox="0 0 210 297">{R1}{T}{S4}{C4}</svg><p>أقصّ الأشكال وألصقها على الورق المقوّى، فأبني قلعتي</p>'
cards('6', 'بطاقات الأشكال الأربعة و«قلعة الأشكال»', ['بطاقات الأشكال وأوصافها، ثمّ مكبّر الأشكال للعبة التحرّي، لكلّ مجموعةٍ مكبّرها، ثمّ ما تجده المجموعات من حولها، ثمّ نموذج القلعة وقصاصاتها للنشاط المصاحب.', f'لوحة الفرز الرباعيّة ومزيدٌ من صور الأشياء في {LS4}. ' + CUT],
  shcards(G4, '', SUBT) + sheet_('ln4', ''.join(f'<div>{lens(n)}<b>مجموعة {"ال" + n}</b></div>' for n in G4)) + grid(2, 'pw mh ob o2', [f'<article class="c">{pic(a)}<h2>{w}</h2></article>' for a, w in (('باب مستطيل', 'باب'), ('نافذة', 'نافذة'), ('ساعة دائرة', 'ساعة'), ('لوحة', 'لوحة'))]) +
  sheet_('cst', castle(1) + '<p>المستطيلات للأبراج، والمثلّثات للأسقف، والمربّعات للنوافذ، والدوائر للزينة</p>') + sheet_('fp', pieces()))
ws('6', 'قلعة الأشكال', 'ورقة مهاراتي ٦: الأشكال الهندسية الأربعة الأساسية. تُستعمل بعد جولة البحث والتحرّي.', [
  ('ألوّن كلّ شكلٍ بلونه', '', '<div class="k6"><div class="ky6">' + ''.join(f'<span>{svg(shp(n), "", n)}{n}</span>' for n in G4) + f'</div>{castle(0)}</div>'),
  ('ألوّن دائرة ما يشبه المثلّث', '', opts(['نافذة', 'قطعة بيتزا', 'ساعة دائرة', 'شمّاعة'])),
  ('ألوّن دائرة ما يشبه المستطيل', '', opts(['باب مستطيل', 'صحن', 'لوحة', 'سقف']))])
