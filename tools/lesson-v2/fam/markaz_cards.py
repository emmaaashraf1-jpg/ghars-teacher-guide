# -*- coding: utf-8 -*-
"""بطاقات مراكز «نعمة العائلة»: python -X utf8 tools/lesson-v2/fam/markaz_cards.py
الأدوات والأنشطة من صفحات المراكز نفسها (tools/lesson-v2/src/markaz-*.html)، والروابط تُكتب في المصدر ثمّ تُبنى الصفحة بـmarkaz_fam.py. عدّلي هنا لا في الناتج.
ما كان له ملفّ قائم (أوراق العمل، وكتابة الأحرف، وبطاقات الأركان fam-print-*) لا يُكرَّر هنا."""
import sys
sys.path[:0] = ['tools/lesson-v2/am']
import cardkit
from mathkit import *
NOW['unit'] = 'نعمة العائلة'
S_ = (('print-mm', 'q1'), ('print-lm', 'l1'), ('print-mf', 'f1')); cardkit.CSS += S_
cell = lambda b, k='': f'<div class="{k}">{b}</div>'
LV = 'م = مستقل · ت = بتلميح · س = بمساعدة مباشرة'

# ───── اللغة: ما يتكرّر في أكثر من مركز
subject('markaz-lugha', 'markaz-lugha-lesson', 'مركز اللغة')
PATH = {'ث': ('-62 -84 124 100', ('M46,-34 C50,-14 40,0 0,0 C-40,0 -50,-12 -46,-32',), ((26.5, -3, 164), (-38.4, -7.7, -145)), ((46, -34),), ((0, -66), (12, -46), (-12, -46)))}   # المسار من ملفّ «كتابة الأحرف الهجائية»
def road_(l, say):   # مسار الحرف كبيرًا: يصفّ الطفل القطع على المسار، ثمّ يضع النقاط في دوائرها
    vb, D_, AW, ST, DT = PATH[l]
    return sheet_('rd', f'<svg viewBox="{vb}" role="img" aria-label="مسار حرف {l}"><g fill="none" stroke-linecap="round" stroke-linejoin="round">' + ''.join(f'<path d="{d}" stroke="#E3EBA0" stroke-width="15"/>' for d in D_) + ''.join(f'<path d="{d}" stroke="{CO[0]}" stroke-width="1" stroke-dasharray="3 2.6"/>' for d in D_) + ''.join(f'<circle cx="{x}" cy="{y}" r="8" stroke="#B5311A" stroke-width="1" stroke-dasharray="2.6 2"/>' for x, y in DT) + '</g>' +
        ''.join(f'<path d="M-3.4-3.6 3.4 0-3.4 3.6Z" fill="{CO[0]}" transform="translate({x} {y}) rotate({r_})"/>' for x, y, r_ in AW) + ''.join(f'<circle cx="{x}" cy="{y}" r="3.6" fill="#B5311A"/>' for x, y in ST) + f'</svg><p>{say}</p>')
# الكشّاف الورقيّ: دائرة الضوء بيضاء بقدر خانة الشبكة
def torch(x, y): return f'<g transform="translate({x} {y})"><path d="M-14 36-9 58V90a5 5 0 0 0 5 5H4a5 5 0 0 0 5-5V58L14 36Z" fill="{CO[1]}" stroke="#B9AEA1" stroke-width=".4"/><circle r="38" fill="#fff" stroke="#B9AEA1" stroke-width=".5" stroke-dasharray="2 1.4"/><path d="M-9 58H9" stroke="{CO[0]}" stroke-width="1.4"/><rect x="-3" y="66" width="6" height="11" rx="3" fill="#fff"/></g>'
TORCH = page(torch(155, 46) + torch(55, 46) + torch(155, 192) + torch(55, 192))
board = lambda L_: sheet_('g12 lwh bk', ''.join(cell(l) for l in L_.split()))
KSH = 'شبكة الحروف تُطبع على ورقٍ شفّاف، أو تُنسخ حروفها بقلمٍ أسود على الملف الشفّاف. توضع الورقة السوداء خلف الحروف، ويتحرّك الكشّاف الأبيض بينهما فيظهر الحرف.'
quad = lambda C, k='': sheet_('q4 ' + k, ''.join(f'<article>{x}</article>' for x in C))
six = lambda L_: sheet_('q6', ''.join(f'<article><b>{l}</b></article>' for l in L_.split()))

# ───── اللغة ١ · حرف الثاء: الكشف والبناء والمطابقة
cards('1', 'بطاقات حرف الثاء (ث)', ['شبكة لوح الكشف: ١٢ حرفًا، منها ٥ ث و٧ من ب وت، ثمّ أربعة كشّافات ورقيّة، ثمّ مسار الثاء الكبير، ثمّ بطاقات ث · ب · ت وبطاقة «ثَوْب»، ثمّ بطاقات جديدة للتقويم لا يلمسها الطفل قبله، ثمّ بطاقة ملاحظة المعلمة.',
    KSH, 'الشبكة والمسار وبطاقة الملاحظة لا تُقصّ، والباقي يُقصّ على الخطّ المتقطّع ويُغلَّف. وبطاقة التتبّع بالقلم من ملف <a href="assets/gq_center_lugha_writing.pdf">كتابة الأحرف الهجائية</a>.'],
  board('ب ث ت ث ب ت ت ث ب ث ت ث') + TORCH + road_('ث', 'أصفّ القطع على المسار من النقطة الحمراء، ثمّ أضع النقاط الثلاث') +
  quad(['<b>ث</b>', '<b>ب</b>', '<b>ت</b>', f'<img src="{W}thawb.jpg" alt="ثَوْب"><h2><em>ثَ</em>وْب</h2>']) + six('ت ث ب ث ب ت') +
  rasd(['يختار ث بين ب وت', 'ينطق ثَ', 'يضع ٣ نقاط فوق الجسم', 'يطابق ث بـ«ثَوْب»', 'يتتبّع المسار'], 'يُسجَّل مرّة واحدة بعد التطبيق الفردي، ولا يتحوّل المركز إلى اختبار.', LV))
