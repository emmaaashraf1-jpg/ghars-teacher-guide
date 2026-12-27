# -*- coding: utf-8 -*-
"""بطاقات وأوراق عمل «مهاراتي» الستّة في «أنا مؤمن»: python -X utf8 tools/lesson-v2/amn/maharati_cards.py
الأرقام ٥–١٠ ثمّ المجسّمات. الآيات والكلمات من اللقاءات نفسها (tools/lesson-v2/src/amn-maharati-lesson*.html). عدّلي هنا لا في الناتج."""
import sys
sys.path[:0] = ['tools/lesson-v2/am', 'tools/lesson-v2/amn']
import cardkit
from solids import *
subject('maharati', 'amn-maharati-lesson', 'مهاراتي'); NOW['unit'] = 'أنا مؤمن'
cardkit.CSS += (('print-mh', 'h1'), ('print-mq', 'q2')); cardkit.WSX = (('print-mh', 'h1'), ('print-mq', 'q2'))
PIC['قلم'] = r(39, 6, 22, 9, R, 3) + r(39, 15, 22, 6, '#C9D2D4') + r(39, 21, 22, 50, Y) + r(46, 21, 8, 50, '#F0CB6E') + p('M39 71H61L50 95Z', '#F0E3CF') + p('M46.300 87H53.700L50 95Z', K)
A5 = '١٢٣٤٥٦'

# ───── ١–٥ · الأرقام ٥ إلى ١٠
def hol(n):
    vb = '-60 -73 120 100' if n == 10 else '-42 -73 84 100'
    return f'<svg class="ho" viewBox="{vb}" role="img" aria-label="{num(n)} مفرّغًا"><text text-anchor="middle">{num(n)}</text></svg>'
ring = lambda n: f'<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="42" fill="#fff" stroke="{CO[1]}" stroke-width="7"/><text x="50" y="66" text-anchor="middle">{num(n)}</text></svg>'
rings = lambda n: sheet_('rg' + (' r3' if n > 6 else ''), ''.join(ring(i) for i in range(1, n+1)))
roll = lambda L_: sheet_('rl r5' if len(L_) == 5 else 'rl r2', ''.join(f'<div><b>{num(n)}</b>{dots(n, CO[1], "", 5, True)}</div>' for n in L_))
pegs = lambda N: sheet_('pg', '<div>' + ''.join(f'<article><b>{num(n)}</b><p>{"<i></i>"*n}</p></article>' for n in N) + '</div>')   # بطاقات «مشابك العدد»: دائرة عند الحافّة لكلّ مشبك
num7 = lambda n: f'<b>{num(n)}</b>'
tower = lambda: sheet_('tw', '<div>' + ''.join(f'<article>{num7(n)}<span>{"<i></i>"*n}</span><u></u></article>' for n in range(1, 8)) + '<article class="q"><h3>أيّهما أطول؟</h3></article></div>')   # «برج العدد»: مربّع القاعدة تُبنى فوقه المكعّبات
beads = lambda: sheet_('bdz', ''.join(f'<div>{num7(n)}<p>{"<i></i>"*n}</p></div>' for n in range(1, 9)))   # «خيط الخرز»
tenf = lambda: sheet_('tf', '<p>' + '<i></i>'*10 + '</p>') + sheet_('tn', '<div>' + ''.join(num7(n) for n in range(1, 11)) + '</div>')   # «كرتونة العشرة»: لوحة العشرة والأرقام
ROLN = {6: 'ثمّ بطاقات «مشابك العدد» من ١ إلى ٦', 7: 'ثمّ بطاقات «برج العدد» من ١ إلى ٧', 8: 'ثمّ بطاقات «خيط الخرز» من ١ إلى ٨'}
things = lambda P: grid(2, 'pw mh qc', [f'<article class="c">{many(x, n, {10: 5, 7: 4, 8: 4}.get(n, 3))}</article>' for x, n in P])
HANDXY = ((74, 17), (59, 8), (43, 8), (26, 18), (11, 43))   # أطراف الأصابع بالنسبة المئويّة من الصورة، من اليمين
hand = sheet_('hd5', '<div><img src="assets/lesson-v2/cards/yad.webp" alt="نموذج اليد">' + ''.join(f'<b style="left:{x}%;top:{y}%">{num(i+1)}</b>' for i, (x, y) in enumerate(HANDXY)) + '</div><h2>كم إصبعًا خلق الله في أيدينا؟</h2>')
num1 = lambda L_: sheet_(f'nm1 k{len(L_)}', ''.join(f'<div><b>{num(n)}</b>{dots(n)}</div>' for n in L_))
def ayat(L_): return sheet_('big1 ay1' + (' ay2' if len(L_) > 1 else ''), ''.join((f'<div><h2>﴿{a}﴾</h2><p class="ds">[{s}]</p></div>' if len(L_) > 1 else f'<h2>﴿{a}﴾</h2><p class="ds">[{s}]</p>') for a, s in L_))
FEW = '<a href="amn-maharati-lesson1-cards.html">بطاقات مهاراتي ١</a>'
AY = {5: ('وَيَقُولُونَ خَمْسَةٌ سَادِسُهُمْ كَلْبُهُمْ رَجْمًا بِالْغَيْبِ', 'الكهف: ٢٢'), 6: ('وَلَقَدْ خَلَقْنَا السَّمَاوَاتِ وَالْأَرْضَ وَمَا بَيْنَهُمَا فِي سِتَّةِ أَيَّامٍ', 'ق: ٣٨'),
      7: ('وَبَنَيْنَا فَوْقَكُمْ سَبْعًا شِدَادًا', 'النبأ: ١٢'), 8: ('وَيَحْمِلُ عَرْشَ رَبِّكَ فَوْقَهُمْ يَوْمَئِذٍ ثَمَانِيَةٌ', 'الحاقة: ١٧'),
      9: ('وَكَانَ فِي الْمَدِينَةِ تِسْعَةُ رَهْطٍ', 'النمل: ٤٨'), 10: ('تِلْكَ عَشَرَةٌ كَامِلَةٌ', 'البقرة: ١٩٦')}
