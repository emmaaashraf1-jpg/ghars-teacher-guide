# -*- coding: utf-8 -*-
"""بطاقات مراكز «نعمة المسكن»: python -X utf8 tools/lesson-v2/mk/markaz_cards.py
الأدوات والأنشطة من صفحات المراكز نفسها (tools/lesson-v2/src/mk-markaz-*.html). عدّلي هنا لا في الناتج.
ما كان له ملفّ قائم (أوراق العمل mk-math-* وmk-lugha-*، وبطاقات الأركان mk-print-*) لا يُكرَّر هنا."""
import sys
sys.path[:0] = ['tools/lesson-v2/am']
import cardkit
from mathkit import *
NOW['unit'] = 'نعمة المسكن'
cardkit.CSS += (('print-mm', 'q1'), ('print-lm', 'l1'), ('print-mf', 'f1'), ('print-mc', 'c1'))
LV = 'م = مستقل · ت = بتلميح · س = بمساعدة مباشرة'
A = 'units-art/ws-am/'; im = lambda f, a: f'<img src="{f}" alt="{a}">'

# ───── الرياضيات ٢ · الساعة وروتين اليوم
subject('markaz-math', 'mk-markaz-math-lesson', 'مركز الرياضيات')
at = lambda cx, cy, R_, d: (cx + R_*math.sin(math.radians(d)), cy - R_*math.cos(math.radians(d)))   # الزاوية من موضع ١٢ مع اتّجاه العقارب
def quarter(L_):   # ربع القرص بثلاثة مواضع فارغة، وتحته أرقامه الثلاثة؛ الأرباع متطابقة فتُجمع بالتدوير
    X, Y_, R_ = 8, 204, 194; a, b = at(X, Y_, 120, 22), at(X, Y_, 120, 66)
    return page(f'<path d="M{X} {Y_}V{Y_-R_}A{R_} {R_} 0 0 1 {X+R_} {Y_}Z" fill="#FBF3EC" stroke="#B9AEA1" stroke-width=".4"/><path d="M{X} {Y_-R_+3}A{R_-3} {R_-3} 0 0 1 {X+R_-3} {Y_}" fill="none" stroke="{CO[0]}" stroke-width="3"/>' +
        ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="22" fill="#fff" stroke="{CO[0]}" stroke-width=".7" stroke-dasharray="2.6 2"/>' for x, y in (at(X, Y_, 160, d) for d in (15, 45, 75))) +
        f'<path d="M{a[0]:.1f} {a[1]:.1f}A120 120 0 0 1 {b[0]:.1f} {b[1]:.1f}" fill="none" stroke="{CO[0]}" stroke-width="1.6" opacity=".55"/><path d="M-5-4.5 5 0-5 4.5Z" fill="{CO[0]}" opacity=".55" transform="translate({b[0]:.1f} {b[1]:.1f}) rotate(67)"/><path d="M{X} {Y_-4}A4 4 0 0 1 {X+4} {Y_}" fill="none" stroke="{CO[0]}" stroke-width=".6"/>' +
        ''.join(f'<circle cx="{x}" cy="250" r="20.5" fill="#fff" stroke="#B9AEA1" stroke-width=".4" stroke-dasharray="2 1.4"/><text x="{x}" y="259" text-anchor="middle" font-family="Amiri" font-weight="700" font-size="27" fill="{CO[0]}">{num(n)}</text>' for x, n in zip((168, 105, 42), L_)))
def hand(x, y, L_, w, f, t, s=1):   # عقربٌ رأسه إلى أعلى، ومحوره في (x، y)
    h = w/2; return f'<g transform="translate({x} {y}) scale({s})"><path d="M{-h} 9V{-L_+w*1.1}L0 {-L_}L{h} {-L_+w*1.1}V9a{h} {h} 0 0 1 {-w} 0Z" fill="{f}"/><circle r="{w*.17}" fill="#fff"/>' + (f'<text transform="translate({w*.17} {-L_*.48}) rotate(-90)" text-anchor="middle" font-family="AlAwwal" font-weight="700" font-size="{w*.52}" fill="#fff">{t}</text>' if t else '') + '</g>'
