# -*- coding: utf-8 -*-
"""بطاقات مركز اللغة في «أنا مؤمن» وأوراقه: python -X utf8 tools/lesson-v2/amn/markaz_lugha_cards.py
الكلمات والأدوات من صفحتَي المركز نفسهما (tools/lesson-v2/src/amn-markaz-lugha-lesson*.html). عدّلي هنا لا في الناتج."""
import sys, os
sys.path.insert(0, 'tools/lesson-v2/am')
import cardkit
from cardkit import *
subject('markaz-lugha', 'amn-markaz-lugha-lesson', 'مركز اللغة'); NOW['unit'] = 'أنا مؤمن'
cardkit.CSS += (('print-mm', 'q1'), ('print-al', 'a1'), ('print-mn', 'n1')); cardkit.WSX = (('print-al', 'a1'), ('print-mn', 'n1'))
V = 'assets/lesson-v2/words/'
WEB.update({w: V + f + '.webp' for w, f in {'نَخلة': 'nakhla', 'رُمّان': 'rumman', 'ريحان': 'rayhan', 'فاكهة': 'fakiha', 'فيل': 'fil', 'صخرة': 'sakhra', 'صقر': 'saqr', 'حِصان': 'hisan', 'حوت': 'hut', 'ذِئب': 'dhib', 'ذهب': 'dhahab'}.items()})
NOP = {w for w in WEB if WEB[w].startswith(V) and not os.path.exists(WEB[w])}   # كلمةٌ لم تصل صورتها بعد: تُطبع مكتوبةً
WEB['نَجم'] = W + 'nujum.jpg'; PIC.pop('حوت', None)
L6 = (('نَ', 'النون', 'نَجم', 'نَخلة'), ('رَ', 'الراء', 'رُمّان', 'ريحان'), ('فَ', 'الفاء', 'فاكهة', 'فيل'), ('صَ', 'الصاد', 'صخرة', 'صقر'), ('حَ', 'الحاء', 'حِصان', 'حوت'), ('ذَ', 'الذال', 'ذِئب', 'ذهب'))
DONE = 'أصاب مستقلًّا · أصاب بمساعدة · '

# ───── ١ · فرز الصور بحسب صوت الحرف
label = lambda a, b: sheet_('', '<div class="fc lbl">' + ''.join(f'<article><h2>{x[0]}</h2><p>سلّة {x[1]}</p></article>' for x in (a, b)) + '</div>')
pw = lambda w: f'<span>{"" if w in NOP else pic(w)}<em>{w}</em></span>'
board = sheet_('', '<div class="bd6">' + ''.join(f'<div><b>{l}</b><small>{n}</small>{pw(a)}{pw(b)}</div>' for l, n, a, b in L6) + '</div>')
cards('1', 'بطاقات سلال الحروف وصور الفرز', ['ستّ بطاقات حروفٍ كبيرة تُلصق على السلال، ثمّ اثنتا عشرة صورةً (صورتان لكلّ حرف)، ثمّ لوحة الحروف الستّة مرجعًا للطفل، ثمّ جدول الرصد.', 'تُطبع نسخةٌ من الصور لكلّ مجموعة، وتُخلط قبل الفرز. ' + CUT],
  ''.join(label(*L6[i:i+2]) for i in (0, 2, 4)) + ''.join(grid(3, 'pw hh al', [f'<article class="c wd{" big" if x[j] in NOP else ""}">{"" if x[j] in NOP else pic(x[j])}<h2>{x[j]}</h2></article>' for x in L6]) for j in (2, 3)) + board +
  rasd([x[0] for x in L6], 'المعيار: أربعةُ حروفٍ صحيحةٍ من ستّة، ويُعاد النشاطُ في الأسبوع التالي لمن لم يبلغها.', DONE + 'لم يميّز').replace('class="p rsd"', 'class="p rsd rl"'))
pick = lambda w, a, b: f'<div class="pk">{pic(w)}<span><b>{a}</b><i></i></span><span><b>{b}</b><i></i></span></div>'
ws('1', 'أسمع أوّل الكلمة', 'ورقة مركز اللغة ١: فرز الصور بحسب صوت الحرف. تُستعمل بعد الفرز في السلال.', [
  ('بأيّ حرفٍ تبدأ؟', 'تنطق المعلمة اسم الصورة، ويلوّن الطفل الدائرة تحت حرفها الأوّل.', '<div class="pks">' + pick('نَجم', 'نَ', 'رَ') + pick('صخرة', 'فَ', 'صَ') + pick('حوت', 'حَ', 'ذَ') + pick('فاكهة', 'صَ', 'فَ') + '</div>'),
  ('أصل كلّ صورةٍ بسلّة حرفها', 'أسمع الصوت الأوّل، ثمّ أصل.', '<div class="zz bk"><div>' + ''.join(f'<span>{pic(x)}<i></i></span>' for x in ('ريحان', 'ذهب', 'نَخلة', 'حِصان')) + '</div><div>' + ''.join(f'<span><i></i><svg class="bsk" viewBox="0 0 100 98"><path d="M8 14H92L84 94H16Z"/><path d="M3 6H97V16H3Z"/><text x="50" y="{y}" text-anchor="middle">{l}</text></svg></span>' for l, y in (('حَ', 66), ('نَ', 72), ('رَ', 66), ('ذَ', 74))) + '</div></div>'),
  ('أيّ صورةٍ لا تبدأ بصوت «صَ»؟', SAY, opts(['صخرة', 'رُمّان', 'صقر'], 'few'))])

