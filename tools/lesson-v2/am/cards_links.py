# -*- coding: utf-8 -*-
"""يربط لقاءات «أنا مخلوق»، و«لساني عربي» و«مهاراتي» في «أنا مؤمن»: «لساني عربي» و«مهاراتي» و«أدب واقتداء» ومركزَي الرياضيات واللغة ببطاقاتها وورقة عملها، في الناتج والمصدر معًا، ويُعاد تشغيله بلا تكرار."""
import re
b = open('am-allamni-lesson3.html', encoding='utf-8').read()
m = re.search(r'    <a class="print-link" href="am-allamni-lesson3-cards\.html".*?</a>\n', b, re.S)[0]
A = re.compile(r'[ ]*<div class="sec-head"><div class="num gold">\s*<i class="gi" data-i="النشاط المصاحب"')   # العنوان في سطرٍ أو سطرين
M = 'tools/lesson-v2/src/'
B = '<div class="sec-head"><div class="num"><i class="gi" data-i="مؤشر النجاح والتقويم"'   # صفحات المراكز: بعد صورة «النشاط بلمحة»
def links(f):   # (روابط الناتج، روابط المصدر)
    T = [re.search(r'<h1>(.*?)</h1>', open(f'{f}-{k}.html', encoding='utf-8').read())[1] for k in ('cards', 'print')]
    R = (('cards', T[0] + '، جاهزةً للطباعة', 'اطبعيها وقُصّيها لعرضها على الأطفال ↗'), ('print', f'ورقة عمل «{T[1]}»', 'ورقةٌ واحدة لكلّ طفل ↗'))
    out = ''.join(re.sub(r'<b>.*?</b><small>.*?</small>', lambda _: f'<b>{t}</b><small>{s}</small>', m.replace('am-allamni-lesson3-cards', f'{f}-{k}')) for k, t, s in R)
    src = ''.join(f'    <a class="linkbtn" href="{f}-{k}.html" target="_blank" rel="noopener" style="margin-top:10px"><i class="gi" data-i="طباعة / PDF" data-size="20"></i> {t} — {s}</a>\n' for k, t, s in R)
    return out, src
def put(p, f, x, find):
    h = open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in h else '\n'
    h = re.sub(rf'[ ]*<a class="(?:print-link|linkbtn)" href="{f}-(?:cards|print)\.html".*?</a>\r?\n', '', h, flags=re.S)
    assert len(re.findall(find, h)) == 1, p
    open(p, 'w', encoding='utf-8', newline='').write(re.sub(find, lambda z: x.replace('\n', nl) + z[0], h))
def only_cards(f, t):   # لقاءٌ له بطاقات وورقة عمله ملفٌّ قائم: رابطٌ واحد في الناتج والمصدر
    t += '، جاهزةً للطباعة'; s = 'اطبعيها وقُصّيها لعرضها على الأطفال ↗'
    put(f + '.html', f, re.sub(r'<b>.*?</b><small>.*?</small>', lambda _: f'<b>{t}</b><small>{s}</small>', m.replace('am-allamni-lesson3-cards', f + '-cards')), A.pattern)
    put(f'{M}{f}.html', f, f'    <a class="linkbtn" href="{f}-cards.html" target="_blank" rel="noopener" style="margin-top:10px"><i class="gi" data-i="طباعة / PDF" data-size="20"></i> {t} — {s}</a>\n', A.pattern)
if __name__ == '__main__':
    for f in [f'am-lisani-lesson{l}' for l in '1 2 3 4 5 6 7 8 9 10a 10 11 12 13'.split()] + [f'am-maharati-lesson{l}' for l in range(1, 7)] + [f'am-adab-lesson{l}' for l in range(1, 4)] + [f'amn-lisani-lesson{l}' for l in range(1, 13)] + [f'amn-maharati-lesson{l}' for l in range(1, 7)] + ['amn-adab-lesson1']:
        out, src = links(f); put(f + '.html', f, out, A.pattern); put(f'{M}{f}.html', f, src, A.pattern)
    for f in [f'am-markaz-math-lesson{l}' for l in range(1, 6)] + [f'am-markaz-lugha-lesson{l}' for l in range(1, 4)] + [f'amn-markaz-lugha-lesson{l}' for l in range(1, 3)] + [f'amn-markaz-math-lesson{l}' for l in range(1, 3)]:
        out, src = links(f); put(f + '.html', f, out, re.escape(B))
        put(f'{M}{f}.html', f, src, r'[ ]*<div class="mc-note" style="margin:0"><strong>يلزم تجهيزه:')
