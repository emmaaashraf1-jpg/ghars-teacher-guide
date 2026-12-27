# -*- coding: utf-8 -*-
"""«كتابي المنير» في «أنا مؤمن» (سورة النازعات): بطاقات ترتيب أحداث القصّة ولوحتها (٦)، ولوحة رحلة السورة (١٠): python -X utf8 tools/lesson-v2/amn/kitabi_boards.py
بالكلمات بلا تصوير. بطاقات موضوعات المحطّات نفسها في amn-kitabi-lesson10-match-cards.html (من print.py)، والشكل على اللوحة هو شكل البطاقة."""
import sys, re; sys.path[:0] = ['tools/lesson-v2/am']
import cardkit
from cardkit import *
import cards_links as cl
subject('kitabi', 'amn-kitabi-lesson', 'كتابي المنير'); NOW['unit'] = 'أنا مؤمن'
cardkit.CSS = cardkit.CSS + (('print-tf', 't1'), ('print-rh', 'r1'))
AN = '١٢٣٤٥٦'
def board(title, lab, shape=lambda i, x, y: ''):   # صفحتان تُلصقان طوليًّا: طريقٌ متعرّج، وفي كلّ محطّةٍ رقمها ومكان بطاقتها
    o = ''
    for pg in (0, 1):
        X = (157, 53, 157) if pg == 0 else (53, 157, 53); Y = (54, 148, 247)
        a = f'M{X[0]} {Y[0]}' if pg == 0 else f'M118-7L105 0C79 14 {X[0]} 16 {X[0]} {Y[0]}'
        p = a + ''.join(f'C{X[k]} {Y[k]+52} {X[k+1]} {Y[k+1]-52} {X[k+1]} {Y[k+1]}' for k in (0, 1)) + ('C157 285 131 283 105 297l-13 7' if pg == 0 else '')
        s = f'<path d="{p}" fill="none" stroke="#EADFCB" stroke-width="17" stroke-linecap="round"/><path d="{p}" fill="none" stroke="{CO[1]}" stroke-width="1" stroke-dasharray="4 4"/>'
        for k in range(3):
            i = pg*3 + k; x = X[k]; sx = 3.5 if x > 105 else 107.5; y = Y[k]
            s += f'<rect x="{sx}" y="{99*k+4}" width="99" height="91" rx="6" fill="#fff" stroke="{CO[0]}" stroke-width=".7" stroke-dasharray="3 2.4"/><circle cx="{x}" cy="{y}" r="19" fill="{CO[0]}" stroke="#fff" stroke-width="2.4"/><text class="n" x="{x}" y="{y+9}">{AN[i]}</text>'
            if lab: s += f'<text class="m" x="{sx+49.5}" y="{99*k+18}">{lab[i]}</text>'
            s += shape(i, x, y)
        if pg == 0: s += f'<text class="t" x="157" y="21">{title}</text>'
        o += sheet_('rh', f'<svg viewBox="0 0 210 297" role="img" aria-label="{title}">{s}</svg>')
    return o
def link(n, t, s):   # رابطٌ قبل «النشاط المصاحب» في الناتج والمصدر
    f = f'amn-kitabi-lesson{n}'
    put = lambda p, x: cl.put(p, f, x, cl.A.pattern)
    put(f + '.html', re.sub(r'<b>.*?</b><small>.*?</small>', lambda _: f'<b>{t}</b><small>{s}</small>', cl.m.replace('am-allamni-lesson3-cards', f + '-cards')))
    put(cl.M + f + '.html', f'    <a class="linkbtn" href="{f}-cards.html" target="_blank" rel="noopener" style="margin-top:10px"><i class="gi" data-i="طباعة / PDF" data-size="20"></i> {t} — {s}</a>\n')
JOIN = 'صفحتا اللوحة تُلصقان طوليًّا: الأولى فوق والثانية تحتها، فيتّصل الطريق.'
GOD = 'البطاقات فيها اسم الله، فاللوحة تُعلَّق أو تُوضع على طاولةٍ مرتفعة، ولا تُوضع على الأرض.'

E_ = (('نداءُ الله لموسى عليه السلام', '١٦'), ('الإرسالُ إلى فرعون', '١٧'), ('الدعوةُ برفق', '١٨–١٩'), ('الآيةُ الكبرى', '٢٠'), ('تكذيبُ فرعون وتكبّرُه', '٢١–٢٤'), ('أخذُ الله له', '٢٥'))
cards(6, 'بطاقات «رتّب أحداث القصّة» ولوحة الترتيب', ['ستّ بطاقاتٍ لأحداث القصّة ثمّ لوحة ترتيبٍ مرقّمة: تخلط المعلمة البطاقات وتقرؤها، ويضع الطفل كلّ حدثٍ عند رقمه. رقم الآية أسفل البطاقة للمعلمة.', JOIN, GOD],
  sheet_('', '<div class="grid tf">' + ''.join(f'<article class="c ev"><h2>{t}</h2><p>الآية {a}</p></article>' for t, a in E_) + '</div>') + board('رتّب أحداث القصّة', None))
link(6, 'بطاقات «رتّب أحداث القصّة» ولوحتها، جاهزةً للطباعة', 'اطبعيها، وقُصّي البطاقات، والصقي صفحتَي اللوحة ↗')

P = ('M-8 0a8 8 0 1 0 16 0a8 8 0 1 0-16 0', 'M-7.5-7.5h15v15h-15Z', 'M0-10 10 0 0 10-10 0Z', 'M0-9 9 7H-9Z', 'M-4.5-8h9L9 0 4.5 8h-9L-9 0Z', 'M-9-7H9L0 9Z')
cards(10, 'لوحة «رحلة سورة النازعات»', ['لوحةٌ بستّ محطّاتٍ مرقّمة: يقف الطفل عند محطّةٍ ويذكر موضوعها، ويضع بطاقتها في موضعها. الشكل عند كلّ محطّةٍ هو الشكل الذي على بطاقتها.', 'بطاقات المحطّات تُطبع من <a href="amn-kitabi-lesson10-match-cards.html">بطاقات مطابقة المحطّات</a>.', JOIN, GOD],
  board('رحلة سورة النازعات', ['المحطّة ' + w for w in ('الأولى', 'الثانية', 'الثالثة', 'الرابعة', 'الخامسة', 'السادسة')], lambda i, x, y: f'<path d="{P[i]}" transform="translate({x + (40 if x < 105 else -40)*.86:.0f} {y}) scale(.8)" fill="{CO[1]}"/>'))
link(10, 'لوحة «رحلة سورة النازعات»، جاهزةً للطباعة', 'اطبعي الصفحتين والصقيهما طوليًّا ↗')
