# -*- coding: utf-8 -*-
"""بطاقات مراكز «نعمة العائلة»: python -X utf8 tools/lesson-v2/fam/markaz_cards.py
الأدوات والأنشطة من صفحات المراكز نفسها (tools/lesson-v2/src/markaz-*.html)، والروابط تُكتب في المصدر ثمّ تُبنى الصفحة بـmarkaz_fam.py. عدّلي هنا لا في الناتج.
ما كان له ملفّ قائم (أوراق العمل، وكتابة الأحرف، وبطاقات الأركان fam-print-*) لا يُكرَّر هنا."""
import sys, math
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

# ───── رسوم كلماتٍ لا صورة لها عندنا
DRAW = {
 'وَتَد': '<path d="M40 14H60L57 74 50 94 43 74Z" fill="#B98247"/><path d="M50 14H60L57 74 50 94Z" fill="#9C6A36"/><rect x="35" y="8" width="30" height="9" rx="3" fill="#8A5A2B"/><path d="M41 30H59M41.500 36H58.500" stroke="#EADBC0" stroke-width="3"/><path d="M58 33Q76 26 96 8" stroke="#CBB68F" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M4 78Q28 70 50 76T96 76V92Q50 100 4 92Z" fill="#A9C27B"/>',
 'مَوْز': '<path d="M52 12C46 40 32 58 10 68c-3 2-2 6 2 7 32 6 58-18 52-60Z" fill="#F2C53D"/><path d="M56 12C58 44 48 66 28 80c-3 3 0 7 4 6C64 80 80 50 68 13Z" fill="#F7D65A"/><path d="M62 12C72 44 70 68 56 86c-2 4 2 7 6 4C88 72 92 40 72 11Z" fill="#EDB92E"/><path d="M50 5H70L74 16Q62 20 50 15Z" fill="#7A5A2B"/>',
 'دَلْو': '<path d="M18 34C18 0 82 0 82 34" fill="none" stroke="#7C8A94" stroke-width="4"/><path d="M14 34H86L76 88Q50 97 24 88Z" fill="#4F9BB5"/><path d="M60 34H86L76 88Q68 91 60 92Z" fill="#3E839B"/><ellipse cx="50" cy="34" rx="36" ry="8" fill="#2F6A7E"/><ellipse cx="50" cy="36" rx="31" ry="5" fill="#BFE3EE"/>',
 'شَمْعَة': '<path d="M50 6C62 20 62 34 50 36 38 34 38 20 50 6Z" fill="#F39A2D"/><path d="M50 17C56 25 56 32 50 33 44 32 44 25 50 17Z" fill="#FBE08A"/><path d="M50 33V44" stroke="#4A3A2C" stroke-width="2.4"/><rect x="38" y="42" width="24" height="42" rx="3" fill="#FFF6E2" stroke="#E4D3B2"/><path d="M38 50Q42 58 45 48T52 52 62 47V44Q50 38 38 44Z" fill="#F4E4C1"/><path d="M22 82H78L70 93H30Z" fill="#B98247"/>',
 'حَدِيث': '<path d="M16 10H76a6 6 0 0 1 6 6V90H22a8 8 0 0 1-8-8V12Z" fill="#2E6B57"/><path d="M22 78H82V90H22a6 6 0 0 1 0-12Z" fill="#F6EFDD"/><path d="M24 82H82M24 86H82" stroke="#D8CBAA" stroke-width="1"/><rect x="24" y="18" width="50" height="52" rx="3" fill="none" stroke="#D9B35A" stroke-width="2"/><text x="49" y="50" font-size="17" text-anchor="middle" fill="#F3DFA9" style="font-family:Amiri,serif;font-weight:700">الحديث</text>'}
