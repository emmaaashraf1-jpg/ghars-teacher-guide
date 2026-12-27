# -*- coding: utf-8 -*-
"""بطاقات لقاءات «نعمة العائلة»: python -X utf8 tools/lesson-v2/fam/lesson_cards.py
الأدوات من «قائمة تجهيز اللقاء» و«النشاط المصاحب» في صفحة اللقاء نفسها. أوراق الأركان fam-print-* وبطاقات المراكز لا تُكرَّر هنا."""
import sys, re
sys.path[:0] = ['tools/lesson-v2/am', 'tools/lesson-v2/fam']
import cardkit
from famart import *
from cards_links import only_cards, M as SRC
NOW['unit'] = 'نعمة العائلة'
cardkit.CSS += (('print-mm', 'q1'), ('print-lm', 'l1'), ('print-mf', 'f1'), ('print-my', 'y1'))
def ready(f, old):   # رابط «جاهزةٌ للطباعة» في قائمة التجهيز إلى بطاقات اللقاء، ويبقى رابط الركن كما هو
    for p in (f + '.html', f'{SRC}{f}.html'):
        h = open(p, encoding='utf-8', newline='').read(); h, k = re.subn(rf'(class="reflink" href="){old}\.html"', rf'\g<1>{f}-cards.html"', h)
        assert k == 1 or f'class="reflink" href="{f}-cards.html"' in h, p
        open(p, 'w', encoding='utf-8', newline='').write(h)

# ───── لساني ٢ · مواضع الثاء على حبل القمصان
subject('lisani', 'lisani-lesson', 'لساني عربي')
SH = 'M66 6C74 20 116 20 124 6L150 14 186 52 160 74 148 62V132H42V62L30 74 4 52 40 14Z'   # قميصٌ يُقصّ على حدّه
def shirt(w, f, b=''): return f'<article><svg viewBox="0 0 190 138" aria-hidden="true"><path d="{SH}" fill="{f}" stroke="#8C8279" stroke-width=".7" stroke-dasharray="3 2" stroke-linejoin="round"/><path d="M66 6C72 27 118 27 124 6" fill="none" stroke="#8C8279" stroke-width=".9"/></svg><div>{b}{f"<h2>{w}</h2>" if w else ""}</div></article>'
C3 = ('#FDF1D8', '#E3EDF1', '#E9F0DA')   # اللون لا يدلّ على الموضع
ws_ = lambda *G: ''.join(sheet_('shrt', ''.join(shirt(w, C3[k], im(w) if w in ('ثَوْب', 'مِثْل', 'حَدِيث') else '') for w, k in g)) for g in G)
T2 = 'بطاقات حبل القمصان ومواضع الثاء'
cards('2', T2, ['عناوين الحبل الثلاثة، ثمّ أشكال الثاء الثلاثة منفصلةً عنها ليطابق الطفل كلّ شكلٍ بموضعه، ثمّ القمصان الورقيّة: ثَوْب ومِثْل وحَدِيث مصوّرة، ثمّ ثَبَتَ ونَثَرَ ولَبِثَ تقرؤها المعلمة، ثمّ قميصان فارغان لكلمةٍ يقترحها الطفل.',
    'تُعلَّق العناوين من اليمين: أوّل الكلمة، ثمّ وسط الكلمة، ثمّ آخر الكلمة. وألوان القمصان لا تدلّ على الموضع، فيرجع الطفل إلى الكلمة نفسها.',
    'تُقصّ القمصان على حدّها المتقطّع وتُغلَّف، ليضع الطفل الدائرة حول الثاء بالقلم القابل للمسح ثمّ يمسحها.'],
  rows3([f'<h3>{p}</h3>' for p in POS], 'ttl') + rows3([f'<b>{x}</b>' for x in ('ـثـ', 'ـث', 'ثـ')], 'shp3') +
  ws_((('حَدِيث', 0), ('ثَوْب', 1)), (('مِثْل', 2), ('لَبِثَ', 1)), (('ثَبَتَ', 0), ('نَثَرَ', 2)), (('', 1), ('', 0))))
only_cards('lisani-lesson2', T2); ready('lisani-lesson2', 'fam-print-fs2a')

# ───── لساني ٤ · وردة مواضع الواو وتركيب الكلمات
T4 = 'بطاقات وردة المواضع وتركيب كلمات الواو'
cards('4', T4, ['لوحة الوردة ببتلاتها الثلاث، ثمّ بطاقات «وَرَقَة، مَوْز، دَلْو» المصوّرة ومعها و وـو للمطابقة بالموضع، ثمّ الأحرف الكبيرة لتركيب الكلمات الثلاث، وكلّ كلمةٍ في صفّ.',
    'تُكبَّر لوحة الوردة عند الطباعة إلى مقاس A3 لتتّسع البتلة لبطاقتها ولا تُقصّ، والباقي يُقصّ على الخطّ المتقطّع ويُغلَّف، فيضع الطفل الدائرة حول الواو بالقلم القابل للمسح.',
    'عند التركيب يُلصق ما قبل الواو بها، وتُترك بعدها مسافة: مَـ مع ـوْ، ثمّ مسافة، ثمّ ز.'],
  flower() + six_([pw_(w, HW[w]) for w in HW] + ['<b class="bg">و</b>', '<b class="bg">ـو</b>', '<b class="bg">ـو</b>'], 'wfl') +
  sheet_('g34', ''.join(cell(x, 'wq' if 'و' in x else '') if x else cell('') for x in ('وَ', 'رَ', 'قَـ', 'ـة', 'مَـ', 'ـوْ', 'ز', '', 'دَ', 'لْـ', 'ـو', ''))))
