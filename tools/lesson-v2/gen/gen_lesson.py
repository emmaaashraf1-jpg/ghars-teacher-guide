import os
# -*- coding: utf-8 -*-
# درسٌ كامل بقالب «القارب»: يأخذ محتوى الدرس الحقيقيّ حرفيًّا (التبويبات الإحدى عشرة + الوسائط) ويُلبسه التصميم الجديد
import sys, os, re, runpy
SCR = os.path.dirname(os.path.abspath(__file__))
ROOT = sys.argv[1]; SRC = sys.argv[2]; SLUG = sys.argv[3]   # مثال: amn-allamni-lesson1.html  allamni-1
sys.argv = ['gen_boat.py', ROOT, *(os.path.join(SCR, '..', os.environ[k]) if k in os.environ else os.path.join(SCR, f) for k, f in (('GH_DATA', 'amn.json'), ('GH_DAYS', 'days.json')))]
G = runpy.run_path(os.path.join(SCR, 'gen_boat.py'))
d = next(x for x in G['L'] if f"{x['subj']}-{x['n']}" == SLUG)
shell = G['page'](d)
src = open(os.path.join(ROOT, SRC), encoding='utf-8').read()

# ---------- استخراج التبويبات
tabs = re.findall(r'class="tab[^"]*"[^>]*data-p="([^"]+)"[^>]*>(.*?)</button>', src, re.S)
tabs = [(p, re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', t)).strip()) for p, t in tabs]
ids = [p for p, _ in tabs]
pos = [src.index(f'id="{i}"') for i in ids]
start = [src.rfind('<div', 0, p) for p in pos]
endall = src.find('<footer', pos[-1]); endall = endall if endall > 0 else src.find('</body>')
def balanced(s, i):
    depth = 0
    for m in re.finditer(r'<(/?)div\b[^>]*>', s[i:]):
        depth += -1 if m.group(1) else 1
        if depth == 0: return s[i:i+m.end()]
    raise ValueError('unbalanced')
panels = [balanced(src, st) for st in start]

KEEP = {'left', 'top', 'width', 'height', 'max-width'}
RENAME = {'side': 'lside', 'row': 'arow', 'grid': 'cgrid', 'w': 'wd', 'q': 'qq', 'ref': 'cref', 'sub': 'csub', 'foot': 'cfoot', 'panel': 'panel', 'active': ''}
def clean(h):
    h = re.sub(r'<style.*?</style>', '', h, flags=re.S)
    h = re.sub(r'<script.*?</script>', '', h, flags=re.S)
    def st(m):
        keep = []
        for decl in m.group(1).split(';'):
            if ':' not in decl: continue
            k, v = decl.split(':', 1); k = k.strip().lower()
            if k in ('left', 'top'): keep.append(f'{k}:{v.strip()}')
        return f' style="{";".join(keep)}"' if keep else ''
    h = re.sub(r'\sstyle="([^"]*)"', st, h)
    def cl(m):
        toks = [RENAME.get(t, t) for t in m.group(1).split()]
        toks = [t for t in toks if t]
        return f' class="{" ".join(toks)}"' if toks else ''
    h = re.sub(r'\sclass="([^"]*)"', cl, h)
    h = re.sub(r'(src|href)="(assets/|brand/)', r'\1="../\2', h)
    h = re.sub(r'href="((?!https?:|#|\.\./|mailto:)[^"]+\.html[^"]*)"', r'href="../\1" target="_blank"', h)
    h = re.sub(r'<div[^>]*class="[^"]*gq-dev-credit[^"]*".*?</div>', '', h, flags=re.S)
    return h
panels = [clean(p) for p in panels]
sys.path.insert(0, SCR); import p1_enhance
panels = [p1_enhance.enhance(h) if i == 'p1' else h for i, h in zip(ids, panels)]
import tabs_enhance
panels = [tabs_enhance.enhance(i, h) for i, h in zip(ids, panels)]
panels = [tabs_enhance.act_rich(h) for h in panels]
panels = [tabs_enhance.video_dl(h) for h in panels]
panels = [tabs_enhance.voc_web(h) for h in panels]
if not os.environ.get('NOSTORY') and 'p2' in ids: panels[ids.index('p2')] = tabs_enhance.p2_story(panels[ids.index('p2')])
if not os.environ.get('NOSTORY') and 'p3' in ids: panels[ids.index('p3')] = tabs_enhance.p3_story(panels[ids.index('p3')])
if 'p1' in ids and 'p2' in ids:
    _t = re.search(r'<h1[^>]*>(.*?)</h1>', src, re.S)
    panels[ids.index('p1')] = tabs_enhance.link_map(panels[ids.index('p1')], panels[ids.index('p2')], re.sub(r'\s*\(.*?\)\s*$','',tabs_enhance.strip(re.split(r'<br\s*/?>',_t.group(1))[-1])) if _t else 'الدرس')

DESC = {
 'ptahdir': 'ما تُجهّزه بيدها وما تعرفه في رأسها — يُقرأ ليلةَ أمس.',
 'p1': 'سير اللقاء خطوةً خطوة من الإشارة إلى كفّارة المجلس.',
 'p2': 'كيف يتّصل هذا اللقاء ببقيّة لقاءات اليوم.',
 'p3': 'أربعة أنواع من التقويم، كلُّ سؤالٍ مربوطٌ بهدف.',
 'pilaj': 'ماذا تفعل المعلمة بعد قراءة مؤشّرات النجاح.',
 'p4': 'مواقف صفّيّة وردودٌ مقترحة مربوطة بالدرس.',
 'p5': 'ما يُطبّقه وليّ الأمر قبل الدرس وبعده، ورسالة اليوم.',
 'p6': 'القيم والمفاهيم وأدلّتها، والاستراتيجيات والوسائل.',
 'p7': 'كلمات الدرس ومصطلحاته وبيان معانيها.',
 'p8': 'مصادر التفسير والحديث والتربية المعتمدة.',
 'p9': 'ركنان جاهزان بملفّات طباعة ونشاطٍ تطبيقيّ سريع.',
}
AR = G['an']; N = len(tabs)
side_tabs = ''.join(f'<button class="ltab{" on" if j==0 else ""}" type="button" data-p="{p}" aria-controls="{p}"><span class="ix">{AR(j+1).rjust(2,"٠")}</span><span>{t}</span></button><nav class="sub" data-for="{p}" aria-label="أقسام التبويب"></nav>' for j,(p,t) in enumerate(tabs))
mob_tabs = ''.join(f'<button class="ltab{" on" if j==0 else ""}" type="button" data-p="{p}">{t}</button>' for j,(p,t) in enumerate(tabs))
body = ''
for j, ((p, t), h) in enumerate(zip(tabs, panels)):
    inner = re.sub(r'^<div[^>]*>', '', h.strip(), count=1)
    inner = inner[:inner.rfind('</div>')] if inner.rstrip().endswith('</div>') else inner
    pv = f'<button class="tnav" type="button" data-go="{tabs[j-1][0]}"><small>التبويب السابق</small><b>→ {tabs[j-1][1]}</b></button>' if j > 0 else '<span></span>'
    nx = f'<button class="tnav nx" type="button" data-go="{tabs[j+1][0]}"><small>التبويب التالي</small><b>{tabs[j+1][1]} ←</b></button>' if j+1 < N else ''
    body += f'''<section class="panel{" on" if j==0 else ""}" id="{p}" role="tabpanel" aria-label="{t}"{"" if j==0 else " hidden"}>
<header class="phead"><span class="eb">التبويب {AR(j+1)} من {AR(N)}</span><h2>{t}</h2><p>{DESC.get(p,"")}</p></header>
<div class="pbody">{inner}</div>
<nav class="tfoot" aria-label="التنقّل بين التبويبات">{pv}{nx}</nav></section>'''

# ---------- دمج في القشرة
shell = re.sub(r'<nav class="tabs-m".*?</nav>', f'<nav class="tabs-m" aria-label="تبويبات الدرس"><div class="in">{mob_tabs}</div></nav>', shell, count=1, flags=re.S)
shell = re.sub(r'(<span class="lbl">فهرس الدرس</span>).*?(<div class="nav2">)', lambda m: m.group(1) + side_tabs + m.group(2), shell, count=1, flags=re.S)
shell = re.sub(r'(<section class="manifesto">.*?</section>\s*)(.*?)(<footer class="foot">)', lambda m: m.group(1) + '<div id="panels">' + body + '</div>\n  ' + m.group(3), shell, count=1, flags=re.S)
shell = shell.replace("document.querySelectorAll('.tab').forEach(function(t){t.addEventListener('click',function(){var i=t.dataset.i;document.querySelectorAll('.tab').forEach(function(x){x.classList.toggle('on',x.dataset.i===i)})})});", '')
shell = shell.replace('نموذج تجريبيّ — قالب «القارب» · غرس القيم', 'نموذج تجريبيّ — الدرس كاملًا بقالب «القارب» · المحتوى منقولٌ حرفيًّا من دليل المعلمة')

CSS = open(os.path.join(SCR, 'lesson.css'), encoding='utf-8').read() + open(os.path.join(SCR, 'tabs.css'), encoding='utf-8').read()
JS = open(os.path.join(SCR, 'lesson.js'), encoding='utf-8').read()
shell = shell.replace('</style></head>', CSS + '</style><script src="../brand/guide-icons.js?v=3"></script></head>', 1)
shell = shell.replace('</body></html>', '<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js" defer></script><script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js" defer></script><script>' + JS + '</script><script src="motion.js?v=14" defer></script></body></html>')
open(os.path.join(ROOT, '_boat', f'{SLUG}.html'), 'w', encoding='utf-8').write(shell)
print('lesson ok', SLUG, len(shell), [t for _, t in tabs])
