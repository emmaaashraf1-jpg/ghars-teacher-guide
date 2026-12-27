# -*- coding: utf-8 -*-
"""بطاقات مركز الرياضيات في «أنا مؤمن» وأوراقه: python -X utf8 tools/lesson-v2/amn/markaz_math_cards.py
الأدوات والمعايير من صفحتَي المركز نفسهما (tools/lesson-v2/src/amn-markaz-math-lesson*.html). عدّلي هنا لا في الناتج."""
import sys, math
sys.path[:0] = ['tools/lesson-v2/am', 'tools/lesson-v2/amn']
import cardkit
from solids import *
subject('markaz-math', 'amn-markaz-math-lesson', 'مركز الرياضيات'); NOW['unit'] = 'أنا مؤمن'
S_ = (('print-mh', 'h1'), ('print-mm', 'q1'), ('print-mq', 'q1'), ('print-mr', 'r1')); cardkit.CSS += S_; cardkit.WSX = S_
star = 'M' + 'L'.join(f'{50+(42 if i % 2 == 0 else 18)*math.sin(i*math.pi/5):.1f} {52-(42 if i % 2 == 0 else 18)*math.cos(i*math.pi/5):.1f}' for i in range(10)) + 'Z'
PIC.update({'نجمة': f'<path d="{star}" fill="{Y}" stroke="{Y}" stroke-width="5" stroke-linejoin="round"/>',
  'ورقة شجر': p('M50 8C84 30 82 66 50 84 18 66 16 30 50 8Z', G) + ln('M50 24V94M50 46 66 36M50 46 34 36M50 62 66 52M50 62 34 52', '#456C48', 3),
  'خرزة': c(50, 50, 38, U) + c(50, 50, 12, '#fff') + '<path d="M24 40A28 28 0 0 1 42 23" stroke="#fff" stroke-opacity=".6" stroke-width="6" fill="none" stroke-linecap="round"/>',
  'حصاة': p('M14 58C10 34 32 20 54 22 80 24 92 42 88 60 84 80 60 84 42 82 26 80 16 74 14 58Z', '#B58E6A') + p('M28 44C34 32 48 29 58 31 46 34 38 40 34 50Z', '#D8BC9C'),
  'غطاء': ''.join(f'<rect x="46" y="6" width="8" height="14" rx="3" fill="{R}" transform="rotate({k*20} 50 50)"/>' for k in range(18)) + c(50, 50, 38, R) + '<circle cx="50" cy="50" r="26" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="4"/>'})

# ───── ١ · عدّ المعدودات ومطابقتها بالأعداد
SETS = (('نجمة', 5), ('برتقالة', 6), ('ورقة شجر', 7), ('خرزة', 8), ('حصاة', 9), ('غطاء', 10))
PER = {5: 3, 6: 3, 7: 4, 8: 4, 9: 5, 10: 5}
nc = lambda a, b: sheet_('nb2', ''.join(f'<div>{num(n)}</div>' for n in (a, b)))
frame = sheet_('fr2', '<div><i></i></div>'*2)
tray = sheet_('ty', '<i></i>'*10)
cards('1', 'بطاقات الأعداد والمجموعات المصوّرة', ['بطاقات الأعداد من ٥ إلى ١٠ لسلال المركز، ثمّ ستّ بطاقاتٍ مصوّرة للمطابقة البصريّة، ثمّ بطاقتان فارغتان يكوّن عليهما الطفل مجموعته، ثمّ ورقة الخانات العشر لمن يتخطّى في العدّ: شيءٌ واحدٌ في كلّ خانة، ثمّ جدول الرصد.', 'ورقة الخانات لا تُقصّ. ' + CUT],
  nc(5, 6) + nc(7, 8) + nc(9, 10) + grid(3, 'pw mh pk6', [f'<article class="c">{many(x, n, PER[n])}</article>' for x, n in SETS]) + frame + tray +
  rasd(('العدّ', 'المطابقة', 'التكوين'), 'العدّ: من ٥ إلى ١٠ عدًّا صحيحًا دون تخطٍّ أو تكرار. المطابقة: يختار بطاقة العدد. التكوين: يُحضر عددًا مطلوبًا.', 'مستقلًّا · بمساعدة · لم يطابق'))
def cnt(x, n, o): return f'<div class="ct"><div>{many(x, n, PER[n])}</div>' + ''.join(f'<span><b>{num(k)}</b><i></i></span>' for k in o) + '</div>'
ws('1', 'أعدّ وأطابق', 'ورقة مركز الرياضيات ١: عدّ المعدودات ومطابقتها بالأعداد. تُستعمل بعد عدّ مجموعات السلال، وليس فيها كتابةُ أرقام.', [
  ('كم عددها؟', 'أضع إصبعي على كلّ شيءٍ وأنا أعدّ، ثمّ ألوّن دائرة العدد.', '<div class="cts">' + cnt('نجمة', 5, (6, 5)) + cnt('ورقة شجر', 7, (7, 9)) + cnt('خرزة', 8, (6, 8)) + '</div>'),
  ('أصل العدد بمجموعته', 'أعدّ أوّلًا، ثمّ أصل.', link((6, 9, 10), (9, 10, 6), lambda n: dots(n, CO[0]))),
  ('أكوّن مجموعةً بالعدد المطلوب', 'ألوّن من الدوائر بقدر العدد، لا أزيد ولا أنقص.', '<div class="cb">' + ''.join(f'<div><b>{num(n)}</b>{dots(10, CO[0], "", 10, True)}</div>' for n in (7, 9)) + '</div>')])

