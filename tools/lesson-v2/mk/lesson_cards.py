# -*- coding: utf-8 -*-
"""بطاقات لقاءات «نعمة المسكن»: python -X utf8 tools/lesson-v2/mk/lesson_cards.py
الأدوات من «قائمة تجهيز اللقاء» وخطوات اللقاء نفسها. أوراق الأركان mk-print-* وبطاقات المراكز لا تُكرَّر هنا."""
import sys
sys.path[:0] = ['tools/lesson-v2/am']
import cardkit
from countkit import *
from cards_links import only_cards
NOW['unit'] = 'نعمة المسكن'
cardkit.CSS += (('print-mm', 'q1'), ('print-lm', 'l1'), ('print-mf', 'f1'), ('print-my', 'y1'), ('print-mz', 'z1'))
A = 'units-art/ws-am/'

# ───── لساني ١ · شمس المواضع
subject('lisani', 'mk-lisani-lesson', 'لساني عربي')
def sun():   # ثلاثة أشعّةٍ كبيرة تتّسع للبطاقات، تُقرأ من اليمين
    o = ''.join(f'<path d="M105 52L{105+47*math.cos(math.radians(a)):.1f} {52+47*math.sin(math.radians(a)):.1f}" stroke="#F2C53D" stroke-width="5" stroke-linecap="round"/>' for a in range(-180, 1, 30))
    o += ''.join(f'<path d="M105 56L{x+7} 116H{x+54}Z" fill="#FBDD7E"/>' for x in (8, 74.5, 141)) + ''.join(f'<rect x="{x}" y="108" width="61" height="180" rx="8" fill="#FFF3CC" stroke="#D9A520" stroke-width="1"/><text class="tl" x="{x+30.5}" y="122" font-size="10.500" text-anchor="middle" style="fill:#7A5200">{p}</text>' for p, x in zip(POS, (141, 74.5, 8)))
    return page(o + '<circle cx="105" cy="52" r="36" fill="#F9D04A" stroke="#D9A520" stroke-width="1"/><text x="105" y="62" font-size="44" text-anchor="middle" fill="#4A3300">ش</text>')
wd = lambda w, f='': '<article>' + (f'<img src="{A}{f}.jpg" alt="{w}">' if f else '') + f'<h2>{w}</h2></article>'
T1 = 'بطاقات شمس المواضع لحرف الشين'
cards('1', T1, ['لوحة الشمس بأشعّتها الثلاثة، ثمّ بطاقة الحرف «شَ» الكبيرة، ثمّ بطاقات الكلمات «شكر، نشر، هرش، شُبّاك، فِراش، عُشّ» ومعها أشكال الشين الثلاثة.',
    'تُكبَّر لوحة الشمس عند الطباعة إلى مقاس A3 لتتّسع الأشعّة للبطاقات ولا تُقصّ، والباقي يُقصّ على الخطّ المتقطّع ويُغلَّف، فيضع الطفل الدائرة حول الشين بالقلم القابل للمسح.',
    'توضع أشكال الشين على الأشعّة عند الشرح أوّلًا، ثمّ تُرفع قبل فرز الكلمات. وتحديد الموضع على الورق في القسم الرابع من <a href="mk-lugha-sh-worksheet.html">ورقة عمل حرف الشين</a>.'],
  sun() + sheet_('one1', '<b>شَ</b>') + sheet_('g9 sn', wd('شكر') + wd('نشر') + wd('هرش') + wd('شُبّاك', 'nafitha') + wd('فِراش', 'firash') + wd('عُشّ', 'ush') + ''.join(f'<article><b>{x}</b></article>' for x in ('ـش', 'شـ', 'ـشـ'))))
only_cards('mk-lisani-lesson1', T1)

