# -*- coding: utf-8 -*-
"""فصل «ابدئي من هنا» بمكوّنات تصميم الوحدات الجديد (lesson-v2) داخل الكرّاسة — يُستدعى من gen29"""
import re, html as H
def build(ROOT):
    s = open(ROOT + '/tools/intro-book/intro-guide-source.html', encoding='utf-8').read()
    m = re.search(r'<section[^>]*\bid="start"[^>]*>', s); g = s[m.end():s.find('id="vision"', m.end())]
    T = lambda x: re.sub(r'\s+', ' ', H.unescape(re.sub('<[^>]+>', '', x))).strip()
    one = lambda pat: re.search(pat, g, re.S).group(1)
    B = []
    eb = T(one(r'class="gp-eyebrow">(.*?)</span>\s*<h1')); h1 = T(one(r'<h1>(.*?)</h1>'))
    lede = T(one(r'class="gp-lede">(.*?)</p>')); intro = one(r'class="gp-intro">(.*?)</p>').strip()
    B.append(f'<div class="blk ch-head"><span class="ch-eb">{eb}</span><h1>{h1}</h1><p class="ch-lede">{lede}</p></div>')
    B.append(f'<div class="blk ch-intro"><p>{intro}</p></div>')
    stats = re.findall(r'<b>([^<]+)</b>\s*<span>([^<]+)</span>', g[g.find('gp-intro'):g.find('مساعد المعلمة')])
    B.append('<div class="blk ch-stats">' + ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in stats) + '</div>')
    def sec(i, eyebrow, h2, p):
        return f'<div class="blk keep sh2"><div class="sh2-top"><span class="sh2-n">{i}</span><div><span class="sh2-eb">{eyebrow}</span><h2>{h2}</h2></div></div><div class="sh2-rule"></div><p>{p}</p></div>'
    heads = re.findall(r'class="gp-sechead[^"]*"[^>]*><span class="gp-eyebrow">(.*?)</span><h2>(.*?)</h2><p>(.*?)</p>', g)
    # ١ مسار المعلمة
    B.append(sec('١', *heads[0]))
    ICF = ['خريطة الأسبوع', 'ورقة التدريس السريعة', 'النشاط التطبيقي', 'مؤشر النجاح والتقويم']
    steps = re.findall(r'<div class="gp-fstep"><span class="gp-n">(.*?)</span><div class="gp-dot"></div><h3>(.*?)</h3><p>(.*?)</p><ul>(.*?)</ul></div>', g)
    for k in range(0, 4, 2):
        B.append('<div class="blk cg2">' + ''.join(
            f'<article class="v2c"><header><i class="gi" data-i="{ICF[k+j]}" data-size="30"></i><span class="v2n">{n}</span></header><h3>{h}</h3><p>{p}</p><ul class="v2l">{u}</ul></article>'
            for j, (n, h, p, u) in enumerate(steps[k:k+2])) + '</div>')
    # ٢ روح المعلّمة
    B.append(sec('٢', *heads[1]))
    ICR = ['قلب', 'دعاء', 'مصباح']
    ruh = re.findall(r'<article class="ruh-p"><span class="ruh-n">(.*?)</span><h3>(.*?)</h3><p class="ruh-sub">(.*?)</p><p class="ruh-lead">(.*?)</p><blockquote class="ruh-txt">(.*?)</blockquote><ul>(.*?)</ul></article>', g)
    for j, (n, h, sub, lead, q, u) in enumerate(ruh):
        B.append(f'<div class="blk"><article class="v2c ruh"><header><i class="gi" data-i="{ICR[j]}" data-size="30"></i><div><h3>{h}</h3><small>{sub}</small></div><span class="v2n">{n}</span></header><p class="lead">{lead}</p><blockquote class="wahy">{q}</blockquote><ul class="v2l">{u}</ul></article></div>')
    day = re.search(r'class="ruh-day[^"]*"><b>(.*?)</b>(.*?)</div>', g, re.S)
    words = re.findall(r'<span><i>(.*?)</i>(.*?)</span>', day.group(2))
    B.append(f'<div class="blk day3"><b>{day.group(1)}</b><div>' + ''.join(f'<span><i>{a}</i>{b}</span>' for a, b in words) + '</div></div>')
    # ٣ تبدئين من هنا — بطاقات الجانب
    tips = re.findall(r'<div class="(?:quick-card|teacher-tip|reference-card)"><span class="tip-label">(.*?)</span><h3>(.*?)</h3><p>(.*?)</p></div>', g)
    ICT = ['ابدئي من هنا', 'تنبيه للمعلمة', 'المخرج المتوقع']
    for j, (l, h, p) in enumerate(tips):
        B.append(f'<div class="blk"><div class="tip"><i class="gi" data-i="{ICT[j]}" data-size="34"></i><div><span>{l}</span><h3>{h}</h3><p>{p}</p></div></div></div>')
    # ٤ فصول الدليل
    B.append(sec('٣', *heads[2]))
    cards = re.findall(r'<a class="gp-card" href="#([^"]+)".*?src="([^"]+)".*?gp-card-num">(.*?)</span>.*?<h4>(.*?)</h4><small>(.*?)</small>', g, re.S)
    for k in range(0, len(cards), 2):
        B.append('<div class="blk cg2">' + ''.join(
            f'<a class="chc" href="intro-guide.html#{i}" data-id="{i}"><i style="background-image:url({img})"></i><div><span>{n}</span><b>{h}</b><small>{sm}</small></div></a>'
            for i, img, n, h, sm in cards[k:k+2]) + '</div>')
    return {'num': '٠١', 'title': h1, 'c': '#1A9488', 'cd': '#0F5F57', 'v2': True, 'blocks': B}

CSS = r'''
/* ===== فصول بتصميم الوحدات الجديد (lesson-v2) ===== */
.v2p{--line:#E6DFD3;--soft:#F4EFE6;--ink:#1F2E2C;--ink2:#4F5753}
.v2p .gi{display:inline-flex;flex:none;min-width:30px;min-height:30px}.v2p .tip .gi{min-width:34px;min-height:34px}
.ch-head{padding-top:2%}.ch-eb{font:700 12.5px 'Saudi';color:var(--c)}
.v2p .ch-head h1{font:700 clamp(40px,4vw,60px)/1.1 'AlAwwal';color:var(--ink);margin:10px 0 12px;letter-spacing:-.5px}
.ch-lede{font-size:18px;line-height:1.8;color:var(--ink2)}
.ch-intro p{font-size:14.5px;line-height:2.05;color:#5b625e;padding-inline-start:16px;border-inline-start:2px solid var(--c)}
.ch-stats{display:flex;gap:0;border-top:1px solid var(--line);border-bottom:1px solid var(--line);margin-top:18px}
.ch-stats div{flex:1;padding:14px 4px;text-align:center}.ch-stats div+div{border-inline-start:1px solid var(--line)}
.ch-stats b{display:block;font:700 30px/1.1 'AlAwwal';color:var(--c)}.ch-stats span{font-size:12.5px;color:#7a7f7b}
.sh2{margin-top:10px}.sh2-top{display:flex;gap:14px;align-items:flex-end}
.sh2-n{font:700 54px/.8 'AlAwwal';color:var(--c);min-width:34px}
.sh2-eb{font:700 12px 'Saudi';color:var(--cd)}.v2p .sh2 h2{font:700 28px/1.25 'AlAwwal';color:var(--ink);margin:2px 0 0}
.sh2-rule{height:1px;background:var(--line);margin:12px 0 10px}.sh2 p{font-size:14px;line-height:1.9;color:#6a6f6b}
.cg2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.v2c{background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 18px;transition:box-shadow .35s,transform .35s}
.v2c:hover{box-shadow:0 22px 44px -34px rgba(29,43,42,.45)}
.v2c header{display:flex;align-items:center;gap:10px;margin-bottom:8px}.v2n{margin-inline-start:auto;font:700 13px 'Saudi';color:#b3aa9b}
.v2p .v2c h3{font:700 18px/1.4 'AlAwwal';color:var(--ink);margin:0 0 6px}.v2c p{font-size:13.5px;line-height:1.85;color:var(--ink2)}
.v2l{list-style:none;padding:0;margin:10px 0 0;display:grid;gap:6px}
.v2l li{position:relative;padding-inline-start:16px;font-size:13px;line-height:1.75;color:#4b524e}
.v2l li:before{content:"";position:absolute;inset-inline-start:2px;top:.7em;width:6px;height:6px;border-radius:50%;background:var(--c);opacity:.7}
.ruh header h3{margin:0}.ruh header small{font-size:12.5px;color:var(--cd);font-weight:700}
.ruh .lead{font-size:14.5px;color:var(--ink)}
.wahy{margin:12px 0 4px;background:var(--cd);color:#FBF6EC;border-radius:14px;padding:16px 18px;font:400 19px/2 'Amiri',serif;text-align:center}
.wahy cite,.v2l cite,.lead cite{font:700 11.5px 'Saudi';font-style:normal;opacity:.75}
.wahy cite{color:#E9D9B5}
.day3{background:var(--soft);border-radius:18px;padding:14px 16px}.day3>b{display:block;font:700 15px 'AlAwwal';color:var(--ink);margin-bottom:8px;text-align:center}
.day3>div{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.day3 span{background:#fff;border-radius:12px;padding:10px;text-align:center;font:400 15.5px/1.7 'Amiri',serif;color:var(--ink)}
.day3 i{display:block;font:700 11.5px 'Saudi';font-style:normal;color:var(--c);margin-bottom:2px}
.tip{display:flex;gap:14px;align-items:flex-start;border:1px solid var(--line);border-radius:18px;padding:14px 16px;background:linear-gradient(180deg,#fff,#FCFAF5)}
.tip span{font:700 11.5px 'Saudi';color:var(--c)}.v2p .tip h3{font:700 17px 'AlAwwal';color:var(--ink);margin:1px 0 4px}.tip p{font-size:13.5px;line-height:1.85;color:var(--ink2)}
.chc{display:flex;gap:12px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:16px;padding:8px;transition:box-shadow .35s,transform .35s}
.chc:hover{transform:translateY(-2px);box-shadow:0 18px 34px -26px rgba(29,43,42,.5)}
.chc i{width:62px;height:62px;flex:none;border-radius:12px;background:center/cover}
.chc span{font:700 11.5px 'Saudi';color:var(--c)}.chc b{display:block;font:700 14.5px/1.35 'AlAwwal';color:var(--ink)}.chc small{display:block;font-size:11.5px;line-height:1.6;color:#7a7f7b}
'''
CSS += r'''
#mbody.v2p .ch-head h1{font-size:40px}
@media(max-width:860px){#mbody .cg2,#mbody .day3>div{grid-template-columns:1fr}#mbody .blk{margin-bottom:14px}}
'''

# ================= مكوّنات مشتركة للفصول التالية =================
def _sec(ROOT, sid):
    s = open(ROOT + '/tools/intro-book/intro-guide-source.html', encoding='utf-8').read()
    m = re.search(r'<section[^>]*\bid="%s"[^>]*>' % sid, s); e = re.search(r'<section class="page[ "]', s[m.end():])
    return s[m.end(): m.end() + e.start() if e else len(s)]
def _T(x): return re.sub(r'\s+', ' ', H.unescape(re.sub('<[^>]+>', '', x))).strip()
def _head(g):
    hd = g[g.find('class="gp-head'):g.find('class="page-body"')]
    eb = _T(re.search(r'gp-eyebrow">(.*?)</(?:span|div)>', hd).group(1)); h1 = _T(re.search(r'<h1>(.*?)</h1>', hd).group(1))
    lede = re.sub(r'\s+',' ',re.search(r'gp-lede">(.*?)</p>', hd, re.S).group(1)).strip()
    B = [f'<div class="blk ch-head"><span class="ch-eb">{eb}</span><h1>{h1}</h1><p class="ch-lede">{lede}</p></div>']
    st = re.findall(r'class="gp-stat"><i></i><b>(.*?)</b><span>(.*?)</span>', hd)
    it = re.search(r'gp-intro">(.*?)</p>', hd, re.S)
    if it: B.append(f'<div class="blk ch-intro"><p>{it.group(1).strip()}</p></div>')
    if st: B.append('<div class="blk ch-stats">' + ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in st) + '</div>')
    return h1, B
def _sh(i, eyebrow, h2, p=''):
    return f'<div class="blk keep sh2"><div class="sh2-top"><span class="sh2-n">{i}</span><div><span class="sh2-eb">{eyebrow}</span><h2>{h2}</h2></div></div><div class="sh2-rule"></div>{f"<p>{p}</p>" if p else ""}</div>'
def _tips(g, icons):
    return [f'<div class="blk"><div class="tip"><i class="gi" data-i="{icons[j]}" data-size="34"></i><div><span>{l}</span><h3>{h}</h3><p>{p}</p></div></div></div>'
            for j, (l, h, p) in enumerate(re.findall(r'<div class="(?:quick-card|teacher-tip|reference-card)"><span class="tip-label">(.*?)</span><h3>(.*?)</h3><p>(.*?)</p></div>', g))]
def _note(x): return f'<div class="blk note2"><p>{x.strip()}</p></div>'

AXC = ['#1A9488', '#5FA03E', '#9DAA1C', '#E39A2E', '#D9701F', '#D2441B']   # ألوان المحاور في «المنظومة تتدفّق» المعتمدة في الرئيسيّة
def build_vision(ROOT):
    g = _sec(ROOT, 'vision'); h1, B = _head(g)
    ho = re.search(r'whead-ours.*?<small>(.*?)</small><b>(.*?)</b>', g, re.S); ht = re.search(r'whead-other.*?<small>(.*?)</small><b>(.*?)</b>', g, re.S)
    rows = re.findall(r'<b class="wt wt-ours">(.*?)</b><span class="wt-axis">(.*?)</span><b class="wt wt-other">(.*?)</b>', g)
    foot = re.findall(r'<div class="wf (ours|other)"><small>(.*?)</small><b>(.*?)</b></div>', g)
    R = ''.join(f'<div class="wx" style="--c:{AXC[i]}"><span class="ax"><i></i>{a}</span><b class="o">{o}</b><span class="vs">في مقابل</span><span class="t">{t}</span></div>' for i, (o, a, t) in enumerate(rows))
    F = ''.join(f'<div class="wxf {k}"><small>{sm}</small><b>{b}</b></div>' for k, sm, b in foot)
    B.append(f'<div class="blk"><div class="wxc"><div class="wxh"><span class="o">{ho.group(2)}<small>{ho.group(1)}</small></span><span class="t">{ht.group(2)}<small>{ht.group(1)}</small></span></div>{R}<div class="wxfs">{F}</div></div></div>')
    notes = re.findall(r'<p class="wahy-note"[^>]*>(.*?)</p>', g, re.S)
    B.append(_note(notes[0]))
    hd = re.search(r'class="gp-sechead[^"]*"><span class="gp-eyebrow">(.*?)</span><h2>(.*?)</h2><p>(.*?)</p>', g)
    B.append(_sh('١', *hd.groups()))
    eff = re.findall(r'<div class="gp-eff" style="--c:([^"]+)"><h4>(.*?)</h4><p>(.*?)</p></div>', g)
    ICE = ['المخطط الدراسي للمنهج', 'بنية اللقاء التعليمي', 'أركان', 'مؤشر النجاح والتقويم']
    for k in range(0, len(eff), 2):
        B.append('<div class="blk cg2">' + ''.join(f'<article class="v2c eff" style="--ec:{c}"><header><i class="gi" data-i="{ICE[k+j]}" data-size="30"></i></header><h3>{h}</h3><p>{p}</p></article>' for j, (c, h, p) in enumerate(eff[k:k+2])) + '</div>')
    B.append(_note(notes[1]))
    ah = re.search(r'gp-aside-head"><div class="k">(.*?)</div><h2>(.*?)</h2>', g)
    B.append(_sh('٢', ah.group(1), ah.group(2)))
    B += _tips(g, ['الهدف', 'ميزان', 'بوصلة'])
    return {'num': '٠٢', 'title': h1, 'c': '#1A9488', 'cd': '#0F5F57', 'v2': True, 'blocks': B}

