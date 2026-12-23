# -*- coding: utf-8 -*-
"""أوراق سجلّ الملاحظة للّقاءات الـ١٨: مؤشّراتها من سلّم الحكم نفسه (lev) في sections.py وtext_*.py، فلا يختلف السجلّ عن الدرس.
يُشغَّل من الجذر بعد sections.py: python -X utf8 tools/lesson-v2/fam/sijil_src.py ثمّ sijil.py fam"""
import re, runpy
L = runpy.run_path('tools/lesson-v2/fam/sections.py')['L']
P = 'tools/lesson-v2/src/sijil-family.html'
SUB = {'kitabi': 'كتابي المنير', 'lisani': 'لساني عربي', 'maharati': 'مهاراتي', 'ohb': 'أحبّك ربّي', 'qal': 'قال رسولي', 'adab': 'أدب واقتداء'}
A, Z = '<!-- أوراق اللقاءات الـ١٨ -->\n', '<!-- /أوراق اللقاءات الـ١٨ -->\n'
s = open(P, encoding='utf-8').read()
s = re.sub(re.escape(A) + '.*?' + re.escape(Z), '', s, flags=re.S)
first = re.search(r'<section class="sheet">.*?</section>\s*</section>\n?', s, re.S)[0]
o = ''
for f, d in L.items():
    t = re.search(r'<title>([^<]*?) · ', open(f + '.html', encoding='utf-8').read())[1]
    x = re.sub(r'(<h2 class="sh-title">)[^<]*', lambda m: m[1] + t, first)
    x = re.sub(r'(<span>المادّة: )[^<]*', lambda m: m[1] + SUB[f.split('-')[0]], x)
    for a, (n, *_) in zip(re.findall(r'class="ind">([^<]*)', first), d['lev']): x = x.replace(f'class="ind">{a}<', f'class="ind">@{n}<')
    x = x.replace('class="ind">@', 'class="ind">')
    g = ''.join(f'    <div class="lvblock"><div class="lvind">{n}</div>\n' + ''.join(f'      <div class="lvrow"><span class="lvt">{k}</span><span class="lvd">{v}</span></div>\n' for k, v in zip(('مبتدئ', 'نامٍ', 'متمكّن'), v3)) + '    </div>\n' for n, *v3 in d['lev'])
    x, c = re.subn(r'(<div class="lvgrid">\n).*(    </div>\n\s*</section>\s*</section>\n?)$', lambda m: m[1] + g + m[2], x, flags=re.S); assert c == 1
    o += x if x.endswith('\n') else x + '\n'
i = s.rindex('</section>') + len('</section>')
s = s[:i] + '\n' + A + o + Z + s[i:].lstrip('\n')
s, c = re.subn(r'\((?:5|23) لقاءً\)', '(23 لقاءً)', s); assert c == 1
open(P, 'w', encoding='utf-8', newline='\n').write(s); print('أوراق', s.count('<section class="sheet">'))
