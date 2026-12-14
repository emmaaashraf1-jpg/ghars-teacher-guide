"""ينقل صور الوحدات المتحرّكة من المسوّدة (_boat/modern) إلى assets/unit-photo ويركّبها في index.html.
التشغيل: python -X utf8 tools/unit-modern/install.py <رقم النسخة>   (ارفع الرقم مع كلّ تعديل: الكاش عند الزائر لا يسأل عن الملفّ ثانيةً)
الرجوع للوحات: git revert لتغيير index.html وحده؛ units-art وassets/unit-motion باقيتان كما هما."""
import re, shutil, sys
from pathlib import Path
V = sys.argv[1]; SRC = Path('_boat/modern'); OUT = Path('assets/unit-photo'); OUT.mkdir(parents=True, exist_ok=True)
t = open('index.html', encoding='utf-8', newline='').read()
trial = open('_index-modern.html', encoding='utf-8').read()
ks = re.findall(r'data-k="([^"]+)"', trial); assert len(ks) == 18
for k in ks:
    for s in ('-card', '-m', '-l'): shutil.copyfile(SRC / f'{k}{s}.webp', OUT / f'{k.split("/")[-1]}{s}.webp')
# المحرّك: مشاهد الصور المعتمدة وحدها، والخرائط تأخذ رقم نسخة السكربت
js = (SRC / 'modern.js').read_text(encoding='utf-8')
a = js.index(' var SC={'); b = js.index(' var VS=')
keep = [f"{k.split('/')[-1]}:{re.search(r'(?m)^.*?' + re.escape(chr(39) + k + chr(39) if '/' in k else k) + r':(\{.*?\})(?:,|\}};)?\s*$', js[a:b]).group(1)}" for k in ks]
js = js[:a] + ' var SC={' + ',\n  '.join(keep) + '};\n' + js[b:]
for x, y in ((r"""DIR=document.currentScript.src.replace(/[^\/]*$/,'');""", r"""SRC=document.currentScript.src,DIR=SRC.replace(/[^\/]*$/,''),Q=(SRC.match(/\?.*$/)||[''])[0];"""), ("i.src=DIR+n+'.webp';", "i.src=DIR+n+'.webp'+Q;")):
    assert js.count(x) == 1, x; js = js.replace(x, y)
open(OUT / 'unit-photo.js', 'w', encoding='utf-8', newline='\n').write(js)
# الصفحة
for k in ks:
    n = k.split('/')[-1]
    t, c = re.subn(r'<div class="card-art(?: mm)?"(?: data-card data-k="[^"]*")?(?: data-scene)?="?' + n + r'"|<div class="card-art mm" data-card data-k="' + n + r'"', f'<div class="card-art mm" data-card data-k="{n}"', t); assert c == 1, (n, c)
    t, c = re.subn(r'(data-k="' + n + r'">(?:<span class="soon-badge">[^<]*</span>)?<span class="card-num">[^<]*</span><img src=")[^"]*"', rf'\g<1>assets/unit-photo/{n}-card.webp?v={V}"', t); assert c == 1, (n, c)
t, c = re.subn(r'assets/(?:unit-motion/unit-motion|unit-photo/unit-photo)\.js\?v=\d+', f'assets/unit-photo/unit-photo.js?v={V}', t); assert c == 1
t = t.replace('.card-art{position:relative;aspect-ratio:4/3;', '.card-art{position:relative;aspect-ratio:16/9;')
mob = '    .card-art{aspect-ratio:16/9}\n'; pos = '    .card-art :is(img,canvas){object-position:50% 70%}\n'; assert t.count(mob) == 1
if pos not in t: t = t.replace(mob, mob + pos)
open('index.html', 'w', encoding='utf-8', newline='').write(t)
print('ركّبت', len(ks))
