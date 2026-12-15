# -*- coding: utf-8 -*-
# إعادة بناء بصريّ لتبويب «دليل الدرس كامل» — النصّ حرفيّ، البنية جديدة
import re

def I(d, w=1.7, fill='none'):
    return f'<svg viewBox="0 0 24 24" fill="{fill}" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
SV = {
 'play': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8.5 5.8v12.4c0 .8.9 1.3 1.6.9l9.6-6.2c.6-.4.6-1.3 0-1.7l-9.6-6.2c-.7-.5-1.6 0-1.6.8z" fill="currentColor"/></svg>',
 'ext': I('<path d="M14 4h6v6"/><path d="M20 4l-8.5 8.5"/><path d="M18 14v4.5A1.5 1.5 0 0 1 16.5 20h-11A1.5 1.5 0 0 1 4 18.5v-11A1.5 1.5 0 0 1 5.5 6H10"/>'),
 'print': I('<path d="M7 9V4h10v5"/><rect x="3.5" y="9" width="17" height="8" rx="2"/><path d="M7 14h10v6H7z"/><path d="M16.5 11.8h.01"/>'),
 'home': I('<path d="M4 11.5 12 5l8 6.5"/><path d="M6 10v9h12v-9"/><path d="M10 19v-5h4v5"/>'),
 'clock': I('<circle cx="12" cy="12" r="8"/><path d="M12 8v4.3l2.8 1.7"/>'),
 'know': I('<path d="M9 18h6"/><path d="M10 21h4"/><path d="M12 3a6 6 0 0 0-3.6 10.8c.6.5 1 1.2 1 2V16h5.2v-.2c0-.8.4-1.5 1-2A6 6 0 0 0 12 3z"/>'),
 'heart': I('<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>'),
 'skill': I('<path d="M9 4h6v3.2a2 2 0 1 0 3 0V4h2v6h-2.8a2 2 0 1 0 0 3H20v7H4v-7h3.2a2 2 0 1 0 0-3H4V4z"/>'),
 'film': I('<rect x="3.5" y="5" width="17" height="14" rx="2.5"/><path d="M10 9.5v5l4.2-2.5z" fill="currentColor"/>'),
}
LAW = {
 'نظافة': I('<path d="M4.5 7h15"/><path d="M9.5 7V4.8h5V7"/><path d="M6.5 7l1.1 12.2c.1.8.7 1.3 1.5 1.3h5.8c.8 0 1.4-.5 1.5-1.3L17.5 7"/><path d="M10.2 11v5.5M13.8 11v5.5"/>'),
 'إنصات': I('<path d="M7 9.8a5 5 0 1 1 10 0c0 2.5-1.5 3.5-2.5 4.5-.8.8-1 1.6-1 2.6a3 3 0 0 1-5.6 1.5"/><path d="M10 10a2 2 0 1 1 4 0c0 1.3-1.1 1.7-1.6 2.3"/>'),
 'حفظ اللسان واليد': I('<path d="M12 3.5 5.5 6v5.3c0 4.2 2.8 7.4 6.5 8.9 3.7-1.5 6.5-4.7 6.5-8.9V6z"/><path d="m9.2 12 2 2 3.8-4"/>'),
 'جلوس مؤدَّب': I('<rect x="3.5" y="12" width="17" height="5" rx="2.5"/><path d="M6.5 17v2.5M17.5 17v2.5"/><path d="M7.5 12V7.5c0-1 .8-1.8 1.8-1.8h5.4c1 0 1.8.8 1.8 1.8V12"/>'),
 'رفع اليد': I('<path d="M8.5 12.5V6a1.5 1.5 0 0 1 3 0v5"/><path d="M11.5 10.5V4.5a1.5 1.5 0 0 1 3 0v6"/><path d="M14.5 10.5V6a1.5 1.5 0 0 1 3 0v8a6 6 0 0 1-6 6h-.6a5.5 5.5 0 0 1-4.3-2.1l-3-3.8a1.6 1.6 0 0 1 2.4-2.1l2 2V9a1.5 1.5 0 0 1 3 0"/>'),
}
AN = lambda n: str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))
def toint(t): return int(re.sub(r'\D', '', t.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789'))) or 0)
def minutes(n): return f'{AN(n)} ' + ('دقائق' if 3 <= n <= 10 else 'دقيقة')
def strip(t): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', t)).strip()

def block(h, start):
    """نهاية الـdiv المتوازن الذي يبدأ عند start"""
    d = 0
    for m in re.finditer(r'<(/?)div\b[^>]*>', h[start:]):
        d += -1 if m.group(1) else 1
        if d == 0: return start + m.end()
    return len(h)
def card_with(h, needle):
    i = h.find(needle)
    if i < 0: return None
    s = h.rfind('<div class="card', 0, i)
    return s, block(h, s)

def say(html):
    out = []; depth = 0
    for tok in re.split(r'(<[^>]+>)', html):
        if tok.startswith('<'):
            if re.match(r'<div\b', tok): depth += 1
            elif tok.startswith('</div'): depth -= 1
            out.append(tok)
        else:
            out.append(re.sub(r'«([^«»]{6,})»', r'<q class="say">«\1»</q>', tok) if depth == 0 else tok)
    return ''.join(out)

KIND = [('المعنى المركزي', 'st-key'), ('تصحيح فهم', 'st-fix'), ('الجملة الختامية', 'st-end')]
HUE = {'كتابي المنير': 155, 'علّمني ربي': 195, 'أحبك ربي': 95, 'قال رسولي': 62, 'أدب واقتداء': 115, 'لساني عربي': 252, 'مهاراتي': 35}

def quick_sheet(h):
    a = h.find('<div class="quick-sheet">')
    if a < 0: return h
    b = block(h, a); seg = h[a:b]
    def li(m):
        t = m.group(1).strip()
        mm = re.match(r'([^:«﴿]{3,40}?):\s*(.+)$', t, re.S)
        return f'<li><b>{mm.group(1)}</b><span>{mm.group(2)}</span></li>' if mm else f'<li><b>{t}</b></li>'
    seg = re.sub(r'<li>(.*?)</li>', li, seg, flags=re.S)
    tot = 0
    def ph(m):
        nonlocal tot
        n = toint(m.group(2)); tot += n
        return f'<div class="qs-ph-h"><span class="qs-n"></span><b>{m.group(1).strip()}</b><span class="qs-min">{SV["clock"]}{minutes(n)}</span></div>'
    seg = re.sub(r'<div class="qs-ph-h"><span class="qs-n">[^<]*</span>(.*?)<span class="qs-min">([^<]*)</span></div>', ph, seg, flags=re.S)
    seg = re.sub(r'<div class="qs-head">\s*(.*?)\s*—\s*(.*?)</div>',
                 lambda m: f'<div class="qs-head"><div><b>{m.group(1)}</b><small>{m.group(2)}</small></div><span class="qs-total">{SV["clock"]}مدّة اللقاء {minutes(tot)}</span></div>', seg, count=1, flags=re.S)
    seg = re.sub(r'<div class="qs-home">\s*<strong>(.*?):?</strong>\s*(.*?)</div>',
                 lambda m: f'<div class="qs-home"><span class="ic">{SV["home"]}</span><div><b>{m.group(1).rstrip(":")}</b>{m.group(2)}</div></div>', seg, count=1, flags=re.S)
    return h[:a] + seg + h[b:]

def objectives(h):
    h = re.sub(r'<div>\s*<div class="lbl">أهداف عامة</div>\s*<div>', '<div class="obj-gen"><div class="lbl">أهداف عامة</div><div class="obj-lead">', h, count=1)
    h = h.replace('<div class="lbl">أهداف التعلّم المحدّدة (الإجرائيّة)</div>', '<div class="lbl obj-sub">أهداف التعلّم المحدّدة (الإجرائيّة)</div>', 1)
    DOM = {'معرفية': ('k', 'know'), 'وجدانية قيمية': ('v', 'heart'), 'مهارية تطبيقية': ('m', 'skill')}
    def dom(m):
        name = m.group(1); objs = m.group(2); k, ic = DOM[name]
        n = len(re.findall(r'class="obj"', objs))
        return f'<div class="dom dom-{k}"><div class="dom-h"><span class="dic">{SV[ic]}</span><b>{name}</b><small>{AN(n)} {"أهداف" if 3 <= n <= 10 else "هدفان" if n == 2 else "هدف"}</small></div>{objs}</div>'
    return re.sub(r'<div>\s*<div class="lbl">(معرفية|وجدانية قيمية|مهارية تطبيقية)</div>((?:\s*<div class="obj">(?:(?!</div>).)*</div>)+)\s*</div>', dom, h, flags=re.S)

def values(h):
    r = card_with(h, '<div class="lbl">القيم والمفاهيم والاستراتيجيات</div>')
    if not r: return h
    s, e = r; c = h[s:e]
    g = dict((k, v.strip()) for k, v in re.findall(r'<b>(القيم|المفاهيم|الاستراتيجيات):</b>([^<]*)', c))
    items = lambda k: [x.strip() for x in g.get(k, '').split('·') if x.strip()]
    new = ('<div class="card vcard"><div class="lbl">القيم والمفاهيم والاستراتيجيات</div>'
        f'<div class="vg"><h5>القيم</h5><div class="pills val">{"".join(f"<span>{x}</span>" for x in items("القيم"))}</div></div>'
        f'<div class="vg"><h5>المفاهيم</h5><ol class="concepts">{"".join(f"<li>{x}</li>" for x in items("المفاهيم"))}</ol></div>'
        f'<div class="vg"><h5>الاستراتيجيات</h5><div class="pills str">{"".join(f"<span>{x}</span>" for x in items("الاستراتيجيات"))}</div></div></div>')
    return h[:s] + new + h[e:]

def stimulus(h):
    r = card_with(h, 'المثير</div>')
    if not r: return h
    s, e = r; c = h[s:e]
    f = re.search(r'<b>النوع:</b>\s*(.*?)\s*·\s*<b>الوظيفة:</b>\s*(.*?)</div>', c, re.S)
    minis = re.findall(r'<div class="mini">(.*?)</div>', c, re.S)
    minis = [m for m in minis if 'النوع:' not in m]
    def head(t):
        t = t.strip(); mm = re.match(r'((?:<i[^>]*></i>\s*)?)([^:«]{3,30}):\s*(.+)$', t, re.S)
        return f'{mm.group(1)}<b>{mm.group(2)}</b><span>{mm.group(3)}</span>' if mm else f'<span>{t}</span>'
    facts = f'<dl class="mfacts"><div><dt>النوع</dt><dd>{f.group(1)}</dd></div><div><dt>الوظيفة</dt><dd>{f.group(2)}</dd></div></dl>' if f else ''
    new = f'<div class="card mcard"><div class="lbl">المثير</div>{facts}<ol class="mseq">{"".join(f"<li>{head(m)}</li>" for m in minis)}</ol></div>'
    return h[:s] + new + h[e:]

def materials(h):
    r = card_with(h, '<div class="lbl">المواد المساعدة</div>')
    if not r: return h
    s, e = r; c = h[s:e]
    minis = [re.sub(r'^\s*(?:<i[^>]*></i>)?\s*•?\s*', '', m).strip() for m in re.findall(r'<div class="mini">(.*?)</div>', c, re.S)]
    lis = ''.join(f'<li><label><input type="checkbox"><span>{m}</span></label></li>' for m in minis)
    return h[:s] + f'<div class="card chcard"><div class="lbl">المواد المساعدة</div><ul class="checks">{lis}</ul><p class="chhint">علّمي على ما جهّزتِه — للتذكير فقط ولا يُحفظ.</p></div>' + h[e:]

def links(h):
    def yt(m):
        title = strip(m.group(2)).replace('▶', '').replace('(يوتيوب)', '').replace('أنشودة', '').strip()
        return (f'<a class="media-yt" href="{m.group(1)}" target="_blank" rel="noopener"><span class="pl">{SV["play"]}</span>'
                f'<span class="mt"><small>أنشودة · تُفتح على يوتيوب</small><b>{title}</b></span><span class="ex">{SV["ext"]}</span></a>')
    h = re.sub(r'<a class="linkbtn" href="(https?://[^"]*youtu[^"]*)"[^>]*>(.*?)</a>', yt, h, flags=re.S)
    def pr(m):
        t = strip(m.group(2)); x, _, y = t.partition('—')
        return (f'<a class="print-link" href="{m.group(1)}" target="_blank" rel="noopener"><span class="pl">{SV["print"]}</span>'
                f'<span class="mt"><b>{x.strip()}</b><small>{y.strip()}</small></span><span class="ex">{SV["ext"]}</span></a>')
    h = re.sub(r'<a class="linkbtn" href="([^"]+)"[^>]*>(.*?)</a>', pr, h, flags=re.S)
    # بطاقات الأركان: الرابط زرٌّ في المنتصف تحت البطاقات
    m = re.search(r'(<div class="acards-lead">.*?)\s*<a href="([^"]+)"[^>]*>.*?</a>\s*</div>', h, re.S)
    if m:
        h = h[:m.start()] + m.group(1) + '</div>' + h[m.end():]
        a = h.find('<div class="deedgrid">'); e = block(h, a)
        h = h[:e] + f'<div class="deck-act"><a class="btn-print" href="{m.group(2)}" target="_blank" rel="noopener">{SV["print"]}<span>اطبعي البطاقات بالحجم الكبير</span></a></div>' + h[e:]
    return h

def activity(h):
    h = h.replace('<div class="row2">', '<div class="row2 facts">')
    h = re.sub(r'<div class="miniblock"><b>خطوات التنفيذ</b></div>\s*<ol>', '<h4 class="ah">خطوات التنفيذ</h4><ol class="stepper">', h)
    h = re.sub(r'<div class="miniblock"><b>(أسئلة أثناء النشاط)</b></div>\s*<div class="opts">', r'<h4 class="ah">\1</h4><div class="opts askq">', h)
    h = re.sub(r'<div class="miniblock"><b>(اختيارات حسب حاجة الطفل)</b></div>\s*<div class="opts">', r'<h4 class="ah">\1</h4><div class="opts needs">', h)
    return h

def reorder(h):
    # «مسار بداية اللقاء» ينتقل إلى ما بعد «حول الدرس» مباشرةً (قبل سير اللقاء)
    i = h.find('مسار بداية اللقاء</h2>')
    if i < 0: return h
    s = h.rfind('<div class="sec-head', 0, i)
    o = h.find('<div class="opening">', i); e = block(h, o)
    seg = h[s:e]; h = h[:s] + h[e:]
    m = h.find('<div class="mainflow">')
    seg = seg.replace('class="sec-head first"', 'class="sec-head"')
    return h[:m] + seg + h[m:]

def side_layout(h):
    a = h.find('<aside class="lside">')
    if a < 0: return h
    e = h.find('</aside>', a)
    seg = h[a:e]
    def take(needle):
        nonlocal seg
        i = seg.find(needle)
        if i < 0: return ''
        s = seg.rfind('<div class="card', 0, i); t = block(seg, s)
        c = seg[s:t]; seg = seg[:s] + seg[t:]; return c
    vals = take('القيم والمفاهيم والاستراتيجيات</div>'); voc = take('>المفردات</div>')
    ayat = take('>الآيات والأحاديث</div>'); mot = take('>المثير</div>')
    mat = take('>المواد المساعدة</div>'); lnk = take('>ترابط المواد</div>')
    cols = (f'{vals}{voc}<div class="cols"><div class="col">{lnk}</div>'
            f'<div class="col">{ayat}</div></div>{mot}{mat}')
    seg = seg.rstrip() + cols
    return h[:a] + seg + h[e:]

def enhance(h):
    def step(m):
        body = m.group(1); cls = 'step'
        for k, c in KIND:
            if k in body[:200]: cls += ' ' + c
        return f'<div class="{cls}">' + say(body)
    h = re.sub(r'<div class="step">(.*?)(?=<div class="step|</div>\s*</div>\s*</div>\s*<div class="sec-head)', step, h, flags=re.S)
    h = re.sub(r'((?:<div class="qapair">(?:(?!</div>).)*</div>\s*)+)', r'<div class="qagrid">\1</div>', h, flags=re.S)
    h = re.sub(r'<div class="dua">(\s*<div class="seal">[^<]*</div>\s*<div class="l">[^<]*كفارة)', r'<div class="dua kaffara">\1', h)
    h = re.sub(r'<div class="dua">(\s*<div class="seal">[^<]*</div>\s*<div class="l">[^<]*طلب العلم)', r'<div class="dua dua-open">\1', h)
    a = h.find('<div class="flow-card'); b = h.find('<div class="les">')
    if 0 < a < b: h = h[:a] + '<div class="opening">' + h[a:b] + '</div>' + h[b:]
    h = h.replace('<div class="flow">', '<p class="legend"><q class="say">«هكذا»</q> يظهر كلامُ المعلمة للأطفال — تقوله بنصّه أو بمعناه.</p><div class="flow">', 1)
    # أيقونات قوانين الفصل أكبر
    a = h.find('<div class="law-grid">')
    if a > 0:
        e = block(h, a)
        seg = re.sub(r'<i class="gi" data-i="([^"]+)"[^>]*></i>\s*', lambda m: f'<span class="lic">{LAW.get(m.group(1), "")}</span>', h[a:e])
        h = h[:a] + seg + h[e:]
    # الفيديو: عنوان وملاحظة
    h = re.sub(r'(<div class="step-media">.*?)<div class="cap">\s*((?:(?!</div>|<small).)*?)\s*—\s*((?:(?!</div>).)*?)</div>',
               lambda m: m.group(1) + f'<div class="cap"><span class="vic">{SV["film"]}</span><span><b>{strip(m.group(2))}</b><small>{m.group(3)}</small></span></div>', h, count=1, flags=re.S)
    h = re.sub(r'<span class="chip v">([^<]+)</span>', lambda m: f'<span class="chip v" style="--h:{HUE.get(m.group(1).strip(), 195)}">{m.group(1)}</span>', h)
    for f in (quick_sheet, objectives, values, stimulus, materials, links, activity, side_layout, reorder): h = f(h)
    return h
