# -*- coding: utf-8 -*-
"""يستخرج بيانات وحدة العائلة من صفحاتها الأصليّة: lessons.json (الغلاف ومسار اليوم) وdays.json (جدول الأيّام).
يقرأ نسخة الوحدة قبل التصميم الجديد (da8f9812)، ويحفظ أصل كلّ درس في src/ إن لم يكن محفوظًا."""
import json, re, html, subprocess, os, sys
import lxml.html as L
REV = 'da8f9812'; SRC = 'tools/lesson-v2/src/'
SUB = {'family': 'allamni', 'kitabi': 'kitabi', 'lisani': 'lisani', 'maharati': 'maharati', 'ohb': 'ohb', 'qal-rasuli': 'rasuli', 'adab-iqtida': 'adab', 'markaz-lugha': 'markaz-lugha', 'markaz-math': 'markaz-math'}
get = lambda f: subprocess.run(['git', 'show', f'{REV}:{f}'], capture_output=True, check=True).stdout.decode('utf-8').replace('\r\n', '\n')
dom = lambda s: L.fromstring(re.sub(r'(?s)<(style|script)\b.*?</\1>', '', s))
t = lambda e: re.sub(r'\s+', ' ', e.text_content()).strip()
u = dom(get('unit-family.html')); days = []; files = []
KIND = {'dhikr': 'dhikr', 'meal': 'meal', 'corner': 'corner', 'yard': 'yard'}
tabs = u.xpath('//button[contains(@class,"daytab")]')
for b in tabs:
    n = int(b.get('data-d')); d = u.get_element_by_id(f'd{n}'); items = []
    subs = d.xpath('./div[contains(@class,"subtabs")]/button'); pans = d.xpath('./div[contains(concat(" ",@class," ")," subpanel ")]')
    by = {}
    for p in pans:
        h = [x.split('#')[0] for x in p.xpath('.//@href|.//@src|.//@data-src') if re.fullmatch(r'[\w-]+-lesson\d+\.html(#.*)?', x)]
        s = p.xpath('.//span[contains(concat(" ",@class," ")," subj ")]')
        if h and s: by[t(s[0])] = h[0]
    for s in subs:
        c = s.get('class').split(); k = next((KIND[x] for x in c if x in KIND), None); lab = t(s); src = ''
        if not k:
            k = 'manzoom' if lab == 'منظومة الوحدة' else 'lesson'
            if k == 'lesson': src = by[lab]; files.append(src)
        items.append(dict(label=lab, kind=k, src=src, time=''))
    days.append(dict(n=n, title=t(b.xpath('./span[@class="d-t"]')[0]), items=items))
assert len(files) == len(set(files)), files
out = []
for f in files:
    s = get(f)
    if not os.path.exists(SRC + f): open(SRC + f, 'w', encoding='utf-8', newline='\n').write(s)
    b = dom(s); m = re.fullmatch(r'(.+)-lesson(\d+)\.html', f); g = lambda c: t(b.xpath(f'//*[@class="{c}"]')[0])
    h1 = b.xpath('//h1')[0]; br = h1.find('br'); title = re.sub(r'\s+', ' ', (br.tail or '')).strip()
    raw = re.sub(r'<[^>]+>', '\n', re.sub(r'(?s)<(style|script|svg)\b.*?</\1>', '', s)); j = re.search(r'\n\s*جوهر اللقاء\s*\n\s*([^\n]+)', html.unescape(raw))
    cen = re.split(r'[؛.]', j[1])[0].strip() + '.' if j else ''
    out.append(dict(file=f, subj=SUB[m[1]], n=int(m[2]), title=title, meta=g('c-meta'), dur=(re.search(r'المدة: [^<·]+', s) or ['المدة: ٣٠ دقيقة'])[0].strip(), central=cen, ayah='', ref='', prep=[]))
J = lambda n, o: open(f'tools/lesson-v2/fam/{n}.json', 'w', encoding='utf-8', newline='\n').write(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
J('lessons', sorted(out, key=lambda x: (x['subj'], x['n']))); J('days', days)
for x in out: print(x['file'], '|', x['title'], '|', x['dur'], '|', x['central'])
for d in days: print(d['n'], d['title'], [i['label'] + ('=' + i['src'] if i['src'] else '') for i in d['items']])
