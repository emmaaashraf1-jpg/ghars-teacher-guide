# -*- coding: utf-8 -*-
# إعادة بناء بصريّ لبقيّة التبويبات — النصّ حرفيّ، البنية جديدة
import re
from p1_enhance import I, SV, AN, block, strip, say

IC = {
 'cut': I('<circle cx="6.5" cy="17.5" r="2.5"/><circle cx="6.5" cy="6.5" r="2.5"/><path d="M8.6 8 20 18.5M8.6 16 20 5.5"/>'),
 'down': I('<path d="M12 4v10"/><path d="m7.5 10 4.5 4.5 4.5-4.5"/><path d="M4.5 15.5v2.5c0 1 .8 1.8 1.8 1.8h11.4c1 0 1.8-.8 1.8-1.8v-2.5"/>'),
 'ring': I('<circle cx="12" cy="12" r="6.2"/><circle cx="12" cy="3.6" r="1.3" fill="currentColor"/><circle cx="12" cy="20.4" r="1.3" fill="currentColor"/><circle cx="4.7" cy="8" r="1.3" fill="currentColor"/><circle cx="19.3" cy="8" r="1.3" fill="currentColor"/><circle cx="4.7" cy="16" r="1.3" fill="currentColor"/><circle cx="19.3" cy="16" r="1.3" fill="currentColor"/>'),
 'basket': I('<path d="M3.5 10h17l-1.6 8.4c-.2.9-.9 1.6-1.9 1.6H7c-1 0-1.7-.7-1.9-1.6z"/><path d="M8 10l3-5.5M16 10l-3-5.5"/><path d="M9.5 13.5v3M14.5 13.5v3"/>'),
 'alert': I('<path d="M12 4.2 2.8 19.5h18.4z"/><path d="M12 10v4.2"/><path d="M12 17h.01"/>'),
 'check': I('<circle cx="12" cy="12" r="8.5"/><path d="m8.3 12.2 2.5 2.5 5-5.2"/>'),
 'x': I('<circle cx="12" cy="12" r="8.5"/><path d="m9.2 9.2 5.6 5.6M14.8 9.2l-5.6 5.6"/>'),
 'book': I('<path d="M12 6.5C10.2 5 7.6 4.5 4 4.5v13c3.6 0 6.2.5 8 2 1.8-1.5 4.4-2 8-2v-13c-3.6 0-6.2.5-8 2z"/><path d="M12 6.5v13"/>'),
 'shield': I('<path d="M12 3.5 5.5 6v5.3c0 4.2 2.8 7.4 6.5 8.9 3.7-1.5 6.5-4.7 6.5-8.9V6z"/><path d="m9.2 12 2 2 3.8-4"/>'),
 'ask': I('<path d="M5 5.5h14c.8 0 1.5.7 1.5 1.5v8.5c0 .8-.7 1.5-1.5 1.5h-7l-4.5 3.5V17H5c-.8 0-1.5-.7-1.5-1.5V7c0-.8.7-1.5 1.5-1.5z"/><path d="M10.2 9.5a1.9 1.9 0 1 1 2.6 1.7c-.5.3-.8.7-.8 1.3"/><path d="M12 14.4h.01"/>'),
 'say': I('<path d="M19 5.5H5c-.8 0-1.5.7-1.5 1.5v8.5c0 .8.7 1.5 1.5 1.5h7l4.5 3.5V17H19c.8 0 1.5-.7 1.5-1.5V7c0-.8-.7-1.5-1.5-1.5z"/><path d="M7.5 10h9M7.5 13h6"/>'),
 'bulb': SV['know'], 'heart': SV['heart'], 'skill': SV['skill'], 'clock': SV['clock'], 'home': SV['home'],
 'film': SV['film'], 'print': SV['print'], 'ext': SV['ext'],
 'arrow': I('<path d="M19 12H5"/><path d="m10 7-5 5 5 5"/>'),
 'link': I('<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1.2 1.2"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1.2-1.2"/>'),
 'target': I('<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.8"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/>'),
 'step': I('<path d="M4 18h5v-4h5v-4h6"/><path d="M17 7l3 3-3 3"/>'),
 'star': I('<path d="m12 4 2.4 5 5.4.6-4 3.7 1.1 5.3L12 16l-4.9 2.6 1.1-5.3-4-3.7 5.4-.6z"/>'),
 'eye': I('<path d="M2.8 12S6 6 12 6s9.2 6 9.2 6-3.2 6-9.2 6-9.2-6-9.2-6z"/><circle cx="12" cy="12" r="2.6"/>'),
 'hand': I('<path d="M8 12.5V7a1.5 1.5 0 0 1 3 0v4"/><path d="M11 10.5V5.5a1.5 1.5 0 0 1 3 0v5"/><path d="M14 10.5V7a1.5 1.5 0 0 1 3 0v7a6 6 0 0 1-6 6h-.5a5.5 5.5 0 0 1-4.3-2.1L4 15.3a1.6 1.6 0 0 1 2.4-2l1.6 1.6"/>'),
 'brush': I('<path d="M14.5 4.5l5 5-7.8 7.8-5-5z"/><path d="M6.7 12.3c-2 .3-3.2 2-3.2 4.2 0 1.2-.5 2.2-1 3 2.3 0 6.3-.4 7.2-4.2"/>'),
 'cards': I('<rect x="3.5" y="6.5" width="11" height="14" rx="2"/><path d="M8 4.5c0-.6.4-1 1-1h9.5c.6 0 1 .4 1 1v13c0 .6-.4 1-1 1"/>'),
 'ear': I('<path d="M7 9.8a5 5 0 1 1 10 0c0 2.5-1.5 3.5-2.5 4.5-.8.8-1 1.6-1 2.6a3 3 0 0 1-5.6 1.5"/><path d="M10 10a2 2 0 1 1 4 0c0 1.3-1.1 1.7-1.6 2.3"/>'),
 'moon': I('<path d="M19.5 14.5A8 8 0 0 1 9.5 4.5a8 8 0 1 0 10 10z"/>'),
 'route': I('<circle cx="6" cy="18" r="2.2"/><circle cx="18" cy="6" r="2.2"/><path d="M8.2 18H15a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h6.8"/>'),
 'quote': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M10 7.5C7 8.6 5.5 10.9 5.5 14v3h5v-5H8c0-1.6.8-2.7 2.5-3.3zm8.5 0c-3 1.1-4.5 3.4-4.5 6.5v3h5v-5h-2.5c0-1.6.8-2.7 2.5-3.3z"/></svg>',
 'globe': I('<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17"/><path d="M12 3.5c2.4 2.4 3.6 5.2 3.6 8.5S14.4 18.1 12 20.5C9.6 18.1 8.4 15.3 8.4 12S9.6 5.9 12 3.5z"/>'),
 'scroll': I('<path d="M7 4.5h11.5v13a3 3 0 0 1-3 3H6.5"/><path d="M7 4.5a2 2 0 0 0-2 2v2h4v-2a2 2 0 0 0-2-2z"/><path d="M9 20.5a2.5 2.5 0 0 0 2.5-2.5v-1H4v1a2.5 2.5 0 0 0 2.5 2.5"/><path d="M11 9h4.5M11 12.5h4.5"/>'),
 'grid': I('<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>'),
 'sprout': I('<path d="M12 20v-8"/><path d="M12 12c0-3.5-2.5-6-6.5-6 0 3.5 2.5 6 6.5 6z"/><path d="M12 14.5c0-3 2.2-5.5 6.5-5.5 0 3-2.2 5.5-6.5 5.5z"/>'),
 'users': I('<circle cx="12" cy="8" r="3"/><path d="M6 19.5c0-3.3 2.7-5.5 6-5.5s6 2.2 6 5.5"/>'),
}
ic = lambda k: IC.get(k, IC['star'])
LEVELS = ['مبتدئ', 'نامٍ', 'متمكّن']

SPI = r'(?:(?!</?span).|<span\b[^>]*>(?:(?!</?span).)*</span>)*'  # محتوى span وفي داخله span واحد (آية داخل جملة)
def li_items(ul):
    return [x.strip() for x in re.findall(r'<li>(.*?)</li>', ul, re.S)]

def kv(li):
    m = re.match(r'\s*<b>([^<]*?)\s*[:：]\s*</b>\s*(.*)$', li, re.S)
    return (m.group(1).strip(), m.group(2).strip()) if m else (None, li)

