# -*- coding: utf-8 -*-
"""بطاقات لقاءات «لساني عربي» في «الليل والنهار»: python -X utf8 tools/lesson-v2/ln/lisani_cards.py
الأدوات من «قائمة تجهيز اللقاء» و«النشاط المصاحب» في صفحة اللقاء، ويُكتب الرابط في الصفحة ومصدرها معًا بلا تكرار. عدّلي هنا لا في الناتج.
ما كان له ملفّ قائم (ورقة العمل ln-lugha-harakat-worksheet، وبطاقات الأركان ln-print-l*) لا يُكرَّر هنا."""
import sys, re
sys.path[:0] = ['tools/lesson-v2/am']
import cardkit
from markazkit import *
from cards_links import m as LINK, A as BEFORE, put
NOW['unit'] = 'الليل والنهار'
cardkit.CSS += (('print-mm', 'q1'), ('print-lm', 'l1'), ('print-mf', 'f1'), ('print-li', 'i1'))
subject('lisani', 'ln-lisani-lesson', 'لساني عربي')
CUT = 'والباقي يُقصّ على الخطّ المتقطّع ويُغلَّف.'

# ───── ١ · الحركات الثلاث: بيت الحركات وصنفرة الحركات
FAT, DAM = 'M-16 7 16-7', 'M11-9C2-8-4-12-4-19-4-26 2-30 8-29 16-28 18-21 16-13 13-3 3 3-10 4'   # الفتحة والكسرة شكلٌ واحد، والموضع يفرّق
HR = (('الفتحة', 'فوق الحرف', FAT, 0, '#FDF1D8'), ('الضمّة', 'فوق الحرف', DAM, 0, '#E9F0DA'), ('الكسرة', 'تحت الحرف', FAT, 1, '#E3EDF1'))
RED = '#B5311A'
hk = lambda q, x, y, s=1, c=RED, w=6: f'<path d="{q}" transform="translate({x} {y}) scale({s})" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def syl(l, i):   # حرفٌ ثابت، والحركة وحدها بالأحمر
    n, d, q, lo, _ = HR[i]; y = {'أ': 37 if i == 1 else 30, 'إ': 2}.get(l, 18 if i == 1 else 14)   # همزة الألف تحتاج فسحةً عن الحركة
    return f'<svg viewBox="-50 -64 100 128" role="img" aria-label="{l} مع {n}"><text text-anchor="middle" y="{y}" font-family="Amiri" font-weight="700" font-size="62" fill="#111">{l}</text>{hk(q, 0, (53 if l == 'إ' else 48) if lo else ((-46 if l == 'أ' else -34) if i == 0 else (-38 if l == 'أ' else -31)), .72)}</svg>'
three = sheet_('sy3', ''.join(f'<article>{syl("ب", i)}<h2>{HR[i][0]}<small>{HR[i][1]}</small></h2></article>' for i in range(3)))
def room(i):   # ثلاث صفحاتٍ متجاورة من بيتٍ واحد عرضه ٦٣٠مم، تبدأ من اليمين
    n, d, q, lo, f = HR[i]; o = 420 - 210*i; x = o + 105
    b = f'<path d="M14 104 315 14 616 104V288H14Z" fill="#FFFDF8"/><rect x="{o if i < 2 else 14}" y="104" width="{196 if i in (0, 2) else 210}" height="184" fill="{f}"/><path d="M0 108 315 14 630 108" fill="none" stroke="{CO[0]}" stroke-width="7" stroke-linejoin="round"/><path d="M14 104V288H616V104" fill="none" stroke="{CO[0]}" stroke-width="3"/><path d="M14 104H616" stroke="{CO[0]}" stroke-width="1.6"/><path d="M210 104V288M420 104V288" stroke="{CO[0]}" stroke-width="3"/>'
    b += f'<rect x="{x-37}" y="{134 if lo else 172}" width="74" height="80" rx="3" fill="#fff" stroke="#8C8279" stroke-width=".8" stroke-dasharray="3 2"/>' + hk(q, x, 234 if lo else (151 if i == 0 else 160.5), 1.2 if q == FAT else 1.05, w=7)
    return page(f'<svg x="0" y="0" width="210" height="297" viewBox="{o} 0 210 297">{b}<rect x="{x-46}" y="108" width="92" height="17" rx="8.500" fill="{CO[0]}"/><text x="{x}" y="120.500" class="tl" text-anchor="middle" font-size="10.500" style="fill:#fff">غرفة {n}</text><text x="{x}" y="276" class="tl" text-anchor="middle" font-size="9" style="fill:#1E1A18">{d}</text></svg>')
