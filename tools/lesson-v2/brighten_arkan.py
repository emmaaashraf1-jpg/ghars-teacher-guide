# -*- coding: utf-8 -*-
"""تفتيح صور الأركان الغامقة (متوسّط السطوع أقلّ من ١٢٥) في assets/arkan-img بلا تغيير محتواها: python -X utf8 tools/lesson-v2/brighten_arkan.py
يرفع الظلال ونصف الدرجات على السطوع وحده. الأصول في تاريخ git. شُغّل مرّةً في 2026-12؛ ln-d4-maktaba (مشهد ليل) تبقى دون الحدّ، فإعادة التشغيل تفتّحها ثانيةً."""
import re, subprocess, numpy as np
from PIL import Image
used = set()
for f in subprocess.run(['git', '-c', 'core.quotepath=off', 'ls-files', '*.html'], capture_output=True, encoding='utf8').stdout.split('\n'):
    if f and '/' not in f and not f.startswith('_'): used |= set(re.findall(r'assets/arkan-img/[^"\')\s?]+\.(?:webp|jpg|png)', open(f, encoding='utf8').read()))
for p in sorted(used):
    im = Image.open(p); im.load(); x = np.asarray(im.convert('RGB')).astype(float)/255; L = x @ [.299, .587, .114]
    if L.mean()*255 >= 125: continue
    n = L**np.clip(np.log(.58)/np.log(max(L.mean(), .2)), .5, 1)
    y = (x*(n/np.maximum(L, .02))[..., None]*.8 + n[..., None]*.2)*[.985, 1, 1.03]
    o = Image.fromarray((np.clip(y, 0, 1)*255).round().astype('uint8'))
    o.save(p, **({'quality': 88} if p.endswith('webp') else {'quality': 88, 'optimize': True, 'progressive': True}))
    print(p, round(L.mean()*255), '→', round(np.asarray(o.convert('L')).mean()))