def cards(seg):
    out, i = [], 0
    while True:
        a = seg.find('<div class="card', i)
        if a < 0: return out
        b = block(seg, a); out.append((a, b, seg[a:b])); i = b

def lbl(c):
    m = re.search(r'<div class="lbl[^"]*">(.*?)</div>', c, re.S)
    return m.group(1).strip() if m else ''

def pbody(h, fn):
    a = h.find('<div class="pbody">')
    if a < 0: return fn(h)
    b = block(h, a)
    inner = h[a + len('<div class="pbody">'): b - 6]
    return h[:a] + '<div class="pbody">' + fn(inner) + '</div>' + h[b:]

def section(seg, title):
    """(بداية محتوى القسم بعد ترويسته، نهايته عند الترويسة التالية)."""
    t = seg.find(title + '</h2>')
    if t < 0: return None
    hs = seg.rfind('<div class="sec-head', 0, t); a = block(seg, hs)
    b = seg.find('<div class="sec-head', a)
    return a, (b if b >= 0 else len(seg))

def put(seg, title, fn):
    r = section(seg, title)
    if not r: return seg
    a, b = r
    return seg[:a] + '\n' + fn(seg[a:b]) + '\n' + seg[b:]

def info_of(seg):
    m = re.search(r'<div class="info">.*?</div>', seg, re.S)
    return m.group(0) if m else ''

def badge(k, cls=''): return f'<span class="ib {cls}">{ic(k)}</span>'

# ───────────────────────── التحضير والخلفية
PREP = {'يُطبع ويُقصّ': 'cut', 'يُحمَّل مسبقًا': 'down', 'يُجهَّز في المكان': 'ring', 'يُجمع من البيئة': 'basket'}

def t_prep(seg):
    def prep(s):
        cols = []
        for _, _, c in cards(s):
            name = lbl(c); items = li_items(c)
            note = re.search(r'<div class="miniblock"><b>([^<]*)</b>\s*(.*?)</div>', c, re.S)
            rows = ''.join(f'<li><span class="bx"></span><span>{x}</span></li>' for x in items)
            nt = f'<div class="pnote">{ic("alert")}<span><b>{note.group(1)}</b> {note.group(2)}</span></div>' if note else ''
            cols.append(f'<div class="pcol">{badge(PREP.get(name, "grid"))}<div class="ph"><b>{name}</b><small>{AN(len(items))} {"عناصر" if 3 <= len(items) <= 10 else "عنصر" if len(items)==1 else "عنصران"}</small></div><ul class="pl">{rows}</ul>{nt}</div>')
        return f'<div class="prep">{"".join(cols)}</div><p class="hint">علّمي على ما جهّزتِه — للتذكير فقط ولا يُحفظ.</p>'
    def know(s):
        out = [info_of(s)]
        for _, _, c in cards(s):
            ay = re.search(r'<div class="(ayah|hadith)">.*?</div>', c, re.S)
            kvs = re.findall(r'<span class="k">(.*?)</span><span class="v">('+SPI+')</span>', c, re.S)
            if not kvs: kvs = [(k, re.sub(r'<span class="src">('+SPI+')</span>', r'<small class="ksrc">\1</small>', v, flags=re.S)) for k, v in map(kv, li_items(c))]
            src = ''.join(f'<p class="srcline">{ic("book")}<span><b>{k}:</b> {v}</span></p>' for k, v in kvs if k == 'المصدر')
            tiles = ''.join(f'<div class="kt"><b>{k}</b><p>{v}</p></div>' for k, v in kvs if k != 'المصدر')
            L = lbl(c)
            head = f'<div class="kcap">{L}</div>' if L else ''
            out.append(f'<div class="card kcard">{head}{ay.group(0) if ay else ""}{f"<div class=ktiles>{tiles}</div>" if tiles else ""}{src}</div>')
        return '\n'.join(out)
    def faq(s):
        c = cards(s)[0][2]
        items = [(m.group(1), m.group(2)) if (m := re.match(r'\s*<b>(.*?)</b>\s*(.*)$', x, re.S)) else ('', x) for x in li_items(c)]
        rule = re.search(r'<div class="miniblock"><b>([^<]*)</b>\s*(.*?)</div>', c, re.S)
        qs = ''.join(f'<div class="fq"><div class="fqh"><span class="qm">س{AN(i+1)}</span><b>{q}</b></div><p>{a}</p></div>' for i, (q, a) in enumerate(items))
        rb = f'<div class="rulebar">{badge("shield")}<div><b>{rule.group(1).rstrip(":")}</b><p>{rule.group(2)}</p></div></div>' if rule else ''
        return info_of(s) + f'<div class="faq">{qs}</div>{rb}'
    def dabit(s):
        c = cards(s)[0][2]; out = []
        for li in li_items(c):
            k, v = kv(li)
            src = re.search(r'<span class="src">('+SPI+')</span>', v, re.S)
            body = re.sub(r'<span class="src">'+SPI+'</span>', '', v, flags=re.S)
            ev = ''
            if src:
                e = re.sub(r'^الدليل:\s*', '', src.group(1))
                ev = f'<div class="ev"><span class="evl">الدليل</span><span>{e}</span></div>'
            out.append(f'<div class="dc"><div class="dch">{badge("shield")}<b>{k}</b></div><p>{body}</p>{ev}</div>')
        return f'<div class="dgrid">{"".join(out)}</div>'
    def ask(s):
        cs = cards(s); pre = ''; qs = []
        for _, _, c in cs:
            L = lbl(c); items = li_items(c)
            if L == 'قبل الجواب':
                pre = '<div class="prerule"><div class="prl">' + badge('bulb') + f'<b>{L}</b></div><ol>' + ''.join(f'<li>{x}</li>' for x in items) + '</ol></div>'
                continue
            parts = dict(); order = []
            for li in items:
                k, v = kv(li); parts[k] = v; order.append(k)
            ans = parts.get('قولي', '')
            ev = parts.get('الدليل', ''); tn = parts.get('تنبيه', ''); mx = parts.get('للتوسّع', '')
            qs.append(
                f'<div class="askc"><div class="kid">{badge("ask")}<div><small>يسأل الطفل</small><b>{L}</b></div></div>'
                f'<div class="tans"><small>{ic("say")} قولي</small><p>{ans}</p></div>'
                + (f'<div class="ev"><span class="evl">الدليل</span><span>{ev}</span></div>' if ev else '')
                + (f'<div class="warn">{ic("alert")}<span><b>تنبيه:</b> {tn}</span></div>' if tn else '')
                + (f'<div class="more">{ic("link")}<span><b>للتوسّع:</b> {mx}</span></div>' if mx else '')
                + '</div>')
        return pre + f'<div class="askgrid">{"".join(qs)}</div>'
    def errs(s):
        cs = cards(s); rows = []; self_ = ''
        for _, _, c in cs:
            L = lbl(c); items = [kv(x) for x in li_items(c)]
            d = dict(items)
            if 'الخطأ' in d:
                n, t = (L.split('·', 1) + [''])[:2]
                rows.append(f'<div class="mis"><div class="mh"><span class="mn">{n.strip()}</span><b>{t.strip()}</b></div><div class="mcmp"><div class="bad">{ic("x")}<div><small>الخطأ</small><p>{d["الخطأ"]}</p></div></div><span class="marr">{ic("arrow")}</span><div class="good">{ic("check")}<div><small>العلاج</small><p>{d["العلاج"]}</p></div></div></div></div>')
            else:
                icons = {'اقرئي': 'book', 'جرّبي': 'hand', 'احفظي': 'heart'}
                tiles = ''.join(f'<div class="st3">{badge(icons.get(k, "star"))}<b>{k}</b><p>{v}</p></div>' for k, v in items)
                self_ = f'<div class="card selfprep"><div class="sph"><b>{L}</b><span class="pill">{ic("clock")} قبل اللقاء</span></div><div class="st3g">{tiles}</div></div>'
        return ''.join(rows) + self_
    seg = put(seg, 'قائمة تجهيز اللقاء', prep)
    seg = put(seg, 'ما تحتاجين معرفته', know)
    seg = put(seg, 'الخلفية العقديّة المبسّطة', faq)
    seg = put(seg, 'الضابط العقديّ وحدُّ ما يُقال للطفل', dabit)
    seg = put(seg, 'إن سأل الطفل… فقولي', ask)
    seg = put(seg, 'ثلاثة أخطاء شائعة في هذا اللقاء', errs)
    return seg

