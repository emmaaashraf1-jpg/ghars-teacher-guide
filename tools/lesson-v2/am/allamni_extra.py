# -*- coding: utf-8 -*-
"""صفحات تُزاد في آخر بطاقات «علّمني ربي» ٢ و٤ و٧ (أنا مخلوق)، من نصوص نشاط اللقاء: python -X utf8 tools/lesson-v2/am/allamni_extra.py
يُعاد تشغيله بلا تكرار: الصفحة المزادة بين علامتي <!--tf-->."""
import re
W = 'units-art/ws-am/'; K = 'units-art/makhluq-activities/'
CSS = '<link rel="stylesheet" href="assets/lesson-v2/print-tf.css?v=t1">'
c = lambda k, b: f'<article class="c {k}">{b}</article>'
im = lambda s, a, k='': f'<img{" class="+chr(34)+k+chr(34) if k else ""} src="{s}" alt="{a}">'
def add(n, note, cells):
    f = f'am-allamni-lesson{n}-cards.html'; h = open(f, encoding='utf-8', newline='').read()
    h = re.sub(r'<!--tf-->.*?<!--/tf-->', '', h, flags=re.S).replace(CSS, '')
    for o, x in (('</head>', CSS + '</head>'), ('<button class="go"', f'<!--tf--><p>{note}</p><!--/tf--><button class="go"'), ('</main>', '<!--tf--><div class="a4"><div class="p"><div class="grid tf">' + ''.join(cells) + '</div></div></div><!--/tf--></main>')):
        assert h.count(o) == 1, (f, o); h = h.replace(o, x)
    open(f, 'w', encoding='utf-8', newline='').write(h)
add(2, 'وفي الصفحة الأخيرة البطاقات المرقّمة: يضع الطفل كلَّ رقمٍ أمام مرحلته في نشاط «رتّب مراحل خلق الإنسان».', [c('nu', f'<h2>{x}</h2>') for x in '١٢٣٤٥٦'])
add(4, 'وفي الصفحة الأخيرة بطاقات نشاط «صِلْ»: صورٌ بلا أسماء وكلماتها منفصلة؛ تُقصّ وتُخلط، ويصل الطفل الصورة بكلمتها.',
    [x for s, a, w, k in (('sura-udhun', 'الأذن', 'السمع', ''), ('sura-ayn', 'العين', 'البصر', 'wide'), ('sura-qalb', 'القلب', 'الفؤاد', 'whole')) for x in (c('', im(K + s + '.jpg', a, k)), c('wo', f'<h2>{w}</h2>'))])
Q = '<small>فكّر لتعرف ما هذا المخلوق؟</small>'
add(7, 'وفي الصفحة الأخيرة بطاقات «فكّر لتعرف ما هذا المخلوق؟»: تقرأ المعلمة الوصف فيخمّن الأطفال، ثمّ ترفع صورة الجواب.',
    [x for q, s, a in (('حشرةٌ هداها اللهُ للعمل بنظام، لها ملكةٌ وعاملات؟', 'nahla', 'النحلة'), ('حشرةٌ هداها اللهُ لبناء مسكنها في تربة الأرض؟', 'namla', 'النملة'), ('آيةٌ نراها في الصباح؟', 'sabah', 'الشمس')) for x in (c('as', f'<h2>{Q}{q}</h2>'), c('an', im(W + s + '.jpg', a) + f'<h2>{a}</h2>'))])