only_cards('lisani-lesson4', T4); ready('lisani-lesson4', 'fam-print-fs4a')

# ───── مهاراتي ١ · العدد ١٤: شريط الأعداد وأسماكه وإطار العشرة
subject('maharati', 'maharati-lesson', 'مهاراتي')
def fish(n, f):   # سمكة ورقيّة بلا عينٍ ولا فم
    return f'<article><svg viewBox="0 0 96 88" role="img" aria-label="سمكة العدد {num(n)}"><path d="M30 44C40 16 78 12 92 44 78 76 40 72 30 44L6 66Q14 44 6 22Z" fill="{f}" stroke="#8C8279" stroke-width=".7" stroke-dasharray="3 2" stroke-linejoin="round"/><path d="M12 34 22 42M11 44H22M12 54 22 46" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/><text x="59" y="54" text-anchor="middle" font-size="30" font-family="Amiri" font-weight="700" fill="#111">{num(n)}</text></svg></article>'
FC = ('#F7D9A8', '#BFDCE6', '#D5E3B5')
ball = lambda P_, k: f'<article><svg class="bl14" viewBox="0 0 180 120" role="img" aria-label="{num(len(P_))}">' + ''.join(f'<circle cx="{x}" cy="{y}" r="11" fill="{k}"/>' for x, y in P_) + '</svg></article>'
gr = lambda *R_: [(180/2 + 28*(i - (n-1)/2), 60 + 28*(j - (len(R_)-1)/2)) for j, n in enumerate(R_) for i in range(n)]
QT = ((gr(4, 5, 4), G), (gr(5, 5, 4), U), (gr(4, 3, 4, 3), Y), (gr(6, 6), G), (gr(3, 4, 4, 3), Y), (gr(5, 5, 5), U)); assert [len(q) for q, _ in QT] == [13, 14, 14, 12, 14, 15]
fr14 = page(''.join(f'<rect x="{20+34*(i%5)}" y="{48+34*(i//5)}" width="34" height="34" fill="#fff" stroke="{CO[0]}" stroke-width="1"/>' for i in range(10)) + ''.join(f'<rect x="{34+36*i}" y="140" width="34" height="34" rx="3" fill="#fff" stroke="#2E6E8C" stroke-width="1" stroke-dasharray="3 2"/>' for i in range(4)) +
    '<text class="tl" x="105" y="38" text-anchor="middle" font-size="11">عشرة</text><text class="tl" x="105" y="190" text-anchor="middle" font-size="11">وأربعة</text><rect x="62" y="206" width="86" height="66" rx="4" fill="none" stroke="#8C8279" stroke-width=".8" stroke-dasharray="4 3"/>')
T1 = 'بطاقات العدد ١٤ وأسماك الأعداد'
cards('1', T1, ['بطاقات الأعداد ١–١٥ لشريط الأعداد ومعها بطاقة الاسم «أربعة عشر» مرّتين، ثمّ ستّ أسماكٍ للصيد منها ثلاثٌ تحمل ١٤، ثمّ لوح عشرة وأربعة، ثمّ بطاقات العدّ: في ثلاثٍ منها ١٤ بترتيبٍ مختلف، وفي الباقي ١٢ و١٣ و١٥، ثمّ بطاقة تتبّع الرمز ١٤.',
    'تُقصّ الأسماك على حدّها، ويُثبَّت المغناطيس بإحكامٍ خلف السمكة. تُعلَّق بطاقات الأعداد في مستوى نظر الأطفال من اليمين، وتكون بطاقة ١٤ قابلةً للنزع.',
    'لوح عشرة وأربعة يُكبَّر إلى A3 إن كانت الكرات كبيرة، وتوضع بطاقة ١٤ في إطاره السفليّ. ولا يُقصّ هو ولا بطاقة التتبّع. والباقي يُقصّ على الخطّ المتقطّع ويُغلَّف.'],
  sheet_('g12 n14', ''.join(cell(num(n)) for n in range(1, 13))) + sheet_('g12 n14', ''.join(cell(num(n)) for n in (13, 14, 15)) + cell('أربعة عشر', 'nme')*2 + cell('<img src="brand/logo-ghars.webp" alt="">') + ''.join(cell(num(14)) for _ in range(3))) +
  sheet_('fsh', ''.join(fish(n, FC[i % 3]) for i, n in enumerate((14, 13, 4, 14, 14, 11)))) + fr14 +
  ''.join(sheet_('gb3', ''.join(ball(*q) for q in QT[i:i+3])) for i in (0, 3)) + sheet_('tr14', f'{tr("١٤", (-56, -80, 112, 96), 180)}<p>أتتبّع بإصبعي أوّلًا، ثمّ بالقلم</p>'))
