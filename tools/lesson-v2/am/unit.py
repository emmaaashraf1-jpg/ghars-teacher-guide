# -*- coding: utf-8 -*-
"""وحدة أنا مخلوق بالتصميم المعتمد: python -X utf8 tools/lesson-v2/build.py am
البيانات من am/data.py. نصّ الدروس يُعدَّل في src/."""
import json, os
U = dict(p='am', name='أنا مخلوق كرّمني الله', page='unit-makhluq.html', key='gq-makhluq-day', hero='makhlouq', v='am1', mo='3', knot=1)
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lessons.json'), encoding='utf-8'))
FILES = {f"{x['subj']}-{x['n']}": x['file'] for x in D}
X = lambda s, n, alt='', at=[], **k: dict(f=FILES[f'{s}-{n}'][:-5], k=f'{s}-{n}', s=s, alt=alt, at=at, **k)
P = lambda x, y, t, z=3, r=0: (round(x / 14, 1), round(y / 10.5, 1), r, t, z)
# صور الأنشطة المصحَّحة لتطابق نصّ النشاط من am/acts.py
LESSONS = [
 X('allamni', 1, 'عجلة دوّارة ملوّنة بسهم خشبيّ، وبجانبها بطاقات وسلّة', pic='am-a1', src='am-a1'),
 X('allamni', 2, 'لوحة مغناطيسيّة عليها ستّ بطاقات مرقّمة من اليمين، وتحتها أرقام مغناطيسيّة من ١ إلى ٦'),
 X('allamni', 3, 'بطاقات مقلوبة مخفيّة وسلّة، وبجانبها ثلاث بطاقات مكشوفة: الأذن والعين والقلب', src='am-a1'),
 X('allamni', 4, 'لوحة «صِلْ»: على اليمين صور الأذن والعين والقلب، وعلى اليسار كلماتها: السمع والبصر والفؤاد', [P(x, y, t, 4) for x, y, t in ((464, 346, 'السمع'), (462, 570, 'البصر'), (458, 795, 'الفؤاد'))]),
 X('allamni', 5),
 X('allamni', 6, 'لوحة «صِلْ»: من اليمين العصفور والجمل والسمكة، ثمّ مسكن كلّ واحد، ثمّ طعامه'),
 X('allamni', 7),
 X('allamni', 8),
 X('allamni', 9, 'بطاقات قصّة رغيف الخبز مرتّبة من اليمين: سنابل القمح، ثمّ الطحن، ثمّ العجين، ثمّ الرغيف'),
 X('allamni', 10, 'أعواد مثلّجات ملوّنة مصفوفة على الطاولة', src='am-a1'),
 X('allamni', 11, 'سلّة القرعة وبجانبها قصاصات الأسئلة', src='am-a1'),
 X('allamni', 12, 'وعاء البيئة البحريّة فيه أصداف وأحجار وكائنات، وبجانبه صندوق بخانتين وبطاقات التصنيف'),
 X('allamni', 13),
 X('allamni', 14),
]