MIX = (3, 8, 0, 6, 9, 2, 7, 5, 1, 4)   # ترتيب الأرقام المفرّغة في الورقة
learned = lambda k: '<div class="ld">' + ''.join(hol(i) for i in MIX) + '</div>'
for k, n in enumerate((5, 6, 7, 8), 1):
    w = num(n)
    cards(str(k), f'بطاقات الرقم {w}', [f'ورقة الآية، {"ثمّ نموذج اليد وعلى كلّ إصبعٍ رقمه، " if n == 5 else ""}ثمّ بطاقة الرقم {w} ونقطه، ثمّ ورقة الرمل: يُرسم الغراء داخل الرقم ويغطّيه الطفل بالرمل، ثمّ بطاقات المعدود، ثمّ حلقات السلسلة على السبورة من ١ إلى {w}، ' + (ROLN[n] + ' للنشاط المصاحب، ثمّ ورقة الكرات والملقاط لركن الإدراك.' if n > 5 else 'ثمّ ورقة الكرات والملقاط للنشاط المصاحب.') + ('' if n == 5 else f' أوراق الكرات من ١ إلى ٥ في {FEW}.'),
        'ورقة الرمل تُطبع على ورقٍ مقوّى ولا تُغلَّف ليثبت الغراء. ' + ('في بطاقات المشابك يُقصّ على الخطّ حتّى تصير الدوائر عند الحافّة. ' if n == 6 else '' if n > 6 else 'وللمجموعة تُلصق أوراق الكرات على الرول. ') + CUT + ' ' + UP],
      ayat([AY[n]]) + (hand if n == 5 else '') + num1((n,)) + sheet_('snd one', f'<div>{hol(n)}</div>') +
      things([('قلم', n), ('مكعّب', n), ('كرة', n), ('مفتاح', n)]) + rings(n) + {5: '', 6: pegs(range(1, 7)), 7: tower(), 8: beads()}[n] + roll({5: (1, 2, 3, 4, 5), 6: (6, 6), 7: (6, 7), 8: (7, 8)}[n]))
    G_ = {5: (4, 5, 3), 6: (6, 4, 5), 7: (5, 6, 7), 8: (7, 8, 6)}[n]
    ws(str(k), f'الرقم {w}', f'ورقة مهاراتي {A5[k-1]}: الرقم {w}. تُستعمل بعد اكتشاف الرقم بالرمل.', [
      (f'أتتبّع الرقم {w}', FING, '<div class="trace nt">' + trd(n, 26)*4 + '</div>'),
      (f'ألوّن دائرة ما عدده {w}', 'أعدّ أوّلًا، ثمّ ألوّن.', f'<div class="pcs" style="--n:3">' + ''.join(f'<span>{many("مكعّب", x, 4 if n > 6 else 3)}<i></i></span>' for x in G_) + '</div>'),
      ('ألوّن من الدوائر بقدر الرقم', 'لا أزيد ولا أنقص.', f'<div class="cb"><div><b>{w}</b>{dots(10, CO[0], "", 10, True)}</div></div>'),
      (f'ألوّن الأرقام التي تعلّمناها من ٠ حتى {w}', 'أترك ما لم نتعلّمه بعد.', learned(n))])