IMG = {'ثَوْب': 'thawb', 'وَرَقَة': 'waraqa', 'وَرْدَة': 'zahra', 'شَمْس': 'shams', 'شَجَرَة': 'shajara'}
leaf2 = f'<span class="tw">' + f'<img src="{W}waraqa.jpg" alt="">'*2 + '</span>'
im = lambda w: leaf2 if w == 'مِثْل' else svg(DRAW[w], '', w) if w in DRAW else f'<img src="{W}{IMG[w]}.jpg" alt="{w}">'
six_ = lambda C, k='': sheet_('q6 ' + k, ''.join(f'<article>{x}</article>' for x in C))
pw_ = lambda w, h=None: im(w) + f'<h2>{h or w}</h2>'
rows3 = lambda C, k='': sheet_('w3 ' + k, ''.join(f'<article>{x}</article>' for x in C))
POS = ('أوّل الكلمة', 'وسط الكلمة', 'آخر الكلمة')
NOTE = 'يُسجَّل مرّة واحدة بعد التطبيق الفردي، ولا يتحوّل المركز إلى اختبار.'; NOTE2 = 'يُسجَّل مرّة واحدة في بطاقة الملاحظة، ولا يتحوّل المركز إلى اختبار.'
WR = 'وبطاقة التتبّع بالقلم من ملف <a href="assets/gq_center_lugha_writing.pdf">كتابة الأحرف الهجائية</a>.'
PATH['و'] = ('-42 -60 84 96', ('M18,-14 C-2,-8 -12,-22 -4,-36 C6,-52 28,-44 28,-22 C28,8 8,26 -28,24',), ((-6.6, -28.8, -82), (28, -19.8, 92), (-4.1, 21.9, 165)), ((18, -14),), ())
PATH['ش'] = ('-70 -98 144 146', ('M62,-30 C64,-12 60,0 50,0 C40,0 37,-10 37,-26 C37,-8 32,0 23,0 C13,0 10,-10 10,-26 C12,10 6,34 -24,34 C-52,34 -58,16 -52,-8',), ((53.5, -.6, 161), (33.7, -6.9, 117), (10.3, -18.1, 89), (-8.8, 31.2, 157), (-53.5, 14.5, -101)), ((62, -30),), ((36, -76), (48, -56), (24, -56)))

# ───── اللغة ٢ · صيد الثاء ومواضعه
g16 = lambda L_: sheet_('g16', ''.join(cell(l) for l in L_.split()))
cards('2', 'لوحات صيد الثاء وبطاقات المواضع', ['لوحتا التغطية بالأكواب (في كلٍّ منهما ٨ ث، و٤ ب، و٤ ت)، ثمّ بطاقات «ثَوْب، مِثْل، حَدِيث» المصوّرة، ثمّ عناوين الحبل الثلاثة وأمام كلٍّ منها شكل الثاء في موضعه، ثمّ كلمات جديدة للتقويم وللطفل المتقن، ثمّ بطاقة ملاحظة المعلمة.',
    'تُكبَّر لوحتا الأكواب عند الطباعة إلى مقاس A3 ولا تُقصّان، والباقي يُقصّ على الخطّ المتقطّع ويُغلَّف.'],
  g16('ث ب ث ت ت ث ب ث ث ت ث ب ب ث ت ث') + g16('ب ث ت ث ث ث ب ت ت ب ث ث ث ت ث ب') + rows3([pw_(w) for w in ('ثَوْب', 'مِثْل', 'حَدِيث')]) +
  six_([x for p, f in zip(POS, ('ثـ', 'ـثـ', 'ـث')) for x in (f'<h3>{p}</h3>', f'<b>{f}</b>')], 'po') + six_([f'<b>{w}</b>' for w in ('ثَبَتَ', 'ثَمَر', 'نَثَرَ', 'كَثِير', 'لَبِثَ', 'غَيْث')], 'nw') +
  rasd(['لا يخلط ث بـ ب أو ت', 'يتتبّع الكلمة من اليمين', 'يحدّد موضع ث في كلمتين من ثلاث', 'يطابق ثـ / ـثـ / ـث بالموضع', 'يصحّح بعد تلميح واحد'], NOTE2, LV))

