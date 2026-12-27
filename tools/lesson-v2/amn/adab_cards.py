# -*- coding: utf-8 -*-
"""بطاقات «أدب واقتداء ١» في «أنا مؤمن» (إكرام الضيف) وورقة عمله: python -X utf8 tools/lesson-v2/amn/adab_cards.py
الحديث وخطوات الاستقبال من اللقاء نفسه (tools/lesson-v2/src/amn-adab-lesson1.html). عدّلي هنا لا في الناتج. وبطاقات اللقاء ٢ «صح / خطأ» ملفٌّ مستقلّ."""
import sys
sys.path[:0] = ['tools/lesson-v2/am']
import cardkit
import cards_links as cl
from cardkit import *
subject('adab', 'amn-adab-lesson', 'أدب واقتداء'); NOW['unit'] = 'أنا مؤمن'
cardkit.CSS += (('print-an', 'n1'),); cardkit.WSX = (('print-an', 'n1'),)
WEB.update({'طفلٌ يفتح الباب للضيف': W + 'felt-tarhib.jpg', 'طفلان يتبادلان السلام': W + 'felt-salam.jpg', 'طفلٌ يقدّم التمر والقهوة للضيف': W + 'felt-ikram-dayf.jpg', 'طفلةٌ تقدّم الطعام للضيفة': W + 'felt-taqdim-taam.jpg',
            'مجلس الضيوف': W + 'majlis.jpg', 'ضيافةٌ من القهوة والتمر': 'assets/lesson-v2/act/amn-adab-lesson1.webp', 'طفلةٌ تسقي الزرع': W + 'felt-saqy.jpg', 'فاكهة': W + 'fawakih.jpg'})
cardkit.SCENE += tuple(k for k in WEB if k not in ('يد', 'قدم', 'عين', 'أذن', 'فاكهة'))
SC = ('طفلٌ يفتح الباب للضيف', 'طفلان يتبادلان السلام', 'طفلٌ يقدّم التمر والقهوة للضيف', 'طفلةٌ تقدّم الطعام للضيفة')
bub = f'<div class="bub"><svg viewBox="0 0 200 150" aria-hidden="true"><path d="M24 8H176A16 16 0 0 1 192 24V96A16 16 0 0 1 176 112H86L52 142V112H24A16 16 0 0 1 8 96V24A16 16 0 0 1 24 8Z" fill="#FBF3E8" stroke="{CO[0]}" stroke-width="3" stroke-linejoin="round"/></svg><b>أهلًا وسهلًا<br>تفضّل</b></div>'
smile = '<div class="sml"><b>أبتسم</b></div>'
STEP = ((pic(SC[0]), 'أفتح له الباب'), (pic(SC[1]), 'أسلّم'), (smile, 'بوجهٍ بشوش'), (bub, 'أرحّب'), (pic('مجلس الضيوف'), 'أقدّم له مكان الجلوس'), (pic('ضيافةٌ من القهوة والتمر'), 'أقدّم ما تيسّر من الضيافة'))
cards('1', 'بطاقات إكرام الضيف', ['ورقة الحديث، ثمّ أربع صورٍ لحسن استقبال الضيف بلا كلام، يستخرج منها الأطفال الأدب بأنفسهم، ثمّ ستّ بطاقات «كيف نستقبل الضيف؟».', 'بطاقة «أبتسم» كلمةٌ بلا صورة: تُريها المعلمة للأطفال بابتسامتها. ' + CUT + ' وورقة الحديث تُعلَّق أو تُرفع على حامل، ولا تُوضع على الأرض ولا بجانب الأحذية.'],
  sheet_('big1 ay1', '<h2><small>عن أبي هريرة رضي الله عنه عن النبيّ ﷺ قال:</small>«مَن كان يؤمن بالله واليوم الآخر فليُكرم ضيفه»</h2><p class="ds">رواه البخاري (٦٠١٨) ومسلم (٤٧)</p>') +
  ''.join(sheet_('sc2', ''.join(f'<div>{pic(x)}</div>' for x in SC[i:i+2])) for i in (0, 2)) +
  grid(3, 'pw stp', [f'<article class="c">{a}<h2>{t}</h2></article>' for a, t in STEP]))
ws('1', 'أُكرم ضيفي', 'ورقة أدب واقتداء ١: إكرام الضيف والترحيب به. تُستعمل بعد النشاط العمليّ «الترحيب بالضيف».', [
  ('أين الضيف؟', 'الضيف هو الشخص الذي يأتي لزيارتنا. ألوّن الدائرة تحت كلّ صورةٍ فيها ضيف.', opts([SC[0], 'طفلةٌ تسقي الزرع', SC[2]], 'few big')),
  ('ماذا أقدّم لضيفي؟', 'ألوّن الدائرة تحت ما يصلح للضيافة.', opts(['ماء', 'مفتاح', 'فاكهة', 'فرشاة', 'لبن'])),
  ('ألوّن مائدة الضيافة', 'وأقول لضيفي: أهلًا وسهلًا، تفضّل.', f'<img class="mdy" src="{W}col-maidat-diyafa.png" alt="مائدةٌ عليها قهوةٌ وتمر، للتلوين">')])

