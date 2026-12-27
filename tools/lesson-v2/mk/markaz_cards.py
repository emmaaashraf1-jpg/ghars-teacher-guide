# -*- coding: utf-8 -*-
"""بطاقات مراكز «نعمة المسكن»: python -X utf8 tools/lesson-v2/mk/markaz_cards.py
الأدوات والأنشطة من صفحات المراكز نفسها (tools/lesson-v2/src/mk-markaz-*.html). عدّلي هنا لا في الناتج.
ما كان له ملفّ قائم (أوراق العمل mk-math-* وmk-lugha-*، وبطاقات الأركان mk-print-*) لا يُكرَّر هنا."""
import sys
sys.path[:0] = ['tools/lesson-v2/am']
import cardkit
from markazkit import *
NOW['unit'] = 'نعمة المسكن'
cardkit.CSS += (('print-mm', 'q1'), ('print-lm', 'l1'), ('print-mf', 'f1'), ('print-mc', 'c1'))
A = 'units-art/ws-am/'; im = lambda f, a: f'<img src="{f}" alt="{a}">'

# ───── اللغة: ما يتكرّر في المركزين
subject('markaz-lugha', 'mk-markaz-lugha-lesson', 'مركز اللغة')
IMG = {'شُبّاك': 'nafitha', 'فِراش': 'firash', 'عُشّ': 'ush', 'تَنُّور': 'tannur', 'هَدِيَّة': None}
pw_ = lambda w, h: im(A + IMG[w] + '.jpg' if IMG[w] else 'assets/cards/family-gift.jpg', w) + f'<h2>{h}</h2>'
sort_ = lambda l: sheet_('srt', f'<div><h3>{l}</h3></div><div class="o"><h3>حروف أخرى</h3></div>')   # شبكة فرز لحرفٍ واحد
forms = lambda F_: six_([x for p, f in zip(POS, F_) for x in (f'<h3>{p}</h3>', f'<b>{f}</b>')], 'po')

# ───── اللغة ١ · الشين
cards('1', 'بطاقات حرف الشين (ش) ومواضعه', ['بطاقات الفرز: ١٢ حرفًا، منها ٥ ش، ثمّ شبكة الفرز، ثمّ مسار الشين الكبير، ثمّ شكل الشين في مواضعه الثلاثة، ثمّ بطاقات «شُبّاك، فِراش، عُشّ» المصوّرة، ثمّ بطاقات جديدة للتقويم لا يلمسها الطفل قبله، ثمّ جدول الرصد.',
    'تُكبَّر شبكة الفرز عند الطباعة إلى مقاس A3 لتتّسع للبطاقات. الشبكة والمسار وجدول الرصد لا تُقصّ، والباقي يُقصّ على الخطّ المتقطّع ويُغلَّف. وبطاقة التتبّع بالقلم من ملف <a href="assets/mk-lugha-sh-tracing.pdf">التدرّب على كتابة حرف الشين</a>.'],
  sheet_('g12 frz', ''.join(cell(l) for l in 'ش ب ش ث ن ش س د ش ت ش ث'.split())) + sort_('<b>ش</b>') + road_('ش', 'أصفّ القطع على المسار من النقطة الحمراء، ثمّ أضع النقاط الثلاث') + forms(('شـ', 'ـشـ', 'ـش')) +
  rows3([pw_('شُبّاك', '<em>شُ</em>بّاك'), pw_('فِراش', 'فِرا<em>ش</em>'), pw_('عُشّ', 'عُ<em>شّ</em>')], 'mk') + six('ث ش س ش ش ن') +
  rasd(['يميّز ش بعلامته بين حروف مشابهة', 'ينطق صوته قريبًا من النموذج', 'يضع نقاط الشين الثلاث', 'يطابقه بكلمته من المسكن', 'يتتبّع مساره في اتجاهه الصحيح'], NOTE, LV))

