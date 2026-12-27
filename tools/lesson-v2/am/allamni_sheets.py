# -*- coding: utf-8 -*-
"""أوراق عمل «علّمني ربي» في «أنا مخلوق»: python -X utf8 tools/lesson-v2/am/allamni_sheets.py
لا تُعمل ورقةٌ إلا لنشاطٍ يطلبها اللقاء نفسه. عدّلي هنا لا في الناتج."""
import sys
sys.path[:0] = ['tools/lesson-v2/am']
import cardkit
from cardkit import *
from cards_links import M as SRC
cardkit.WSX = (('print-ah', 'h1'),)
def sheet_link(f, t):   # رابط الورقة بعد رابط بطاقات اللقاء، في الناتج والمصدر
    s = 'ورقةٌ واحدة لكلّ طفل ↗'
    for p, k in ((f + '.html', 'print-link'), (f'{SRC}{f}.html', 'linkbtn')):
        h = open(p, encoding='utf-8', newline='').read()
        h = re.sub(rf'(?s)\r?\n?[ ]*<a class="{k}" href="{f}-print\.html".*?</a>', '', h)
        a = re.findall(rf'(?s)[ ]*<a class="{k}" href="{f}-cards\.html".*?</a>', h); assert len(a) == 1, (p, len(a))
        n = a[0].replace('-cards.html', '-print.html')
        n = re.sub(r'<b>.*?</b><small>.*?</small>', lambda _: f'<b>ورقة عمل «{t}»</b><small>{s}</small>', n) if k == 'print-link' else f'    <a class="linkbtn" href="{f}-print.html" target="_blank" rel="noopener" style="margin-top:10px"><i class="gi" data-i="طباعة / PDF" data-size="20"></i> ورقة عمل «{t}» — {s}</a>'
        h = h.replace(a[0], a[0] + ('\r\n' if '\r\n' in h else '\n') + n)
        open(p, 'w', encoding='utf-8', newline='').write(h)
im = lambda f, a: f'<img src="{f if "/" in f else W + f + ".jpg"}" alt="{a}">'
def join(A_, B_): return '<div class="zz ph"><div>' + ''.join(f'<span>{im(*x)}<i></i></span>' for x in A_) + '</div><div>' + ''.join(f'<span><i></i>{im(*x)}</span>' for x in B_) + '</div></div>'

# ───── ٦ · الله الهادي: «صِلْ الحيوان بمسكنه وطعامه»
subject('allamni', 'am-allamni-lesson', 'علّمني ربي')
ws('6', 'صِلْ الحيوان بمسكنه وطعامه', 'ورقة علّمني ربي ٦: الله الهادي، وهي ورقة النشاط المصاحب. تسأل المعلمة عند كلّ وصلة: «مَن الذي هدى العصفورَ لبناء عشّه؟» فيجيب الطفل: «اللهُ الهادي».', [
  ('أصل كلّ حيوانٍ بمسكنه', 'أتتبّع بإصبعي أوّلًا، ثمّ أصل بالقلم وأقول: اللهُ الهادي.', join((('taer', 'عصفور'), ('nahla', 'نحلة'), ('namla', 'نملة')), (('khaliyya', 'خليّة النحل'), ('naml-tall', 'مسكن النمل'), ('ush', 'عشّ العصفور')))),
  ('أصل كلّ حيوانٍ بطعامه', 'اللهُ الهادي هداه إلى طعامه.', join((('khayl', 'خيل'), ('taer', 'عصفور'), ('nahla', 'نحلة')), (('zahra', 'زهرة فيها الرحيق'), ('alaf', 'علف'), ('hubub', 'حبوب'))))])
sheet_link('am-allamni-lesson6', 'صِلْ الحيوان بمسكنه وطعامه')

# ───── ١٢ · التفكّر في البحار: «ورقة التصنيف»، وصورها في صفحةٍ ثانية تُقصّ
BINS = (('samaka', 'أسماك'), ('asdaf', 'أصداف ولؤلؤ'), ('murjan', 'طحالب وشعب مرجانيّة'))
ITEMS = (('samaka-zarqa', 'سمكة زرقاء'), ('sadafa', 'صدفة'), ('tahalib', 'طحالب'), ('luluah', 'لؤلؤة في صدفتها'), ('samaka-fiddiyya', 'سمكة فضّيّة'), ('murjan', 'شعب مرجانيّة'))
ws('12', 'التصنيف من البيئة البحرية', 'ورقة علّمني ربي ١٢: التفكّر في البحار، وهي ورقة النشاط المصاحب. يضع الطفل ما أخرجه من الوعاء في خانته، أو يلصق الصور من الصفحة الثانية. تسأل المعلمة عند كلّ عنصر: «من خلقه؟ ولماذا سخّره اللهُ لنا؟».', [
  ('أضع كلّ عنصرٍ في خانته', 'أسمّيه أوّلًا، ثمّ أضعه في خانته وأقول: سبحان الله الذي خلق البحرَ وسخّره لنا.', '<div class="bins">' + ''.join(f'<div>{im(*b)}<b>{b[1]}</b></div>' for b in BINS) + '</div>')])
p = 'am-allamni-lesson12-print.html'; h = open(p, encoding='utf-8').read()
h = h.replace('</main></body>', '</main><section class="sheet cuts"><p>تُقصّ الصور على الخطّ المتقطّع، ثمّ يلصقها الطفل في خاناتها. الصفحة تكفي طفلين.</p><div>' + ''.join(f'<span>{im(*x)}</span>' for x in ITEMS * 2) + '</div></section></body>')
open(p, 'w', encoding='utf-8', newline='\n').write(h)
sheet_link('am-allamni-lesson12', 'التصنيف من البيئة البحرية')