H1, H2 = '#B5311A', '#3F6F80'
def model():   # نموذجٌ كامل لمن يحتاج دعمًا
    n = ''.join(f'<text x="{x:.1f}" y="{y+8:.1f}" text-anchor="middle" font-family="Amiri" font-weight="700" font-size="25" fill="{CO[0]}">{num(k)}</text>' for k in range(1, 13) for x, y in (at(105, 148, 76, 30*k),))
    return page(f'<circle cx="105" cy="148" r="94" fill="#FBF3EC" stroke="{CO[0]}" stroke-width="4"/>{n}<g transform="rotate(210 105 148)">{hand(105, 148, 42, 10, H1, "")}</g>{hand(105, 148, 60, 6.5, H2, "")}<circle cx="105" cy="148" r="2.4" fill="#fff"/>')
DAY = (('يوقظنا الله', A + 'ghurfat-nawm.jpg'), ('فطور', A + 'fatoor.jpg'), ('لعب وتعلّم', A + 'mukaabat.jpg'), ('غداء', A + 'ghadaa.jpg'), ('صلاة', 'assets/cards/ln-a3-sajjada.jpg'), ('نوم', 'assets/cards/mk-act-sleep.jpg'))
TIME = (('صباح', 'sabah'), ('ظهر', 'zuhr'), ('مساء', 'masaa'), ('ليل', 'layl'))
arw = lambda k: f'<svg class="aw" viewBox="0 0 100 60" aria-hidden="true"><path d="M96 30 60 4V20H6V40H60V56Z"{" transform=" + chr(34) + "rotate(180 50 30)" + chr(34) if k else ""}/></svg>'
cards('2', 'قرص الساعة وبطاقات يومي', ['قرص الساعة في أربع صفحات: في كلّ صفحة ربع القرص بمواضعه الفارغة، وتحته ثلاثة من أرقامه. ثمّ العقربان، ثمّ ساعة كاملة نموذجًا لمن يحتاج دعمًا، ثمّ بطاقات اليوم الستّ، ثمّ لوحة الأوقات الأربعة، ثمّ بطاقتا «قبل» و«بعد»، ثمّ بطاقة ملاحظة المعلمة.',
    'تُدوَّر الأرباع وتُلصق على كرتون فيصير القرص نحو ٣٩سم، ويُثبَّت العقربان في وسطه بمشبكٍ دوّار. ولوحة الأوقات تُطبع A3 لتسع البطاقات. والصلاة خمسٌ في اليوم، فتُقبل بطاقتها في كلّ وقتٍ من أوقاتها على اللوحة.'],
  ''.join(quarter(L_) for L_ in ((12, 1, 2), (3, 4, 5), (6, 7, 8), (9, 10, 11))) +
  page(hand(145, 215, 92, 26, H1, 'الساعات') + hand(65, 215, 138, 17, H2, 'الدقائق')) + model() +
  sheet_('q6 dy', ''.join(f'<article>{im(f, t)}<h3>{t}</h3></article>' for t, f in DAY)) +
  sheet_('q4 tb', ''.join(f'<article>{im(A + f + ".jpg", t)}<h3>{t}</h3></article>' for t, f in TIME)) +
  sheet_('hd2 qb', f'<article><h3>قبل</h3>{arw(0)}</article><article><h3>بعد</h3>{arw(1)}</article>') +
  rasd(['يرتّب أرقام ١–١٢ حول الساعة في اتجاهٍ واحد', 'يميّز العقرب الصغير من الكبير', 'يرتّب روتين اليوم بالتسلسل الصحيح', 'يطابق النشاط بوقته', 'يستعمل «قبل/بعد» صحيحًا'], 'يُسجَّل بعد التطبيق الفردي، ولا يتحوّل المركز إلى اختبار.', LV))