# ───── اللغة ٢ · التاء والهاء
cards('2', 'بطاقات التاء (ت) والهاء (هـ)', ['بطاقات الفرز: ١٢ حرفًا، منها ٤ ت و٤ هـ، ثمّ شبكتا الفرز، ثمّ مسار التاء ومسار الهاء، ثمّ شكل كلّ حرفٍ في مواضعه الثلاثة، ثمّ بطاقتا «تَنُّور» و«هَدِيَّة» المصوّرتان، ثمّ بطاقات جديدة للتقويم لا يلمسها الطفل قبله، ثمّ جدول الرصد.',
    'تُكبَّر شبكتا الفرز عند الطباعة إلى مقاس A3 لتتّسعا للبطاقات. الشبكتان والمساران وجدول الرصد لا تُقصّ، والباقي يُقصّ على الخطّ المتقطّع ويُغلَّف. وبطاقة تتبّع الهاء بالقلم من ملف <a href="assets/mk-lugha-ha-tracing.pdf">التدرّب على كتابة حرف الهاء</a>.'],
  sheet_('g12 frz', ''.join(cell(l) for l in 'ت هـ ب هـ ت ث ن ت هـ هـ د ت'.split())) + sort_('<b>ت</b>') + sort_('<b>هـ</b>') +
  road_('ت', 'أصفّ القطع على المسار من النقطة الحمراء، ثمّ أضع النقطتين') + road_('ه', 'أصفّ القطع على المسار من النقطة الحمراء، والهاء بلا نقاط') + forms(('تـ', 'ـتـ', 'ـت')) + forms(('هـ', 'ـهـ', 'ـه')) +
  quad(['<b>ت</b>', pw_('تَنُّور', '<em>تَـ</em>نُّور'), '<b>هـ</b>', pw_('هَدِيَّة', '<em>هَـ</em>دِيَّة')], 'kl') + six('ث ت هـ ب ت هـ') +
  rasd(['يميّز ت وهـ بالعلامة بين حروف مشابهة', 'ينطق الصوت قريبًا من النموذج', 'يضع نقطتَي التاء ويترك الهاء بلا نقاط', 'يطابق كلّ حرف بكلمته من المسكن', 'يتتبّع المسار في اتجاهه الصحيح'], NOTE, LV))

# ───── الرياضيات ١ · العدد ١٥
subject('markaz-math', 'mk-markaz-math-lesson', 'مركز الرياضيات')
cards('1', 'بطاقات العدد ١٥ ولوحاته', ['خمس عشرة حلقةً مرقّمة للوحة خيط التسلسل، ثمّ شريط الأعداد ١–١٥ (نسختان، تُلصق كلّ ثلاث قطعٍ متتابعة)، ثمّ البطاقات المنفصلة للأعداد، ثمّ بطاقتا الرمز ١٥ وبطاقتا الاسم، ثمّ بطاقتا البحث (في كلٍّ منهما ٥ صور للرمز ١٥ بألوانٍ مختلفة)، ثمّ لوحة إطار العشرة والخمس، ثمّ جدول الرصد.',
    'تُثقب كلّ حلقةٍ عند الدائرة الرماديّة ويمرّ فيها الخيط. بطاقتا البحث ولوحة الإطار وجدول الرصد لا تُقصّ. والنقود والحصّالة في ملف <a href="assets/mk-math15-hasala.pdf">حصّالتي</a>، وتتبّع العدد في ملف <a href="assets/mk-math15-tracing.pdf">أكتب العدد ١٥</a>.'],
  rings(range(1, 10)) + rings(range(10, 16)) + sheet_('stp fv', ''.join('<div>' + ''.join(f'<b>{num(n)}</b>' for n in range(a, a + 5)) + '</div>' for _ in range(2) for a in (1, 6, 11))) +
  sheet_('g16 nm', ''.join(cell(num(n)) for n in range(1, 16)) + cell('<img src="brand/logo-ghars.webp" alt="">')) + quad(['<b>١٥</b>', '<b>١٥</b>', '<h3>أربعة عشر</h3>', '<h3>خمسة عشر</h3>'], 'nm5') +
  srch((15, 12, 5, 1, 15, 13, 10, 15, 14, 15, 13, 15), 2) + srch((13, 15, 1, 15, 14, 5, 12, 15, 10, 15, 15, 1), 3) + sheet_('tf2 fv', '<div>' + '<i></i>'*10 + '</div><div>' + '<i></i>'*5 + '</div>') +
  rasd(['يضع ١٥ بعد ١٤', 'يميّز ١٥ مع تغيّر اللون والموضع', 'يعدّ ١٥ واحدًا لواحد', 'يبني ١٥ من عشرة وخمس', 'يطابق الرمز والكمية والاسم'], 'يُسجَّل بعد التطبيق الفردي، ولا يتحوّل المركز إلى اختبار.', LV))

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