w = 'الرقمين ٩ و١٠'
cards('5', f'بطاقات {w}', [f'ورقة الآيتين، ثمّ بطاقتا الرقمين ونقطهما، ثمّ ورقتا الرمل: يُرسم الغراء داخل الرقم ويغطّيه الطفل بالرمل، ثمّ بطاقات المعدود، ثمّ حلقات السلسلة على السبورة من ١ إلى ١٠، ثمّ لوحة العشرة وبطاقات الأرقام للنشاط المصاحب «كرتونة العشرة»، ثمّ ورقة الكرات والملقاط لركن الإدراك. أوراق الكرات من ١ إلى ٥ في {FEW}.', 'ورقتا الرمل تُطبعان على ورقٍ مقوّى ولا تُغلَّفان ليثبت الغراء. ' + CUT + ' ' + UP],
  ayat([AY[9], AY[10]]) + num1((9, 10)) + sheet_('snd', ''.join(f'<div>{hol(n)}</div>' for n in (9, 10))) +
  things([('قلم', 9), ('مكعّب', 10), ('كرة', 10), ('مفتاح', 9)]) + rings(10) + tenf() + roll((9, 10)))
ws('5', 'الرقمان ٩ و١٠', 'ورقة مهاراتي ٥: الرقمان ٩ و١٠. تُستعمل بعد اكتشاف الرقمين بالرمل.', [
  ('أتتبّع الرقمين', FING, '<div class="trace nt">' + ''.join(trd(n, 36 if n == 10 else 23) for n in (9, 9, 10, 10)) + '</div>'),
  ('أصل الرقم بمعدوده', 'أعدّ أوّلًا، ثمّ أصل.', link((8, 9, 10), (10, 8, 9), lambda n: dots(n, CO[0]))),
  ('ألوّن من الدوائر بقدر الرقم', 'لا أزيد ولا أنقص.', '<div class="cb">' + ''.join(f'<div><b>{num(n)}</b>{dots(10, CO[0], "", 10, True)}</div>' for n in (9, 10)) + '</div>'),
  ('ما الرقم الناقص؟', 'أعدّ مع المعلمة، ثمّ ألوّن الدائرة بجانب الرقم الناقص.', '<div class="nms"><div>' + ''.join('<b class="q">؟</b>' if x == '؟' else f'<b>{x}</b>' for x in ('٦', '٧', '٨', '؟', '١٠')) + '</div><div class="op">' + ''.join(f'<span><b>{x}</b><i></i></span>' for x in '٥٩') + '</div></div>')])

# ───── ٦ · المجسّمات: كرة ومكعّب ومخروط وهرم
G3 = tuple(SOL)
SUB3 = {'كرة': 'مستديرةٌ لا زوايا لها', 'مكعّب': 'له ستّةُ أوجهٍ مستوية', 'مخروط': 'له قاعدةٌ مستديرةٌ ورأسٌ مدبّب', 'هرم': 'له قاعدةٌ ورأسٌ مدبّب'}
THG = (('كرة', 'كرة لعب', 'كرة'), ('كرة', 'برتقالة', 'برتقالة'), ('مكعّب', 'صندوق', 'صندوق'), ('مكعّب', 'هديّة', 'علبة هديّة'), ('مخروط', 'قمع البوظة', 'قمع البوظة'), ('مخروط', 'قمع المرور', 'قمع المرور'), ('هرم', 'خيمة', 'خيمة'), ('هرم', 'سقف هرميّ', 'سقفٌ هرميّ'))
al = lambda n: 'ال' + n
lens = lambda n: f'<svg viewBox="0 0 100 140"><path d="M50 92V134" stroke="{D}" stroke-width="10" stroke-linecap="round"/><circle cx="50" cy="48" r="43" fill="#fff" stroke="{D}" stroke-width="6"/><g transform="translate(23 21) scale(.54)">{sol(n)}</g></svg>'
def castle(col):   # المخاريط للأبراج، والأهرام للأسقف، والمكعّبات للنوافذ، والكرات للزينة
    g = lambda n, x, y, sx, sy=None: f'<g transform="translate({x} {y}) scale({sx} {sy or sx})">{sol(n, col)}</g>'
    wall = 'fill="#F0E3CF" stroke="#D8C3A0" stroke-width=".8"' if col else f'fill="#fff" stroke="{K}" stroke-width=".9"'
    return f'<svg class="cs" viewBox="0 0 200 172" role="img" aria-label="قلعة الأشكال"><path d="M14 74H50V104H76V78H124V104H150V74H186V164H14Z" {wall}/><path d="M86 164V142A14 14 0 0 1 114 142V164Z" {"fill=" + chr(34) + D + chr(34) if col else wall}/>' + g('مخروط', 4, 4, .56, .82) + g('مخروط', 140, 4, .56, .82) + g('هرم', 68, 31, .64) + g('هرم', 48, 83, .3) + g('هرم', 122, 83, .3) + ''.join(g('مكعّب', x, y, .2) for x, y in ((22, 88), (158, 88), (22, 118), (158, 118), (90, 99), (56, 124), (124, 124))) + ''.join(g('كرة', x, 150, .13) for x in (18, 34, 50, 66, 121, 137, 153, 169)) + '</svg>'
