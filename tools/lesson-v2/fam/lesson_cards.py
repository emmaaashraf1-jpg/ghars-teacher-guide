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