# ───────────────────────── التكامل اليومي
SUBJ_H = {'كتابي': 155, 'علّمني': 195, 'أحبك': 95, 'رسولي': 62, 'أدب': 115, 'لساني': 252, 'مهاراتي': 35}
def hue_of(t):
    for k, v in SUBJ_H.items():
        if k in t: return v
    return 195

def t_takamul(seg):
    def first(s):
        minis = re.findall(r'<div class="mini"><b>([^<]*?):?</b>\s*(.*?)</div>', s, re.S)
        nodes = []
        for i, (k, v) in enumerate(minis):
            nodes.append(f'<div class="cn{" me" if i == len(minis)-1 else ""}"><small>{k}</small><p>{v}</p></div>')
        return f'<div class="chain">{f"<span class=chl>{ic("arrow")}</span>".join(nodes)}</div>'
    def hub(s):
        intro = re.search(r'<p class="mini">(.*?)</p>', s, re.S)
        cis = re.findall(r'<div class="ci"><div class="term">(.*?)</div><div class="def">(.*?)</div></div>', s, re.S)
        cards_ = []
        for term, d in cis:
            t = re.sub(r'<i class="gi"[^>]*></i>\s*', '', term).strip()
            name, _, topic = t.partition('—')
            mv = re.split(r'<b>حركةُ المعلمة:</b>', d)
            body = mv[0].strip(); move = mv[1].strip() if len(mv) > 1 else ''
            cards_.append(f'<div class="sb" style="--h:{hue_of(name)}"><div class="sbh"><span class="dot"></span><b>{name.strip()}</b>{f"<small>{topic.strip()}</small>" if topic else ""}</div><p>{body}</p>' + (f'<div class="move"><small>{ic("say")} حركةُ المعلمة</small><p>{move}</p></div>' if move else '') + '</div>')
        tip = day = ''
        for _, _, c in cards(s):
            if 'فكرة للربط السريع' in c:
                p = re.search(r'<p class="mini">(.*?)</p>', c, re.S)
                tip = f'<div class="tip">{badge("bulb")}<div><b>فكرة للربط السريع</b><p>{p.group(1) if p else ""}</p></div></div>'
            elif lbl(c) and 'class="ci"' not in c:  # «شريط اليوم» / «التكامل اليومي · اليوم…» بعد فكرة الربط
                p = re.search(r'<div class="info">(.*?)</div>|<p class="mini">(.*?)</p>', c, re.S)
                if p: day += f'<div class="tip">{badge("link")}<div><b>{strip(lbl(c))}</b><p>{(p[1] or p[2]).strip()}</p></div></div>'
        ib = ''
        if intro:
            x = intro.group(1); k, _, v = x.partition('=')
            ib = f'<div class="defbar"><b>{k.strip()}</b><p>{v.strip()}</p></div>'
        return ib + f'<div class="hub"><div class="hubc">{ic("link")}<b>علّمني ربي</b><small>الإيمان بالله</small></div><div class="sbgrid">{"".join(cards_)}</div></div>{tip}{day}'
    a = seg.find('<div class="card cardblue">')
    if a >= 0:
        b = block(seg, a); seg = seg[:a] + first(seg[a:b]) + seg[b:]
    seg = put(seg, 'كيف يتكامل هذا اللقاء مع بقية دروس اليوم والوحدة؟', hub)
    return seg

# ───────────────────────── التقويم
PH = [('قبلي', 'التشخيصيّ', 'أوّل الدرس', 'target'), ('بنائي', 'التكوينيّ', 'أثناء الدرس', 'route'), ('نهائي', 'الختاميّ', 'آخر الدرس', 'check'), ('تتبّعي', '', 'بعد الدرس بمدّة', 'step')]
DOM = {'الوجداني': ('heart', 'v'), 'المعرفي': ('bulb', 'k'), 'السلوكي': ('hand', 'b'), 'الفني': ('brush', 'f')}

def t_taqwim(seg):
    a = seg.find('<div class="cgrid g2">'); b = block(seg, a); g = seg[a:b]
    phases = []
    for i, (_, _, c) in enumerate(cards(g)):
        h3 = strip(re.search(r'<h3>(.*?)</h3>', c, re.S).group(1))
        title, _, when = h3.partition('—')
        items = li_items(c); qs = []; crit = note = ''
        for li in items:
            if li.startswith('<span>'):
                t = strip(li); m = re.match(r'(.*?)\s*\(([^()]*)\)\s*$', t)
                qs.append(f'<li><span class="qd">؟</span><span>{m.group(1)}</span><em>{m.group(2)}</em></li>' if m and len(m.group(2)) < 40 else f'<li><span class="qd">؟</span><span>{t}</span></li>')
            elif 'المعيار' in li:
                crit = f'<div class="crit">{ic("target")}<span>{strip(li).replace("المعيار:", "<b>المعيار:</b>",1)}</span></div>'
            else:
                t = strip(li); k, _, v = t.partition(':')
                note = f'<div class="dec">{ic("bulb")}<span><b>{k}:</b>{v}</span></div>' if v else f'<div class="dec">{ic("bulb")}<span>{t}</span></div>'
        p = PH[i]
        phases.append(f'<div class="ph4" data-n="{AN(i+1)}"><div class="p4h"><span class="p4n">{AN(i+1)}</span><div><b>{title.strip()}</b><small>{ic("clock")} {when.strip()}</small></div></div><ul class="qlist">{"".join(qs)}</ul>{crit}{note}</div>')
    rail = '<div class="p4rail">' + ''.join(f'<div class="p4s"><span>{AN(i+1)}</span><b>{x[0]}</b><small>{x[2]}</small></div>' for i, x in enumerate(PH)) + '</div>'
    seg = seg[:a] + rail + f'<div class="ph4grid">{"".join(phases)}</div>' + seg[b:]
    def ind(s):
        cis = re.findall(r'<div class="ci"><div class="term">(.*?)</div><div class="def">(.*?)</div></div>', s, re.S)
        t = ''
        for term, d in cis:
            k = term.replace('المؤشر', '').strip(); ik, cls = DOM.get(k, ('star', 'k'))
            t += f'<div class="ind d-{cls}">{badge(ik)}<small>المؤشّر</small><b>{k}</b><p>{d}</p></div>'
        # شريط «ورقة التقييم» إن وُجد قبل المؤشّرات
        w = re.search(r'<div[^>]*>\s*<div[^>]*>([^<]+)</div>\s*<div[^>]*>([^<]+)</div>\s*</div>\s*<a href="([^"]+)"[^>]*>(.*?)</a>', s, re.S)
        w = f'<div class="tip" style="margin-bottom:44px">{badge("scroll")}<div><b>{w[1].strip()}</b><p>{w[2].strip()}</p><a class="btn-print sm" href="{w[3]}" target="_blank" rel="noopener">{ic("print")} {w[4].replace("↗","").strip()}</a></div></div>' if w else ''
        return f'{w}<div class="indgrid">{t}</div>'
    return put(seg, 'مؤشرات النجاح', ind)

