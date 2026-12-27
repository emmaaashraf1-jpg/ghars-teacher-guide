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

# ───── الرياضيات ١ · العدد ١٠: العدد والمعدود (ورقة العمل ملفّ PDF قائم)
nb = lambda a, b: sheet_('nb2', ''.join(f'<div>{num(n)}</div>' for n in (a, b)))
cards('1', 'بطاقات العدد ١٠', ['بطاقة العدد ١٠ ونقطه، ثمّ لوح الخانات العشر: شيءٌ واحدٌ في كلّ خانة حتى تكتمل العشرة، ثمّ عشر نجومٍ تُعدّ ومعها بطاقة العدد، ثمّ بطاقات أعدادٍ قريبة من ٥ إلى ١٠ يختار الطفل منها ١٠.',
    'تُطبع لكلّ مجموعةٍ نسخةٌ من النجوم ولوح الخانات، وتكفي نسخةٌ واحدةٌ من بطاقات الأعداد. ولوح الخانات لا يُقصّ. ' + CUT],
  sheet_('ten', f'<div><b>١٠</b>{dots(10)}</div>') + sheet_('ty', '<i></i>'*10) +
  sheet_('g12', ''.join([cell(svg(PIC['نجمة']))]*10) + cell('١٠') + cell('<img src="brand/logo-ghars.webp" alt="">')) + nb(5, 6) + nb(7, 8) + nb(9, 10))

# ───── اللغة ١ · تشكيل الحروف والحركات بالصلصال (أوراق العمل ملفّات PDF قائمة)
subject('markaz-lugha', 'ln-markaz-lugha-lesson', 'مركز اللغة')
FAJR = '<svg class="fj" viewBox="0 0 400 300" role="img" aria-label="أفق الفجر قبل طلوع الشمس"><defs><linearGradient id="fj" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14203F"/><stop offset=".45" stop-color="#2F4A78"/><stop offset=".66" stop-color="#8FA9C6"/><stop offset=".76" stop-color="#F3E3C6"/><stop offset=".8" stop-color="#F6E9D2"/></linearGradient></defs><rect width="400" height="300" fill="url(#fj)"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="#fff" opacity=".85"/>' for x, y, q in ((52, 40, 1.8), (120, 74, 1.3), (188, 30, 1.6), (262, 62, 1.3), (330, 34, 1.9), (370, 92, 1.2), (30, 104, 1.2))) + '<path d="M0 236Q60 222 120 234T240 230 330 238 400 228V300H0Z" fill="#1B2A3A"/></svg>'
WEB.update({'شَمس': W + 'shams.jpg', 'قَمَر': W + 'qamar.jpg', 'لَيل': W + 'layl.jpg', 'نَهار': W + 'nahar.jpg'}); cardkit.SCENE += ('شَمس', 'قَمَر', 'لَيل', 'نَهار')
LT = {'أ': '-38 -100 76 112', 'ز': '-44 -62 88 100', 'ض': '-66 -68 132 116', 'ط': '-56 -74 112 100', 'ح': '-52 -58 104 116'}
hl = lambda l: sheet_('clay lc', f'<svg viewBox="{LT[l]}" role="img" aria-label="{l} مفرّغًا"><text text-anchor="middle">{l}</text></svg><p>أملأ الحرف بالصلصال، ثمّ أضع حركته</p>')
HR = (('الفتحة', 'فوق الحرف', 'M34 34 66 20'), ('الكسرة', 'تحت الحرف', 'M34 92 66 78'), ('الضمّة', 'فوق الحرف', 'M61 21C52 22 46 18 46 11 46 4 52 0 58 1 66 2 68 9 66 17 63 27 53 33 40 34'))
def hrk(n, d, q):   # الدائرة المتقطّعة مكان الحرف، والحركة في موضعها منه
    b = f'<path d="{q}" fill="none" stroke="{CO[0]}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    return f'<article><svg viewBox="-6 -12 112 116" role="img" aria-label="{n}"><circle cx="50" cy="56" r="15" fill="none" stroke="#B9AEA1" stroke-width="1.6" stroke-dasharray="4 3"/>{b}</svg><h2>{n}<small>{d}</small></h2></article>'
cards('1', 'بطاقات الحروف والحركات', ['خمسة حروفٍ كبيرة مفرّغة (أ · ز · ض · ط · ح) يبنيها الطفل بالصلصال، ثمّ بطاقات الحركات الثلاث، والدائرة المتقطّعة فيها مكان الحرف، ثمّ كلمات الختام من الوحدة: شمس، قمر، فجر، ليل، نهار.',
    'مع الكسرة تُكتب الهمزة تحت الألف: إِ. وأوراق الحروف لا تُقصّ، وتُغلَّف ليُرفع عنها الصلصال. ' + CUT],
  ''.join(hl(l) for l in LT) + sheet_('hr3', ''.join(hrk(*x) for x in HR)) +
  grid(3, 'pw hh uw', [f'<article class="c wd">{pic(w) if w in WEB else FAJR}<h2>{w}</h2></article>' for w in ('شَمس', 'قَمَر', 'فَجر', 'لَيل', 'نَهار')] + ['<div class="c e"><img src="brand/logo-ghars.webp" alt=""></div>']))

# ───── اللغة ٢ · التهجئة بالفتح وتحليل الكلمات (ورقة الإدراك وبطاقات التهجئة ملفّا PDF قائمان، ومنهما الكلمات الأربع)
petal = ''.join(f'<ellipse cx="50" cy="19" rx="15.500" ry="18" transform="rotate({k*45} 50 50)" fill="#E3EBA0" stroke="{CO[1]}" stroke-width="1"/>' for k in range(8))
flw = lambda l: cell(f'<svg class="fw" viewBox="0 0 100 100" role="img" aria-label="{l}">{petal}<circle cx="50" cy="50" r="30" fill="#fff" stroke="{CO[1]}" stroke-width="1"/></svg><b>{l}</b>')
strip = lambda w: f'<article><h2>{w}</h2><div><i></i><i></i><i></i></div></article>'
W4 = (('كَسَبَ', 'كَ سَ بَ'), ('خَرَجَ', 'خَ رَ جَ'), ('دَخَلَ', 'دَ خَ لَ'), ('رَضِيَ', 'رَ ضِ يَ'))
cards('2', 'بطاقات الزهرات وتحليل الكلمات', ['زهراتٌ بالفتح توضع واحدةٌ في كلّ ظرف، ثمّ زهراتٌ بالحركات الثلاث، ثمّ أربع كلماتٍ تحت كلٍّ منها ثلاث خانات، ثمّ بطاقات حروفها يرتّبها الطفل في الخانات من اليمين.',
    'كلمة «رَضِيَ» في وسطها كسرة، فتُؤخَّر لمن أتقن الكلمات الثلاث الأولى. وصور كلمات الوحدة في <a href="ln-markaz-lugha-lesson1-cards.html">بطاقات الحروف والحركات</a>. ' + CUT],
  sheet_('g12 fl', ''.join(flw(l) for l in 'بَ تَ جَ أَ خَ دَ رَ زَ سَ فَ كَ لَ'.split())) + sheet_('g12 fl', ''.join(flw(l) for l in 'بَ بِ بُ تَ تِ تُ جَ جِ جُ زَ زِ زُ'.split())) +
  ''.join(sheet_('an2', ''.join(strip(w) for w, _ in W4[i:i+2])) for i in (0, 2)) + sheet_('g12 lt', ''.join(cell(l) for _, q in W4 for l in q.split())))