place = page(f'<rect x="20" y="24" width="170" height="70" rx="6" fill="#FDF7EC" stroke="{RED}" stroke-width=".9" stroke-dasharray="4 3"/><rect x="68" y="108" width="74" height="80" rx="3" fill="#fff" stroke="#8C8279" stroke-width=".8" stroke-dasharray="3 2"/><rect x="20" y="202" width="170" height="70" rx="6" fill="#EDF3F5" stroke="{RED}" stroke-width=".9" stroke-dasharray="4 3"/>' + ''.join(f'<text x="182" y="{y}" text-anchor="start" direction="rtl" font-size="8" class="tl" style="fill:#5B514A">{t}</text>' for y, t in ((36, 'فوق الحرف'), (214, 'تحت الحرف'))))
sand = page(''.join(f'<g transform="translate({105 + (47 if j == 0 else -47)} {(46, 142, 238)[i]}) scale(1.7)"><path d="{q}" transform="translate(0 {9 if q == DAM else 0})" fill="none" stroke="#8C8279" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/><path d="{q}" transform="translate(0 {9 if q == DAM else 0})" fill="none" stroke="#FBF3E4" stroke-width="11.300" stroke-linecap="round" stroke-linejoin="round"/></g><text x="{105 + (47 if j == 0 else -47)}" y="{(82, 186, 274)[i]}" text-anchor="middle" font-size="8" class="tl" style="fill:#1E1A18">{n}</text>' for i, (n, d, q, lo, f) in enumerate(HR) for j in (0, 1)))
lawha = sheet_('lwhr', ''.join(f'<h2 style="background:{x[4]}">{x[0]}<small>{x[1]}</small></h2>' for x in HR) + ''.join(f'<div>{syl(l[i], i)}</div>' for l in ('ببب', 'تتت', 'أأإ') for i in range(3)))
wp = lambda w, f, a: f'<img src="{W}{f}.jpg" alt="{a}"><h2>{w}</h2>'
G1 = dict(t='بطاقات بيت الحركات', body=three + ''.join(room(i) for i in range(3)) + sheet_('g12 frz', ''.join(cell(l) for l in 'ب ت ث ج م ن س ل د ر ف ك'.split())) + place + sand + lawha +
    quad([wp('لَيْل', 'layl', 'لَيْل'), wp('نَهار', 'nahar', 'نَهار'), wp('شَمْس', 'shams', 'شَمْس'), wp('قَمَر', 'qamar', 'قَمَر')], 'kl'),
  P=['بطاقة الحرف نفسه بالحركات الثلاث للمثير، ثمّ «بيت الحركات» في ثلاث صفحاتٍ لكلّ حركةٍ غرفة، ثمّ ١٢ بطاقة حرف، ثمّ لوح الموضع: فوق الحرف وتحته، ثمّ قوالب الحركات للصنفرة، ثمّ لوحة الحركات الثلاث، ثمّ بطاقات «لَيْل، نَهار، شَمْس، قَمَر».',
     'تُلصق صفحات البيت الثلاث متجاورةً: الفتحة يمينًا، ثمّ الضمّة، ثمّ الكسرة. يُدخل الطفل بطاقة الحرف في الإطار الأبيض فيرى حركة الغرفة معه، والحرف في يده لم يتغيّر.',
     'تُنقل القوالب إلى ورق الصنفرة وتُقصّ. ولا بطاقة للألف بين الحروف، لأنّ همزتها تنزل مع الكسرة: إِ، وهي في لوحة الحركات. لوحة الحركات تُطبع A3 وتُعلَّق، ' + CUT])

