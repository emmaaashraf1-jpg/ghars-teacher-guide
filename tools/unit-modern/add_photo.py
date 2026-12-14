# -*- coding: utf-8 -*-
"""يأخذ أصل صورة الوحدة (من التنزيلات إن وُجد مطابق لنسخة المحادثة) ← _boat/modern/photo/<k>.webp
python -X utf8 tools/unit-modern/add_photo.py <k> <نسخة المحادثة> [flip]"""
import sys, glob, os
import numpy as np
from PIL import Image
k, src = sys.argv[1:3]; s = lambda i: np.asarray(i.convert('RGB').resize((48, 27)), float)
best = Image.open(src); a = s(best)
for f in sorted(glob.glob(os.path.expanduser('~/Downloads/*.png')), key=os.path.getmtime)[-12:]:
    i = Image.open(f)
    if abs(i.width / i.height - best.width / best.height) < .02 and np.abs(s(i) - a).mean() < 2: print('الأصل:', os.path.basename(f), i.size); best = i
best = best.convert('RGB').resize((1672, 941), Image.LANCZOS)
if 'flip' in sys.argv: best = best.transpose(Image.FLIP_LEFT_RIGHT)
best.save(f'_boat/modern/photo/{k}.webp', quality=94)