# ───── اللغة ٣ · الواو: الكشف والمسار والفرز
cards('3', 'بطاقات حرف الواو (و)', ['شبكة لوح الكشف: ١٢ حرفًا، منها ٤ و، ثمّ أربعة كشّافات ورقيّة، ثمّ مسار الواو الكبير، ثمّ بطاقة الحرف والصور الخمس، ثمّ عنوانا صينيّة الفرز، ثمّ حروف جديدة للتقويم لا يلمسها الطفل قبله، ثمّ بطاقة ملاحظة المعلمة.',
    KSH, 'الشبكة والمسار وبطاقة الملاحظة لا تُقصّ، والباقي يُقصّ على الخطّ المتقطّع ويُغلَّف. ' + WR],
  board('ر و د ق ز و و ف ذ د و ر') + TORCH + road_('و', 'أتتبّع بإصبعي من النقطة الحمراء مع الأسهم، والواو بلا نقطة') +
  six_(['<b class="bg">و</b>'] + [pw_(w) for w in ('وَرَقَة', 'وَرْدَة', 'وَتَد', 'ثَوْب', 'شَمْس')]) +
  sheet_('hd2', '<article><h3>يبدأ بـ</h3><b>وَ</b></article><article class="no"><h3>لا يبدأ بـ</h3><b>وَ</b></article>') + six('ز و ف و و ر') +
  rasd(['يختار و من بين حروف مألوفة', 'ينطق وَ من غير إطالة زائدة', 'لا يضيف نقطة إلى الواو', 'يتتبّع الشكل في اتجاهه', 'يطابق و بصورة تبدأ بـ وَ'], NOTE2, LV))

# ───── اللغة ٤ · مواضع الواو وتوقّف الاتصال
def flower():
    P_ = ((155, 186, POS[0], 236), (105, 82, POS[1], 32), (55, 186, POS[2], 236))
    o = f'<path d="M105 170V290" stroke="{CO[0]}" stroke-width="4" stroke-linecap="round"/>'
    for x, y, t, ty in P_: o += f'<ellipse cx="{x}" cy="{y}" rx="46" ry="68" fill="#FBE3DC" stroke="#D98A74" stroke-width="1"/>'
    for x, y, t, ty in P_: o += f'<text class="tl" x="{x}" y="{ty}" font-size="10" text-anchor="middle" style="fill:#8A3414">{t}</text>'
    return page(o + f'<circle cx="105" cy="142" r="15" fill="#F2C53D"/><text x="105" y="147" font-size="24" text-anchor="middle" fill="#5B3A12">و</text>')
HW = {'وَرَقَة': '<em>وَ</em>رَقَة', 'مَوْز': 'مَ<em>وْ</em>ز', 'دَلْو': 'دَلْ<em>و</em>'}
disc = lambda b, k: f'<article><i class="{k}">{b}</i></article>'
cards('4', 'وردة المواضع وبطاقات الواو', ['لوحة الوردة ببتلاتها الثلاث، ثمّ ثلاث مجموعات من بطاقات «وَرَقَة، مَوْز، دَلْو»، ثمّ أقراص «توقّف» الحمراء وملصقات و للأكواب الشفّافة، ثمّ بطاقتا و وـو وسهما اتجاه القراءة، ثمّ كلمات جديدة للتقويم، ثمّ بطاقة ملاحظة المعلمة.',
    'تُكبَّر لوحة الوردة عند الطباعة إلى مقاس A3 لتتّسع كلّ بتلةٍ لبطاقاتها ولا تُقصّ، والباقي يُقصّ على الخطّ المتقطّع ويُغلَّف.'],
  flower() + sheet_('g9', ''.join(f'<article>{pw_(w, HW[w])}</article>' for _ in range(3) for w in HW)) + sheet_('dk', ''.join([disc('توقّف', 'st')]*6 + [disc('و', 'wl')]*6)) +
  quad(['<b>و</b>', '<b>ـو</b>'] + ['<svg class="aw" viewBox="0 0 100 60"><path d="M96 22H42V6L4 30 42 54V38H96Z"/></svg><h3>أقرأ من اليمين</h3>']*2) +
  six_([f'<b>{w}</b>' for w in ('وَجْه', 'يَوْم', 'عَفْو', 'وَقْت', 'حَوْض', 'جَرْو')], 'nw') +
  rasd(['يحدّد الواو ويبدأ من اليمين', 'يصنّف كلمتين من ثلاث', 'يلاحظ أن الواو لا تتصل بما بعدها', 'لا يخلط بين موضع الواو وصوتها'], 'يُسجَّل مرّة واحدة في بطاقة الملاحظة بعد التطبيق الفردي، ولا يتحوّل المركز إلى اختبار.', LV))