# ───── ٢ · إجابة الدعوة وآداب الزيارة: ورقة ركن الفنون «بطاقة آداب الزيارة»
WEB.update({'طفلٌ يطرق الباب برفق': W + 'felt-atrq.jpg', 'طفلةٌ تسلّم عند الباب': W + 'felt-astadhin.jpg', 'طفلةٌ تودّع صاحبة البيت': W + 'felt-arjaa.jpg'})
VIS = (('طفلٌ يطرق الباب برفق', 'أستأذن'), ('طفلةٌ تسلّم عند الباب', 'أسلّم'), ('طفلةٌ تودّع صاحبة البيت', 'أشكر المضيف'))
cardkit.SCENE += tuple(k for k, _ in VIS)
def visit():   # بيتٌ وبابٌ وزرعٌ بخطوطٍ فارغة تُملأ بالقصاصات، وإطارٌ من أشكالٍ فارغة
    fr = ''.join(f'<circle cx="{x}" cy="{y}" r="4.6"/>' for y in (8, 112) for x in range(8, 174, 11)) + ''.join(f'<circle cx="{x}" cy="{y}" r="4.6"/>' for x in (8, 173) for y in (18.4, 28.8, 39.2, 49.6, 60, 70.4, 80.8, 91.2, 101.6))
    pot = lambda x: f'<path d="M{x-8} 84H{x+8}L{x+5.500} 99H{x-5.500}ZM{x} 84V66"/><path d="M{x} 78Q{x-13} 77 {x-13} 64 {x-1} 65 {x} 78ZM{x} 78Q{x+13} 77 {x+13} 64 {x+1} 65 {x} 78ZM{x} 67Q{x-8} 58 {x} 49 {x+8} 58 {x} 67Z"/>'
    return (f'<svg class="vst" viewBox="0 0 181 120" role="img" aria-label="بطاقة آداب الزيارة، تُزيَّن بالقصاصات"><g fill="#fff" stroke="#4A3F36" stroke-width=".7" stroke-linejoin="round"><rect x="1" y="1" width="179" height="118" rx="5"/>{fr}<g transform="translate(0 -4)">'
      f'<path d="M66 99V52Q66 33 90.500 27 115 33 115 52V99Z"/><path d="M73 99V54Q73 41 90.500 36 108 41 108 54V99ZM90.500 36V99"/><path d="M77 62H86.500V74H77ZM94.500 62H104V74H94.500ZM77 80H86.500V93H77ZM94.500 80H104V93H94.500Z"/><circle cx="87.800" cy="77" r="1.200"/><circle cx="93.200" cy="77" r="1.200"/>{pot(42)}{pot(139)}<path d="M20 99H161"/></g></g>'
      f'<g text-anchor="middle" fill="{CO[0]}"><text x="90.500" y="21.500" font-size="7.500">آداب الزيارة</text><text x="90.500" y="102.500" font-size="5.400">إجابةُ الدعوة حقُّ المسلم</text></g></svg>')
cardkit.WSX += (('print-av', 'v1'),)
ws('2', 'بطاقة آداب الزيارة', 'ورقة أدب واقتداء ٢: إجابة الدعوة وآداب الزيارة، وهي ورقة ركن الفنون. تُجهَّز لها قصاصات ورقٍ ملوّن ولاصق.', [
  ('أزيّن بطاقة آداب الزيارة', 'ألصق قصاصات الورق الملوّن على الباب والزرع والإطار.', visit()),
  ('أذكر أدبًا من آداب الزيارة', 'ألوّن الدائرة تحت الأدب الذي ذكرته، وأقول: إجابةُ الدعوة حقُّ المسلم.', f'<div class="pcs few big">' + ''.join(f'<span>{pic(a)}<b>{w}</b><i></i></span>' for a, w in VIS) + '</div>')])
T, s = 'ورقة عمل «بطاقة آداب الزيارة»', 'لركن الفنون، ورقةٌ واحدة لكلّ طفل ↗'
cl.put('amn-adab-lesson2.html', 'amn-adab-lesson2', re.sub(r'<b>.*?</b><small>.*?</small>', lambda _: f'<b>{T}</b><small>{s}</small>', cl.m.replace('am-allamni-lesson3-cards', 'amn-adab-lesson2-print')), cl.A.pattern)
cl.put(f'{cl.M}amn-adab-lesson2.html', 'amn-adab-lesson2', f'    <a class="linkbtn" href="amn-adab-lesson2-print.html" target="_blank" rel="noopener" style="margin-top:10px"><i class="gi" data-i="طباعة / PDF" data-size="20"></i> {T} — {s}</a>\n', cl.A.pattern)