# ───────────────────────── العلاج والإثراء
def t_ilaj(seg):
    def rubric(s):
        inf = info_of(s); rows = ''
        for _, _, c in cards(s):
            L = lbl(c); k = L.replace('المؤشّر', '').strip()
            ik, cls = DOM.get(k.replace('ّ', '').replace('يّ', 'ي'), ('star', 'k'))
            for kk, vv in DOM.items():
                if kk[:4] in k.replace('ّ', ''): ik, cls = vv
            defs = re.findall(r'<div class="def">(.*?)</div>', c, re.S)
            rows += f'<div class="rr d-{cls}"><div class="rk">{badge(ik)}<b>{k}</b></div>' + ''.join(f'<div class="rc l{j+1}"><span class="lvm">{LEVELS[j]}</span><p>{x}</p></div>' for j, x in enumerate(defs)) + '</div>'
        head = '<div class="rr rhead"><div class="rk"><small>المؤشّر</small></div>' + ''.join(f'<div class="rc l{j+1}"><b>{x}</b><span class="lvb">' + ''.join(f'<i class="{"on" if q <= j else ""}"></i>' for q in range(3)) + '</span></div>' for j, x in enumerate(LEVELS)) + '</div>'
        return inf + f'<div class="rubric">{head}{rows}</div>'
    def remedy(s):
        inf = info_of(s); out = []
        for _, _, c in cards(s):
            L = lbl(c); dom, _, rest = L.partition('·')
            tm = re.match(r'\s*(\S+\s+دقائق|\S+\s+دقيقة)\s*(.*)', rest.strip())
            time_ = tm.group(1) if tm else rest.strip(); place = tm.group(2) if tm else ''
            tools = succ = ''; steps = []
            for li in li_items(c):
                k, v = kv(li)
                if k == 'الأدوات': tools = f'<div class="tools"><small>{ic("cards")} الأدوات</small><p>{v}</p></div>'
                elif k == 'علامة النجاح': succ = f'<div class="succ">{ic("check")}<span><b>علامة النجاح:</b> {v}</span></div>'
                else: steps.append(f'<li>{say(li)}</li>')
            ik = 'bulb' if 'معرف' in dom else 'heart'
            out.append(f'<div class="card rem"><div class="remh">{badge(ik)}<div><b>{dom.strip()}</b><div class="pills"><span class="pill">{ic("clock")} {time_}</span>{f"<span class=pill>{ic("home")} {place}</span>" if place else ""}</div></div></div>{tools}<ol class="stepper">{"".join(steps)}</ol>{succ}</div>')
        return inf + f'<div class="remgrid">{"".join(out)}</div>'
    def adv(s):
        cis = re.findall(r'<div class="ci"><div class="term">(.*?)</div><div class="def">(.*?)</div></div>', s, re.S)
        icons = ['ask', 'star', 'link', 'route']
        return '<div class="advgrid">' + ''.join(f'<div class="adv">{badge(icons[i % 4])}<b>{t}</b><p>{d}</p></div>' for i, (t, d) in enumerate(cis)) + '</div>'
    def fall(s):
        c = cards(s)[0][2]; rows = ''
        for li in li_items(c):
            k, v = kv(li)
            rows += f'<div class="fb"><div class="fbq">{ic("alert")}<b>{k}</b></div><span class="marr">{ic("arrow")}</span><div class="fba">{v}</div></div>'
        return f'<div class="fbl">{rows}</div>'
    seg = put(seg, 'ما الذي أبحث عنه؟ — سلّم الحكم', rubric)
    seg = put(seg, 'إن لم يتحقّق المؤشّر', remedy)
    seg = put(seg, 'للطفل المتقدّم', adv)
    seg = put(seg, 'إن تعذّرت الوسيلة', fall)
    return seg

# ───────────────────────── الآداب الصفية
def t_adab(seg):
    a = seg.find('<div class="card cardblue">')
    if a >= 0:
        b = block(seg, a); c = seg[a:b]
        pairs = re.findall(r'<div class="lbl">(.*?)</div>\s*<ul class="steps">(.*?)</ul>', c, re.S)
        cols = ''
        for i, (L, ul) in enumerate(pairs):
            t, _, sub = L.partition('—')
            cols += f'<div class="ac">{badge("users" if i else "say")}<div class="ach"><b>{t.strip()}</b>{f"<small>{sub.strip()}</small>" if sub else ""}</div><ol>' + ''.join(f'<li>{x}</li>' for x in li_items(ul)) + '</ol></div>'
        seg = seg[:a] + f'<div class="adab2">{cols}</div>' + seg[b:]
    out = []; i = 0
    while True:
        a = seg.find('<div class="adab">', i)
        if a < 0: break
        b = block(seg, a); c = seg[a:b]
        h = re.search(r'<div class="h">(.*?)</div>', c, re.S).group(1)
        n, _, t = h.partition('·')
        rows = dict(re.findall(r'<span class="tag \w+">(.*?)</span><span>('+SPI+')</span>', c, re.S))
        rk = next((x for x in rows if x.startswith(('الرد', 'رد '))), 'الرد المقترح')
        link = re.search(r'<div class="link">(.*?)</div>', c, re.S)
        lk = link.group(1) if link else ''
        lk = re.sub(r'^(ربط[^:]*):', r'<b>\1:</b>', lk)
        vals = ''.join(f'<span class="vchip">{v.strip()}</span>' for v in re.split(r'\s+—\s+', rows.get('القيمة', '').rstrip('.')) if v.strip())
        card = (f'<div class="situ"><div class="sh"><span class="mn">{n.strip()}</span><b>{t.strip()}</b></div>'
                f'<div class="kidb"><small>{ic("ask")} الموقف</small><p>{rows.get("الموقف", "")}</p></div>'
                f'<div class="tchb"><small>{ic("say")} {rk}</small><p>{rows.get(rk, "")}</p></div>'
                f'<div class="vals"><small>القيمة</small><div class="vchips">{vals}</div></div>'
                f'<div class="slink">{ic("link")}<span>{lk}</span></div></div>')
        out.append((a, b, card)); i = b
    if out:
        first, last = out[0][0], out[-1][1]
        seg = seg[:first] + f'<div class="situgrid">{"".join(x[2] for x in out)}</div>' + seg[last:]
    return seg

# ───────────────────────── تحضيرات وليّ الأمر
PAR = {'وجدانية': 'heart', 'معرفية': 'bulb', 'حسية': 'eye', 'عملية': 'hand', 'سلوكية': 'sprout', 'بالقصص': 'book'}
def t_parent(seg):
    cs = cards(seg); tiles = []; extra = []
    span = None
    for a, b, c in cs:
        if 'card par' not in c[:30]: continue
        if span is None: span = [a, b]
        span[1] = b
        h = strip(re.search(r'<div class="h">(.*?)</div>', c, re.S).group(1))
        if '·' in h:
            n, _, t = h.partition('·')
            ik = next((v for k, v in PAR.items() if k in t), 'star')
            hs = re.findall(r'<div class="hs"><span class="n">(.*?)</span><span>('+SPI+')</span></div>', c, re.S)
            mini = re.search(r'<p class="mini">(.*?)</p>', c, re.S)
            body = ''.join(f'<li><span class="hn">{n}</span>{v}</li>' for n, v in hs) if hs else ''
            if not hs and mini: body = f'<li>{mini.group(1)}</li>'
            aft = re.search(r'<div class="after">←?\s*(.*?)</div>', c, re.S)
            tiles.append(f'<div class="pt">{badge(ik)}<div class="pth"><small>{n.strip()}</small><b>{t.strip()}</b></div><ul class="ptl">{body}</ul>' + (f'<div class="pto">{ic("arrow")}<span>{aft.group(1)}</span></div>' if aft else '') + '</div>')
        elif 'أسئلة' in h:
            pqs = re.findall(r'<div class="pq">(.*?)</div>', c, re.S)
            extra.append(f'<div class="card pqs"><div class="pqh">{badge("ask")}<b>{h}</b></div><div class="pqg">' + ''.join(f'<div class="pqb"><span>{AN(i+1)}</span><p>{q}</p></div>' for i, q in enumerate(pqs)) + '</div></div>')
        else:
            t, _, sub = h.partition(':')
            ps = re.findall(r'<p class="mini"><b>(.*?):?</b>\s*(.*?)</p>', c, re.S)
            d = {k.rstrip(':'): v for k, v in ps}
            txt = d.get('نصّها لأولياء الأمور', '')
            qm = re.match(r'\s*«(.*?)»\s*(.*)', txt, re.S)
            extra.append(f'<div class="wasiya"><div class="wq">{ic("quote")}</div><small>{t.strip()}</small><h4>{sub.strip()}</h4>' + '<small class="wl">نصّها لأولياء الأمور</small>' + (f'<blockquote>{qm.group(1)}</blockquote><p class="wsrc">{qm.group(2)}</p>' if qm else f'<p>{txt}</p>') + f'<div class="forT">{ic("say")}<span><b>للمعلّمة:</b> {d.get("للمعلّمة", "")}</span></div></div>')
    if span:
        seg = seg[:span[0]] + f'<div class="ptgrid">{"".join(tiles)}</div>' + ''.join(extra) + seg[span[1]:]
    def ret(s):
        c = cards(s)[0]; cc = c[2]
        inf = info_of(cc)
        d = dict(kv(x) for x in li_items(cc))
        hk = next((k for k in ('ما يفعله في البيت', 'ما يأخذه الطفل') if k in d), 'ما يفعله في البيت'); h = d.get(hk, ''); gk = next((k for k in d if k.startswith('استثمارها في')), ''); assert gk, list(d); g = d[gk]
        m = re.match(r'(.*?)<b>(.*?)</b>\s*$', h, re.S)
        card = (f'<div class="card retc">{inf}<div class="rflow"><div class="rs">{badge("home")}<small>{hk}</small><p>{m.group(1) if m else h}</p>'
                + (f'<div class="kidsay">«{m.group(2)}»</div>' if m else '') +
                f'</div><span class="marr">{ic("arrow")}</span><div class="rs">{badge("sprout")}<small>{gk}</small><p>{g}</p></div></div></div>')
        bk = d.get('ما يعود به', '')
        if bk: card = card.replace('</div><span class="marr">', f'<div class="rback"><small>ما يعود به</small><p>{bk}</p></div></div><span class="marr">', 1)
        return s[:c[0]] + card + s[c[1]:]
    return put(seg, 'بطاقة العودة من البيت', ret)