# ───── اللغة ٥ · الشين: القرص والبناء والمطابقة
def wheel8(L_):
    o = f'<circle cx="105" cy="148" r="94" fill="#fff" stroke="{CO[0]}" stroke-width="1.4"/>'
    for i, l in enumerate(L_.split()):
        a = math.radians(45*i); b = a + math.radians(22.5)
        o += f'<path d="M105 148L{105+94*math.cos(a):.1f} {148+94*math.sin(a):.1f}" stroke="{CO[0]}" stroke-width=".9"/><text x="{105+64*math.cos(b):.1f}" y="{148+64*math.sin(b)+9:.1f}" font-size="40" text-anchor="middle" fill="#111">{l}</text>'
    return page(o + f'<circle cx="105" cy="148" r="7" fill="{CO[1]}"/>')
cards('5', 'قرص الشين (ش) وبطاقاته', ['قرصان بثمانية أجزاء: ٣ ش، و٢ س، و١ ث، وحرفان مألوفان، والثاني بترتيبٍ آخر للطفل المتقن، ثمّ مسار الشين الكبير، ثمّ بطاقات ش · س · ث والصور الثلاث، ثمّ بطاقات جديدة للتقويم، ثمّ بطاقة ملاحظة المعلمة.',
    'يُقصّ القرص على دائرته ويُلصق على كرتونٍ ويُغلَّف، ويُثبَّت المشبك على حافّته. المسار وبطاقة الملاحظة لا يُقصّان. ' + WR],
  wheel8('ش س و ش ث س ب ش') + wheel8('س ش ت س ش ر ش ث') + road_('ش', 'أبني الأسنان والقوس من النقطة الحمراء، ثمّ أضع النقاط الثلاث') +
  six_(['<b>ش</b>', pw_('شَمْس'), '<b>س</b>', pw_('شَجَرَة'), '<b>ث</b>', pw_('شَمْعَة')], 'shn') + six('س ش ث س ش ث') +
  rasd(['يختار ش من بين س وث', 'ينطق شَ', 'يذكر أنّ فوق ش ثلاث نقاط', 'يميّز جسم ش عن ث', 'يتتبّع ش ويطابقه بـ«شَمْس»'], NOTE, LV))