# ───── ٢ و٣ و٤ · التهجئة بالفتحة والكسرة والضمّة
RP = {**{w: W + p + '.jpg' for w, p in (('قَمَر', 'qamar'), ('نَهَار', 'nahar'), ('مَطَر', 'matar'))}, 'كُتُب': 'assets/cards/rasuli-books.jpg'}
MILH = '<svg class="ml" viewBox="0 0 100 76" role="img" aria-label="مِلْح"><path d="M20 38Q34 10 50 9T80 38Z" fill="#fff" stroke="#C9C2B8" stroke-width="1.4"/><g fill="#D9D3C9">' + ''.join(f'<rect x="{x}" y="{y}" width="2.6" height="2.6"/>' for x, y in ((36, 30), (44, 22), (52, 16), (58, 27), (66, 32), (49, 31), (62, 20))) + '</g><path d="M10 38H90C90 58 74 70 50 70S10 58 10 38Z" fill="#8A9A3F"/><path d="M10 38H90V43H10Z" fill="#6F7E2C"/></svg>'
def mark(i, x, y, s): n, d, q, lo, _ = HR[i]; return hk(q, x, y + (0 if q == FAT else 11*s), s, w=6)
def sign(i, t):   # بطاقة الحركة، ووسم السلّة وفيه سهم الموضع
    n, d, q, lo, f = HR[i]; ay = 'M-4 0H4V14H10L0 26-10 14H-4Z'
    b = f'<svg viewBox="-50 -70 100 140" role="img" aria-label="{d}"><circle r="19" fill="none" stroke="#B9AEA1" stroke-width="1.6" stroke-dasharray="4 3"/>{mark(i, 0, 34 if lo else -34, .72)}<path d="{ay}" transform="translate(38 {-2 if lo else 2}) scale(1 {1 if lo else -1})" fill="{CO[0]}"/></svg>'
    return sheet_('sy3 two', f'<article>{syl("ب", i)}<h2>{n}<small>{d}</small></h2></article><article style="background:{f}">{b}<h2>{t}<small>{d}</small></h2></article>')
frz = lambda L_: sheet_('g12 frz hv', ''.join(cell(l) for l in L_.split()))
tokens = lambda i: page(''.join(f'<circle cx="{30 + 50*(k % 4)}" cy="{38 + 55*(k//4)}" r="21" fill="{HR[i][4]}" stroke="#8C8279" stroke-width=".5" stroke-dasharray="2.4 1.8"/>{mark(i, 30 + 50*(k % 4), 38 + 55*(k//4), .8)}' for k in range(20)))
LOH = sheet_('loh', '<div class="r3"><i>١</i><i>٢</i><i>٣</i></div><svg viewBox="0 0 60 40" aria-hidden="true"><path d="M24 2H36V20H48L30 38 12 20H24Z"/></svg><div class="kl"></div>')
def wrd(L_):   # بطاقات الكلمات، ثلاثٌ في الصفحة، بقدر خانة الكلمة في لوحة التهجئة
    a = [f'<article>{MILH if w == "مِلْح" else im_(w)}<h2>{w}</h2></article>' for w in L_]; a += ['<article><img class="lg" src="brand/logo-ghars.webp" alt=""></article>']*(-len(a) % 3)
    return ''.join(sheet_('w3 wr', ''.join(a[i:i+3])) for i in range(0, len(a), 3))
im_ = lambda w: f'<img src="{RP[w]}" alt="{w}">' if w in RP else ''
def parts(*G):   # حروف كلّ كلمةٍ في صفّ، بقدر خانات اللوحة
    return ''.join(sheet_('g12 frz pt', ''.join(''.join(cell(x) for x in r.split()) + '<div></div>'*(3 - len(r.split())) for r in g)) for g in G)