# ───────────────────────── القيم والمفاهيم
MEANS_I = {'مرئية': 'eye', 'سمعية': 'ear', 'عملية': 'hand', 'قيمية': 'heart'}
def t_values(seg):
    def cg_tiles(s, cls, num=True):
        def rep(m):
            cis = re.findall(r'<div class="ci"><div class="term">(.*?)</div><div class="def">(.*?)</div></div>', m.group(0), re.S)
            out = ''
            for i, (t, d) in enumerate(cis):
                n, sep, tt = t.partition('·')
                if sep: t = tt
                out += f'<div class="vt"><span class="vn">{AN(i+1)}</span><b>{t.strip()}</b><p>{d}</p></div>'
            return f'<div class="vtg {cls}">{out}</div>'
        return re.sub(r'<div class="cg">.*?</div>\s*</div>\s*</div>', rep, s, count=1, flags=re.S) if False else _cg_replace(s, rep)
    def instill(s):
        for a, b, c in cards(s):
            if 'كيف تغرس' in c:
                items = li_items(c)
                rows = ''.join(f'<li>{say(x)}</li>' for x in items)
                return s[:a] + f'<div class="card inst"><div class="insth">{badge("sprout")}<b>{lbl(c)}</b></div><ol class="stepper">{rows}</ol></div>' + s[b:]
        return s
    def evid(s):
        c = cards(s)[0]; cc = c[2]
        ay = re.findall(r'<div class="ayah">(.*?)<span class="cref">(.*?)</span></div>', cc, re.S)
        hd = re.findall(r'<div class="hadith">(.*?)<span class="cref">(.*?)</span></div>', cc, re.S)
        note = re.search(r'<p>(.*?)</p>', cc, re.S)
        cards_ = ''
        for t, r in ay:
            ref, _, why = r.partition('—')
            cards_ += f'<div class="evc"><div class="ayah">{t}<span class="cref">{ref.strip()}</span></div><p class="why">{why.strip()}</p></div>'
        hds = ''.join(f'<div class="hadith">{t}<span class="cref">{r}</span></div>' for t, r in hd)
        nt = f'<div class="tip">{badge("book")}<div><p>{note.group(1)}</p></div></div>' if note else ''
        return s[:c[0]] + f'<div class="evgrid">{cards_}</div><div class="hdgrid">{hds}</div>{nt}' + s[c[1]:]
    def strat(s):
        c = cards(s)[0]
        kvs = re.findall(r'<span class="k">(.*?)</span><span class="v">('+SPI+')</span>', c[2], re.S)
        return s[:c[0]] + '<div class="stg">' + ''.join(f'<div class="stt"><b>{k}</b><p>{v}</p></div>' for k, v in kvs) + '</div>' + s[c[1]:]
    def means(s):
        a = s.find('<div class="means">'); b = block(s, a)
        ms = re.findall(r'<div class="m[^"]*"><h4>(.*?)</h4>(.*?)</div>', s[a:b], re.S)
        out = ''
        for h4, body in ms:
            items = re.findall(r'<span class="i">(.*?)</span>', body, re.S)
            k = next((v for kk, v in MEANS_I.items() if kk in h4), 'star')
            out += f'<div class="mc">{badge(k)}<b>{h4}</b><ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul></div>'
        return s[:a] + f'<div class="mgrid">{out}</div>' + s[b:]
    seg = put(seg, 'القيم الأساسية للدرس', lambda s: instill(cg_tiles(s, 'gold')))
    seg = put(seg, 'المفاهيم الأساسية', lambda s: cg_tiles(s, 'two'))
    seg = put(seg, 'الأدلّة الشرعية للمفاهيم الستّة', evid)
    seg = put(seg, 'الاستراتيجيات التعليمية', strat)
    seg = put(seg, 'الأساليب العشرة', lambda s: cg_tiles(s, 'ten'))
    seg = put(seg, 'الوسائل', means)
    return seg

def _cg_replace(s, rep):
    a = s.find('<div class="cg">')
    if a < 0: return s
    b = block(s, a)
    class M:
        def __init__(self, t): self.t = t
        def group(self, i=0): return self.t
    return s[:a] + rep(M(s[a:b])) + s[b:]

# ───────────────────────── الحصيلة اللغوية
def t_voc(seg):
    out = seg
    for a, b, c in reversed(cards(seg)):
        if '<table' in c:
            rows = re.findall(r'<tr><td><span class="wd">(.*?)</span></td><td>(.*?)</td></tr>', c, re.S)
            L = lbl(c); term = 'المصطلحات' in L
            tiles = ''.join(f'<div class="wcard"><b>{w}</b><p>{d}</p></div>' for w, d in rows)
            out = out[:a] + f'<div class="card vocc{" terms" if term else ""}"><div class="vch">{badge("scroll" if term else "cards")}<b>{L}</b><small>{AN(len(rows))} {"مصطلحات" if term else "كلمات"}</small></div><div class="wgrid">{tiles}</div></div>' + out[b:]
        elif 'كيف تستخدم' in c:
            items = li_items(c)
            out = out[:a] + f'<div class="card inst"><div class="insth">{badge("say")}<b>{lbl(c)}</b></div><ol class="stepper">' + ''.join(f'<li>{say(x)}</li>' for x in items) + '</ol></div>' + out[b:]
    return out

# ───────────────────────── المراجع
REFI = {'القرآن': 'book', 'السنة': 'scroll', 'شرعية': 'shield', 'تربوية حديثة': 'sprout', 'رقمية': 'globe'}
def t_refs(seg):
    blocks_ = []; span = None
    for a, b, c in cards(seg):
        if 'refblock' not in c[:40]: continue
        if span is None: span = [a, b]
        span[1] = b
        h = strip(re.search(r'<div class="h">(.*?)</div>', c, re.S).group(1))
        title, _, sub = h.partition('—')
        cs_ = re.search(r'<div class="csub">(.*?)</div>', c, re.S)
        if cs_: h = h.replace(strip(cs_.group(1)), '').strip(); title, _, sub = h.partition('—'); sub = (sub.strip() + ' · ' if sub.strip() else '') + cs_.group(1)
        k = next((v for kk, v in REFI.items() if kk in h), 'book')
        items = []
        i = 0
        while True:
            x = c.find('<div class="refitem">', i)
            if x < 0: break
            y = block(c, x); it = c[x:y]; i = y
            badge_ = strip(re.search(r'<span class="rbadge[^"]*">(.*?)</span>', it).group(1))
            tt = re.search(r'<div class="tt">(.*?)</div>', it, re.S).group(1)
            dd = re.search(r'<div class="dd">(.*?)</div>', it, re.S)
            lnk = ''.join(x.replace('class="reflink"', 'class="rlink"').replace('</a>', f'{ic("ext")}</a>') for x in re.findall(r'<a class="reflink"[^>]*>.*?</a>', it, re.S))
            items.append(f'<div class="ri{" q" if badge_ == "قرآن" else ""}"><span class="rtag">{badge_}</span><div class="rtt">{tt}</div><div class="rmeta"><span>{dd.group(1) if dd else ""}</span>{lnk}</div></div>')
        blocks_.append(f'<section class="rb"><div class="rbh">{badge(k)}<div><b>{title.strip()}</b>{f"<small>{sub.strip()}</small>" if sub else ""}</div><span class="cnt">{AN(len(items))}</span></div><div class="rgrid">{"".join(items)}</div></section>')
    if span:
        seg = seg[:span[0]] + f'<div class="rbs">{"".join(blocks_)}</div>' + seg[span[1]:]
    return seg