# ───── الرياضيات ١ · العدد ١٤
subject('markaz-math', 'markaz-math-lesson', 'مركز الرياضيات')
MC = (CO[0], '#2E6E8C', '#585E18', '#6E4A8C', '#8A5A2B')
ring = lambda n: f'<article><i>{num(n) if n else ""}</i></article>'
rings = lambda R_: sheet_('rg', ''.join(ring(n) for n in R_))
srch = lambda L_, s: sheet_('g12 lwh', ''.join(f'<div style="color:{MC[(i*s+i//3) % 5]}">{num(n)}</div>' for i, n in enumerate(L_)))
for L_ in ('ث ب ث ت ت ث ب ث ث ت ث ب ب ث ت ث', 'ب ث ت ث ث ث ب ت ت ب ث ث ث ت ث ب'): assert [L_.count(x) for x in 'ثبت'] == [8, 4, 4]
def pie14():   # عشرةٌ في القطاع الكبير وأربعةٌ في الصغير، بنسبة عددهما
    X, Y, R0 = 105, 148, 97; pt = lambda d, q: (X + q*math.cos(math.radians(d)), Y + q*math.sin(math.radians(d))); s = 360*4/14; a0 = -90 - s/2; a1 = a0 + s
    (x0, y0), (x1, y1) = pt(a0, R0), pt(a1, R0)
    o = f'<circle cx="{X}" cy="{Y}" r="{R0}" fill="#FDEDE6" stroke="{CO[0]}" stroke-width="1.2"/><path d="M{X} {Y}L{x0:.1f} {y0:.1f}A{R0} {R0} 0 0 1 {x1:.1f} {y1:.1f}Z" fill="#E4EEF2" stroke="{CO[0]}" stroke-width="1.2"/>'
    o += ''.join('<circle cx="%.1f" cy="%.1f" r="11.500" fill="#fff" stroke="#2E6E8C" stroke-width="1" stroke-dasharray="3 2"/>' % pt(a0 + s*(k+.5)/4, 80) for k in range(4))
    o += ''.join(f'<circle cx="%.1f" cy="%.1f" r="11.500" fill="#fff" stroke="{CO[0]}" stroke-width="1" stroke-dasharray="3 2"/>' % pt(a1 + (360-s)*(k+.5)/10, 80) for k in range(10))
    return page(o + f'<circle cx="{X}" cy="{Y}" r="30" fill="#fff" stroke="{CO[0]}" stroke-width="1.2"/><text x="{X}" y="{Y+13}" font-size="38" text-anchor="middle" fill="{CO[0]}">١٤</text>')
cards('1', 'بطاقات العدد ١٤ ولوحاته', ['أربع عشرة حلقةً مرقّمة للوحة خيط التسلسل، ثمّ شريط الأعداد ١–١٤ (ثلاث نسخ، تُلصق كلّ قطعتين متتابعتين)، ثمّ البطاقات المنفصلة ومعها بطاقتا الاسم، ثمّ بطاقتا البحث (في كلٍّ منهما ٥ صور للرمز ١٤ بألوانٍ مختلفة)، ثمّ لوحة الدائرة: عشرة وأربعة، ثمّ إطارا العشرة، ثمّ بطاقة ملاحظة المعلمة.',
    'تُثقب كلّ حلقةٍ عند الدائرة الرماديّة ويمرّ فيها الخيط. لوحة الدائرة تُطبع مرّتين. بطاقتا البحث ولوحة الدائرة والإطاران لا تُقصّ. ' + 'وتتبّع العدد ١٤ في <a href="family-math-num14-worksheet.html">ورقة العمل</a>.'],
  rings(range(1, 10)) + rings(range(10, 15)) + sheet_('stp', ''.join('<div>' + ''.join(f'<b>{num(n)}</b>' for n in R_) + '</div>' for _ in range(3) for R_ in (range(1, 8), range(8, 15)))) +
  sheet_('g16 nm', ''.join(cell(num(n)) for n in range(1, 15)) + cell('ثلاثة عشر', 'nme') + cell('أربعة عشر', 'nme')) +
  srch((14, 12, 4, 1, 14, 13, 10, 14, 11, 14, 13, 14), 2) + srch((13, 14, 1, 14, 11, 4, 12, 14, 10, 14, 14, 1), 3) + pie14() + sheet_('tf2', ('<div>' + '<i></i>'*10 + '</div>')*2) +
  rasd(['يضع ١٤ بعد ١٣', 'يميّز ١٤ مع تغيّر اللون والموضع', 'يعدّ ١٤ واحدًا لواحد', 'يبني ١٤ من عشرة وأربع', 'يطابق الرمز والكمية والاسم'], 'يُسجَّل بعد التطبيق الفردي، ولا يتحوّل المركز إلى اختبار.', LV))