CSS += r'''
.note2 p{font-size:14.5px;line-height:2;color:var(--ink);background:var(--soft);border-radius:16px;padding:14px 18px}.note2 b{color:var(--cd)}
.wxc{background:#fff;border:1px solid var(--line);border-radius:22px;padding:14px 16px 12px}
.wxh{display:grid;grid-template-columns:96px 1fr 70px 1fr;padding:0 0 8px;border-bottom:1px solid var(--line);margin-bottom:4px}
.wxh span{font:700 15px/1.3 'AlAwwal'}.wxh small{display:block;font:400 11px 'Saudi'}
.wxh .o{grid-column:2;color:var(--cd);text-align:center}.wxh .o small{color:var(--c)}.wxh .t{grid-column:4;color:#8a837c;font-weight:400;text-align:center}.wxh .t small{color:#a39c94}
.wx{display:grid;grid-template-columns:96px 1fr 70px 1fr;align-items:center;padding:9px 0;border-bottom:1px dashed #EEE8DF}
.wx .ax{font:700 12.5px 'Saudi';color:#6f6a63;display:flex;align-items:center;gap:7px}.wx .ax i{width:8px;height:8px;border-radius:50%;background:var(--c);flex:none}
.wx .o{font:700 19px/1.3 'AlAwwal';color:#3E2614;text-align:center}
.wx .vs{justify-self:center;font-size:10.5px;color:#8a837c;border:1px solid var(--line);border-radius:999px;padding:2px 8px;background:#fff}
.wx .t{font:400 15px/1.3 'AlAwwal';color:#9C958E;text-align:center}
.wxfs{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:10px}
.wxf{border-radius:14px;padding:10px 12px;text-align:center}.wxf small{display:block;font:700 11px 'Saudi'}.wxf b{font:700 14.5px/1.5 'AlAwwal'}
.wxf.ours{background:var(--cd);color:#FBF6EC}.wxf.ours small{color:#CFE9E3}.wxf.other{background:#F1EEEA;color:#8a837c}
.eff{border-top:3px solid var(--ec)}
'''
CSS += r'''
@media(max-width:860px){#mbody .wxh,#mbody .wx{grid-template-columns:74px 1fr 52px 1fr}#mbody .wx .o{font-size:16px}#mbody .wx .t{font-size:13px}#mbody .wx .ax{font-size:11px}#mbody .wxc{padding:12px 10px}}
'''

def _secheads(g):
    return re.findall(r'class="gp-sechead[^"]*"[^>]*><span class="gp-eyebrow">(.*?)</span><h2>(.*?)</h2><p>(.*?)</p>', g)
def _asides(g):
    return re.findall(r'gp-aside-head"><div class="k">(.*?)</div><h2>(.*?)</h2>', g)
def _cards(items, icons):
    out = []
    for k in range(0, len(items), 2):
        out.append('<div class="blk cg2">' + ''.join(f'<article class="v2c"><header><i class="gi" data-i="{icons[k+j]}" data-size="30"></i></header><h3>{h}</h3><p>{p}</p></article>' for j, (h, p) in enumerate(items[k:k+2])) + '</div>')
    return out

def build_components(ROOT):
    g = _sec(ROOT, 'components'); h1, B = _head(g); SH = _secheads(g); AS = _asides(g); n = iter('١٢٣٤٥٦')
    # ١ المصفوفة
    B.append(_sh(next(n), *SH[0]))
    th = re.findall(r'<th>(.*?)</th>', g[g.find('components-matrix'):g.find('</thead>', g.find('components-matrix'))])
    body = g[g.find('<tbody>', g.find('components-matrix')):g.find('</tbody>', g.find('components-matrix'))]
    rows = []
    for tr in re.findall(r'<tr>(.*?)</tr>', body, re.S):
        tds = re.findall(r'<td>(.*?)</td>', tr)
        rows.append('<tr><th>' + tds[0] + '</th>' + ''.join('<td>' + ('<i></i>' if 'matrix-dot' in x else '') + '</td>' for x in tds[1:]) + '</tr>')
    B.append('<div class="blk"><div class="mxc"><table class="mx"><thead><tr><th></th>' + ''.join(f'<th><span>{t}</span></th>' for t in th[1:]) + '</tr></thead><tbody>' + ''.join(rows) + '</tbody></table></div></div>')
    # ٢ المكوّنات العشرة
    B.append(_sh(next(n), *SH[1]))
    rc = re.findall(r'<div class="resource-card"><h4>(.*?)</h4><p>(.*?)</p></div>', g)
    B += _cards(rc, ['الوحدة', 'المخطط الدراسي للمنهج', 'بطاقات ونماذج مصوّرة', 'مكتبة الركن المصوّرة', 'مركز اللغة', 'مركز الرياضيات', 'اللياقة البدنية', 'مراجع إثرائية للمعلمة', 'استمارات التقييم والأسرة', 'مساعد المعلمة للبحث', 'كتب', 'قائمة', 'رسالة لولي الأمر', 'مخطوطة'])
    # ٣ جدول الموارد
    B.append(_sh(next(n), *SH[2]))
    at = g[g.find('class="asset-table"'):]
    ath = re.findall(r'<th>(.*?)</th>', at[:at.find('</thead>')])
    for k, tr in enumerate(re.findall(r'<tr><td>(.*?)</td><td>(.*?)</td><td>(.*?)</td></tr>', at[:at.find('</tbody>')])):
        B.append(f'<div class="blk rr"><b>{tr[0]}</b><div><small>{ath[1]}</small><p>{tr[1]}</p></div><div><small>{ath[2]}</small><p>{tr[2]}</p></div></div>')
    # ٤ ثلاثة أسئلة عمليّة
    B.append(_sh(next(n), *AS[0]))
    for k, (q, a) in enumerate(re.findall(r'<div class="refs-helper-card"><b>(.*?)</b><p>(.*?)</p></div>', g)):
        B.append(f'<div class="blk qa2"><span>{"١٢٣"[k]}</span><div><b>{q}</b><p>{a}</p></div></div>')
    # ٥ ثلاث ملاحظات
    B.append(_sh(next(n), *AS[1]))
    B += _tips(g, ['قائمة', 'طباعة/PDF', 'مراجع إثرائية للمعلمة'])
    return {'num': '٠٣', 'title': h1, 'c': '#1A9488', 'cd': '#0F5F57', 'v2': True, 'blocks': B}

CSS += r'''
.ch-lede b{color:var(--cd)}
.mxc{background:#fff;border:1px solid var(--line);border-radius:20px;padding:10px 12px}
.mx{width:100%;border-collapse:collapse}.mx th,.mx td{padding:6px 2px;border-bottom:1px solid #F0EBE3;text-align:center}
.mx thead th{font:700 11px 'Saudi';color:var(--cd);padding-bottom:8px}
.mx tbody th{text-align:right;font:700 12.5px/1.45 'Saudi';color:var(--ink);padding-inline-end:6px}
.mx tbody tr:last-child th,.mx tbody tr:last-child td{border:0}
.mx td i{display:inline-block;width:11px;height:11px;border-radius:50%;background:var(--c);box-shadow:0 0 0 3px color-mix(in srgb,var(--c) 18%,#fff)}
.rr{display:grid;grid-template-columns:110px 1fr 1fr;gap:12px;align-items:start;background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px 14px}
.rr>b{font:700 15px/1.45 'AlAwwal';color:var(--cd)}.rr small{font:700 10.5px 'Saudi';color:#9a948b}.rr p{font-size:13px;line-height:1.75;color:var(--ink2)}
.qa2{display:flex;gap:14px;align-items:flex-start;padding:12px 4px;border-bottom:1px dashed var(--line)}
.qa2>span{font:700 30px/.9 'AlAwwal';color:var(--c);min-width:24px}.qa2 b{display:block;font:700 16px 'AlAwwal';color:var(--ink);margin-bottom:3px}.qa2 p{font-size:13.5px;line-height:1.85;color:var(--ink2)}
@media(max-width:860px){#mbody .rr{grid-template-columns:1fr;gap:6px}}
'''
CSS += r'''
@media(max-width:860px){#mbody .mx thead th span{writing-mode:vertical-rl;display:inline-block;height:58px;font-size:11px}#mbody .mx tbody th{font-size:12px}#mbody .mx td i{width:10px;height:10px}}
'''

# ألوان المواد المعتمدة (tools/lesson-v2/palette.py): الأساس، لون النصّ عليه، الغامق
SUBC = {'علّمني ربي': ('#0E7C74', '#FFFFFF', '#0B6F69'), 'كتابي المنير': ('#1F4D33', '#FFFFFF', '#1F4D33'),
        'أحبك ربي': ('#FBBF55', '#4A2510', '#8F5A06'), 'قال رسولي': ('#723B19', '#FFFFFF', '#723B19'),
        'أدب واقتداء': ('#EE8136', '#3A1606', '#A2460C'), 'لساني عربي': ('#C9D04F', '#33350B', '#5F6610'),
        'مركز اللغة': ('#EEEFC4', '#33350B', '#585E18'), 'مهاراتي': ('#BF2F1B', '#FFFFFF', '#B02A17'),
        'مركز الرياضيات': ('#FAD5C1', '#4A1608', '#A23A22')}
SUBI = {'أحبك ربي': 'أحبكربي'}
def build_subjects(ROOT):
    g = _sec(ROOT, 'subjects'); h1, B = _head(g); SH = _secheads(g); AS = _asides(g)
    rule = re.search(r'meeting-duration-note"><strong>(.*?)</strong>(.*?)</div>', g, re.S)
    B.append(f'<div class="blk note2"><p><b>{rule.group(1)}</b>{rule.group(2)}</p></div>')
    c1 = re.search(r'class="gp-sechead[^"]*"><span class="gp-eyebrow">([^<]*)</span><h2>(مركزا[^<]*)</h2>', g)
    B.append(_sh('١', c1.group(1), c1.group(2)))
    cb = re.findall(r'<div class="center-brief-card"[^>]*><h4>(.*?)</h4><p>(.*?)</p><div class="center-tags">(.*?)</div></div>', g)
    B.append('<div class="blk cg2">' + ''.join(
        f'<article class="v2c sbc" style="--sb:{SUBC[h][0]};--so:{SUBC[h][1]};--sd:{SUBC[h][2]}"><header><i class="gi" data-i="{h}" data-size="30"></i></header><h3>{h}</h3><p>{p}</p><div class="tags">{tg}</div></article>'
        for h, p, tg in cb) + '</div>')
    th = re.search(r'subject-thesis"><b>(.*?)</b>(.*?)</p>', g)
    B.append(f'<div class="blk note2"><p><b>{th.group(1)}</b>{th.group(2)}</p></div>')
    B.append(_sh('٢', '', SH[-1][1], SH[-1][2]))   # «اضغطي أيّ مادة لتُفتح لوحتها» لا تنطبق: اللوحات كلّها ظاهرة في الكرّاسة
    for art in re.findall(r'<article class="subject-detail[^"]*"[^>]*>(.*?)</article>', g, re.S):
        h = re.search(r'<h3>(.*?)</h3>', art).group(1); tag = re.search(r'</h3><p>(.*?)</p>', art).group(1)
        bx = re.findall(r'<div class="subject-box"><b>(.*?)</b><p>(.*?)</p></div>', art)
        ct = re.search(r'central-thread">(.*?)</div>', art)
        c = SUBC[h]
        B.append(f'<div class="blk"><article class="sbj" style="--sb:{c[0]};--so:{c[1]};--sd:{c[2]}"><header><span class="ic"><i class="gi" data-i="{h}" data-size="30"></i></span><div><h3>{h}</h3><p>{tag}</p></div></header>'
                 + ''.join(f'<div class="row"><b>{q}</b><p>{a}</p></div>' for q, a in bx)
                 + (f'<p class="ct">{ct.group(1)}</p>' if ct else '') + '</article></div>')
    B.append(_sh('٣', AS[0][0], AS[0][1]))
    B += _tips(g, ['تكامل', 'كتابي المنير'])
    return {'num': '٠٤', 'title': h1, 'c': '#1A9488', 'cd': '#0F5F57', 'v2': True, 'blocks': B}

CSS += r'''
.sbc{border-top:4px solid var(--sb)}.sbc .gi{--gi-ln:var(--sd)}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}.tags span{font-size:11.5px;border-radius:999px;padding:3px 10px;background:color-mix(in srgb,var(--sb) 22%,#fff);color:var(--sd);font-weight:700}
.sbj{background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden}
.sbj header{display:flex;gap:12px;align-items:center;background:var(--sb);color:var(--so);padding:14px 16px}
.sbj header .ic{width:44px;height:44px;border-radius:50%;background:#fff;display:grid;place-items:center;flex:none}.sbj .gi{--gi-ln:var(--sd)}
.v2p .sbj h3{font:700 20px 'AlAwwal';color:var(--so);margin:0}.sbj header p{font-size:12.5px;line-height:1.7;color:var(--so);opacity:.88}
.sbj .row{display:grid;grid-template-columns:104px 1fr;gap:10px;padding:10px 16px;border-bottom:1px solid #F1ECE4}
.sbj .row b{font:700 12.5px/1.6 'Saudi';color:var(--sd)}.sbj .row p{font-size:13px;line-height:1.8;color:var(--ink2)}
.sbj .ct{margin:10px 16px 14px;font-size:12.5px;line-height:1.8;background:color-mix(in srgb,var(--sb) 16%,#fff);border-radius:10px;padding:8px 12px;color:var(--ink)}
.sbj .row:last-of-type{border-bottom:0}
@media(max-width:860px){#mbody .sbj .row{grid-template-columns:1fr;gap:2px}}
'''