HOW = 'توضع بطاقات الحروف في الخانات الثلاث من اليمين، ثمّ بطاقة الكلمة في الخانة الكبيرة. لوحة التهجئة تُطبع نسخةً لكلّ ثنائيّ ولا تُقصّ، '
def G_(t, P0, i, box, L_, Wr, Pt): return dict(t=t, body=sign(i, box) + frz(L_) + LOH + parts(*Pt) + wrd(Wr) + tokens(i), P=[P0, HOW + CUT])
SEQ = 'ثمّ لوحة التهجئة، ثمّ الحروف المجزّأة وكلّ كلمةٍ في صفّ، ثمّ بطاقات الكلمات، ثمّ علامات '
G2 = G_('بطاقات التهجئة بالفتحة', 'بطاقة الفتحة ووسم سلّتها، ثمّ ١٢ حرفًا بالفتحة، ' + SEQ + 'الفتحة.', 0, 'سلّة الفتحة', 'بَ تَ ثَ جَ دَ رَ سَ فَ كَ لَ مَ نَ',
        ['أَمَرَ', 'ذَهَبَ', 'دَخَلَ', 'كَسَبَ', 'سَأَلَ', 'قَمَر', 'نَهَار', 'سَحَر', 'مَطَر'], (('أَ مَـ ـرَ', 'ذَ هَـ ـبَ', 'دَ خَـ ـلَ', 'كَـ ـسَـ ـبَ'), ('سَـ ـأَ لَ', 'قَـ ـمَـ ـر', 'نَـ ـهَـ ـار', 'سَـ ـحَـ ـر'), ('مَـ ـطَـ ـر',)))
G3 = G_('بطاقات التهجئة بالكسرة', 'بطاقة الكسرة ووسم صندوقها وفيه السهم إلى أسفل، ثمّ ٨ أحرفٍ بالكسرة و٤ بالفتحة للفرز، ' + SEQ + 'الكسرة.', 2, 'صندوق الكسرة', 'بِ مَ تِ نِ سَ مِ لِ تَ سِ دِ نَ رِ',
        ['إِرَمَ', 'سَمِعَ', 'خَسِرَ', 'عَمِلَ', 'بَرِقَ', 'بِنْت', 'مِلْح', 'مِن'], (('إِ رَ مَ', 'سَـ ـمِـ ـعَ', 'خَـ ـسِـ ـرَ', 'عَـ ـمِـ ـلَ'), ('بَـ ـرِ قَ', 'بِـ ـنْـ ـت', 'مِـ ـلْـ ـح', 'مِـ ـن')))
G4 = G_('بطاقات التهجئة بالضمّة', 'بطاقة الضمّة ووسم سلّتها، ثمّ ٨ أحرفٍ بالضمّة و٤ بالفتحة للفرز، ' + SEQ + 'الضمّة الدائريّة.', 1, 'سلّة الضمّة', 'بُ تُ نَ نُ مُ بَ سُ لُ مَ دُ رُ لَ',
        ['كُتِبَ', 'خُلِقَ', 'حَسُنَ', 'نُور', 'شُكْر', 'كُتُب'], (('كُـ ـتِـ ـبَ', 'خُـ ـلِـ ـقَ', 'حَـ ـسُـ ـنَ', 'نُـ ـو ر'), ('شُـ ـكْـ ـر', 'كُـ ـتُـ ـب')))
for n, g in ((1, G1), (2, G2), (3, G3), (4, G4)):
    f = f'ln-lisani-lesson{n}'; cards(str(n), g['t'], g['P'], g['body'])
    t, s = g['t'] + '، جاهزةً للطباعة', 'اطبعيها وقُصّيها لعرضها على الأطفال ↗'
    put(f + '.html', f, re.sub(r'<b>.*?</b><small>.*?</small>', lambda _: f'<b>{t}</b><small>{s}</small>', LINK.replace('am-allamni-lesson3-cards', f + '-cards')), BEFORE.pattern)
    put(f'tools/lesson-v2/src/{f}.html', f, f'    <a class="linkbtn" href="{f}-cards.html" target="_blank" rel="noopener" style="margin-top:10px"><i class="gi" data-i="طباعة / PDF" data-size="20"></i> {t} — {s}</a>\n', BEFORE.pattern)