# ───────────────────────── الأركان التطبيقية
def t_corners(seg):
    # بطاقة الخيارين (فقدت أصنافها في التنظيف)
    GI = r'<i class="gi"[^>]*></i>\s*'   # وحدات أقدم: رمز قبل كلّ عنوان في البطاقة
    m = re.search(r'<div>\s*<div><span>(?:' + GI + r')?</span>\s*(.*?)</div>', seg, re.S)
    if m:
        a = m.start(); b = block(seg, a); blk = re.sub(GI, '', seg[a:b])
        opts = re.findall(r'<div>\s*<div>(خيار[^<]*<br/>[^<]*)</div>\s*(?:<div>(.*?)</div>\s*)?(?:<div>(.*?)</div>\s*)?<a href="([^"]+)"[^>]*>(.*?)</a>\s*</div>', blk, re.S)
        full = re.findall(r'<a href="([^"]+)"[^>]*>([^<]*?)</a>\s*</div>\s*$', blk, re.S)
        oc = ''
        for i, (t, tag, d, href, _) in enumerate(opts):
            name, _, sub = t.partition('<br/>')
            oc += (f'<div class="opt{" rec" if i == 0 and tag else ""}"><div class="oth"><span class="on">{AN(i+1)}</span>' + (f'<span class="otag">{tag}</span>' if tag else '') + '</div>'
                   f'<b>{sub.strip()}</b><small>{name.strip()}</small>' + (f'<p>{d}</p>' if d else '') +
                   f'<a class="btn-print sm" href="{href}" target="_blank" rel="noopener">{ic("print")} ملف الطباعة</a></div>')
        fl = f'<a class="fulllink" href="{full[-1][0]}" target="_blank" rel="noopener">{full[-1][1].replace("↗", "").strip()} {ic("ext")}</a>' if full else ''
        seg = seg[:a] + f'<div class="opts2"><div class="optsh">{strip(m.group(1))}</div><div class="optg">{oc}</div>{fl}</div>' + seg[b:]
    # الركنان
    out = []; i = 0
    while True:
        a = seg.find('<div class="corner">', i)
        if a < 0: break
        b = block(seg, a); c = seg[a:b]; i = b
        h4 = re.search(r'<h4>(.*?)</h4>', c, re.S).group(1)
        k = strip(re.search(r'<span class="k">(.*?)</span>', c, re.S).group(1))
        rec = re.search(r'</span>\s*<span[^>]*>\s*(الركن الموصى به|بديلٌ جاهز)\s*</span>', c)   # «الركن الموصى به» / «بديلٌ جاهز»
        rec = f'<span class="crec{" on" if "الموصى" in rec[1] else ""}">{rec[1].strip()}</span>' if rec else ''
        f = {}
        for fm in re.finditer(r'<div class="cfield"><b>(.*?)</b>', c):
            x = fm.start(); y = block(c, x); body = c[fm.end():y - 6].strip(); f[fm.group(1)] = body
        faith = re.search(r'<div class="faith">(.*?)</div>', c, re.S)
        gal = re.search(r'<div class="gallery">.*', f.get('نموذج تطبيقي للركن', ''), re.S)
        gals = gal.group(0) if gal else ''
        for x in list(f):   # صورة داخل حقل (كبطاقة قوانين الركن) تُعرض مع صور الركن لا كلماتٍ في سطر القوانين
            if x != 'نموذج تطبيقي للركن' and '<div class="gallery">' in f[x]:
                q = f[x].find('<div class="gallery">'); z = block(f[x], q); gals += f[x][q:z]; f[x] = (f[x][:q] + f[x][z:]).strip()
            for fg in re.findall(r'<figure.*?</figure>', f[x], re.S):
                im_ = re.search(r'<img[^>]*>', fg)[0]; ct = re.search(r'<figcaption[^>]*>(.*?)</figcaption>', fg, re.S)
                gals += f'<div class="gallery"><div class="gitem"><div class="imgwrap">{im_}</div><div class="cap">{ct[1] if ct else ""}</div></div></div>'; f[x] = f[x].replace(fg, '').strip()
        P = lambda t: re.sub(r'^<p>|</p>$', '', f.get(t, '').strip())
        tools = P('الأدوات والوسائل التعليمية'); tnote = ''
        tm = re.match(r'(.*?)\s*\((.*)\)\s*$', tools, re.S)
        if tm: tools, tnote = tm.group(1), tm.group(2)
        tchips = ''.join(f'<span class="tc">{x.strip().rstrip(".")}</span>' for x in re.split(r'\s*[·،]\s*|\s+و(?=بطاقة|أرقام|لوحة)|\s*\((?!.{1,3}\))|(?<!\(.)(?<!\(..)(?<!\(...)\)', strip(tools)) if x.strip() and len(x.strip()) > 1)
        rules = ''.join(f'<li>{x.strip().rstrip(".")}</li>' for x in strip(P('قوانين الركن')).split('·') if x.strip())
        an_ = next((x for x in f if 'النشاط التطبيقي السريع' in x), 'النشاط التطبيقي السريع'); act = f.get(an_, '')
        on_ = 'الناتج الملاحَظ' if 'الناتج الملاحَظ' in f else 'المخرج'
        known = {'الأدوات والوسائل التعليمية', 'قوانين الركن', 'هدف الركن', 'اللعب الحرّ في الركن', 'دور المعلمة', 'خصوصية عقدية وتربوية', 'مناسب للفئة العمرية', 'نموذج تطبيقي للركن', an_, on_}
        more = [x for x in f if x not in known]
        lead = re.search(r'<p>(.*?)</p>', act, re.S); ol = re.search(r'<ol>(.*?)</ol>', act, re.S)
        steps = ''.join(f'<li>{say(x)}</li>' for x in li_items(ol.group(1))) if ol else ''
        # نموذج الركن مكتوبًا بلا صور: ما يبنيه الطفل، وما يمثّله
        cu = [] if gal else re.findall(r'<span class="t">(.*?)</span><span class="d">(.*?)</span>(?:<span class="tag">(.*?)</span>)?', f.get('نموذج تطبيقي للركن', ''), re.S)
        cues = f'<div class="cnb"><small>{ic("bulb")} نموذج تطبيقي للركن</small><ul class="rl">' + ''.join(f'<li><b>{t}</b> — {d}' + (f' ({g})' if g else '') + '</li>' for t, d, g in cu) + '</ul></div>' if cu else ''
        leadt = strip(lead.group(1)) if lead else ''
        lm = re.match(r'(.*?):\s*(.*)$', leadt)
        card = (f'<div class="cn2"><div class="cnh"><div><small>{k}</small><h4>{h4}</h4></div>{rec}</div>'
                f'<div class="cntop"><div class="cng">{badge("target")}<small>هدف الركن</small><p>{P("هدف الركن")}</p></div><div class="cng out">{badge("check")}<small>{on_}</small><p>{P(on_)}</p></div></div>'
                f'<div class="cnrow"><div class="cnb"><small>{ic("cards")} الأدوات والوسائل التعليمية</small><div class="tcs">{tchips}</div>{f"<p class=tnote>{tnote}</p>" if tnote else ""}</div>'
                + (f'<div class="cnb"><small>{ic("shield")} قوانين الركن</small><ul class="rl">{rules}</ul></div>' if rules else '') + ''.join(f'<div class="cnb"><small>{ic("bulb")} {x}</small><p>{P(x)}</p></div>' for x in more) + cues + '</div>'
                f'<div class="cnfree">{badge("sprout")}<div><small>اللعب الحرّ في الركن</small><p>{P("اللعب الحرّ في الركن")}</p></div></div>'
                f'<div class="cnact"><div class="cnah"><b>{an_}</b>' + (f'<span class="pill">{ic("clock")} {re.search(r"[٠-٩]+[–-][٠-٩]+ دقائق", leadt).group(0)}</span>' if re.search(r"[٠-٩]+[–-][٠-٩]+ دقائق", leadt) else '') + '</div>'
                + (f'<p class="cnlead">{lm.group(1)}:</p><p class="cnfoc"><b>{lm.group(2)}</b></p>' if lm else f'<p class="cnlead">{leadt}</p>' if leadt and ol else '') + f'<ol class="stepper">{steps}</ol></div>'
                f'<div class="cn3">' + ''.join(f'<div class="cnn">{badge(ik)}<small>{t}</small><p>{P(t)}</p></div>' for t, ik in [('دور المعلمة', 'say'), ('خصوصية عقدية وتربوية', 'shield'), ('مناسب للفئة العمرية', 'users')] if t in f) + '</div>'
                + (f'<div class="cngal"><small class="gl">{"نموذج تطبيقي للركن" if gal else "صور الركن"}</small>{gals}</div>' if gals else '')
                + (f'<div class="dua cfaith"><div class="l">الجملة الختامية للركن</div><p>{faith.group(1).split(":",1)[-1].strip()}</p></div>' if faith else '')
                + '</div>')
        out.append((a, b, card))
    for a, b, card in reversed(out):
        seg = seg[:a] + card + seg[b:]
    return seg