def build_annual(ROOT):
    g = _sec(ROOT, 'annual-plan'); h1, B = _head(g); n = iter('١٢٣٤٥')
    r = re.search(r'id="annual-plan-operational-rule"><strong>(.*?)</strong>(.*?)</div>', g, re.S)
    B.append(f'<div class="blk note2"><p><b>{r.group(1)}</b>{r.group(2)}</p></div>')
    sp = re.search(r'subjects-plan-head">\s*<div><h2>(.*?)</h2><p>(.*?)</p></div>\s*<div class="stage-badge">(.*?)</div>', g, re.S)
    B.append(_sh(next(n), sp.group(3), sp.group(1), sp.group(2)))
    ac = re.search(r'atlas-kicker">(.*?)</span>\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>', g, re.S)
    met = re.findall(r'<div><strong>(.*?)</strong><span>(.*?)</span></div>', g)
    B.append(f'<div class="blk"><div class="atl"><small>{ac.group(1)}</small><h3>{ac.group(2)}</h3><p>{ac.group(3)}</p><div class="atm">'
             + ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in met) + '</div></div></div>')
    js = re.search(r'gp-sechead gp-reveal"><span class="gp-eyebrow">(رحلة العام)</span><h2>(.*?)</h2>', g)
    B.append(_sh(next(n), js.group(1), js.group(2)))
    tj = re.findall(r'journey-number">(.*?)</div>\s*<div><span>(.*?)</span><b>(.*?)</b><p>(.*?)</p>', g)
    B.append('<div class="blk cg2">' + ''.join(f'<article class="trm"><span class="tn">{''.join('٠١٢٣٤٥٦٧٨٩'[int(d)] for d in i)}</span><small>{a}</small><h3>{b}</h3><p>{p}</p></article>' for i, a, b, p in tj) + '</div>')
    mp = re.search(r'gp-eyebrow">(اضغطي أيّ مادة لخريطتها)</span><h2>(.*?)</h2><p>(.*?)</p>', g)
    B.append(_sh(next(n), '', mp.group(2), mp.group(3)))
    for p in re.findall(r'<section class="subject-map-panel.*?</section>', g, re.S):
        h = re.search(r'<h3>(.*?)</h3>', p).group(1); tag = re.search(r'</h3><p>(.*?)</p>', p).group(1); c = SUBC[h]
        st = f'--sb:{c[0]};--so:{c[1]};--sd:{c[2]}'
        hd = f'<div class="sbj sbh" style="{st}"><header><span class="ic"><i class="gi" data-i="{h}" data-size="30"></i></span><div><h3>{h}</h3><p>{tag}</p></div></header></div>'
        for card in re.findall(r'<article class="subject-term-card.*?</article>', p, re.S):
            t, cnt = re.search(r'term-card-heading"><span>(.*?)</span><b>(.*?)</b>', card).groups()
            tr = f'<div class="trh" style="{st}"><b>{t}</b><span>{cnt}</span></div>'
            B.append(f'<div class="blk keep">{hd}{tr}</div>'); hd = ''
            for gh, chips in re.findall(r'<div class="lesson-group"><h5>(.*?)</h5><div class="lesson-chips">(.*?)</div></div>', card, re.S):
                B.append(f'<div class="blk lg" style="{st}"><h4>{gh}</h4><div class="chips">'
                         + ''.join(f'<span>{x}</span>' for x in re.findall(r'lesson-chip">(.*?)</span>', chips)) + '</div></div>')
    return {'num': '٠٥', 'title': h1, 'c': '#1A9488', 'cd': '#0F5F57', 'v2': True, 'blocks': B}

CSS += r'''
.atl{background:#fff;border:1px solid var(--line);border-radius:20px;padding:18px 20px}
.atl small{font:700 11.5px 'Saudi';color:var(--c)}.v2p .atl h3{font:700 19px/1.5 'AlAwwal';color:var(--ink);margin:4px 0 6px}.atl p{font-size:13.5px;line-height:1.9;color:var(--ink2)}
.atm{display:grid;grid-template-columns:repeat(3,1fr);margin-top:12px;border-top:1px solid #F0EBE3}.atm div{text-align:center;padding-top:10px}.atm b{display:block;font:700 26px 'AlAwwal';color:var(--cd)}.atm span{font-size:11.5px;color:#8a8379}
.trm{background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px}.trm .tn{font:700 34px/1 'AlAwwal';color:var(--c)}.trm small{display:block;font:700 11.5px 'Saudi';color:#8a8379;margin-top:6px}
.v2p .trm h3{font:700 18px 'AlAwwal';color:var(--cd);margin:2px 0 6px}.trm p{font-size:13px;line-height:1.85;color:var(--ink2)}
.sbh{border-radius:18px}
.trh{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid var(--sb);padding:4px 2px 6px}.trh b{font:700 15px 'AlAwwal';color:var(--sd)}.trh span{font-size:12px;color:#8a8379}
.lg{padding:8px 12px 10px;border-inline-start:3px solid var(--sb);background:#fff;border-radius:4px 12px 12px 4px}
.v2p .lg h4{font:700 14px 'AlAwwal';color:var(--ink);margin:0 0 6px}
.chips{display:flex;flex-wrap:wrap;gap:5px}.chips span{font-size:11.5px;line-height:1.5;padding:3px 9px;border-radius:999px;background:color-mix(in srgb,var(--sb) 14%,#fff);color:var(--ink)}
'''

CSS += '.sbh+.trh{margin-top:14px}'

DFC = {'fixed': '#2AA187', 'learning': '#0F5747', 'corner': '#D69A33', 'care': '#8AA48F',
       'subject': '#0F5747', 'center': '#D69A33'}
TSMAP = {'أذكار + تربية بدنية': 'أذكار وتربية بدنية', 'وجبة 1': 'وجبة أولى', 'وجبة 2': 'وجبة ثانية', 'مركز اللغة/الرياضيات': 'مركز اللغة', 'ركن تطبيقي': 'أركان', 'مادة/ركن مرن': 'اختيارات', 'مادة/مهارة': 'مهاراتي', 'مادة مساندة': 'تكامل'}
def TSI(x):
    n = TSMAP.get(x, x)
    return f'<span class="gi" data-i="{n}" data-size="24"></span>'
def build_dayflow(ROOT):
    g = _sec(ROOT, 'dayflow'); h1, B = _head(g)
    B = [re.sub(r'<b>([0-9:–]+)</b>', r'<b dir="ltr">\1</b>', b) for b in B]
    lb = re.search(r'class="lead-box">(.*?)</div>', g, re.S).group(1).replace('strong>', 'b>')
    B.append(f'<div class="blk note2"><p>{lb}</p></div>')
    SH = re.findall(r'class="gp-sechead"><div class="k">(.*?)</div><h2>(.*?)</h2><p>(.*?)</p>', g)
    B.append(_sh('١', *SH[0]))
    lg = re.findall(r'<span class="lg"><i style="--c:(#\w+)"></i>(.*?)</span>', g)
    B.append('<div class="blk lgd">' + ''.join(f'<span><i style="background:{c}"></i>{t}</span>' for c, t in lg) + '</div>')
    sl = re.findall(r'<div class="time-slot (\w+)"><time>(.*?)</time><div>(.*?)</div></div>', g)
    for k in range(0, len(sl), 5):
        B.append('<div class="blk tline">' + ''.join(f'<div class="ts" style="--k:{DFC[c]}"><time>{t}</time><i></i><b>{x}</b>{TSI(x)}</div>' for c, t, x in sl[k:k+5]) + '</div>')
    B.append(_sh('٢', *SH[1]))
    tb = g[g.find('class="schedule"'):g.find('</table>', g.find('class="schedule"'))]
    th = re.findall(r'<th>(.*?)</th>', tb)
    rows = ''.join('<tr><th>' + r[0] + '</th>' + ''.join(f'<td style="--k:{DFC[c]}">{x}</td>' for c, x in re.findall(r'<td class="(\w+)">(.*?)</td>', r[1])) + '</tr>'
                   for r in re.findall(r'<tr><td>(.*?)</td>(.*?)</tr>', tb))
    B.append('<div class="blk"><div class="wkc"><table class="wk"><thead><tr>' + ''.join(f'<th>{t}</th>' for t in th) + '</tr></thead><tbody>' + rows + '</tbody></table></div></div>')
    AS = _asides(g)
    B.append(_sh('٣', AS[0][0], AS[0][1]))
    B += _tips(g, ['الطابور والانتقال', 'المدة · نصف ساعة', 'اختيارات'])
    return {'num': '٠٦', 'title': h1, 'c': '#C98A23', 'cd': '#7A4E10', 'v2': True, 'blocks': B}

CSS += r'''
.lgd{display:flex;flex-wrap:wrap;gap:14px;font-size:12.5px;color:var(--ink2)}.lgd i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-inline-end:6px;vertical-align:-1px}
.tline{position:relative;padding-inline-start:4px}
.ts{display:grid;grid-template-columns:92px 16px 1fr;align-items:center;gap:8px;padding:7px 0;border-bottom:1px dashed #EAE3D8}
.ts time{font:700 13px 'Saudi';color:#8a8379;direction:ltr;text-align:right}
.ts i{width:12px;height:12px;border-radius:50%;background:var(--k);box-shadow:0 0 0 4px color-mix(in srgb,var(--k) 18%,#fff)}
.ts b{font:700 15px 'AlAwwal';color:var(--ink)}
.wkc{background:#fff;border:1px solid var(--line);border-radius:18px;padding:8px;overflow-x:auto}
.wk{width:100%;border-collapse:separate;border-spacing:3px;font-size:11px;line-height:1.35}
.wk thead th{font:700 11.5px 'AlAwwal';color:var(--cd);padding:4px 2px}
.wk tbody th{font:700 10px 'Saudi';color:#8a8379;white-space:nowrap;direction:ltr;text-align:right;padding-inline-end:4px}
.wk td{text-align:center;padding:5px 3px;border-radius:7px;background:color-mix(in srgb,var(--k) 14%,#fff);color:var(--ink)}
@media(max-width:860px){#mbody .wk{min-width:520px}}
'''

CSS += '.ts{grid-template-columns:92px 16px 1fr 28px}.ts .gi{--gi-ln:var(--k)}'

def build_fitness(ROOT):
    g = _sec(ROOT, 'fitness'); h1, B = _head(g)
    B = [re.sub(r'<b>([0-9:–]+)</b>', r'<b dir="ltr">\1</b>', b) for b in B]
    lb = re.search(r'class="lead-box">(.*?)</div>', g, re.S).group(1).replace('strong>', 'b>')
    B.append(f'<div class="blk note2"><p>{lb}</p></div>')
    hc = re.search(r'fitness-hero-card"><h3>(.*?)</h3><p>(.*?)</p><div class="fitness-badge-row">(.*?)</div>', g, re.S)
    ck = re.search(r'fitness-clock"><strong>(.*?)</strong><span><b>(.*?)</b><br>(.*?)</span>', g, re.S)
    B.append(f'<div class="blk"><article class="v2c fhc"><header><i class="gi" data-i="اللياقة البدنية" data-size="30"></i></header><h3>{hc.group(1)}</h3><p>{hc.group(2)}</p>'
             f'<div class="tags">{hc.group(3)}</div><div class="fck"><b dir="ltr">{ck.group(1)}</b><div><small>{ck.group(2)}</small><p>{ck.group(3)}</p></div></div></article></div>')
    SH = re.findall(r'class="gp-sechead"><div class="k">(.*?)</div><h2>(.*?)</h2>', g)
    B.append(_sh('١', *SH[0]))
    fp = re.findall(r'<div class="fitness-purpose"><b>(.*?)</b><span>(.*?)</span></div>', g)
    B += _cards(fp, ['اللياقة البدنية', 'ميزان', 'رفع اليد', 'قلب'])
    B.append(_sh('٢', *SH[1]))
    rs = re.findall(r'fitness-routine-step"><b>(\d) · (.*?)</b><span>(.*?)</span>', g)
    B.append('<div class="blk rtn">' + ''.join(f'<div><span>{"٠١٢٣٤٥"[int(i)]}</span><b>{t}</b><p>{x}</p></div>' for i, t, x in rs) + '</div>')
    sf = re.findall(r'<div><b>(قبل البدء|أثناء اللعب|بعد النشاط)</b>(.*?)</div>', g)
    B.append('<div class="blk sfl">' + ''.join(f'<div><b>{a}</b><p>{x}</p></div>' for a, x in sf) + '</div>')
    gt = re.search(r'song-section-title"><span>.*?</span>(.*?)</h3>', g, re.S).group(1)
    B.append(_sh('٣', '', gt))
    for img, alt, h, tm, p, lis, tg in re.findall(r'<figure><img loading="lazy" src="(.*?)" alt="(.*?)"></figure><div class="fitness-activity-body"><div class="fitness-activity-head"><h4>(.*?)</h4><span class="fitness-time">(.*?)</span></div><p>(.*?)</p><ul>(.*?)</ul><div class="fitness-tags">(.*?)</div>', g, re.S):
        B.append(f'<div class="blk"><article class="fa"><img src="{img}" alt="{alt}" loading="lazy"><div><header><h3>{h}</h3><span>{tm}</span></header><p>{p}</p><ul>{lis}</ul><div class="tags">{tg}</div></div></article></div>')
    fn = re.search(r'fitness-note"><strong>(.*?)</strong>(.*?)</div>', g, re.S)
    B.append(f'<div class="blk note2"><p><b>{fn.group(1)}</b>{fn.group(2)}</p></div>')
    AS = _asides(g)
    B.append(_sh('٤', AS[0][0], AS[0][1]))
    B += _tips(g, ['رفع اليد', 'اختيارات', 'مؤشر النجاح والتقويم'])
    return {'num': '٠٧', 'title': h1, 'c': '#C98A23', 'cd': '#7A4E10', 'v2': True, 'blocks': B}

CSS += r'''
.fhc .tags span{--sb:var(--c);background:color-mix(in srgb,var(--c) 16%,#fff);color:var(--cd)}
.fck{display:flex;gap:12px;align-items:center;margin-top:12px;padding-top:12px;border-top:1px solid #F0EBE3}
.fck>b{font:700 40px/1 'AlAwwal';color:var(--c)}.fck small{font:700 12px 'Saudi';color:var(--cd)}.fck p{font-size:12.5px;line-height:1.7;color:var(--ink2)}
.rtn{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}
.rtn>div{background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px 14px}
.rtn span{font:700 26px/1 'AlAwwal';color:var(--c);margin-inline-end:6px}.rtn b{font:700 15px 'AlAwwal';color:var(--ink)}.rtn p{font-size:12.5px;line-height:1.75;color:var(--ink2);margin-top:4px}
.sfl{display:grid;gap:0;background:color-mix(in srgb,var(--c) 9%,#fff);border-radius:16px;padding:6px 14px}
.sfl>div{display:grid;grid-template-columns:86px 1fr;gap:10px;padding:8px 0;border-bottom:1px dashed color-mix(in srgb,var(--c) 30%,#fff)}.sfl>div:last-child{border:0}
.sfl b{font:700 13px 'AlAwwal';color:var(--cd)}.sfl p{font-size:12.5px;line-height:1.75;color:var(--ink)}
.fa{display:grid;grid-template-columns:38% 1fr;gap:0;background:#fff;border:1px solid var(--line);border-radius:18px;overflow:hidden}
.fa img{width:100%;height:100%;object-fit:cover;min-height:180px}
.fa>div{padding:12px 14px}.fa header{display:flex;justify-content:space-between;align-items:center;gap:8px}
.v2p .fa h3{font:700 16px 'AlAwwal';color:var(--ink);margin:0}.fa header span{font:700 11px 'Saudi';color:var(--cd);background:color-mix(in srgb,var(--c) 16%,#fff);border-radius:999px;padding:3px 9px;white-space:nowrap}
.fa p{font-size:12.5px;line-height:1.75;color:var(--ink2);margin:6px 0}
.fa ul{margin:0;padding-inline-start:16px;font-size:12px;line-height:1.7;color:var(--ink2)}.fa li::marker{color:var(--c)}
.fa .tags span{background:color-mix(in srgb,var(--c) 14%,#fff);color:var(--cd)}
@media(max-width:860px){#mbody .fa{grid-template-columns:1fr}#mbody .fa img{height:200px}#mbody .rtn{grid-template-columns:1fr}}
'''