# ───── ٢ · فرز المجسّمات ثلاثية الأبعاد
G4_ = ('مكعّب', 'هرم', 'مخروط', 'كرة')
def pent(x, y, q, a=0): return 'M' + 'L'.join(f'{x+q*math.sin(math.radians(a+72*i)):.1f} {y-q*math.cos(math.radians(a+72*i)):.1f}' for i in range(5)) + 'Z'
PIC.update({'كرة قدم': '<defs><clipPath id="fb"><circle cx="50" cy="50" r="42"/></clipPath></defs>' + c(50, 50, 42, '#FBF8F2') + '<g clip-path="url(#fb)">' + ''.join(ln(f'M{50+15*math.sin(math.radians(72*i)):.1f} {50-15*math.cos(math.radians(72*i)):.1f}L{50+30*math.sin(math.radians(72*i)):.1f} {50-30*math.cos(math.radians(72*i)):.1f}', K, 2.2) for i in range(5)) + ''.join(p(pent(50+42*math.sin(math.radians(72*i)), 50-42*math.cos(math.radians(72*i)), 14, 72*i+180), K) for i in range(5)) + p(pent(50, 50, 15), K) + f'</g><circle cx="50" cy="50" r="42" fill="none" stroke="{K}" stroke-width="2"/>',
  'قبّعة': p('M50 10 94 74A44 12 0 0 1 6 74Z', '#E2BE7F') + p('M50 10 94 74A44 12 0 0 1 58 85.800Z', '#C99C55') + ln('M36 31Q50 36 64 31M23 50Q50 60 77 50M12 66Q50 80 88 66', '#A97B3B', 1.8)})
THG = (('كرة قدم', 'كرة قدم'), ('برتقالة', 'برتقالة'), ('صندوق', 'صندوق'), ('هديّة', 'علبة'), ('قبّعة', 'قبّعة'), ('قمع المرور', 'قمع المرور'), ('خيمة', 'خيمة'), ('سقف هرميّ', 'سقفٌ هرميّ'))
cards('2', 'بطاقات أوعية الفرز والمطابقة', ['أربع بطاقاتٍ كبيرة تُلصق على أوعية الفرز، على كلٍّ صورةُ المجسّم واسمُه، ثمّ ثماني بطاقاتٍ لأشياء من البيئة تُطابَق بالمجسّمات (اثنتان لكلّ مجسّم)، ثمّ جدول الرصد.', 'يتحسّس الطفل المجسّم الحقيقيّ أوّلًا، ثمّ يختار بطاقته. ' + CUT],
  ''.join(sheet_('vs2', ''.join(f'<div>{S3(n)}<b>{n}</b></div>' for n in q)) for q in (G4_[:2], G4_[2:])) + grid(4, 'pw mh ob o4', [f'<article class="c">{pic(x)}<h2>{a}</h2></article>' for x, a in THG]) +
  rasd(('التمييز', 'الفرز', 'المطابقة'), 'التمييز: يسمّي المجسّمات الأربعة. الفرز: يضعها في أوعيتها. المطابقة: يختار لكلّ مجسّمٍ شيئًا يشبهه من بيئته.', 'مستقلًّا · بمساعدة · لم يميّز'))
ws('2', 'أفرز المجسّمات', 'ورقة مركز الرياضيات ٢: فرز المجسّمات ثلاثية الأبعاد. تُستعمل بعد فرز المجسّمات الحقيقيّة في أوعيتها.', [
  ('ألوّن كلّ مجسّمٍ بلونه', '', '<div class="k6 fz"><div class="ky6">' + ''.join(f'<span>{S3(n)}{n}</span>' for n in G4_) + '</div><div class="mx">' + ''.join(S3(n, 0) for n in ('كرة', 'هرم', 'مكعّب', 'مخروط', 'مكعّب', 'كرة', 'مخروط', 'هرم')) + '</div></div>'),
  ('أصل كلّ شيءٍ بما يشبهه', '', '<div class="zz"><div>' + ''.join(f'<span>{pic(x)}<i></i></span>' for x in ('قبّعة', 'كرة قدم', 'هديّة', 'خيمة')) + '</div><div>' + ''.join(f'<span><i></i>{S3(n)}</span>' for n in ('مكعّب', 'مخروط', 'هرم', 'كرة')) + '</div></div>'),
  ('أيّها يتدحرج؟', 'أجرّب بالمجسّمات الحقيقيّة، ثمّ ألوّن الدائرة.', '<div class="pcs few" style="--n:3">' + ''.join(f'<span>{S3(n)}<i></i></span>' for n in ('مكعّب', 'كرة', 'هرم')) + '</div>')])
