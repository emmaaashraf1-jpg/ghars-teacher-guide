# -*- coding: utf-8 -*-
"""ورقة ركن الفنون «تلوين لوحة الأركان» في «قال رسولي» ٢–٤ (أنا مؤمن): python -X utf8 tools/lesson-v2/amn/rasuli_sheets.py
الأركان بالكلمة لا بالصورة كما في اللقاءات. عدّلي هنا لا في الناتج."""
import sys, os
sys.path[:0] = ['tools/lesson-v2/am']
import cardkit
from cardkit import *
import cards_links as cl
subject('rasuli', 'amn-rasuli-', 'قال رسولي'); NOW['unit'] = 'أنا مؤمن'
cardkit.WSX = (('print-ar', 'r1'),)
R = (('١', 'الإيمانُ بالله', 'الله'), ('٢', 'الإيمانُ بالملائكة', 'الملائكة'), ('٣', 'الإيمانُ بالكتب', 'الكتب'), ('٤', 'الإيمانُ بالرسل', 'الرسل'), ('٥', 'الإيمانُ باليوم الآخر', 'اليوم الآخر'), ('٦', 'الإيمانُ بالقدر خيرِه وشرِّه', 'القدر'))
word = lambda w, k: f'<svg viewBox="0 0 84 {k}" role="img" aria-label="{w}"><text x="42" y="{k*.68:.1f}" text-anchor="middle">{w}</text></svg>'
ws('arkan', 'لوحة أركان الإيمان الستّة', 'ورقة ركن الفنون «تلوين لوحة الأركان» في قال رسولي ٢ و٣ و٤: يلوّن الطفل في كلّ لقاءٍ ركنيه، وتكتمل اللوحة في اللقاء الرابع. فيها اسم الله، فتُحفظ مرفوعةً بين اللقاءات ولا تُوضع على الأرض.', [
  ('ألوّن أركان الإيمان', 'ألوّن الكلمة، وتقرأ معي المعلمة اسم الركن.', '<div class="ark">' + ''.join(f'<div><i>{n}</i><small>{t}</small>{word(w, 40)}</div>' for n, t, w in R) + '</div>')])
F = 'amn-rasuli-arkan-print.html'; T = 'ورقة تلوين اللوحة ↗'
ICON = re.search(r'<svg.*?</svg>', cl.m, re.S)[0]
for i in (2, 3, 4):
    for p, find, a in ((f'amn-rasuli-lesson{i}.html', r'<span class="tc">أقلامٌ وألوان</span></div>', f'<a class="btn-print sm" href="{F}" target="_blank" rel="noopener">{ICON} {T[:-2]}</a>'),
                       (f'{cl.M}amn-rasuli-lesson{i}.html', r'<p>لوحةُ أركان الإيمان الستّة بالكلمات \(بلا صور للغيب\) · أقلامٌ وألوان\.</p>', f'<a href="{F}" target="_blank" rel="noopener" style="display:inline-block;margin-top:9px;background:#723B19;color:#fff;border-radius:9px;padding:7px 13px;text-decoration:none;font-size:12.5px;font-weight:700">{T}</a>')):
        h = open(p, encoding='utf-8', newline='').read(); h = re.sub(rf'<a [^>]*href="{F}".*?</a>', '', h, flags=re.S)
        assert len(re.findall(find, h)) == 1, p
        open(p, 'w', encoding='utf-8', newline='').write(re.sub(find, lambda z: z[0] + a, h))