STEPI = ['الآداب الصفية والقوانين', 'إشارات اللقاءات', 'استدعاء السابق', 'بناء المعنى', 'النشاط التطبيقي', 'التغذية الراجعة', 'كفارة المجلس']
MOCKI = {'سير اللقاء': 'سير اللقاء', 'النشاط': 'النشاط التطبيقي', 'التغذية الراجعة': 'التغذية الراجعة', 'الربط القيمي': 'القيم الأساسية',
         'الهدف': 'الهدف', 'النص': 'آية', 'الأدوات': 'الوسائل والأدوات', 'المؤشر': 'مؤشر النجاح والتقويم'}
def build_lesson2(ROOT):
    g = _sec(ROOT, 'lesson'); h1, B = _head(g)
    SH = re.findall(r'class="gp-sechead"><div class="k">(.*?)</div><h2>(.*?)</h2>(?:<p>(.*?)</p>)?', g)
    B.append(_sh('١', *SH[0]))
    st = re.findall(r'<div class="lesson-step"><div class="no">(\d)</div><div><b>(.*?)</b><p>(.*?)</p></div></div>', g)
    for k in range(0, len(st), 4):
        B.append('<div class="blk stp">' + ''.join(f'<div><span class="n">{"٠١٢٣٤٥٦٧"[int(i)]}</span><i class="gi" data-i="{STEPI[int(i)-1]}" data-size="28"></i><div><b>{b}</b><p>{p}</p></div></div>' for i, b, p in st[k:k+4]) + '</div>')
    B.append(_sh('٢', *SH[1]))
    mh = re.search(r'mock-head">(.*?)</div>', g).group(1)
    mm = re.findall(r'<div class="mock-block"><b>(.*?)</b><span>(.*?)</span></div>', g[g.find('mock-main'):g.find('mock-aside')])
    ma = re.findall(r'<div class="mock-block"><b>(.*?)</b><span>(.*?)</span></div>', g[g.find('mock-aside'):g.find('</aside>', g.find('mock-aside'))])
    cell = lambda b, x: f'<div><i class="gi" data-i="{MOCKI[b]}" data-size="24"></i><b>{b}</b><span>{x}</span></div>'
    B.append(f'<div class="blk"><div class="mock2"><header>{mh}</header><div class="mb"><div class="mm">' + ''.join(cell(*x) for x in mm) + '</div><div class="ma">' + ''.join(cell(*x) for x in ma) + '</div></div></div></div>')
    # تبويبات صفحة اللقاء كما هي في الوحدات (tools/lesson-v2)
    TB = ['التحضير والخلفية', 'دليل الدرس كامل', 'التكامل اليومي', 'التقويم', 'العلاج والإثراء', 'الآداب الصفية', 'تحضيرات ولي الأمر', 'القيم والمفاهيم والاستراتيجيات', 'الحصيلة اللغوية', 'مراجع المعلمة', 'الأركان التطبيقية']
    B.append('<div class="blk day3"><b>أحد عشر تبويبًا في صفحة كلّ لقاء</b><div>' + ''.join(f'<span>{x}</span>' for x in TB) + '</div></div>')
    r = re.search(r'id="lesson-duration-rule"><strong>(.*?)</strong>(.*?)</div>', g, re.S)
    B.append(f'<div class="blk note2"><p><b>{r.group(1)}</b>{r.group(2)}</p></div>')
    B.append(_sh('٣', *SH[2][:2]))
    cy = re.findall(r'<div class="cycle-card"><b>(.*?)</b><span>(.*?)</span></div>', g)
    B.append('<div class="blk cyc">' + ''.join(f'<div><b>{b}</b><p>{x}</p></div>' for b, x in cy) + '</div>')
    AS = _asides(g)
    B.append(_sh('٤', AS[0][0], AS[0][1]))
    B += _tips(g, ['المدة · نصف ساعة', 'النشاط التطبيقي'])
    cs = re.search(r'closing-statement"[^>]*>(.*?)</div>', g).group(1)
    B.append(f'<div class="blk"><blockquote class="wahy">{cs}<br><cite>رواه أبو داود (٤٨٥٩) والترمذيّ (٣٤٣٣)</cite></blockquote></div>')
    return {'num': '٠٨', 'title': h1, 'c': '#C98A23', 'cd': '#7A4E10', 'v2': True, 'blocks': B}

CSS += r'''
.stp{display:grid;gap:8px}
.stp>div{display:grid;grid-template-columns:34px 32px 1fr;gap:10px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:16px;padding:10px 14px}
.stp .n{font:700 28px/1 'AlAwwal';color:var(--c);text-align:center}.stp .gi{--gi-ln:var(--cd)}
.stp b{font:700 15px 'AlAwwal';color:var(--ink)}.stp p{font-size:12.5px;line-height:1.7;color:var(--ink2)}
.mock2{background:#fff;border:1px solid var(--line);border-radius:18px;overflow:hidden}
.mock2 header{background:var(--cd);color:#FBF6EC;font:700 14px 'AlAwwal';padding:9px 14px}
.mock2 .mb{display:grid;grid-template-columns:1.5fr 1fr;gap:0}
.mock2 .mm,.mock2 .ma{display:grid;gap:0;padding:6px 12px}.mock2 .ma{background:color-mix(in srgb,var(--c) 9%,#fff)}
.mock2 .mb>div>div{display:grid;grid-template-columns:28px 1fr;column-gap:8px;padding:8px 0;border-bottom:1px dashed #EAE3D8}
.mock2 .mb>div>div:last-child{border:0}.mock2 .gi{grid-row:span 2;--gi-ln:var(--cd)}
.mock2 b{font:700 13.5px 'AlAwwal';color:var(--ink)}.mock2 span{font-size:12px;line-height:1.6;color:var(--ink2)}
.cyc{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.cyc>div{background:#fff;border:1px solid var(--line);border-top:4px solid var(--c);border-radius:14px;padding:12px}
.cyc b{font:700 15px 'AlAwwal';color:var(--cd)}.cyc p{font-size:12.5px;line-height:1.7;color:var(--ink2);margin-top:4px}
@media(max-width:860px){#mbody .mock2 .mb,#mbody .cyc{grid-template-columns:1fr}}
'''

def _nl(items):
    return [f'<div class="blk nl"><span>{n}</span><div><b>{b}</b><p>{p}</p></div></div>' for n, b, p in items]
def build_ask(ROOT):
    g = _sec(ROOT, 'ask'); h1, B = _head(g); N = iter('١٢٣٤٥٦٧٨٩')
    main = g[:g.find('<aside class="page-aside">')]; aside = g[g.find('<aside class="page-aside">'):]
    # نقسّم المتن على العناوين بالترتيب
    parts = re.split(r'(<div class="gp-sechead"><div class="k">.*?</div><h2>.*?</h2>(?:<p>.*?</p>)?</div>)', main)
    for k in range(1, len(parts), 2):
        hd = re.search(r'<div class="k">(.*?)</div><h2>(.*?)</h2>(?:<p>(.*?)</p>)?', parts[k]).groups()
        B.append(_sh(next(N), hd[0], hd[1], hd[2] or ''))
        x = parts[k + 1]
        for blk in re.findall(r'<p class="ask-p">.*?</p>|<div class="ask-two">.*?</div>\s*</div>|<div class="ask-chain".*?</div>|<div class="ask-ayah">.*?</div>\s*<p class="ask-src">.*?</p>|<div class="ask-three">.*?(?=\Z)|<div class="lesson-steps">.*?(?=<div class="ask-ages"|\Z)|<div class="ask-ages">.*?</div>\s*</div>|<div class="ask-qa">.*?</div>\s*</div>', x, re.S):
            if blk.startswith('<p class="ask-p">'):
                B.append(f'<div class="blk askp"><p>{re.search(r">(.*?)</p>", blk, re.S).group(1)}</p></div>')
            elif 'ask-two' in blk[:30]:
                bx = re.findall(r'ask-tag">(.*?)</span><b>(.*?)</b><p>(.*?)</p>', blk)
                B.append('<div class="blk cg2">' + ''.join(f'<article class="v2c"><header><i class="gi" data-i="{ic}" data-size="30"></i></header><small class="tg">{t}</small><h3>{b}</h3><p>{p}</p></article>' for (t, b, p), ic in zip(bx, ['كتاب مفتوح', 'بذرة'])) + '</div>')
            elif 'ask-chain' in blk[:30]:
                sp = re.findall(r'<span( class="ask-root")?>(.*?)</span>', blk)
                B.append('<div class="blk chn">' + '<i>←</i>'.join(f'<span class="{"rt" if r else ""}">{t}</span>' for r, t in sp) + '</div>')
            elif 'ask-ayah' in blk[:30]:
                a, src = re.search(r'ask-ayah">(.*?)</div>\s*<p class="ask-src">(.*?)</p>', blk, re.S).groups()
                B.append(f'<div class="blk"><blockquote class="wahy">{a}<br><cite>{src}</cite></blockquote></div>')
            elif 'ask-three' in blk[:30]:
                for n, b, rest in re.findall(r'ask-n">(.*?)</span><b>(.*?)</b>(.*?)</div>\s*(?=<div class="ask-box">|</div>)', blk, re.S):
                    ps = re.findall(r'<p(?: class="(ask-q|ask-src)")?>(.*?)</p>', rest)
                    body = ''.join(f'<p class="{c or "x"}">{t}</p>' for c, t in ps)
                    B.append(f'<div class="blk"><article class="asl"><span class="n">{n}</span><div><h3>{b}</h3>{body}</div></article></div>')
            elif 'lesson-steps' in blk[:30]:
                B += _nl(re.findall(r'<div class="no">(.*?)</div><div><b>(.*?)</b><p>(.*?)</p>', blk))
            elif 'ask-ages' in blk[:30]:
                ag = re.findall(r'<div><span>(.*?)</span><p>(.*?)</p></div>', blk)
                B.append('<div class="blk ages">' + ''.join(f'<div><small>{a}</small><p>{p}</p></div>' for a, p in ag) + '</div>')
            elif 'ask-qa' in blk[:30]:
                for q, a, src in re.findall(r'<div class="ask-qi"><b>(.*?)</b><p>(.*?)</p><span class="ask-src">(.*?)</span></div>', blk):
                    B.append(f'<div class="blk qi"><b>{q}</b><p>{a}</p><small>{src}</small></div>')
    hd = re.findall(r'<div class="k">(.*?)</div><h2>(.*?)</h2>', aside)
    B.append(_sh(next(N), *hd[0]))
    cy = re.findall(r'<div class="cycle-card"><b>(.*?)</b><span>(.*?)</span></div>', aside)
    B.append('<div class="blk cyc">' + ''.join(f'<div><b>{b}</b><p>{x}</p></div>' for b, x in cy) + '</div>')
    B.append(_sh(next(N), *hd[1]))
    B += _tips(aside, ['قلب', 'ضابط عقدي وشرعي', 'ميزان', 'بذرة'])
    return {'num': '٠٩', 'title': h1, 'c': '#C98A23', 'cd': '#7A4E10', 'v2': True, 'blocks': B}

CSS += r'''
.askp p{font-size:14px;line-height:2;color:var(--ink2)}
.v2c .tg{display:inline-block;font:700 11px 'Saudi';color:var(--cd);background:color-mix(in srgb,var(--c) 15%,#fff);border-radius:999px;padding:2px 10px;margin-bottom:6px}
.chn{display:flex;flex-wrap:wrap;align-items:center;gap:6px}.chn span{font:700 13px 'AlAwwal';background:#fff;border:1px solid var(--line);border-radius:999px;padding:6px 12px;color:var(--ink)}
.chn span.rt{background:var(--cd);color:#FBF6EC;border-color:var(--cd)}.chn i{font-style:normal;color:var(--c);font-weight:700}
.asl{display:grid;grid-template-columns:36px 1fr;gap:10px;background:#fff;border:1px solid var(--line);border-radius:18px;padding:14px 16px}
.asl .n{font:700 32px/1 'AlAwwal';color:var(--c)}.v2p .asl h3{font:700 16px 'AlAwwal';color:var(--ink);margin:0 0 4px}
.asl p.x{font-size:13px;line-height:1.85;color:var(--ink2)}.asl p.ask-q{margin-top:8px;font:400 15px/1.9 'Amiri',serif;color:var(--cd);border-inline-start:3px solid var(--c);padding-inline-start:10px}
.asl p.ask-src,.qi small{font:700 11px 'Saudi';color:#9a948b;margin-top:4px}
.nl{display:grid;grid-template-columns:34px 1fr;gap:10px;padding:10px 2px;border-bottom:1px dashed var(--line)}
.nl>span{font:700 28px/1 'AlAwwal';color:var(--c)}.nl b{font:700 15px 'AlAwwal';color:var(--ink)}.nl p{font-size:13px;line-height:1.85;color:var(--ink2);margin-top:2px}
.ages{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.ages>div{background:color-mix(in srgb,var(--c) 10%,#fff);border-radius:14px;padding:10px 12px}
.ages small{font:700 11.5px 'Saudi';color:var(--cd)}.ages p{font:400 14px/1.85 'Amiri',serif;color:var(--ink);margin-top:4px}.ages em{font:700 10.5px 'Saudi';font-style:normal;color:#9a948b}
.qi{background:#fff;border:1px solid var(--line);border-inline-start:4px solid var(--c);border-radius:6px 14px 14px 6px;padding:11px 14px}
.qi>b{font:700 15px 'AlAwwal';color:var(--cd)}.qi p{font-size:13px;line-height:1.85;color:var(--ink);margin:3px 0}
@media(max-width:860px){#mbody .ages{grid-template-columns:1fr}}
'''

