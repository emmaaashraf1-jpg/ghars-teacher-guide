# -*- coding: utf-8 -*-
"""بطاقات «مهاراتي ١» في «الليل والنهار»: python -X utf8 tools/lesson-v2/ln/maharati_cards.py
الأدوات من «قائمة تجهيز اللقاء» و«النشاط المصاحب» في صفحة اللقاء. ما كان له ملفّ قائم (ورقة العمل ln-math-num-worksheet، والبالونات ln-print-m_b، والنقود ln-print-m_a) لا يُكرَّر هنا."""
import sys
sys.path[:0] = ['tools/lesson-v2/am']
import cardkit
from markazkit import *
from cards_links import only_cards
NOW['unit'] = 'الليل والنهار'
cardkit.CSS += (('print-mh', 'h1'), ('print-mm', 'q1'), ('print-mr', 'r1'), ('print-lm', 'l1'), ('print-mf', 'f1'), ('print-mx', 'x1'))
subject('maharati', 'ln-maharati-lesson', 'مهاراتي')
RED = '#B5311A'
PIC['هلال'] = f'<path d="M62 8A43 43 0 1 0 92 66 35 35 0 1 1 62 8Z" fill="{Y}" stroke="{Y}" stroke-width="3" stroke-linejoin="round"/>'
def frame(n, full=1):   # لوح العشرة، وتحته ما زاد عليها: العدد = عشرة وآحاد
    q = ''.join(f'<rect x="{4+38*(i%5)}" y="{4+38*(i//5)}" width="38" height="38" fill="#fff" stroke="{CO[0]}" stroke-width="1.6"/>' for i in range(10))
    if full: q += ''.join(f'<circle cx="{23+38*(4-i%5)}" cy="{23+38*(i//5)}" r="14" fill="{CO[0]}"/>' for i in range(10)) + ''.join(f'<circle cx="{99+(19 if n == 12 else 0)-38*i}" cy="104" r="14" fill="{Y}"/>' for i in range(n - 10))
    return f'<svg class="tf" viewBox="0 0 198 122" role="img" aria-label="{num(n)}">{q}</svg>'
big = ''.join(sheet_('ten tnf', f'<div><b>{num(n)}</b>{frame(n)}</div>') for n in (10, 11, 12))
load = page(''.join(f'<rect x="{20+34*(i%5)}" y="{58+34*(i//5)}" width="34" height="34" fill="#fff" stroke="{CO[0]}" stroke-width="1"/>' for i in range(10)) +
    ''.join(f'<circle cx="{105+s*19}" cy="156" r="14" fill="none" stroke="{RED}" stroke-width=".9" stroke-dasharray="3 2.4"/>' for s in (1, -1)) +
    f'<rect x="65" y="196" width="80" height="62" rx="4" fill="none" stroke="#8C8279" stroke-width=".8" stroke-dasharray="4 3"/><text class="tl" x="105" y="42" text-anchor="middle" font-size="11">أعدّ واحدةً واحدة</text>')
qty = ''.join(sheet_('qty', ''.join(f'<article>{many(x, n, p)}</article>' for x, n, p in g)) for g in ((('نجمة', 10, 5), ('هلال', 11, 4)), (('نجمة', 12, 4), ('هلال', 10, 4)), (('نجمة', 11, 4), ('هلال', 12, 6))))
cube = lambda x, y, s, f: f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s*.09:.1f}" fill="{f}" stroke="#fff" stroke-width="{s*.05:.1f}"/><circle cx="{x+s/2}" cy="{y+s/2}" r="{s*.2:.1f}" fill="#fff" opacity=".45"/>'
tower = lambda x, n, f, s=9: ''.join(cube(x, 92 - s*(k+1), s, f) for k in range(n))
def cmp_(w, a, b, on):   # البرج المقصود في الإطار، والكلمة تصفه
    fr = '' if on is None else f'<rect x="{18+38*on}" y="{90-9*(a, b)[on]}" width="25" height="{9*(a, b)[on]+5}" rx="4" fill="none" stroke="{RED}" stroke-width="1.6"/>'
    return f'<svg class="cm" viewBox="0 0 100 100" role="img" aria-label="{w}">{tower(26, a, G)}{tower(64, b, Y)}{fr}</svg><h2>{w}</h2>'
cmpr = rows3((cmp_('أكثر', 9, 4, 0), cmp_('أقلّ', 9, 4, 1), cmp_('يساوي', 7, 7, None)), 'cmp')
def build(n, name, R_, s):   # R_: عدد المكعّبات في كلّ صفّ من أعلى
    W_ = max(R_); q = ''.join(cube((W_-r)*s/2 + s*i, s*j, s, (G, Y, U)[(i+j) % 3]) for j, r in enumerate(R_) for i in range(r)); assert sum(R_) == n
    return f'<article><svg viewBox="-1 -1 {W_*s+2} {len(R_)*s+2}" role="img" aria-label="{name} من {num(n)} مكعّبًا">{q}</svg><h2>{name}<b>{num(n)}</b></h2></article>'
bld = sheet_('bld', build(10, 'برج', (1,)*10, 10) + build(11, 'سور', (5, 6), 10) + build(12, 'بيت', (1, 2, 3, 3, 3), 10))
wrt = rows3([f'{tr(num(n), (-56, -80, 112, 96), 84)}<i></i>' for n in (10, 11, 12)], 'wrt')
T = 'بطاقات الأعداد ١٠ و١١ و١٢'
cards('1', T, ['بطاقات الأعداد الكبيرة مع معدوداتها، ثمّ لوح العدّ توضع عليه الكرات واحدةً واحدة، ثمّ بطاقات المعدودات (نجوم وأهلّة) ومعها بطاقات الأرقام للمطابقة، ثمّ بطاقات «أكثر، أقلّ، يساوي»، ثمّ نماذج «ابنِ العدد»، ثمّ بطاقات الكتابة.',
    'في كلّ بطاقةٍ عشرةٌ كاملة في اللوح، والزائد عليها بالأصفر تحته: ١١ عشرةٌ وواحد، و١٢ عشرةٌ واثنان. وعلى لوح العدّ توضع بطاقة الرقم في الإطار المتقطّع بعد العدّ. للمقارنة يُطبع لوح العدّ نسختين.',
    'بطاقات الأعداد الكبيرة ولوح العدّ لا تُقصّ. وتُغلَّف بطاقات الكتابة ليُمسح عنها القلم. والباقي يُقصّ على الخطّ المتقطّع ويُغلَّف.'],
  big + load + qty + sheet_('g12 n12', ''.join(cell(num(n)) for n in (10, 11, 12)*4)) + cmpr + bld + wrt)
only_cards('ln-maharati-lesson1', T)
