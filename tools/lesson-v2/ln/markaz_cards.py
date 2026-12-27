# -*- coding: utf-8 -*-
"""بطاقات مراكز «الليل والنهار» وأوراقها: python -X utf8 tools/lesson-v2/ln/markaz_cards.py
الأدوات والأنشطة من صفحات المراكز نفسها (tools/lesson-v2/src/ln-markaz-*.html)، والروابط تُكتب في المصدر ثمّ تُبنى الصفحة بـmarkaz_ln.py. عدّلي هنا لا في الناتج."""
import sys
sys.path[:0] = ['tools/lesson-v2/am']
import cardkit
from mathkit import *
NOW['unit'] = 'الليل والنهار'
S_ = (('print-mh', 'h1'), ('print-mm', 'q1'), ('print-mr', 'r1'), ('print-lm', 'l1')); cardkit.CSS += S_; cardkit.WSX = S_

# ───── الرياضيات ٢ · العددان ١١ و١٢: عدّ ومطابقة وبناء
subject('markaz-math', 'ln-markaz-math-lesson', 'مركز الرياضيات')
twin = lambda k, p='': sheet_('tw11 ' + k, f'<svg viewBox="-46 -72 92 100" role="img" aria-label="١١"><text text-anchor="middle">١١</text></svg>{p}')
cell = lambda b, k='': f'<div class="{k}">{b}</div>'
N12 = [cell(num(n)) for n in range(1, 13)]
cards('2', 'بطاقات العددين ١١ و١٢', ['ورقة الرقم ١١ توضع أسفل الصندوق الشفّاف وفيه الماء والصابون، ثمّ الرقم ١١ مفرّغًا يملؤه الطفل بالصلصال، ثمّ ١١ ورقة شجر تُخبّأ في الرمل ومعها بطاقة العدد، ثمّ لوح الأعداد من ١ إلى ١٢، ثمّ البطاقات البيضاء، ثمّ البطاقات الملوّنة للعدد ١٢.',
    'البطاقات بقدر خانات اللوح، فتوضع فوقها عند المطابقة. ولوح الأعداد وورقتا الرقم ١١ لا تُقصّ. تُغلَّف الأوراق كلّها لتحتمل الماء والرمل.'],
  twin('') + twin('ho1', '<p>أملأ الرقم بالصلصال، ثمّ أتتبّعه بإصبعي</p>') +
  sheet_('g12 lf', ''.join([cell(svg(PIC['ورقة شجر']))]*11) + cell('١١', 'nb')) + sheet_('g12 lwh', ''.join(N12)) +
  sheet_('g12', ''.join(N12[:11]) + cell('<img src="brand/logo-ghars.webp" alt="">')) + sheet_('g12 cl', ''.join([cell('١٢')]*12))) 
cnt = lambda x, n, o: f'<div class="ct"><div>{many(x, n, 6)}</div>' + ''.join(f'<span><b>{num(k)}</b><i></i></span>' for k in o) + '</div>'
ws('2', 'العددان ١١ و١٢', 'ورقة مركز الرياضيات: العددان ١١ و١٢. تُستعمل بعد البحث في الرمل والبناء بالمكعّبات، لا وحدها.', [
  ('كم عددها؟', 'أضع إصبعي على كلّ شيءٍ وأنا أعدّ، ثمّ ألوّن دائرة العدد.', '<div class="cts c2">' + cnt('ورقة شجر', 11, (12, 11)) + cnt('مكعّب', 12, (12, 11)) + '</div>'),
  ('ألوّن من الدوائر بقدر العدد', 'لا أزيد ولا أنقص.', '<div class="cb l2">' + ''.join(f'<div><b>{num(n)}</b>{dots(14, CO[0], "", 7, True)}</div>' for n in (11, 12)) + '</div>'),
  ('ما العدد الناقص؟', 'أعدّ مع المعلمة، ثمّ ألوّن الدائرة بجانب العدد الناقص.', seqn(('٨', '٩', '١٠', '؟', '١٢'), ('٧', '١١')))])