def build_signals(ROOT):
    g = _sec(ROOT, 'signals'); h1, B = _head(g); N = iter('١٢٣٤٥٦')
    lb = re.search(r'class="lead-box">(.*?)</div>', g, re.S).group(1).replace('strong>', 'b>')
    B.append(f'<div class="blk note2"><p>{lb}</p></div>')
    bh, bp = re.search(r'belief-cards-head">\s*<div>\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>', g, re.S).groups()
    bg = re.search(r'belief-cards-badge">(.*?)</div>', g).group(1).replace('<br>', ' ')
    B.append(_sh(next(N), bg, bh))
    B.append(f'<div class="blk askp"><p>{bp.replace("strong>", "b>")}</p></div>')
    bs = re.findall(r'belief-step"><b>(\d) · (.*?)</b><span>(.*?)</span>', g)
    B.append('<div class="blk rtn">' + ''.join(f'<div><span>{"٠١٢٣٤٥"[int(i)]}</span><b>{t}</b><p>{x}</p></div>' for i, t, x in bs) + '</div>')
    bc = re.findall(r'<figure><img src="(.*?)" alt="(.*?)"></figure><div><b>(.*?)</b><a href="(.*?)"[^>]*>(.*?)</a>', g)
    B.append('<div class="blk cg2">' + ''.join(f'<figure class="bcard"><img src="{s}" alt="{a}" loading="lazy"><figcaption><b>{b}</b><a href="{h}" target="_blank" rel="noopener">{t}</a></figcaption></figure>' for s, a, b, h, t in bc) + '</div>')
    bn = re.search(r'belief-note"><strong>(.*?)</strong>(.*?)</div>', g, re.S)
    B.append(f'<div class="blk note2"><p><b>{bn.group(1)}</b>{bn.group(2)}</p></div>')
    sh = re.search(r'class="gp-sechead"><div class="k">(لبنات الإشارة)</div><h2>(.*?)</h2>', g).groups()
    B.append(_sh(next(N), *sh))
    fc = re.findall(r'signal-flow-card"><b>(.*?)</b><p>(.*?)</p>', g)
    B += _cards(fc, ['التكامل اليومي', 'إشارات اللقاءات', 'سؤال اليوم', 'الطابور والانتقال'])
    gt = re.search(r'song-section-title"><span>.*?</span>(.*?)</h3>', g, re.S).group(1)
    B.append(_sh(next(N), '', gt))
    for card in re.findall(r'<div class="signal-material-card"[^>]*>(.*?)</div>\s*(?=<div class="signal-material-card"|</div>\s*<div class="transition-system")', g, re.S):
        h = re.search(r'<h4>(.*?)</h4>', card).group(1)
        lab = re.search(r'sig-label">(.*?)</span>', card); vs = re.search(r'sig-verse">(.*?)</div>', card, re.S); src = re.search(r'sig-src">(.*?)</span>\s*$', card.strip(), re.S)
        p = re.search(r'</h4><p>(.*?)</p>', card)
        c = SUBC.get(h, ('#C98A23', '#FFFFFF', '#7A4E10'))
        ic = h if h in SUBC else 'منظومة الوحدة'
        body = (f'<small>{lab.group(1)}</small>' if lab else '') + (f'<div class="vs">{vs.group(1)}</div>' if vs else '') + (f'<cite>{src.group(1)}</cite>' if src else '') + (f'<p>{p.group(1)}</p>' if p else '')
        B.append(f'<div class="blk"><article class="sig" style="--sb:{c[0]};--so:{c[1]};--sd:{c[2]}"><header><span class="ic"><i class="gi" data-i="{ic}" data-size="26"></i></span><h3>{h}</h3></header><div class="sb">{body}</div></article></div>')
    th = re.search(r'transition-system">\s*<h3>(.*?)</h3>', g).group(1)
    B.append(_sh(next(N), '', th))
    B += _nl([(n, b.rstrip(':'), x.strip()) for n, (b, x) in zip('١٢٣٤٥', re.findall(r'<li><strong>(.*?)</strong>(.*?)</li>', g))])
    AS = _asides(g)
    B.append(_sh(next(N), AS[0][0], 'ملاحظة'))   # شيلت ملاحظة «مرجع الفيديو» بطلبها 12-19، فالعنوان صار مفردًا
    B += [t for t in _tips(g, ['المدة · نصف ساعة', 'x']) if 'مرجع الفيديو' not in t]
    return {'num': '١٠', 'title': h1, 'c': '#C98A23', 'cd': '#7A4E10', 'v2': True, 'blocks': B}

CSS += r'''
.bcard{margin:0;background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden}
.bcard img{width:100%;aspect-ratio:4/3;object-fit:contain;background:#F6F1E7;display:block}
.bcard figcaption{padding:8px 12px;display:flex;justify-content:space-between;gap:8px;align-items:center}.bcard b{font:700 12.5px/1.5 'AlAwwal';color:var(--ink)}
.bcard a{font:700 11px 'Saudi';color:var(--cd);white-space:nowrap}
.sig{background:#fff;border:1px solid var(--line);border-radius:18px;overflow:hidden}
.sig header{display:flex;align-items:center;gap:10px;background:var(--sb);padding:9px 14px}.sig .ic{width:36px;height:36px;border-radius:50%;background:#fff;display:grid;place-items:center}.sig .gi{--gi-ln:var(--sd)}
.v2p .sig h3{font:700 16px 'AlAwwal';color:var(--so);margin:0}
.sig .sb{padding:10px 16px 12px}.sig small{font:700 11px 'Saudi';color:var(--sd)}
.sig .vs{font:400 17px/2 'Amiri',serif;color:var(--ink);text-align:center;margin:6px 0}
.sig cite{display:block;text-align:center;font:700 11px 'Saudi';font-style:normal;color:#9a948b}.sig cite a,.sig .vs a{color:var(--sd)}
.sig p{font-size:13px;line-height:1.85;color:var(--ink2)}
'''

# ألوان الأركان المعتمدة v2 (ذاكرة arkan-color-system) + رموزها
ARK = {'أقرأ لأتعلم': ('#5C8A34', 'ركن أقرأ لأتعلم'), 'أكتشف ما حولي': ('#178A78', 'ركن أكتشف ما حولي'), 'المسكن': ('#4A3B34', 'ركن المسكن'),
       'فنوني الجميلة': ('#8A6BA8', 'ركن فنوني الجميلة'), 'أدرك وأستمتع': ('#3D5A96', 'ركن أدرك وأستمتع'), 'الدكان': ('#CE9A3A', 'ركن الدكان'),
       'ساحة البناء': ('#C25A38', 'ساحة البناء'), 'ساحة الرمل': ('#A79B84', 'ساحة الرمل'), 'الساحة الخارجية': ('#C98A23', 'ساحة خارجية')}
def _ark(name):
    for k, v in ARK.items():
        if k in name: return v
    return ('#C98A23', 'أركان')
def build_corners(ROOT):
    g = _sec(ROOT, 'corners'); h1, B = _head(g); N = iter('١٢٣٤٥٦٧')
    lb = re.search(r'class="lead-box">(.*?)</div>', g, re.S).group(1)
    B.append(f'<div class="blk note2"><p>{lb}</p></div>')
    SH = re.findall(r'class="gp-sechead"><div class="k">(.*?)</div><h2>(.*?)</h2>', g)
    B.append(_sh(next(N), *SH[0]))
    B += _cards(re.findall(r'<div class="principle"><b>(.*?)</b><span>(.*?)</span>', g), ['بناء المعنى', 'مصباح', 'الطابور والانتقال', 'مكعّبات لعب'])
    B.append(_sh(next(N), *SH[1]))
    B += _nl([( "٠١٢٣٤٥"[int(i)], t, x) for i, t, x in re.findall(r'corner-op"><b>(\d) · (.*?)</b><span>(.*?)</span>', g)])
    rh, rp = re.search(r'corner-rules-head">\s*<div>\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>', g, re.S).groups()
    rb = re.search(r'corner-rules-badge">(.*?)</div>', g).group(1).replace('<br>', ' ')
    B.append(_sh(next(N), rb, rh)); B.append(f'<div class="blk askp"><p>{rp}</p></div>')
    rs = re.findall(r'corner-rule-step"><b>(\d) · (.*?)</b><span>(.*?)</span>', g)
    B.append('<div class="blk rtn">' + ''.join(f'<div><span>{"٠١٢٣٤٥"[int(i)]}</span><b>{t}</b><p>{x}</p></div>' for i, t, x in rs) + '</div>')
    rc = re.findall(r'corner-rule-card"><figure><img src="(.*?)" alt="(.*?)"></figure><div><b>(.*?)</b><a href="(.*?)"[^>]*>(.*?)</a>', g)
    for k in range(0, len(rc), 4):
        B.append('<div class="blk rcg">' + ''.join(f'<a class="rc" href="{h}" target="_blank" rel="noopener" style="--k:{_ark(b)[0]}"><img src="{s}" alt="{a}" loading="lazy"><b>{b}</b></a>' for s, a, b, h, t in rc[k:k+4]) + '</div>')
    rn = re.search(r'corner-rules-note"><strong>(.*?)</strong>(.*?)</div>', g, re.S)
    B.append(f'<div class="blk note2"><p><b>{rn.group(1)}</b>{rn.group(2)}</p></div>')
    gt = re.search(r'song-section-title"><span>.*?</span>(.*?)</h3>', g, re.S).group(1)
    B.append(_sh(next(N), '', gt))
    for art in re.findall(r'<article class="corner-library-card".*?</article>', g, re.S):
        img, alt = re.search(r'<img src="(.*?)" alt="(.*?)"', art).groups()
        sub = re.search(r'corner-library-body">\s*<span>(.*?)</span>', art).group(1); h = re.search(r'<h4>(.*?)</h4>', art).group(1)
        p = re.search(r'</h4>\s*<p>(.*?)</p>', art, re.S).group(1).strip()
        meta = re.findall(r'<b>(.*?)</b>\s*<em>(.*?)</em>', art); href, at = re.search(r'<a href="(.*?)"[^>]*>(.*?)</a>', art).groups()
        c, ic = _ark(h)
        B.append(f'<div class="blk"><article class="lib" style="--k:{c}"><img src="{img}" alt="{alt}" loading="lazy"><div><header><i class="gi" data-i="{ic}" data-size="26"></i><div><small>{sub}</small><h3>{h}</h3></div></header>'
                 + (f'<p>{p}</p>' if p else '') + ''.join(f'<div class="mt"><b>{a}</b> {b}</div>' for a, b in meta) + f'<a href="{href}" target="_blank" rel="noopener">{at} ←</a></div></article></div>')
    at = g[g.find('class="asset-table"'):]
    ath = re.findall(r'<th>(.*?)</th>', at[:at.find('</thead>')])
    B.append(_sh(next(N), '', ath[0] + ' · ' + ath[2]))
    for tr in re.findall(r'<tr><td>(.*?)</td><td>(.*?)</td><td>(.*?)</td></tr>', at[:at.find('</tbody>')]):
        B.append(f'<div class="blk rr"><b>{tr[0]}</b><div><small>{ath[1]}</small><p>{tr[1]}</p></div><div><small>{ath[2]}</small><p>{tr[2]}</p></div></div>')
    th = re.search(r'transition-system"><h3>(.*?)</h3><ol>(.*?)</ol>', g, re.S)
    B.append(_sh(next(N), '', th.group(1)))
    B += [f'<div class="blk nl"><span>{n}</span><div><p>{x}</p></div></div>' for n, x in zip('١٢٣', re.findall(r'<li>(.*?)</li>', th.group(2)))]
    AS = _asides(g)
    B.append(_sh(next(N), AS[0][0], AS[0][1]))
    B += _tips(g, ['بوصلة', 'المخرج المتوقع', 'درع'])
    return {'num': '١١', 'title': h1, 'c': '#C98A23', 'cd': '#7A4E10', 'v2': True, 'blocks': B}

CSS += r'''
.rcg{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.rc{display:block;background:#fff;border:1px solid var(--line);border-top:4px solid var(--k);border-radius:12px;overflow:hidden;text-decoration:none}
.rc img{width:100%;aspect-ratio:3/4;object-fit:cover;display:block}.rc b{display:block;font:700 11.5px/1.4 'AlAwwal';color:var(--ink);padding:6px 6px 7px;text-align:center}
.lib{display:grid;grid-template-columns:34% 1fr;background:#fff;border:1px solid var(--line);border-top:4px solid var(--k);border-radius:18px;overflow:hidden}
.lib img{width:100%;height:100%;object-fit:cover;min-height:190px}
.lib>div{padding:12px 14px}.lib header{display:flex;gap:10px;align-items:center}.lib .gi{--gi-ln:var(--k)}
.lib small{font:700 11px 'Saudi';color:var(--k)}.v2p .lib h3{font:700 16px 'AlAwwal';color:var(--ink);margin:0}
.lib p{font-size:12.5px;line-height:1.8;color:var(--ink2);margin:6px 0}
.lib .mt{font-size:12px;line-height:1.7;color:var(--ink2)}.lib .mt b{color:var(--ink);font-weight:700}
.lib a{display:inline-block;margin-top:6px;font:700 11.5px 'Saudi';color:var(--k);text-decoration:none}
@media(max-width:860px){#mbody .rcg{grid-template-columns:repeat(2,1fr)}#mbody .lib{grid-template-columns:1fr}#mbody .lib img{height:190px}}
'''

def build_songs(ROOT):
    g = _sec(ROOT, 'songs'); h1, B = _head(g); N = iter('١٢٣٤٥')
    lb = re.search(r'class="lead-box">(.*?)</div>', g, re.S).group(1)
    B.append(f'<div class="blk note2"><p>{lb}</p></div>')
    ua = re.search(r'unit-anthem-card">.*?<b>(.*?)</b><p>(.*?)</p></div><a class="play-btn" href="(.*?)"[^>]*>.*?</svg>(.*?)</a>', g, re.S)
    B.append(f'<div class="blk"><div class="anth"><i class="gi" data-i="منظومة الوحدة" data-size="40"></i><div><b>{ua.group(1)}</b><p>{ua.group(2)}</p></div><a class="pl" href="{ua.group(3)}" target="_blank" rel="noopener">{ua.group(4)}</a></div></div>')
    parts = re.split(r'<h3 class="song-section-title"><span>.*?</span>(.*?)</h3>', g, flags=re.S)
    icons = {0: 'إشارات اللقاءات', 1: 'أناشيد حركية'}
    for k in range(1, len(parts), 2):
        title, body = parts[k], parts[k + 1]
        B.append(_sh(next(N), '', title))
        if 'song-card' in body:
            for b, p, href, qr in re.findall(r'<b>(.*?)</b><p>(.*?)</p><div class="play-actions"><a class="play-btn" href="(.*?)".*?openQr\(\'(.*?)\'', body, re.S):
                B.append(f'<div class="blk"><article class="song"><i class="gi" data-i="{icons[k//2]}" data-size="28"></i><div><h3>{b}</h3><p>{p}</p><a class="pl" href="{href}" target="_blank" rel="noopener">تشغيل</a></div><a class="qr" href="{qr}" target="_blank" rel="noopener"><img src="{qr}" alt="رمز QR · {b}" loading="lazy"></a></article></div>')
        else:
            th = re.findall(r'<th>(.*?)</th>', body)
            rows = re.findall(r'<tr><td>(?:<svg/>)?\s*(.*?)</td><td>(.*?)</td><td class="actions"><a class="play-btn" href="(.*?)".*?openQr\(\'(.*?)\'', body, re.S)
            for r in range(0, len(rows), 3):
                B.append('<div class="blk utab">' + ''.join(f'<div class="ur"><small>{th[0]}</small><b>{u}</b><small>{th[1]}</small><p>{m}</p><div class="ua"><a class="pl" href="{h}" target="_blank" rel="noopener">{th[2]}</a><a class="qr" href="{q}" target="_blank" rel="noopener"><img src="{q}" alt="رمز QR · {m}" loading="lazy"></a></div></div>' for u, m, h, q in rows[r:r+3]) + '</div>')
    AS = _asides(g)
    B.append(_sh(next(N), AS[0][0], AS[0][1]))
    B += _tips(g, ['اختيارات', 'وقت الراحة'])
    return {'num': '١٢', 'title': h1, 'c': '#C98A23', 'cd': '#7A4E10', 'v2': True, 'blocks': B}