FN = {'ptahdir': t_prep, 'p2': t_takamul, 'p3': t_taqwim, 'pilaj': t_ilaj, 'p4': t_adab, 'p5': t_parent,
      'p6': t_values, 'p7': t_voc, 'p8': t_refs, 'p9': t_corners}

def enhance(tid, h):
    f = FN.get(tid)
    if not f: return h
    try:
        return pbody(h, f)
    except Exception as e:  # لا يُكسر البناء بتبويبٍ واحد
        import traceback; traceback.print_exc()
        print('!! tab failed', tid, e)
        return h


def link_map(p1, p2, title):
    """بطاقة «ترابط المواد»: خريطة علاقة — الدرس في المركز والمواد حوله، لكلّ مادّة موضوعُ يومها وجملةُ الربط."""
    import math
    i = p1.find('>ترابط المواد</div>')
    if i < 0: return p1
    s = p1.rfind('<div class="card', 0, i); e = block(p1, s)
    subs = []
    for m in re.finditer(r'<div class="sb" style="--h:(\d+)"><div class="sbh">(?:<svg.*?</svg>)?<span class="dot"></span>(?:<svg.*?</svg>)?<b>(.*?)</b>(?:<small>(.*?)</small>)?</div>((?:(?!<div class="sb").)*)', p2, re.S):
        mv = re.search(r'<div class="move">.*?</small><p>(.*?)</p>', m.group(4), re.S) or re.search(r'<p>(.*?)</p>', m.group(4), re.S)
        subs.append((m.group(1), strip(m.group(2)), strip(m.group(3) or ''), strip(mv.group(1))))
    if not subs: return p1
    n = len(subs); W, H = 100, 62; cx, cy = 50, 31
    lines = ''; nodes = ''
    for k, (hue, name, topic, move) in enumerate(subs):
        ang = -math.pi / 2 + 2 * math.pi * k / n
        x = cx + 37 * math.cos(ang); y = cy + 23 * math.sin(ang)
        lines += f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" style="--h:{hue}"/>'
        nodes += (f'<a class="lkn" href="#p2" style="--h:{hue};left:{x/W*100:.1f}%;top:{y/H*100:.1f}%" title="{move}">'
                  f'<b>{name}</b>' + (f'<small>{topic}</small>' if topic else '') + '</a>')
    card = (f'<div class="card lkmap"><div class="lbl">ترابط المواد</div>'
            f'<div class="lkm"><svg viewBox="0 0 {W} {H}" preserveAspectRatio="none" aria-hidden="true">{lines}</svg>'
            f'<span class="lkc">{title}</span>{nodes}</div>'
            f'<a class="lkmore" href="#p2">جملة الربط لكلّ مادّة في «التكامل اليومي»</a></div>')
    return p1[:s] + card + p1[e:]


NEED_ICO = {
 'slow': '<path d="M4 12a8 8 0 0 1 14-5.3M20 12a8 8 0 0 1-14 5.3"/><path d="M18 3v4h-4M6 21v-4h4"/>',
 'fast': '<path d="M13 6l-6 6 6 6M19 6l-6 6 6 6"/>',
 'shy': '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
 'act': '<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.5 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/>',
 'home': '<path d="M4 11l8-7 8 7v9H4z"/><path d="M10 20v-5h4v5"/>',
 'art': '<path d="M14 4l6 6-8 8H6v-6z"/><path d="M12 6l6 6"/>',
}
NEED_KIND = [('وقتًا أطول', 'slow', 235), ('البطيء', 'slow', 235), ('السريع', 'fast', 150), ('الخجول', 'shy', 15), ('النشيط', 'act', 70), ('بيتي', 'home', 45), ('فنّي', 'art', 300)]

def _ico(k):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{NEED_ICO[k]}</svg>'

def _kind(label):
    for w, k, hue in NEED_KIND:
        if w in label: return k, hue
    return None, 160

def _tile(label, body):
    k, hue = _kind(label)
    ic = f'<span class="nt-i">{_ico(k)}</span>' if k else ''
    return f'<div class="ntile" style="--nh:{hue}">{ic}<b>{label.rstrip(":： ").strip()}</b><p>{body.strip()}</p></div>'

def act_rich(h):
    """اختيارات الأنشطة الإضافية + اختيارات حسب حاجة الطفل: بطاقات مميَّزة بلون ورمز لكلّ فئة."""
    # داخل النشاط المصاحب
    def needs(m):
        items = re.findall(r'<div class="opt"><b>(.*?)</b>(.*?)</div>', m.group(1), re.S)
        return '<div class="ntiles">' + ''.join(_tile(a, b) for a, b in items) + '</div>'
    h = re.sub(r'<div class="opts needs">(.*?)</div>\s*(?=<div class="central">)', needs, h, flags=re.S)
    a = h.find('<div class="actgrid">')
    if a < 0: return h
    e = block(h, a); seg = h[a:e]
    out = []
    for m in re.finditer(r'<div><span class="t">(.*?)</span>(.*?)</div>', seg, re.S):
        title, body = m.group(1), m.group(2)
        parts = re.split(r'<span class="bd">(.*?)</span>', body)
        lead, pairs = parts[0].strip(), list(zip(parts[1::2], parts[2::2]))
        if 'الاحتياجات' in title or 'التوسيع' in title:
            inner = '<div class="ntiles">' + ''.join(_tile(x, y) for x, y in pairs) + '</div>'
            cls = 'ag-needs' if 'الاحتياجات' in title else 'ag-ext'
        elif 'الربط' in title:
            inner = '<ul class="ag-links">' + ''.join(f'<li><b>{x.rstrip(":")}</b><span>{y.strip()}</span></li>' for x, y in pairs) + '</ul>'
            cls = 'ag-link'
        else:
            inner = '<div class="ntiles">' + ''.join(_tile(x, y) for x, y in pairs) + '</div>' if pairs else f'<p class="ag-rep">{_ico("slow")}<span>{re.sub(r"(\S+ دقائق)", r"<b>\1</b>", lead)}</span></p>'
            cls = 'ag-repeat'
        out.append(f'<section class="agb {cls}"><h4>{title}</h4>{inner}</section>')
    return h[:a] + '<div class="actgrid2">' + ''.join(out) + '</div>' + h[e:]


def p2_story(h):
    """التكامل اليومي: سلسلةٌ بخطٍّ كبير + خيطٌ واحد يمرّ بالمواد محطّاتٍ."""
    # السلسلة: الفكرة الناظمة ← سؤال اليوم ← هذا اللقاء
    def chain(m):
        items = re.findall(r'<div class="cn( me)?"><small>(.*?)</small><p>(.*?)</p></div>', m.group(0), re.S)
        rows = ''.join(f'<div class="tc{" me" if me else ""}"><small>{lab}</small><p>{txt}</p></div>' for me, lab, txt in items)
        return f'<div class="tchain">{rows}</div>'
    h = re.sub(r'<div class="chain">.*?</div>\s*</div>(?=\s*<div class="sec-head)', chain, h, count=1, flags=re.S)
    h = re.sub(r'<div class="defbar"><b>(.*?)</b><p>(.*?)</p></div>', r'<div class="tdef"><b>\1</b><p>\2</p></div>', h, count=1, flags=re.S)
    a = h.find('<div class="hub">')
    if a < 0: return h
    e = block(h, a); seg = h[a:e]
    c = re.search(r'<div class="hubc">(?:<svg.*?</svg>)?<b>(.*?)</b><small>(.*?)</small></div>', seg, re.S)
    st = ''
    for m in re.finditer(r'<div class="sb" style="--h:\d+"><div class="sbh">(?:<svg.*?</svg>)?<span class="dot"></span>(?:<svg.*?</svg>)?<b>(.*?)</b>(?:<small>(.*?)</small>)?</div><p>((?:(?!<div class="sb").)*?)</p>(?:<div class="move">(?:<svg.*?</svg>)?<small>(.*?)</small><p>(.*?)</p></div>)?</div>', seg, re.S):
        name, topic, txt, mv, say = m.groups()
        st += (f'<article class="tst"><span class="tnode" aria-hidden="true"></span><div class="tsb"' + ('>' if say else ' style="grid-template-columns:1fr">') +
               f'<header><b>{name}</b>' + (f'<small>{topic}</small>' if topic else '') + '</header>'
               f'<p>{txt}</p>' + (f'<blockquote class="tsay"><small>{strip(mv)}</small><p>{say}</p></blockquote>' if say else '') + '</div></article>')
    day = (f'<div class="tday"><svg class="tthread" aria-hidden="true"><path class="tt-base"/><path class="tt-live"/></svg>'
           f'<div class="tknot"><b>{c.group(1)}</b><small>{c.group(2)}</small></div>{st}</div>') if c else seg
    return h[:a] + day + h[e:]