# ───── ٢ · تحديد موضع الحرف في الكلمة
PL = ('أوّل الكلمة', 'وسط الكلمة', 'آخر الكلمة')
wheel = lambda x, y, q=9: c(x, y, q, '#8A4B2A') + c(x, y, q*.36, A)
def wagon(t): return f'<svg viewBox="0 0 180 66">{r(2, 47, 176, 4, D, 2)}{r(14, 8, 152, 42, A, 4)}{r(14, 8, 152, 6, D, 3)}{r(40, 19, 100, 22, "#FFFDF7", 3)}{wheel(42, 54)}{wheel(138, 54)}<text x="90" y="35" font-size="13" text-anchor="middle">{t}</text></svg>'
LOCO = f'<svg viewBox="0 0 180 66">{r(2, 47, 90, 4, D, 2)}{r(52, 14, 40, 36, A, 3)}{r(47, 8, 50, 8, "#7C8A4A", 3)}{r(61, 21, 18, 15, "#FFFDF7", 2)}{r(90, 26, 50, 24, B, 8)}{r(116, 12, 10, 16, "#8A4B2A", 2)}{r(112, 9, 18, 5, "#8A4B2A", 2)}{r(137, 26, 8, 24, "#7C8A4A", 4)}{wheel(64, 54)}{wheel(92, 54)}{wheel(124, 54)}</svg>'
train = sheet_('trn', ''.join(f'<div>{x}</div>' for x in (LOCO, *map(wagon, PL))))
WD = ('|نَ|صَحَ', 'قَ|نِ|عَ', 'عَجَ|نَ|', '|رَ|فَعَ', 'عَ|رَ|ضَ', 'أَمَ|رَ|', '|فَ|تَحَ', 'قَ|فَ|زَ', 'وَقَ|فَ|', '|صَ|عِدَ', 'حَ|صَ|دَ', 'نَقَ|صَ|', '|حَ|ضَرَ', 'بَ|حَ|ثَ', 'نَجَ|حَ|', '|ذَ|هَبَ', 'نَ|ذَ|رَ', 'أَخَ|ذَ|')
e = lambda w: w.replace('|', '<em>', 1).replace('|', '</em>', 1)
FM = (('النون', 'نـ', 'ـنـ', 'ـن'), ('الراء', 'ر', 'ـر', 'ـر'), ('الفاء', 'فـ', 'ـفـ', 'ـف'), ('الصاد', 'صـ', 'ـصـ', 'ـص'), ('الحاء', 'حـ', 'ـحـ', 'ـح'), ('الذال', 'ذ', 'ـذ', 'ـذ'))
forms = sheet_('', '<div class="fm6"><span></span>' + ''.join(f'<small>{p}</small>' for p in PL) + ''.join(f'<small>{n}</small>' + ''.join(f'<b>{x}</b>' for x in f) for n, *f in FM) + '</div>')
cards('2', 'قطار المواضع وبطاقات الكلمات', ['القاطرة وثلاث عربات تُلصق متتابعةً من اليمين، ثمّ ثماني عشرة كلمةً حرفُها ملوّن (ثلاثٌ لكلّ حرف: في أوّلها ووسطها وآخرها)، ثمّ لوحة أشكال الحروف مرجعًا للطفل، ثمّ جدول الرصد.', 'تُطبع نسخةٌ من الكلمات لكلّ مجموعة، وتُخلط قبل التصنيف. ' + CUT],
  train + ''.join(grid(3, 'pw ps', [f'<article class="c"><h2 class="wx">{e(w)}</h2></article>' for w in WD[i:i+6]]) for i in (0, 6, 12)) + forms +
  rasd(PL, 'المعيار: يصنّف أربعَ بطاقاتٍ صحيحةٍ من ستّ، ويُعاد النشاطُ في الأسبوع التالي لمن لم يبلغها.', DONE + 'لم يحدّد'))
MW = '<svg viewBox="0 0 100 70"><path d="M8 8H92V50H8Z"/><circle cx="28" cy="58" r="8"/><circle cx="72" cy="58" r="8"/></svg>'
ws('2', 'أين يقع الحرف؟', 'ورقة مركز اللغة ٢: تحديد موضع الحرف في الكلمة. تُستعمل بعد اللعب بقطار المواضع.', [
  ('أين الحرف الملوّن؟', 'ألوّن العربة: أوّل الكلمة، أو وسطها، أو آخرها.', '<div class="wh3 wg cx"><span></span>' + ''.join(f'<small>{a}</small>' for a in PL) + ''.join(f'<b>{e(w)}</b>' + MW*3 for w in ('|رَ|فَعَ', 'أَخَ|ذَ|', 'حَ|صَ|دَ', '|فَ|تَحَ')) + '</div>'),
  ('ألوّن كلّ حرف نون', 'النون حرفٌ واحد وإن اختلف شكله باختلاف موضعه.', lg('نـ ر ـنـ صـ ـن ـف ـنـ ذ نـ ـن')),
  ('أحيط حرف الحاء بدائرة', 'تقرأ المعلمة الكلمة، ثمّ يقول الطفل أين الحاء: في أوّلها أم وسطها أم آخرها.', '<div class="wordwrap">' + ''.join(f'<span class="wordcard">{w}</span>' for w in ('بَحَثَ', 'نَجَحَ', 'حَضَرَ')) + '</div>')])