CSS += r'''
.anth{display:flex;gap:14px;align-items:center;background:linear-gradient(135deg,var(--cd),var(--c));color:#fff;border-radius:18px;padding:16px 18px}.anth .gi{--gi-ln:#fff;flex:none}
.anth b{font:700 15.5px/1.6 'AlAwwal'}.anth p{font-size:12.5px;line-height:1.8;color:#FFF6E6;margin:2px 0 0}
.anth .pl{background:#fff;color:var(--cd)}
.pl:not(.pg){display:inline-block;font:700 11.5px 'Saudi';background:var(--c);color:#fff;border-radius:99px;padding:5px 14px;text-decoration:none;white-space:nowrap}
.song{display:grid;grid-template-columns:auto 1fr auto;gap:12px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px 14px}.song .gi{--gi-ln:var(--cd)}
.v2p .song h3{font:700 15px 'AlAwwal';color:var(--ink);margin:0}.song p{font-size:12.5px;line-height:1.8;color:var(--ink2);margin:2px 0 6px}
.qr img{width:64px;height:64px;display:block;border:1px solid var(--line);border-radius:8px;background:#fff;padding:3px}
.utab{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.ur{background:#fff;border:1px solid var(--line);border-top:3px solid var(--c);border-radius:14px;padding:10px 12px;display:flex;flex-direction:column}
.ur small{font:700 10.5px 'Saudi';color:#9a948b}.ur b{font:700 13.5px/1.5 'AlAwwal';color:var(--ink);margin-bottom:4px}.ur p{font:400 14px/1.6 'Amiri',serif;color:var(--cd);margin:0 0 8px;flex:1}
.ua{display:flex;justify-content:space-between;align-items:end}.ua .qr img{width:52px;height:52px}
@media(max-width:860px){#mbody .utab{grid-template-columns:1fr 1fr}#mbody .anth{flex-wrap:wrap}}
'''

def build_manners(ROOT):
    g = _sec(ROOT, 'manners'); h1, B = _head(g); N = iter('١٢٣٤٥')
    rt = re.search(r'rules-title">(.*?)</div>', g).group(1)
    B.append(_sh(next(N), '', rt))
    rc = re.findall(r'rule-card">.*?<b>(.*?)</b><span>(.*?)</span>', g, re.S)
    B += _cards(rc, ['نظافة', 'إنصات', 'حفظ اللسان واليد', 'جلوس مؤدَّب', 'رفع اليد'])
    ps = re.findall(r'practice-step"><b>(\d) · (.*?)</b><span>(.*?)</span>', g)
    B.append('<div class="blk rtn">' + ''.join(f'<div><span>{"٠١٢٣٤٥"[int(i)]}</span><b>{t}</b><p>{x}</p></div>' for i, t, x in ps) + '</div>')
    sh = re.search(r'gp-sechead"><div class="k">(سجلّ الآداب)</div><h2>(.*?)</h2>', g).groups()
    B.append(_sh(next(N), *sh))
    for art in re.findall(r'<article class="manner-card".*?</article>', g, re.S):
        no = re.search(r'manner-no">(.*?)</span><b>(.*?)</b>', art)
        tx = re.findall(r'manner-text">(.*?)<cite class="manner-ref">(.*?)</cite>', art, re.S)
        use = re.search(r'manner-use">(.*?)</div>', art, re.S).group(1); cat = re.search(r'manner-cat">(.*?)</span>', art).group(1)
        B.append(f'<div class="blk"><article class="adb"><header><span class="n">{an(no.group(1))}</span><h3>{no.group(2)}</h3><span class="tg">{cat}</span></header>'
                 + ''.join(f'<p class="adx">{t.strip()}<cite>{c}</cite></p>' for t, c in tx) + f'<p class="use">{use}</p></article></div>')
    mh, ms = re.search(r'mawaqif-head"><b>(.*?)</b><span>(.*?)</span>', g).groups()
    mc = re.search(r'mawaqif-count"[^>]*>(.*?)</span>', g).group(1)
    B.append(_sh(next(N), mc, mh)); B.append(f'<div class="blk askp"><p>{ms}</p></div>')
    for art in re.findall(r'<article class="mw-card".*?</article>', g, re.S):
        no, t = re.search(r'mw-no">(.*?)</span>(.*?)</b>', art).groups()
        rows = re.findall(r'<span class="mw-tag ?([\w-]*)">(.*?)</span>(.*?)</div>', art, re.S)
        B.append(f'<div class="blk"><article class="mwq"><header><span class="n">{an(no)}</span><h3>{t}</h3></header>'
                 + ''.join(f'<div class="r {c}"><small>{k}</small>{v.strip()}</div>' for c, k, v in rows) + '</article></div>')
    AS = _asides(g)
    B.append(_sh(next(N), AS[0][0], AS[0][1]))
    B += _tips(g, ['بذرة', 'حفظ اللسان واليد', 'سُلّم'])
    return {'num': '١٣', 'title': h1, 'c': '#C98A23', 'cd': '#7A4E10', 'v2': True, 'blocks': B}

def an(x): return ''.join('٠١٢٣٤٥٦٧٨٩'[int(c)] if c.isdigit() else c for c in x)

CSS += r'''
.adb,.mwq{background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px 16px}
.adb header,.mwq header{display:flex;align-items:center;gap:10px;margin-bottom:4px}
.adb .n,.mwq .n{font:700 13px 'Saudi';color:#fff;background:var(--c);border-radius:8px;min-width:30px;height:26px;display:grid;place-items:center}
.v2p .adb h3,.v2p .mwq h3{font:700 15px 'AlAwwal';color:var(--ink);margin:0;flex:1}
.adb .tg{font:700 10.5px 'Saudi';color:var(--cd);background:#FBF1DE;border-radius:99px;padding:2px 10px}
.adb .adx{font:400 16.5px/1.95 'Amiri',serif;color:var(--ink);margin:4px 0;padding-inline-start:10px;border-inline-start:3px solid #EBD3A6}
.adb .adx cite{display:block;font:700 10.5px 'Saudi';font-style:normal;color:#9a948b}
.adb .use{font-size:12.5px;line-height:1.8;color:var(--ink2);margin:6px 0 0;background:#FAF6EE;border-radius:10px;padding:6px 10px}
.mwq .r{font-size:12px;line-height:1.7;color:var(--ink2);padding:3px 0;border-top:1px dashed #EEE6D8}
.mwq .r small{display:block;font:700 10.5px 'Saudi';color:#9a948b}.mwq .r.mw-v small{color:#1A7A52}.mwq .r.mw-g small{color:var(--cd)}
.mwq .r p{margin:0}.mwq .r ul{margin:0;padding-inline-start:18px}
'''

def _tbl_rows(tbl):
    th = re.findall(r'<th>(.*?)</th>', tbl[:tbl.find('</thead>')])
    rows = re.findall(r'<tr>((?:<td>.*?</td>)+)</tr>', tbl[tbl.find('<tbody>'):], re.S)
    return th, [re.findall(r'<td>(.*?)</td>', r, re.S) for r in rows]
def build_assessment(ROOT):
    g = _sec(ROOT, 'assessment'); h1, B = _head(g); N = iter('١٢٣٤٥٦٧٨٩')
    lb = re.search(r'class="lead-box">(.*?)</div>', g, re.S).group(1).replace('strong>', 'b>')
    B.append(f'<div class="blk note2"><p>{lb}</p></div>')
    SH = re.findall(r'class="gp-sechead"[^>]*><div class="k">(.*?)</div><h2>(.*?)</h2>(?:<p>(.*?)</p>)?', g)
    B.append(_sh(next(N), SH[0][0], SH[0][1]))
    dm = re.findall(r'assessment-domain">.*?</div><b>(.*?)</b><span>(.*?)</span>', g, re.S)
    B.append('<div class="blk dom5">' + ''.join(f'<div><i class="gi" data-i="{ic}" data-size="30"></i><b>{b}</b><p>{x}</p></div>' for (b, x), ic in zip(dm, ['ضابط عقدي وشرعي', 'هدف معرفي', 'الحصيلة اللغوية', 'مهاراتي', 'هدف سلوكي'])) + '</div>')
    # أنواع التقويم الأربعة كما هي في تبويب «التقويم» داخل اللقاءات
    EV = [('قبلي', 'أوّل الدرس'), ('بنائي', 'أثناء الدرس'), ('نهائي', 'آخر الدرس'), ('تتبّعي', 'بعد الدرس بمدّة')]
    B.append(_sh(next(N), 'داخل كلّ لقاء', 'أربعة أنواع للتقويم'))
    B.append('<div class="blk rtn">' + ''.join(f'<div><span>{"١٢٣٤"[i]}</span><b>{t}</b><p>{x}</p></div>' for i, (t, x) in enumerate(EV)) + '</div>')
    B.append(_note('وفي سجلّ ملاحظة الوحدة أربعة مؤشّرات لكلّ لقاء: المعرفيّ، والمهاريّ، والوجدانيّ، والتطبيقيّ، بمستويات: مبتدئ · نامٍ · متمكّن.'))
    lp = re.findall(r'loop-card"><b>(.*?)</b><p>(.*?)</p>', g)
    B.append('<div class="blk rtn">' + ''.join(f'<div><span>{"١٢٣٤"[i]}</span><b>{t}</b><p>{x}</p></div>' for i, (t, x) in enumerate(lp)) + '</div>')
    for pan in re.findall(r'<section class="parent-assessment-panel".*?</section>', g, re.S):
        k, h, p = re.search(r'parent-assessment-head"><div><span>(.*?)</span><h3>(.*?)</h3><p>(.*?)</p>', pan, re.S).groups()
        bd = re.search(r'parent-assessment-badge">(.*?)</div>', pan).group(1).replace('<br>', ' ')
        B.append(_sh(next(N), k + ' · ' + bd, h)); B.append(f'<div class="blk askp"><p>{p}</p></div>')
        fl = re.findall(r'parent-flow-step"><b>(.*?)</b><span>(.*?)</span>', pan)
        if fl: B.append('<div class="blk rtn">' + ''.join(f'<div><span>{"١٢٣٤"[i]}</span><b>{t}</b><p>{x}</p></div>' for i, (t, x) in enumerate(fl)) + '</div>')
        for b, x, href, at in re.findall(r'parent-assessment-card"><b>(.*?)</b><p>(.*?)</p><a href="(.*?)"[^>]*>(.*?)</a>', pan, re.S):
            B.append(f'<div class="blk"><article class="doc"><i class="gi" data-i="{"استمارات التقييم والأسرة" if "استمارة" in b else "بطاقات ونماذج مصوّرة"}" data-size="30"></i><div><h3>{b}</h3><p>{x}</p><a class="pl" href="{href}" target="_blank" rel="noopener">{at} ←</a></div></article></div>')
        nt = re.search(r'parent-assessment-note">(.*?)</div>', pan, re.S).group(1)
        B.append(f'<div class="blk note2"><p>{nt}</p></div>')
    B.append(_sh(next(N), SH[1][0], SH[1][1]))
    th, rows = _tbl_rows(re.search(r'<table class="indicator-table">.*?</table>', g, re.S).group(0))
    B += [f'<div class="blk rr"><b>{r[0]}</b><div><small>{th[1]}</small><p>{r[1]}</p></div><div><small>{th[2]}</small><p>{r[2]}</p></div></div>' for r in rows]
    B.append(_sh(next(N), SH[2][0], SH[2][1]))
    B += _cards(re.findall(r'family-card"><b>(.*?)</b><p>(.*?)</p>', g), ['أسئلة للطفل في البيت', 'النشاط التطبيقي', 'رسالة لولي الأمر'])
    th, rows = _tbl_rows(re.search(r'<table class="asset-table">.*?</table>', g, re.S).group(0))
    B.append(_sh(next(N), '', th[0]))
    B += [f'<div class="blk rr r4"><b>{r[0]}</b>' + ''.join(f'<div><small>{th[i]}</small><p>{r[i]}</p></div>' for i in (1, 2, 3)) + '</div>' for r in rows]
    B.append(_sh(next(N), SH[3][0], SH[3][1])); B.append(f'<div class="blk askp"><p>{SH[3][2]}</p></div>')
    hw = re.findall(r'<span>(.*?)</span>', re.search(r'fm-how">(.*?)</div>', g).group(1))
    B.append('<div class="blk fhw">' + ''.join(f'<span>{x}</span>' for x in hw) + '</div>')
    for card in re.findall(r'<div class="fm-card">(.*?)</div>(?=<div class="fm-card">|</div>\s*</div><aside)', g, re.S):
        n, b = re.search(r'fm-n">(.*?)</span><b>(.*?)</b>', card).groups(); msg = re.search(r'fm-msg">(.*?)</p>', card, re.S).group(1)
        src = re.search(r'fm-src">(.*?)</p>', card, re.S)
        B.append(f'<div class="blk"><article class="fmc"><header><span class="n">{n}</span><h3>{b}</h3><button type="button" onclick="navigator.clipboard.writeText(this.closest(\'.fmc\').querySelector(\'.msg\').innerText);this.textContent=\'نُسخت\'">نسخ</button></header><p class="msg">{msg}</p>'
                 + (f'<p class="src">{src.group(1)}</p>' if src else '') + '</article></div>')
    AS = _asides(g)
    B.append(_sh(next(N), AS[0][0], AS[0][1]))
    B += _tips(g, ['ميزان', 'تحضيرات ولي الأمر'])
    return {'num': '١٤', 'title': h1, 'c': '#C98A23', 'cd': '#7A4E10', 'v2': True, 'blocks': B}

CSS += r'''
.dom5{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}
.dom5>div{background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px;text-align:center}.dom5 .gi{--gi-ln:var(--cd)}
.dom5 b{display:block;font:700 14px 'AlAwwal';color:var(--ink);margin-top:4px}.dom5 p{font-size:11.5px;line-height:1.7;color:var(--ink2);margin:2px 0 0}
.doc{display:flex;gap:12px;background:#fff;border:1px solid var(--line);border-inline-start:4px solid var(--c);border-radius:16px;padding:12px 14px}.doc .gi{--gi-ln:var(--cd);flex:none}
.v2p .doc h3{font:700 14.5px 'AlAwwal';color:var(--ink);margin:0}.doc p{font-size:12.5px;line-height:1.8;color:var(--ink2);margin:3px 0 8px}
.rr.r4{grid-template-columns:90px 1fr 1fr 1fr}
.fhw{display:flex;flex-wrap:wrap;gap:6px}.fhw span{font:700 11.5px 'Saudi';color:var(--cd);background:#FBF1DE;border-radius:99px;padding:5px 12px}
.fmc{background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px 16px}
.fmc header{display:flex;align-items:center;gap:10px}.fmc .n{font:700 13px 'Saudi';color:#fff;background:var(--c);border-radius:8px;min-width:30px;height:26px;display:grid;place-items:center}
.v2p .fmc h3{font:700 15px 'AlAwwal';color:var(--ink);margin:0;flex:1}
.fmc button{font:700 11px 'Saudi';color:var(--cd);background:#fff;border:1px solid #EBD3A6;border-radius:99px;padding:3px 12px;cursor:pointer}
.fmc .msg{font-size:13px;line-height:1.9;color:var(--ink);margin:6px 0}
.fmc .src{font:400 15px/1.9 'Amiri',serif;color:var(--cd);margin:0;padding-inline-start:10px;border-inline-start:3px solid #EBD3A6}.fmc .src cite{font:700 10.5px 'Saudi';font-style:normal;color:#9a948b}
@media(max-width:860px){#mbody .dom5{grid-template-columns:1fr 1fr}#mbody .rr.r4{grid-template-columns:1fr}}
'''

