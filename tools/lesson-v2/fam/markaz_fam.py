# -*- coding: utf-8 -*-
"""يبني صفحات مراكز «نعمة العائلة» السبع وحدها من مصادرها: python -X utf8 tools/lesson-v2/fam/markaz_fam.py
(تشغيل build.py fam يعيد كتابة اللقاءات كذلك، وفيها ما عُدّل بعد آخر بناء.)"""
import sys, re, os
sys.path[:0] = ['tools/lesson-v2']
import fam.unit as UM
os.environ.update(GH_DATA='fam/lessons.json', GH_DAYS='fam/days.json', GH_UNIT=UM.U['name'])   # كما في build.py
import markaz
V = re.search(r'markaz\.css\?v=(\w+)', open('markaz-lugha-lesson1.html', encoding='utf-8').read())[1]
markaz.build(V, lambda p, s: open(p, 'w', encoding='utf-8', newline='\n').write(s), UM)