# ───── مهاراتي ١ · العدد ١٥: شريط الأعداد وحساء الخضار
subject('maharati', 'mk-maharati-lesson', 'مهاراتي')
VEG = {
 'الجزر': ''.join(f'<g transform="translate({x} 0) rotate({r} 50 80)"><path d="M41 32Q50 26 59 32L51 88Q50 91 49 88Z" fill="#E8873A"/><path d="M44 46H50M50 58H55M47 70H51" stroke="#C4661F" stroke-width="1.6" stroke-linecap="round"/><path d="M50 30Q42 20 41 8Q48 14 50 26Q50 12 54 4Q56 16 51 27Q56 16 62 12Q60 22 51 30Z" fill="#5E8F3A"/></g>' for x, r in ((-20, -8), (20, 8), (0, 0))),
 'الطماطم': ''.join(f'<circle cx="{x}" cy="{y}" r="21" fill="#D2402E"/><ellipse cx="{x-7}" cy="{y-7}" rx="5" ry="3.500" fill="#E8786A"/><path d="M{x} {y-15}l3 -5 -1 6 8 -1 -6 4 5 5 -8 -3 -1 7 -2 -7 -7 3 4 -6 -6 -3 8 0Z" fill="#4F7F33"/>' for x, y in ((50, 34), (28, 66), (72, 66))),
 'الشوفان': '<path d="M26 26H74L80 88Q50 94 20 88Z" fill="#D9B77E"/><path d="M26 26Q50 34 74 26L70 14Q50 20 30 14Z" fill="#C9A265"/><path d="M27 27Q50 35 73 27" fill="none" stroke="#8A6231" stroke-width="2.500"/><path d="M50 82V46" stroke="#8A6231" stroke-width="1.800"/>' + ''.join(f'<ellipse cx="{50+s*8}" cy="{y}" rx="6.500" ry="3" fill="#F3E3BD" stroke="#8A6231" stroke-width=".8" transform="rotate({s*-38} {50+s*8} {y})"/>' for y in (72, 62, 52) for s in (-1, 1)) + '<ellipse cx="50" cy="42" rx="3" ry="6.500" fill="#F3E3BD" stroke="#8A6231" stroke-width=".8"/>'}
coin = ''.join(f'<svg viewBox="0 0 30 30"><circle cx="15" cy="15" r="13.500" fill="#F4DD9A" stroke="#B98A2C" stroke-width="1.200"/><text x="15" y="21" font-size="17" text-anchor="middle" font-family="Amiri" font-weight="700" fill="#4A3300">١</text></svg>' for _ in range(5))
buy = lambda n: f'<svg class="vg" viewBox="0 0 100 96" role="img" aria-label="{n}">{VEG[n]}</svg><div><h2>{n}</h2><p>{coin}</p></div>'
QT = ((gr(5, 5, 5), G), (gr(5, 5, 4), U), (gr(4, 4, 4, 3), Y), (gr(4, 5, 4), G), (gr(3, 4, 5, 3), Y), (gr(5, 6, 5), U)); assert [len(q) for q, _ in QT] == [15, 14, 15, 13, 15, 16]
T2 = 'بطاقات العدد ١٥ وحساء الخضار'
cards('1', T2, ['بطاقات الأعداد ١–١٦ لشريط الأعداد، ثمّ بطاقتا الرمز ١٥ وبطاقتا الاسم، ثمّ مشتريات حساء الخضار: الجزر والطماطم والشوفان، وتحت كلٍّ منها خمسة ريالات، ثمّ لوح عشرة وخمسة، ثمّ بطاقات العدّ: في ثلاثٍ منها ١٥ بترتيبٍ مختلف، وفي الباقي ١٣ و١٤ و١٦، ثمّ بطاقة تتبّع الرمز ١٥.',
    'تُعلَّق بطاقات الأعداد في مستوى نظر الأطفال من اليمين، وتكون بطاقة ١٥ قابلةً للنزع. وفي القصّة يعدّ الأطفال ريالات المشتريات الثلاثة معًا حتى يصلوا إلى خمسة عشر.',
    'لوح عشرة وخمسة يُكبَّر إلى A3 إن كانت الكرات كبيرة، وتوضع بطاقة ١٥ في إطاره السفليّ. ولا يُقصّ هو ولا بطاقة التتبّع. والباقي يُقصّ على الخطّ المتقطّع ويُغلَّف.'],
  sheet_('g16 n16', ''.join(cell(num(n)) for n in range(1, 17))) + quad(['<b>١٥</b>', '<b>١٥</b>', '<h3>خمسة عشر</h3>', '<h3>خمسة عشر</h3>'], 'nm15') + rows3([buy(n) for n in VEG], 'buy') + tenand(5, 'وخمسة') +
  ''.join(sheet_('gb3', ''.join(ball(*q) for q in QT[i:i+3])) for i in (0, 3)) + sheet_('tr14', f'{tr("١٥", (-56, -80, 112, 96), 180)}<p>أتتبّع بإصبعي أوّلًا، ثمّ بالقلم</p>'))
only_cards('mk-maharati-lesson1', T2)