def build_scope(ROOT):
    g = _sec(ROOT, 'scope'); h1, B = _head(g); N = iter('١٢٣٤٥')
    lb = re.search(r'class="lead-box">(.*?)</div>', g, re.S).group(1)
    B.append(f'<div class="blk note2"><p>{lb}</p></div>')
    SH = re.findall(r'class="gp-sechead"[^>]*><div class="k">(.*?)</div><h2>(.*?)</h2>(?:<p>(.*?)</p>)?', g)
    B.append(_sh(next(N), SH[0][0], SH[0][1])); B.append(f'<div class="blk askp"><p>{SH[0][2]}</p></div>')
    th, rows = _tbl_rows(re.search(r'<table class="scope-table">.*?</table>', g, re.S).group(0))
    for r in rows:
        name = re.sub(r'<svg.*?</svg>|<span[^>]*>ض</span>', '', r[0], flags=re.S).strip()
        c = SUBC.get(name, ('#C98A23', '#FFFFFF', '#7A4E10'))
        cols = ''.join(f'<div><small>{th[i]}</small><div class="chips">' + ''.join(f'<span>{x.strip().rstrip(".")}</span>' for x in r[i].split('؛') if x.strip()) + '</div></div>' for i in (1, 2))
        B.append(f'<div class="blk"><article class="scp" style="--sb:{c[0]};--so:{c[1]};--sd:{c[2]}"><header><span class="ic"><i class="gi" data-i="{name}" data-size="24"></i></span><h3>{name}</h3></header><div class="tt">{cols}</div></article></div>')
    B.append(_sh(next(N), SH[1][0], SH[1][1])); B.append(f'<div class="blk askp"><p>{SH[1][2]}</p></div>')
    mw = re.findall(r'mir-way[^"]*"><span class="mir-tag">(.*?)</span><h3>(.*?)</h3><p>(.*?)</p>', g)
    B.append('<div class="blk cg2">' + ''.join(f'<article class="v2c"><header><i class="gi" data-i="{ic}" data-size="30"></i></header><span class="tg">{t}</span><h3>{h}</h3><p>{p}</p></article>' for (t, h, p), ic in zip(mw, ['كتاب مفتوح', 'الإنسان'])) + '</div>')
    B += _cards(re.findall(r'mir-c"><b>(.*?)</b><p>(.*?)</p>', g), ['النشاط التطبيقي', 'قلب', 'إنصات'])
    mn = re.search(r'mir-note"><b>(.*?)</b>(.*?)(«.*?»)\s*<cite>(.*?)</cite>', g, re.S)
    B.append(f'<div class="blk note2"><p><b>{mn.group(1)}</b> {mn.group(2).strip()}</p><p class="hd">{mn.group(3)}<cite>{mn.group(4)}</cite></p></div>')
    AS = _asides(g)
    B.append(_sh(next(N), AS[0][0], AS[0][1]))
    B += _tips(g, ['خريطة الأسبوع', 'استدعاء السابق'])
    B.append(_sh(next(N), AS[1][0], AS[1][1]))
    tc = re.findall(r'term-card"><b>(.*?) · (.*?)</b><p>(.*?)</p>', g)
    B.append('<div class="blk cg2">' + ''.join(f'<article class="v2c"><header><i class="gi" data-i="{ic}" data-size="30"></i></header><span class="tg">{a}</span><h3>{b}</h3><p>{p}</p></article>' for (a, b, p), ic in zip(tc, ['بذرة', 'غصن'])) + '</div>')
    return {'num': '١٥', 'title': h1, 'c': '#C98A23', 'cd': '#7A4E10', 'v2': True, 'blocks': B}

CSS += r'''
.scp{background:#fff;border:1px solid var(--line);border-radius:18px;overflow:hidden}
.scp header{display:flex;align-items:center;gap:10px;background:var(--sb);padding:8px 14px}.scp .ic{width:32px;height:32px;border-radius:50%;background:#fff;display:grid;place-items:center}.scp .gi{--gi-ln:var(--sd)}
.v2p .scp h3{font:700 15px 'AlAwwal';color:var(--so);margin:0}
.scp .tt{display:grid;grid-template-columns:1fr 1fr;gap:0}.scp .tt>div{padding:8px 12px 10px}.scp .tt>div+div{border-inline-start:1px dashed #E6DFD3}
.scp small{display:block;font:700 10.5px 'Saudi';color:#9a948b;margin-bottom:4px}
.scp .chips{display:flex;flex-wrap:wrap;gap:4px}.scp .chips span{font:600 11.5px/1.5 'AlAwwal';color:var(--ink);background:#F7F3EA;border-radius:8px;padding:2px 8px}
.note2 .hd{font:400 16px/1.9 'Amiri',serif;color:var(--cd);margin:6px 0 0}.note2 .hd cite{font:700 10.5px 'Saudi';font-style:normal;color:#9a948b;margin-inline-start:6px}
@media(max-width:860px){#mbody .scp .tt{grid-template-columns:1fr}#mbody .scp .tt>div+div{border-inline-start:0;border-top:1px dashed #E6DFD3}}
'''

def build_unit(ROOT):
    g = _sec(ROOT, 'unit'); h1, B = _head(g); N = iter('١٢٣٤٥٦٧')
    up = re.search(r'unit-preview-main"><span[^>]*>(.*?)</span><h3>(.*?)</h3><p>(.*?)</p><div class="unit-question">(.*?)</div>', g, re.S)
    B.append(f'<div class="blk"><div class="uhero"><span class="k">{up.group(1)}</span><h3>{up.group(2)}</h3><p>{up.group(3)}</p><div class="q">{up.group(4)}</div></div></div>')
    cells = re.findall(r'<td>(.*?)</td>', re.search(r'unit-facts">(.*?)</table>', g, re.S).group(1), re.S)
    pairs = [(cells[i].strip(), cells[i + 1].strip()) for i in range(0, len(cells) - 1, 2)]
    B.append('<div class="blk fct">' + ''.join(f'<div><small>{a}</small><b>{b}</b></div>' for a, b in pairs) + '</div>')
    SH = re.findall(r'class="gp-sechead"[^>]*><div class="k">(.*?)</div><h2>(.*?)</h2>', g)
    B.append(_sh(next(N), *SH[0]))
    B += _nl([(an(n), b, p) for n, b, p in re.findall(r'unit-day"><span>(.*?)</span><b>(.*?)</b><p>(.*?)</p>', g)])
    B.append(_sh(next(N), *SH[1]))
    ig = []
    for b, p in re.findall(r'unit-int-card"><b>(.*?)</b><p>(.*?)</p>', g, re.S):
        nm = re.sub(r'<svg.*?</svg>|<svg/>|<span[^>]*>ض</span>', '', b, flags=re.S).strip(); c = SUBC.get(nm, ('#C98A23', '#FFFFFF', '#7A4E10'))
        ig.append(f'<article class="igc" style="--sb:{c[0]};--sd:{c[2]}"><header><i class="gi" data-i="{nm}" data-size="24"></i><h3>{nm}</h3></header><p>{p}</p></article>')
    B += ['<div class="blk cg2">' + ''.join(ig[k:k+2]) + '</div>' for k in range(0, len(ig), 2)]
    B.append(_sh(next(N), *SH[2]))
    th, rows = _tbl_rows(re.search(r'<table class="unit-week-table">.*?</table>', g, re.S).group(0))
    head = '<tr>' + ''.join(f'<th>{x}</th>' for x in th) + '</tr>'
    body = ''.join('<tr>' + f'<td style="--sb:{SUBC.get(r[0], ("#C98A23",))[0]}">{r[0]}</td>' + ''.join(f'<td>{x}</td>' if x != '—' else '<td class="e">—</td>' for x in r[1:len(th)]) + '</tr>' for r in rows)
    B.append(f'<div class="blk"><table class="uwk"><thead>{head}</thead><tbody>{body}</tbody></table></div>')
    at = re.search(r'song-section-title"><span>.*?</span>(.*?)</h3>', g, re.S).group(1)
    B.append(_sh(next(N), '', at))
    B += _cards(re.findall(r'asset-card"><h4>(.*?)</h4><p>(.*?)</p>', g), ['بطاقة', 'شمس', 'هلال أوّل', 'بطاقات ونماذج مصوّرة', 'أحبك ربي', 'لساني عربي'])
    pb, pp = re.search(r'unit-program"><b>(.*?)</b><p>(.*?)</p>', g, re.S).groups()
    B.append(f'<div class="blk"><div class="anth"><i class="gi" data-i="أركان" data-size="40"></i><div><b>{pb}</b><p>{pp}</p></div></div></div>')
    B += _cards(re.findall(r'support-card"><b>(.*?)</b><p>(.*?)</p>', g), ['ضابط عقدي وشرعي', 'هدف وجداني', 'هدف سلوكي'])
    cs = re.search(r'closing-statement">(.*?)</div>', g).group(1)
    B.append(f'<div class="blk"><p class="clos">{cs}</p></div>')
    AS = _asides(g)
    B.append(_sh(next(N), AS[0][0], AS[0][1]))
    B += _tips(g, ['الوحدة', 'تكامل'])
    return {'num': '١٦', 'title': h1, 'c': '#C98A23', 'cd': '#7A4E10', 'v2': True, 'blocks': B}

CSS += r'''
.uhero{background:linear-gradient(135deg,#1F2A44,#2E4A6B);color:#fff;border-radius:20px;padding:18px 20px}
.uhero .k{font:700 11px 'Saudi';color:#F3C969}.v2p .uhero h3{font:700 26px 'AlAwwal';color:#fff;margin:2px 0 4px}
.uhero p{font-size:13px;line-height:1.9;color:#E4E9F2;margin:0 0 10px}.uhero .q{font:700 13px/1.8 'AlAwwal';background:rgba(255,255,255,.1);border-radius:12px;padding:8px 12px;color:#FFF3D6}
.fct{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.fct>div{background:#fff;border:1px solid var(--line);border-radius:12px;padding:7px 12px}.fct small{display:block;font:700 10.5px 'Saudi';color:#9a948b}.fct b{font:700 13.5px/1.6 'AlAwwal';color:var(--ink)}
.igc{background:#fff;border:1px solid var(--line);border-top:4px solid var(--sb);border-radius:16px;padding:10px 14px}
.igc header{display:flex;align-items:center;gap:8px}.igc .gi{--gi-ln:var(--sd)}.v2p .igc h3{font:700 14.5px 'AlAwwal';color:var(--sd);margin:0}
.igc p{font-size:12.5px;line-height:1.8;color:var(--ink2);margin:4px 0 0}
.uwk{width:100%;border-collapse:separate;border-spacing:0;background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden;font-size:11px;line-height:1.55}
.uwk th{font:700 11px 'Saudi';background:#FBF1DE;color:var(--cd);padding:7px 4px}
.uwk td{padding:6px 5px;border-top:1px solid #F0EADF;color:var(--ink2);text-align:center;vertical-align:middle}
.uwk td:first-child{font:700 11.5px 'AlAwwal';color:var(--ink);text-align:start;border-inline-start:4px solid var(--sb);white-space:nowrap}.uwk td.e{color:#D4CCBE}
.clos{font:700 19px/1.9 'AlAwwal';color:var(--cd);text-align:center;margin:6px 0;padding:14px 10px;border-top:1px solid #EBD3A6;border-bottom:1px solid #EBD3A6}
@media(max-width:860px){#mbody .uwk{font-size:10px}#mbody .uwk td:first-child{white-space:normal}}
'''