only_cards('maharati-lesson1', T1); ready('maharati-lesson1', 'fam-print-fh1a')

# ───── مهاراتي ٢ · الفارغ والممتلئ والسعة
BK = '#C99A5B'
def basket(full): return ('' if not full else ''.join(f'<circle cx="{x}" cy="{y}" r="11" fill="{f}"/>' for x, y, f in ((34, 34, G), (54, 28, Y), (70, 36, R), (44, 40, U), (60, 42, G)))) + f'<path d="M12 42H88L78 86H22Z" fill="{BK}"/><path d="M16 56H84M19 70H81M32 42 36 86M50 42V86M68 42 64 86" stroke="#A87A3E" stroke-width="2"/>' + ('' if full else '<ellipse cx="50" cy="42" rx="38" ry="8" fill="#8A6231"/>') + f'<ellipse cx="50" cy="42" rx="38" ry="8" fill="none" stroke="#A87A3E" stroke-width="3"/>' * (not full) + f'<path d="M11 42H89" stroke="#A87A3E" stroke-width="5" stroke-linecap="round"/>' * full
def bag(full): return '<path d="M34 34C34 4 66 4 66 34" fill="none" stroke="#3F6C80" stroke-width="4"/>' + ('' if not full else f'<path d="M30 40V16L34 9 38 16V40Z" fill="{Y}"/><rect x="42" y="14" width="18" height="28" fill="{R}"/><path d="M45 19H57" stroke="#fff" stroke-width="2"/><rect x="64" y="10" width="8" height="32" fill="{G}"/>') + '<path d="M18 36H82L86 90H14Z" fill="#6FA0B4"/>' + ('' if full else '<ellipse cx="50" cy="36" rx="32" ry="7" fill="#3F6C80"/>') + '<path d="M36 58H64V74H36Z" fill="#8FB8C8"/>'
def glass(full): return ('<path d="M27.500 30H72.500L66 88H34Z" fill="#BFE3EE"/>' if full else '') + '<path d="M24 12 34 90H66L76 12" fill="none" stroke="#5E7C88" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M27 30H73" stroke="#B5311A" stroke-width="1.6" stroke-dasharray="4 2.4"/>'
def bottle(full): return ('<path d="M31 40H69V84a5 5 0 0 1-5 5H36a5 5 0 0 1-5-5Z" fill="#FBF6EA" stroke="#E6DCC6" stroke-width="1"/>' if full else '') + '<rect x="40" y="4" width="20" height="8" rx="2" fill="#5B8FA8"/><path d="M42 12V22C42 28 30 30 30 40V85a6 6 0 0 0 6 6H64a6 6 0 0 0 6-6V40C70 30 58 28 58 22V12" fill="none" stroke="#5E7C88" stroke-width="3" stroke-linejoin="round"/><path d="M31 40H69" stroke="#B5311A" stroke-width="1.6" stroke-dasharray="4 2.4"/>'
VS = ((glass, 1, 'كوبٌ فيه ماء'), (basket, 0, 'سلّةٌ فارغة'), (bag, 1, 'حقيبةٌ فيها أدوات'), (bottle, 0, 'زجاجةٌ فارغة'), (bag, 0, 'حقيبةٌ فارغة'), (bottle, 1, 'زجاجةٌ فيها حليب'), (glass, 0, 'كوبٌ فارغ'), (basket, 1, 'سلّةٌ فيها ألعاب'))
T3 = 'بطاقات الفارغ والممتلئ والسعة'
cards('2', T3, ['بطاقات «فارغ، ممتلئ، سعتُه أكبر»، ثمّ ثماني صورٍ يصنّفها الأطفال تحت العنوانين: كوبٌ وسلّةٌ وحقيبةٌ وزجاجة، كلٌّ منها فارغةً مرّةً وممتلئةً مرّة.',
    'الصور بلا كلمات، فيقول الطفل: فارغٌ من ماذا؟ وبمَ امتلأ؟ والخطّ الأحمر على الكوب والزجاجة علامة الامتلاء. والزجاجة الفارغة والكوب يصلحان لقصّة فرح.',
    'تُقصّ على الخطّ المتقطّع وتُغلَّف جيّدًا لقربها من الماء. وورقة الكيل ومختبر السعة ملفّان قائمان في قائمة تجهيز اللقاء.'],
  rows3([f'<h3>{w}</h3>' for w in ('فارغ', 'ممتلئ', 'سعتُه أكبر')], 'ttl') + ''.join(quad([vb(f(k), a) for f, k, a in VS[i:i+4]], 'vsl') for i in (0, 4)))
only_cards('maharati-lesson2', T3)
