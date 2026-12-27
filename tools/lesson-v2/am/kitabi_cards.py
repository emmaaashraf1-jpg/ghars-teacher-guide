# -*- coding: utf-8 -*-
"""بطاقات نشاط «كتابي المنير» ٢ و٥ و٦ و٧ في «أنا مخلوق» (سورة النبأ)، من نصوص النشاط في كلّ لقاء: python -X utf8 tools/lesson-v2/am/kitabi_cards.py"""
import sys; sys.path[:0] = ['tools/lesson-v2/am']
import cardkit
from cardkit import *
import cards_links as cl
subject('kitabi', 'am-kitabi-lesson', 'كتابي المنير')
cardkit.CSS = cardkit.CSS + (('print-tf', 't1'), ('print-ks', 'k1'))
c = lambda k, b: f'<article class="c {k}">{b}</article>'
def tf(C, r=3, k=''): return ''.join(sheet_('', f'<div class="grid tf {k}">{"".join(C[i:i+r*2])}</div>') for i in range(0, len(C), r*2))
def out(n, t, P, body): cards(n, t, P, body); cl.only_cards(f'am-kitabi-lesson{n}', t)

LAMP = f'<svg class="fn" viewBox="0 0 100 120" role="img" aria-label="مصباح" fill="none" stroke="{CO[0]}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"><path d="M50 4a7 7 0 1 1-.1 0M50 18v7M30 40 50 25 70 40Z" fill="#fff"/><path d="M28 40h44l6 50H22Z" fill="#FBE7B4"/><path d="M50 40v50M22 90h56l-6 12H28ZM36 102v8h28v-8" /><path d="M50 78c-9 0-11-8-7-14 3-5 6-7 7-13 1 6 4 8 7 13 4 6 2 14-7 14Z" fill="#F2B23E"/></svg>'
QA = (('ما معنى لفظ النبأ؟', 'الخبرُ العظيم'), ('في أيّ آيةٍ ذُكر؟', 'الآية ٢'), ('كم مرّة؟', 'مرّة واحدة'), ('ماذا يعلّمنا اللهُ في السورة؟', 'يردّ على المشركين ويبيّن قدرتَه على الخلق والبعث'))
out(2, 'بطاقات المصابيح', ['أربع بطاقات مصابيح على كلٍّ منها سؤال، وأمام كلّ مصباحٍ بطاقة جوابه. تُثبَّت بطاقة الجواب خلف مصباحها، وتُكشف حين يوجّه الطفل المصباح الضوئيّ عليه.', CUT],
    tf([x for q, a in QA for x in (c('', LAMP + f'<h2>{q}</h2>'), c('lo' if len(a) > 30 else '', f'<h2>{a}</h2>'))], 2, 'lm'))

WH = ' class="whole"'
N = (('٦', 'الأرض', M + 'mashhad-tabiaa.jpg'), ('٧', 'الجبال', W + 'jabal.jpg'), ('٩', 'النوم', W + 'sareer.jpg'), ('١٠', 'الليل', W + 'layl.jpg'), ('١١', 'النهار', W + 'sabah.jpg'), ('١٢', 'السماء', W + 'samaa.jpg'), ('١٣', 'الشمس، السراج الوهّاج', W + 'shams.jpg'), ('١٤', 'ماء المطر', W + 'matar.jpg'), ('١٥', 'الحبّ', W + 'qamh.jpg'))
out(5, 'بطاقات «صورة النعمة ورقم آيتها»', ['صور النعم بلا أسماء، وأمام كلٍّ رقم آيتها: تُقصّ وتُخلط، ويسمّي الطفل النعمة ثمّ يشير إلى رقم آيتها.', 'الترتيب للمعلمة: ' + ' · '.join(f'{a} ({n})' for n, a, _ in N) + '.', CUT],
    tf([x for n, a, s in N for x in (c('', f'<img{WH if "sareer" in s or "qamh" in s else ""} src="{s}" alt="{a}">'), c('nn', f'<small>الآية</small><h2>{n}</h2>'))]))

B = (('عن ماذا علّمنا اللهُ اليوم؟', 'عن يوم القيامة.'), ('وماذا يحصل عند النفخ في الصور؟', 'يُبعث الناسُ أفواجًا للحساب.'), ('متى يكون يوم القيامة؟', 'لا أحد يعرفه إلّا الله.'))
out(6, 'صفحات «كتاب استراتيجية الكتب»', ['ثلاث صفحاتٍ تُجمع كتابًا: تفتح المعلمة صفحةً صفحة وتقرأ السؤال فيجيب الطفل، والجواب أسفل الصفحة للمعلمة. الصفحات بالكلمات بلا صور للغيب.', 'فيها اسم الله، فتُحفظ مرفوعةً ولا تُوضع على الأرض.'],
    ''.join(sheet_('q3', f'<div><i>{AR[k]}</i><h2>{q}</h2><p>{a}</p></div>') for k, (q, a) in enumerate(B)))

ok = c('ok', '<svg class="sg" viewBox="0 0 100 80" aria-hidden="true"><path d="M12 42 38 68 88 12"/></svg><h2>صح</h2>'); wr = c('wr', '<svg class="sg" viewBox="0 0 100 80" aria-hidden="true"><path d="M20 10 80 70M80 10 20 70"/></svg><h2>خطأ</h2>')
out(7, 'بطاقتا «صح» و«خطأ»', ['لكلّ طفلٍ بطاقتان، والصفحة تكفي ثلاثة أطفال؛ تُطبع بعدد المجموعة. تقرأ المعلمة العبارة فيرفع الطفل البطاقة المناسبة.', CUT], tf([ok, wr]*3))