# تصحيحات شرعيّة في التبويب ١٧ (أقواس الآيات + تخريج الأحاديث) — موثّقة بالدرر 12-19
NUT_FIX = [
    ('«فيهِ شِفاءٌ لِلنّاس» (النحل: ٦٩)', '﴿فِيهِ شِفَاءٌ لِّلنَّاسِ﴾ [النحل: ٦٩]'),
    ('«في الحبّة السوداء شفاءٌ من كلّ داءٍ إلا السّام».', '«في الحبّة السوداء شفاءٌ من كلّ داءٍ إلا السّام» [البخاري ٥٦٨٨، ومسلم ٢٢١٥].'),
    ('«من تصبّح بسبع تمراتٍ عجوة...»، و«بيتٌ لا تمر فيه جِياعٌ أهله».', '«من تصبّح بسبع تمراتٍ عجوة...» [البخاري ٥٤٤٥، ومسلم ٢٠٤٧]، و«بيتٌ لا تمر فيه جِياعٌ أهله» [مسلم ٢٠٤٦].'),
    ('من «شجرةٍ مباركةٍ زَيتونة» (النور: ٣٥)، وأقسم الله بها في «والتّينِ والزّيتون».', 'من ﴿شَجَرَةٍ مُّبَارَكَةٍ زَيْتُونَةٍ﴾ [النور: ٣٥]، وأقسم الله بها في ﴿وَالتِّينِ وَالزَّيْتُونِ﴾ [التين: ١].'),
    ('«التّلبينةُ مُجِمّةٌ لفؤاد المريض...».', '«التّلبينةُ مُجِمّةٌ لفؤاد المريض...» [البخاري ٥٤١٧، ومسلم ٢٢١٦].'),
    ('«اللهمّ بارك لنا فيه وزِدْنا منه».', '«اللهمّ بارك لنا فيه وزِدْنا منه» [أبو داود ٣٧٣٠، والترمذي ٣٤٥٥].'),
    ('«وَالتِّينِ وَالزَّيْتُونِ» (التين: ١)', '﴿وَالتِّينِ وَالزَّيْتُونِ﴾ [التين: ١]'),
    ('«ماءُ زمزمَ لِما شُرِبَ له» (رواه ابن ماجه (٣٠٦٢))', '«ماءُ زمزمَ لِما شُرِبَ له» [ابن ماجه ٣٠٦٢]'),
]
def build_nutrition(ROOT):
    g = _sec(ROOT, 'nutrition'); h1, B = _head(g); N = iter('١٢٣٤٥٦٧٨')
    nh, np_ = re.search(r'nh-txt"><h3>(.*?)</h3><p>(.*?)</p>', g, re.S).groups()
    B.append(f'<div class="blk note2"><p><b>{nh}</b> — {np_.replace("strong>", "b>")}</p></div>')
    T = re.findall(r'dl-group-title-x[^"]*">(.*?)</div>', g)
    B.append(_sh(next(N), '', T[0]))
    rows = re.findall(r'hpl-row"><span class="d" style="(.*?)"></span><div class="t">(.*?)</div>', g)
    B.append('<div class="blk plt"><div class="pv"><div class="pl8"><span>طبقُ<br>الطفل</span></div></div><div>' + ''.join(f'<p><i style="{st}"></i>{t}</p>' for st, t in rows) + '</div></div>')
    ref = re.search(r'hpl-ref">(.*?)</p>', g, re.S).group(1)
    B.append(f'<div class="blk askp"><p>{ref}</p></div>')
    al = re.search(r'hpl-alert"><span class="ax">!</span><div>(.*?)</div></div>', g, re.S).group(1)
    B.append(f'<div class="blk"><div class="alrt"><i class="gi" data-i="تنبيه للمعلمة" data-size="30"></i><p>{al}</p></div></div>')
    B.append(_sh(next(N), '', T[1]))
    nw = re.search(r'nutri-warn">.*?</div>\s*<div>(.*?)</div>', g, re.S).group(1)
    B.append(f'<div class="blk"><div class="alrt"><i class="gi" data-i="تنبيه للمعلمة" data-size="30"></i><p>{nw}</p></div></div>')
    fig = re.search(r'<figure class="moh-figure moh-illus">\s*(<svg.*?</svg>)\s*<div class="moh-illus-cap">(.*?)</div>\s*<figcaption>(.*?)</figcaption>', g, re.S)
    B.append(f'<div class="blk"><figure class="ill">{fig.group(1)}<div class="cap">{fig.group(2)}</div><figcaption>{fig.group(3)}</figcaption></figure></div>')
    subs = re.findall(r'nutri-sub">(.*?)</h4>', g)
    B.append(f'<div class="blk keep"><h4 class="sub4">{subs[0]}</h4></div>')
    hc = re.findall(r'harm-card"><div class="h-ic">(<svg.*?</svg>)</div><span>(.*?)</span>', g, re.S)
    B.append('<div class="blk hrm">' + ''.join(f'<div>{sv}<b>{t}</b></div>' for sv, t in hc) + '</div>')
    B.append(f'<div class="blk keep"><h4 class="sub4">{subs[1]}</h4></div>')
    B.append('<div class="blk tipl">' + ''.join(f'<p><i class="gi" data-i="مؤشر النجاح والتقويم" data-size="18"></i>{t}</p>' for t in re.findall(r'tip-check">.*?</span><p>(.*?)</p>', g)) + '</div>')
    B.append(f'<div class="blk keep"><h4 class="sub4">{subs[2]}</h4></div>')
    for src, alt, cap in re.findall(r'<figure class="moh-figure"><img src="(.*?)" alt="(.*?)"[^>]*><figcaption>(.*?)</figcaption>', g):
        B.append(f'<div class="blk"><figure class="mohf"><a href="{src}" target="_blank" rel="noopener"><img src="{src}" alt="{alt}"></a><figcaption>{cap}</figcaption></figure></div>')
    lg, lc = re.search(r'moh-official"><img src="(.*?)"[^>]*><span class="moh-cap">(.*?)</span>', g, re.S).groups()
    B.append(f'<div class="blk"><div class="moho"><img src="{lg}" alt="شعار وزارة الصحة — المملكة العربية السعودية"><p>{lc.replace("strong>", "b>")}</p></div></div>')
    grids = re.findall(r'<div class="dl-grid">(.*?)</div>\s*</div>\s*(?=<div class="dl-group-title-x|</div>\s*<aside)', g, re.S)
    def dls(gr, ic):
        return [f'<div class="blk"><article class="doc"><i class="gi" data-i="{ic}" data-size="30"></i><div><h3>{h}</h3><p>{p}</p><a class="pl" href="{href}" target="_blank" rel="noopener">فتح الملف (PDF) ←</a></div></article></div>'
                for h, p, href in re.findall(r'<h4>(.*?)</h4><p>(.*?)</p><a class="dl-open" href="(.*?)"', gr, re.S)]
    B.append(_sh(next(N), '', T[2])); B += dls(grids[0], 'مراجع إثرائية للمعلمة')
    B.append(_sh(next(N), '', T[3]))
    pl = re.search(r'pn-lead">(.*?)</p>', g, re.S).group(1)
    B.append(f'<div class="blk askp"><p>{pl.replace("strong>", "b>")}</p></div>')
    for sv, h, src, p in re.findall(r'pn-card"><div class="pn-ic">(<svg.*?</svg>)</div><div><h4>(.*?)</h4><span class="pn-src">(.*?)</span><p>(.*?)</p>', g, re.S):
        for a, b in NUT_FIX: p = p.replace(a, b)
        B.append(f'<div class="blk"><article class="pnc">{sv}<div><header><h3>{h}</h3><span class="tg">{src}</span></header><p>{p}</p></div></article></div>')
    B.append(_sh(next(N), '', T[4])); B += dls(grids[1], 'كتب')
    AS = _asides(g)
    B.append(_sh(next(N), AS[0][0], AS[0][1]))
    B += _tips(g, ['كتاب مفتوح', 'رسالة لولي الأمر', 'درع'])
    return {'num': '١٧', 'title': h1, 'c': '#C98A23', 'cd': '#7A4E10', 'v2': True, 'blocks': B}

CSS += r'''
.plt{display:grid;grid-template-columns:150px 1fr;gap:14px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:18px;padding:14px}
.plt .pl8{width:140px;height:140px;border-radius:50%;background:conic-gradient(#4C9A3F 0 50%,#D6A63C 50% 75%,#B5603A 75% 100%);display:grid;place-items:center;box-shadow:0 0 0 8px #F6F1E7}
.plt .pl8 span{width:64px;height:64px;border-radius:50%;background:#fff;display:grid;place-items:center;text-align:center;font:700 12px/1.4 'AlAwwal';color:var(--ink)}
.plt p{font-size:12.5px;line-height:1.7;color:var(--ink2);margin:3px 0;display:flex;gap:8px;align-items:center}.plt p i{width:12px;height:12px;border-radius:50%;flex:none}
.alrt{display:flex;gap:10px;align-items:flex-start;background:#FDF3E3;border:1px solid #EBD3A6;border-radius:14px;padding:10px 14px}.alrt .gi{--gi-ln:#B4551F;flex:none}
.alrt p{font-size:12.8px;line-height:1.85;color:var(--ink);margin:0}
.ill{margin:0;background:#fff;border:1px solid var(--line);border-radius:16px;padding:10px}.ill svg{width:100%;height:auto;display:block}
.ill .cap{text-align:center;font:700 14px 'AlAwwal';color:var(--ink)}.ill .cap .eqx{margin:0 8px;color:#B4551F}.ill .cap .warn-t{color:#B4551F}
.ill figcaption,.mohf figcaption{font-size:11.5px;line-height:1.7;color:#8a847a;text-align:center;margin-top:4px}
.sub4{font:700 14.5px 'AlAwwal';color:var(--cd);margin:4px 0 0}
.hrm{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.hrm>div{background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px;text-align:center}
.hrm svg{width:38px;height:38px}.hrm b{display:block;font:700 12px/1.5 'AlAwwal';color:var(--ink);margin-top:4px}
.tipl p{display:flex;gap:8px;align-items:center;font-size:13px;line-height:1.8;color:var(--ink);background:#fff;border:1px solid var(--line);border-radius:12px;padding:6px 12px;margin:0 0 6px}.tipl .gi{--gi-ln:#1A7A52}
.mohf{margin:0;background:#fff;border:1px solid var(--line);border-radius:16px;padding:10px}.mohf img{width:100%;height:300px;object-fit:contain;display:block}
.moho{display:flex;gap:12px;align-items:center;background:#F6F1E7;border-radius:14px;padding:10px 14px}.moho img{height:44px;width:auto}.moho p{font-size:12.5px;line-height:1.8;margin:0;color:var(--ink2)}
.pnc{display:flex;gap:12px;background:#fff;border:1px solid var(--line);border-radius:16px;padding:12px 14px}.pnc>svg{width:40px;height:40px;flex:none}
.pnc header{display:flex;gap:8px;align-items:center}.v2p .pnc h3{font:700 15px 'AlAwwal';color:var(--ink);margin:0}
.pnc p{font-size:12.8px;line-height:1.95;color:var(--ink2);margin:4px 0 0}
@media(max-width:860px){#mbody .plt{grid-template-columns:1fr;justify-items:center}#mbody .hrm{grid-template-columns:1fr 1fr}}
'''

def build_rules(ROOT):
    g = _sec(ROOT, 'rules'); h1, B = _head(g)
    vid = re.search(r'<video class="grow-vid".*?</video>', g, re.S).group(0).replace('class="grow-vid"', 'class="gvid"')
    conds = re.findall(r'g-cond (c-\w+)"><b>(<svg.*?</svg>)</b>(.*?)</span>', g, re.S)
    intro = re.search(r'grow-intro">(.*?)</p>', g, re.S).group(1).replace('class="g-seed"', 'class="rsd"')
    B.append(f'<div class="blk rlh"><div class="art">{vid}</div><div class="rcs">' + ''.join(f'<span class="{c}">{sv}{t}</span>' for c, sv, t in conds) + '</div></div>')
    B.append(f'<div class="blk askp rli"><p>{intro}</p></div>')
    B.append(_sh('', '', re.search(r'grow-sub">(.*?)</div>', g).group(1)))
    body = g[g.find('class="grow-grid"'):g.find('class="ghars-testament"')]
    for n, h, inner in re.findall(r'grow-leafn">(.*?)</span><h3>(.*?)</h3></div>(.*?)</div>\s*(?=<div class="grow-card"|</div>\s*<style)', body, re.S):
        inner = re.sub(r'<div class="rule-callout"><span class="rc-ic">؟</span><p>(.*?)</p></div>', r'<div class="rcl"><i class="gi" data-i="سؤال اليوم" data-size="26"></i><p>\1</p></div>', inner)
        inner = inner.replace('class="grow-ayah">﴿يَا أَيُّهَا الَّذِينَ آمَنُوا لَا تُقَدِّمُوا بَيْنَ يَدَيِ اللَّهِ وَرَسُولِهِ﴾', 'class="ray">﴿يَا أَيُّهَا الَّذِينَ آمَنُوا لَا تُقَدِّمُوا بَيْنَ يَدَيِ اللَّهِ وَرَسُولِهِ﴾ <small>[الحجرات: ١]</small>')
        inner = inner.replace('class="rule-tip"', 'class="rtp"').replace('class="rule-chips"', 'class="chips"').replace('class="rule-list"', 'class="rls"').replace('class="rule-lead"', 'class="rld"').replace('class="rule-intro"', 'class="rit"')
        B.append(f'<div class="blk"><article class="rlc"><header><span class="rn">{n}</span><h3>{h}</h3></header>{inner}</article></div>')
    t = g[g.find('class="ghars-testament"'):]
    img = re.search(r'gt-scene"[^>]*><img src="(.*?)"', t).group(1)
    lead = re.search(r'gt-lead">(.*?)</p>', t).group(1)
    tb = re.search(r'gt-body">(.*?)</div>', t, re.S).group(1).replace('class="gt-hl"', 'class="rhl"').replace('<span class="gt-qm">«</span>', '«').replace('<span class="gt-qm">»</span>', '»')
    nm = _T(re.search(r'gt-name">(.*?)</span>', t).group(1)); rh = _T(re.search(r'gt-rah">(.*?)</span>', t).group(1))
    B.append(f'<div class="blk"><figure class="tst"><img src="{img}" alt=""><p class="rld">{lead}</p><div class="rbd">{tb}</div><figcaption><b>{nm}</b> <span>{rh}</span></figcaption></figure></div>')
    return {'num': '١٨', 'title': h1, 'c': '#C98A23', 'cd': '#7A4E10', 'v2': True, 'blocks': B}

CSS += r'''
.rlh{display:grid;grid-template-columns:1fr auto;gap:14px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:20px;padding:12px 16px}
.rlh .gvid{width:100%;max-height:190px;object-fit:contain;display:block}
.rlh .rcs{display:flex;flex-direction:column;gap:8px}.rlh .rcs span{display:flex;align-items:center;gap:8px;font:700 13px 'AlAwwal';color:var(--ink);background:#F6F1E7;border-radius:999px;padding:5px 14px 5px 10px}
.rlh .rcs svg{width:22px;height:22px}
.rli .rsd{font-weight:700;color:var(--cd)}
.rlc{background:#fff;border:1px solid var(--line);border-radius:18px;padding:12px 16px}
.rlc header{display:flex;align-items:center;gap:10px;margin-bottom:4px}.rlc .rn{width:30px;height:30px;border-radius:50% 50% 50% 8px;background:#5C8A34;color:#fff;display:grid;place-items:center;font:700 14px 'AlAwwal';flex:none}
.v2p .rlc h3{font:700 16px 'AlAwwal';color:var(--ink);margin:0}
.rlc p{font-size:12.8px;line-height:1.95;color:var(--ink2);margin:4px 0}.rlc .rld{font-weight:700;color:var(--ink)}.rlc .rit{color:var(--cd);font-weight:700}
.rlc .rcl{display:flex;gap:8px;align-items:center;background:#FBF1DE;border-radius:12px;padding:6px 12px;margin-top:6px}.rlc .rcl p{margin:0;color:var(--ink)}
.rlc .rls{margin:2px 0;padding-inline-start:20px;font-size:12.8px;line-height:1.8;color:var(--ink2)}
.rlc .chips{display:flex;flex-wrap:wrap;gap:6px;margin:4px 0}.rlc .chips span{font:700 11.5px 'Saudi';background:#EEF3E6;color:#3F6322;border-radius:999px;padding:3px 12px}
.rlc .ray{font:700 18px/2 'Amiri','AlAwwal';color:#1F4E3D;text-align:center;background:#F3F7EF;border-radius:12px;padding:6px 10px;margin:6px 0}.rlc .ray small{font:600 11px 'Saudi';color:#7a8a72}
.rlc .rtp{background:#F6F1E7;border-inline-start:4px solid var(--c);border-radius:10px;padding:4px 12px;margin-top:6px}
.tst{margin:0;background:linear-gradient(180deg,#FFFDF8,#F7EFE0);border:1px solid #EBD3A6;border-radius:20px;padding:14px 18px;text-align:center}
.tst img{height:90px;width:auto;display:block;margin:0 auto 4px}.tst .rld{font:700 19px 'AlAwwal';color:var(--cd);margin:0 0 6px}
.tst .rbd p{font-size:13px;line-height:2;color:var(--ink);margin:0 0 6px;text-align:justify}.tst .rhl{font-weight:700;color:var(--cd)}
.tst figcaption b{font:700 14px 'AlAwwal';color:var(--ink)}.tst figcaption span{font-size:12px;color:#8a847a}
@media(max-width:860px){#mbody .rlh{grid-template-columns:1fr}#mbody .rlh .rcs{flex-direction:row;flex-wrap:wrap;justify-content:center}}
'''