# ───── الرياضيات ٢ · السعة
WTR = '#BFE3EE'
def jar(wide, full, k=1.6):   # وعاءٌ شفّاف وخطّ امتلائه الأحمر
    x, w = (14, 72) if wide else (30, 40); y, h = (34, 54) if wide else (10, 78); l = y + h*.22
    return (f'<path d="M{x+1} {l}H{x+w-1}V{y+h-6}a6 6 0 0 1-6 6H{x+7}a6 6 0 0 1-6-6Z" fill="{WTR}"/>' if full else '') + f'<path d="M{x} {y}V{y+h-6}a6 6 0 0 0 6 6H{x+w-6}a6 6 0 0 0 6-6V{y}" fill="none" stroke="#5E7C88" stroke-width="{k*1.6}" stroke-linecap="round"/><path d="M{x} {l}H{x+w}" stroke="#B5311A" stroke-width="{k}" stroke-dasharray="4 2.4"/>'
cup = lambda f=WTR, s=.32, x=0, y=0: f'<g transform="translate({x} {y}) scale({s})"><path d="M18 14H82L72 90H28Z" fill="{f}" stroke="#5E7C88" stroke-width="5" stroke-linejoin="round"/></g>'
cups = lambda n, f=WTR: f'<svg class="cu" viewBox="0 0 150 {32*(-(-n//5))}">' + ''.join(cup(f, .29, 120 - 30*(i % 5) - 15*(5 - min(5, n - i//5*5)), 32*(i//5)) for i in range(n)) + '</svg>'
vb = lambda b, a: f'<svg class="jr" viewBox="0 0 100 100" role="img" aria-label="{a}">{b}</svg>'
cards('2', 'بطاقات السعة والقياس', ['بطاقات «فارغ من الماء، ممتلئ إلى العلامة، سعته أكبر، سعته أقل»، ثمّ وسما الوعاءين أ وب لمحطّتين، ثمّ بطاقات الأعداد، ثمّ علامات العدّ (كلّ كوبٍ يُسكب توضع له علامة)، ثمّ بطاقة التسجيل، ثمّ بطاقة ملاحظة المعلمة.',
    'تُطبع بطاقة التسجيل نسخةً لكلّ طفل ولا تُغلَّف. والباقي يُقصّ على الخطّ المتقطّع ويُغلَّف جيّدًا لقربه من الماء، وبطاقة الملاحظة لا تُقصّ.'],
  quad([vb(jar(0, 0), 'وعاء فارغ') + '<h3>فارغ من الماء</h3>', vb(jar(0, 1), 'وعاء ممتلئ إلى العلامة') + '<h3>ممتلئ إلى العلامة</h3>', vb(jar(1, 1), '') + cups(8) + '<h3>سعته أكبر</h3>', vb(jar(0, 1), '') + cups(4) + '<h3>سعته أقل</h3>'], 'cp') +
  quad(['<b>أ</b>', '<b>ب</b>']*2) + sheet_('g12', ''.join(cell(num(n)) for n in range(1, 11)) + cell('<img src="brand/logo-ghars.webp" alt="">')*2) + sheet_('g12', cell(f'<svg class="sh" viewBox="0 0 100 100">{cup(WTR, .9, 5, 3)}</svg>')*12) +
  sheet_('rec', '<h2>أيّهما أكبر سعة؟</h2><p class="n">الاسم: <i></i></p>' + ''.join(f'<section><h3>{t}</h3>{b}</section>' for t, b in (
    ('أتوقّع: ألوّن دائرة الوعاء الذي يسع أكثر', '<div class="ab"><span><b>أ</b><i></i></span><span><b>ب</b><i></i></span></div>'),
    ('أقيس: ألوّن كوبًا كلّما سكبت كوبًا', '<div class="ab m"><span><b>أ</b>' + cups(10, '#fff') + '</span><span><b>ب</b>' + cups(10, '#fff') + '</span></div>'),
    ('أستنتج: ألوّن دائرة الأكبر سعة، وأقول لماذا', '<div class="ab"><span><b>أ</b><i></i></span><span><b>ب</b><i></i></span></div>')))) +
  rasd(['يميّز الفارغ من الممتلئ', 'يستخدم كلمة السعة بمعناها', 'يختار الكوب نفسه', 'يعدّ دون فقد أو تكرار', 'يحدّد الأكبر سعة بالعدد', 'يحافظ على الماء'], NOTE, LV))