def p3_story(h):
    """التقويم: شريط مراحل ثابت يمتلئ مع القراءة + أربع محطّات."""
    rail = re.search(r'<div class="p4rail">(.*?)</div></div>(?=<div class="ph4grid">)', h, re.S)
    if rail:
        steps = re.findall(r'<div class="p4s"><span>(.*?)</span><b>(.*?)</b><small>(.*?)</small></div>', rail.group(0), re.S)
        r = ''.join(f'<a class="evs" href="#ev{i+1}" data-ev="{i+1}"><span>{n}</span><b>{b}</b><small>{s}</small></a>' for i, (n, b, s) in enumerate(steps))
        h = h.replace(rail.group(0), f'<nav class="evrail" aria-label="مراحل التقويم"><div class="evtrack"><i></i></div>{r}</nav>', 1)
    a = h.find('<div class="ph4grid">')
    if a < 0: return h
    e = block(h, a); seg = h[a:e]
    out = ''
    for k, m in enumerate(re.finditer(r'<div class="ph4" data-n="(.*?)"><div class="p4h"><span class="p4n">.*?</span><div><b>(.*?)</b><small>(.*?)</small></div></div>(.*?)(?=<div class="ph4" data-n=|\Z)', seg[len('<div class="ph4grid">'):-6], re.S)):
        n, title, when, body = m.groups()
        body = re.sub(r'</div>\s*$', '', body.strip())
        qs = re.findall(r'<li><span class="qd">.*?</span><span>(.*?)</span>(?:<em>(.*?)</em>)?</li>', body, re.S)
        ql = ''.join(f'<li><span class="qn">{"١٢٣٤٥٦٧٨٩"[i]}</span><p>{q}' + (f'<em>{w}</em>' if w else '') + '</p></li>' for i, (q, w) in enumerate(qs))
        notes = ''
        for cls, txt in re.findall(r'<div class="(dec|crit)">(?:<svg.*?</svg>)?<span>(.*?)</span></div>', body, re.S):
            mm = re.match(r'\s*<b>(.*?)</b>\s*(.*)', txt, re.S)
            lab, t = (mm.group(1).rstrip(':： '), mm.group(2)) if mm else ('', txt)
            notes += f'<div class="evnote {cls}">' + (f'<b>{lab}</b>' if lab else '') + f'<p>{t}</p></div>'
        out += (f'<section class="evst" id="ev{k+1}" data-ev="{k+1}"><div class="evh"><span class="evn">{n}</span>'
                f'<h3>{title}</h3><small>{when.strip()}</small></div><div class="evb"><ol class="evq">{ql}</ol>{notes}</div></section>')
    return h[:a] + f'<div class="evflow">{out}</div>' + h[e:]


def video_dl(h):
    """زرّ تحميل لكلّ فيديو درس: الرابط نفسه بخاصّيّة download، ويُضاف داخل شريط التعليق."""
    def add(m):
        blk = m.group(0)
        src = re.search(r'<source src="([^"]+)"', blk)
        if not src or 'class="vdl"' in blk: return blk
        name = src.group(1).rsplit('/', 1)[-1]
        btn = (f'<a class="vdl" href="{src.group(1)}" download="{name}">'
               '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11"/><path d="m7 10 5 5 5-5"/><path d="M5 20h14"/></svg>'
               '<span>تحميل الفيديو</span></a>')
        return re.sub(r'(</div></div>)$', btn + r'\1', blk, count=1)
    return re.sub(r'<div class="step-media"><video.*?</video><div class="cap">.*?</div></div>', add, h, flags=re.S)


def voc_web(h):
    """شبكة الحصيلة: بذرة الكلمة المركزيّة تنبت منها خيوط متموّجة إلى كلمات الدرس (بدل الصورة)."""
    import math
    def rep(m):
        blk = m.group(0)
        ws = re.findall(r'<span class="vw (center|branch)"[^>]*>(.*?)</span>', blk)
        c = [w for k, w in ws if k == 'center']; b = [w for k, w in ws if k == 'branch']
        if not c or not b: return blk
        n = len(b); out = []
        for i, w in enumerate(b):
            t = i / (n - 1) if n > 1 else .5
            ang = math.pi * (.1 + .8 * t)
            far = i % 2 == 0
            x = 50 + (43 if far else 27) * math.cos(ang)
            y = 66 - (52 if far else 30) * math.sin(ang)
            out.append(f'<span class="vw-b" style="--x:{x:.1f}%;--y:{y:.1f}%">{w}</span>')
        return ('<figure class="vweb" aria-label="شبكة كلمات الحصيلة"><svg class="vw-svg" aria-hidden="true"></svg>'
                + ''.join(out) + f'<b class="vw-c">{c[0]}</b><span class="vw-seed" aria-hidden="true"></span>'
                '<figcaption>كلّ كلمة جديدة تتّصل بما سبق.</figcaption></figure>')
    return re.sub(r'<div class="voc-web">.*?</div>', rep, h, flags=re.S)


def voc_web(h):  # v2: تفاعليّة — كلّ كلمة زرّ يُظهر معناها من قائمة الدرس
    defs = dict(re.findall(r'<div class="wcard"><b>(.*?)</b><p>(.*?)</p></div>', h))
    AR = '٠١٢٣٤٥٦٧٨٩'
    def rep(m):
        ws = re.findall(r'<span class="vw (center|branch)"[^>]*>(.*?)</span>', m.group(0))
        c = [w for k, w in ws if k == 'center']; b = [w for k, w in ws if k == 'branch']
        if not c or not b: return m.group(0)
        n = len(b); bt = []
        for i, w in enumerate(b):
            num = ''.join(AR[int(d)] for d in str(i + 1))
            d = defs.get(w, '').replace('"', '&quot;')
            x = 50 + 40 * (1 - 2 * i / max(n - 1, 1)); y = 30 if i % 2 == 0 else 52
            bt.append(f'<button type="button" class="vw-w" data-def="{d}" style="left:{x:.0f}%;top:{y}%"><i>{num}</i>{w}</button>')
        cd = defs.get(c[0], '').replace('"', '&quot;')
        sprout = ('<svg class="vw-sprout" viewBox="0 0 40 28" aria-hidden="true"><path d="M20 27V13"/>'
                  '<path d="M20 15c-2-7-8-10-15-9 1 7 7 10 15 9z"/><path d="M20 12c2-7 8-10 15-9-1 7-7 10-15 9z"/></svg>')
        return ('<figure class="vweb2" aria-label="شبكة كلمات الحصيلة"><div class="vw-stage"><svg class="vw-svg" aria-hidden="true"></svg>'
                + ''.join(bt) +
                f'<button type="button" class="vw-core on" data-def="{cd}"><small>الكلمة المحور</small><b>{c[0]}</b></button>{sprout}</div>'
                f'<div class="vw-def" aria-live="polite"><b>{c[0]}</b><p>{defs.get(c[0], "")}</p></div>'
                '<figcaption>كلّ كلمة جديدة تتّصل بما سبق.</figcaption></figure>')
    return re.sub(r'<div class="voc-web">.*?</div>', rep, h, flags=re.S)