def pieces():
    a = f'fill="none" stroke="{K}" stroke-width=".4" stroke-dasharray="2 1.4"'
    cell = lambda n, x, y, w, h: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" {a}/><g transform="translate({x+2} {y+2}) scale({(w-4)/100} {(h-4)/100})">{sol(n)}</g>'
    return '<svg viewBox="0 0 210 297">' + ''.join(cell('مخروط', x, 10, 58, 84) for x in (12, 76, 140)) + ''.join(cell('هرم', 12+48*i, 100, 42, 42) for i in range(4)) + ''.join(cell('مكعّب', 12+32*(i % 6), 148+32*(i//6), 27, 27) for i in range(12)) + ''.join(cell('كرة', 12+24*(i % 8), 214+24*(i//8), 20, 20) for i in range(16)) + '</svg><p>أختار الأشكال التي أحتاجها، وألصقها على الورق المقوّى، فأبني قلعتي</p>'
cards('6', 'بطاقات المجسّمات و«قلعة الأشكال»', ['بطاقات الأشكال الأربعة وأوصافها، ثمّ مكبّر الأشكال للعبة التحرّي، لكلّ مجموعةٍ مكبّرها، ثمّ أشياء من حولنا تُطابَق بأشكالها، ثمّ لوحة الفرز الرباعيّة، ثمّ نموذج القلعة وقصاصاتها للنشاط المصاحب.', 'تُعرض البطاقات مع المجسّمات نفسها: يلمس الطفل المجسّم أوّلًا، ثمّ يرى صورته. ' + CUT],
  grid(2, 'pw mh sc', [f'<article class="c">{S3(n)}<h2>{n}<small>{SUB3[n]}</small></h2></article>' for n in G3]) + sheet_('ln4', ''.join(f'<div>{lens(n)}<b>مجموعة {al(n)}</b></div>' for n in G3)) +
  grid(4, 'pw mh ob o4', [f'<article class="c">{pic(x)}<h2>{a}</h2></article>' for _, x, a in THG]) + sheet_('bd4', ''.join(f'<div>{S3(n, 0)}<b>{al(n)}</b></div>' for n in G3)) +
  sheet_('cst', castle(1) + '<p>المخاريط للأبراج، والأهرام للأسقف، والمكعّبات للنوافذ، والكرات للزينة</p>') + sheet_('fp', pieces()))
ws('6', 'الأشكال ثلاثية الأبعاد', 'ورقة مهاراتي ٦: الكرة والمكعّب والمخروط والهرم. تُستعمل بعد جولة البحث والتحرّي.', [
  ('ألوّن كلّ شكلٍ بلونه', '', '<div class="k6"><div class="ky6">' + ''.join(f'<span>{S3(n)}{n}</span>' for n in G3) + f'</div>{castle(0)}</div>'),
  ('أصل كلّ شيءٍ بشكله', '', '<div class="zz"><div>' + ''.join(f'<span>{pic(x)}<i></i></span>' for x in ('صندوق', 'خيمة', 'برتقالة', 'قمع البوظة')) + '</div><div>' + ''.join(f'<span><i></i>{S3(n)}</span>' for n in ('كرة', 'مخروط', 'مكعّب', 'هرم')) + '</div></div>'),
  ('ألوّن دائرة ما يشبه المخروط', '', opts(['كرة لعب', 'قمع المرور', 'هديّة', 'قمع البوظة']))])
