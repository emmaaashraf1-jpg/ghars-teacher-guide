# -*- coding: utf-8 -*-
"""وحدة أنا مخلوق بالتصميم المعتمد: python -X utf8 tools/lesson-v2/build.py am
البيانات من am/data.py. نصّ الدروس يُعدَّل في src/."""
import json, os
U = dict(p='am', name='أنا مخلوق كرّمني الله', page='unit-makhluq.html', key='gq-makhluq-day', hero='makhlouq', v='am1', mo='3', knot=1)
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lessons.json'), encoding='utf-8'))
FILES = {f"{x['subj']}-{x['n']}": x['file'] for x in D}
X = lambda s, n, alt='', at=[], **k: dict(f=FILES[f'{s}-{n}'][:-5], k=f'{s}-{n}', s=s, alt=alt, at=at, **k)
LESSONS = [
 X('allamni', 1, 'عجلة دوّارة ملوّنة بسهم خشبيّ، وبجانبها بطاقات وسلّة', pic='am-a1', src='am-a1'),
]
