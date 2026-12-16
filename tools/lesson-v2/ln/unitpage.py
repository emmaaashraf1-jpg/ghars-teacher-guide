"""ما تختلف به صفحتا وحدة الليل والنهار ونعمة العائلة عن «أنا مؤمن»؛ يُنفَّذ داخل unit.py: python -X utf8 tools/lesson-v2/unit.py ln|fam"""
def part(c):
    """مقطع من بطاقة نشاط الركن؛ ما لا يُعرف يوقف البناء"""
    k = cls(c); ch = q1(c, 'chip'); t = f'<h4>{txt(ch)}</h4>' if ch is not None else ''
    if 'gmanz' in k: return f'<p class="mzn">{inner(q1(c, "mn").getnext())}</p>'
    if 'rtop' in k: return f'<a class="go" href="{q1(c, "rules-th").get("href")}" target="_blank" rel="noopener">{txt(q1(c, "rlabel"))}{ARR}</a>'
    if 'idea' in k: return f'<p class="ld">{inner(c)}</p>'
    if 'ayah' in k: return f'<div class="ay"><small>{txt(q1(c, "lbl"))}</small><p>{txt(q1(c, "txt"))}</p></div>'
    if 'sort' in k: return '<div class="us two srt">' + ''.join(f'<div class="u"><h4>{txt(x[0])}</h4><p>{txt(x[1])}</p></div>' for x in c) + '</div>'
    if 'gact-foot' in k: return ''.join(f'<a class="btn" href="{a.get("href")}" target="_blank" rel="noopener">{txt(a)}</a>' for a in c.xpath('.//a'))
    fl, nt, sf = q1(c, 'flow'), q1(c, 'tools-note'), q1(c, 'soft')
    if fl is not None: return t + '<ol class="fl">' + ''.join(f'<li>{inner(x).replace("<span class=" + chr(34) + "ph" + chr(34) + ">", "<b>").replace("</span>", "</b>")}</li>' for x in fl) + '</ol>'
    if sf is not None: return t + '<div class="its">' + ''.join(f'<div class="it">{inner(x)}</div>' for x in sf) + '</div>'
    if nt is not None:
        P = [(i, txt(i.getnext()) if i.getnext() is not None and i.getnext().tag == 'span' else '') for i in c.xpath('.//img')]
        return t + f'<div class="tls n{len(P)}">' + ''.join(f'<figure><img src="{i.get("src")}" alt="{i.get("alt") or n}" loading="lazy">{f"<figcaption>{n}</figcaption>" if n else ""}</figure>' for i, n in P) + f'</div><p class="tn">{inner(nt)}</p>'
    raise SystemExit(f'مقطع ركن غير معروف: {k} {txt(c)[:60]}')
corner0 = corner
def review(c):
    """بطاقة ركن المراجعة (اليوم الخامس من العائلة): أركان بلا آية ولا خطوات"""
    im, r, pr = q1(c, 'hero'), q1(c, 'rules'), q1(c, 'print'); rl = re.sub(r'^\W+', '', txt(q1(c, 'rlabel')))
    return f'''<article class="cor"><img src="{im.get('src')}" alt="{im.get('alt')}" loading="lazy"><small>{txt(q1(c, 'corner'))}</small><h3>{txt(q1(c, 'ttl'))}</h3><p class="ld">{inner(clean(q1(c, 'desc')))}</p>
<a class="go" href="{r.get('href')}" target="_blank" rel="noopener">{rl}{ARR}</a><div class="its">{''.join(f'<div class="it">{inner(clean(x))}</div>' for x in q1(c, 'meta'))}</div><a class="btn" href="{pr.get('href')}" target="_blank" rel="noopener">{txt(pr)}</a></article>'''
def corner(c):
    if 'amc2' in cls(c): return review(c)
    clean(c); h = q1(c, 'gact-title')
    return f'<article class="cor"><small>{txt(q1(c, "gact-eye"))}</small><h3>{txt(h)}</h3><p class="sb">{txt(q1(c, "gact-sub"))} · {txt(q1(c, "gact-time"))}</p>' + ''.join(part(x) for x in q1(c, 'gact-body')) + ''.join(part(x) for x in q(c, 'gact-foot') if x.getparent() is c) + '</article>'
def dialog(name, time, o):
    i = len(sheets); sheets.append(f'<dialog class="sheet" id="s{i}" aria-label="{name}"><div class="sh-top"><div><h2>{name}</h2><small>{time}</small></div><button type="button" class="x" aria-label="إغلاق"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg></button></div><div class="sh-b">{o}</div></dialog>'); return i
sheet0 = sheet
def sheet(p):
    b = P.xpath(f'.//button[@data-s="{p.get("data-s")}"]')[0]
    if q(p, 'gact'):
        G = q(p, 'gact'); pics = [(x.xpath('.//img[contains(@src,"assets/cards/")]')[0].get('src'), re.sub(r' · .*', '', txt(q1(x, 'gact-eye'))), txt(q1(x, 'gact-title'))) for x in G]
        i = dialog(txt(b), f'{nm} · {t}', f'<div class="cors">{"".join(corner(x) for x in G)}</div>'); return i, txt(b), '', pics, ''
    if q(p, 'day-head'):  # منظومة الوحدة: صفحتها المستقلّة
        key = 'mnz'
        if key not in seen:
            h = q1(p, 'day-head'); n, s, a = txt(q1(h, 'subj')), txt(h.xpath('.//h2')[0]), q1(h, 'open').get('href')
            seen[key] = (dialog(n, s, f'<p class="ld">{s}</p><a class="go" href="{a}" target="_blank" rel="noopener">{n}{ARR}</a>'), n, s, [], '')
        return seen[key]
    return sheet0(p)
def is_lesson(p): return bool(q(p, 'subj')) and 'manzuma' not in q1(p, 'open').get('href')
def pic_of(k): return f'assets/lesson-v2/act/{k}.webp' if os.path.exists(f'assets/lesson-v2/act/{k}.webp') else f'assets/unit-photo/{CF["photo"]}.webp'

def l_usage():
    p = panel('usage'); o = head(p) + note(q1(p, 'u-note')) + h3(txt(p.xpath('.//h3')[0])) + '<ol class="steps">'
    for x in q(p, 'u-card', 'div'):
        n, t = txt(x[0]).split(' ', 1); o += f'<li><i>{ar("①②③④".index(n) + 1)}</i><div><h4>{t}</h4><p>{inner(x[1])}</p></div></li>'
    o += '</ol>' + ''.join(note(x) for x in q(p, 'u-note')[1:]); G = q(p, 'u-card', 'a')
    if G:  # أدلّة لوحات الجوخ
        h = p.xpath('./h3')[1]; o += h3(txt(h)) + f'<p class="ld">{inner(h.getnext())}</p><div class="lks">' + ''.join(f'<a href="{a.get("href")}" target="_blank" rel="noopener"><span><b>{re.sub("↗", "", txt(a[0])).strip()}</b><small>{txt(a[1])}</small></span>{ARR}</a>' for a in G) + '</div>'
    return o
def l_manzooma():
    p = panel('manzooma'); a = q1(p, 'mpv-btn'); v = p.xpath('.//video')[0]
    o = head(p) + f'<div class="hymn">{L.tostring(v, encoding="unicode", with_tail=False)}<a class="btn" href="{a.get("href")}" target="_blank" rel="noopener">{txt(a).replace("↗", "").strip()}</a></div>' + note(q1(p, 'mpv-call').xpath('./div')[0])
    o += h3(txt(q1(p, 'mpv-leslbl'))) + '<div class="us two">' + ''.join(f'<div class="u"><h4>{txt(q1(x,"mpv-gh"))}</h4><p>{inner(x.xpath(".//p")[0])}</p></div>' for x in q(p, 'mpv-gcard'))
    return o + f'</div><blockquote class="big">{inner(q1(p,"mpv-foot").xpath("./div")[0])}</blockquote>'
def l_week():
    p = panel('week'); o = head(p) + '<div class="wk wk2" role="list">'
    for d, a in enumerate(q(p, 'mpv-day'), 1):
        it = ''
        for x in q(a, 'mpv-tag'):
            s = txt(x[-1]) if len(x) and x[-1].tag == 'small' else ''; n = txt(x)[:len(txt(x)) - len(s)].strip(); it += f'<li style="{col(by_name(n) or "maharati")}">{n}{f"<small>{s}</small>" if s else ""}</li>'
        o += f'<button type="button" role="listitem" data-d="{d}"><i>{ar(d)}</i><span class="wt2"><small>{txt(q1(a,"mpv-medday"))}</small><b>{txt(q1(a,"mpv-theme"))}</b><em>{txt(q1(a,"mpv-aim"))}</em></span><ul>{it}</ul>{ARR}</button>'
    return o + '</div>' + note(q1(p, 'mpv-foot').xpath('./div')[0])
def l_corners():
    p = panel('corners'); o = head(p); L2 = [txt(x) for x in q(p, 'mpv-leslbl')]; a = q1(p, 'mpv-btn')
    o += ''.join(note(x.xpath('./div')[0]) for x in q(p, 'mpv-call')) + ''.join(f'<a class="go" href="{a.get("href")}" target="_blank" rel="noopener">{txt(a)}{ARR}</a>' for a in q(p, 'mpv-btn')) + h3(L2[0])
    W = q(p, 'ark-day')
    if W:  # المسكن: توزيع الأركان على الأيّام، وبعده أنواع الأركان
        o += '<div class="wk wk2" role="list">' + ''.join(f'<button type="button" role="listitem" data-d="{d}"><i>{ar(d)}</i><span class="wt2"><small>{txt(q1(a, "ark-dn"))}</small><b>{txt(q1(a, "ark-dt"))}</b><em>{txt(q1(a, "ark-act"))}</em></span><ul>' + ''.join(f'<li>{txt(x)}</li>' for x in q(a, 'ark-chip')) + f'</ul>{ARR}</button>' for d, a in enumerate(W, 1)) + '</div>' + h3(L2[1])
    o += '<div class="crn">'
    for x in q(p, 'mpv-gcard'): Q = x.xpath('.//p'); o += f'<div><h4>{txt(q1(x,"mpv-gh"))}</h4><p>{inner(Q[0])}</p><p class="tch">{inner(Q[1])}</p></div>'
    o += '</div>' + h3(L2[-1]) + '<ol class="steps">'
    for r in q(p, 'mpv-tbl')[0].xpath('.//tr')[1:]: n, t = txt(r[0]).split('·', 1); o += f'<li><i>{n.strip()}</i><div><h4>{t.strip()}</h4><p>{inner(r[1])}</p></div></li>'
    return o + '</ol>'
def l_fitness():
    p = panel('fitness'); o = head(p)
    for e in list(p)[1:]:
        if 'u-grid' in cls(e): o += '<div class="us two">' + ''.join(f'<div class="u"><h4>{txt(x[0]).rstrip(":")}</h4><p>{(x[0].tail or "").strip()}</p></div>' for x in e) + '</div>'
        elif 'fitness-grid' in cls(e):
            o += '<div class="fit">'
            for x in e:
                im = q1(x, 'fitness-image'); b = q1(x, 'fitness-body')
                o += f'<article><img src="{im.get("src")}" alt="{im.get("alt") or ""}" loading="lazy"><div><h4>{txt(b.xpath(".//h3")[0])}</h4><small>{txt(q1(b,"fitness-duration"))}</small><p>{inner(b.xpath("./p")[0])}</p><ol>' + ''.join(f'<li>{inner(y)}</li>' for y in q1(b, 'fitness-steps')) + '</ol></div></article>'
            o += '</div>'
        else: o += flow([e])
    return o
PANX = {'usage': l_usage, 'manzooma': l_manzooma, 'week': l_week, 'corners': l_corners, 'fitness': l_fitness}
if PX == 'mk': PANX.pop('fitness')  # بطاقات التمارين بصيغة «أنا مؤمن»
if PX == 'am':  # صياغتها كـ«أنا مؤمن» إلّا خريطة الأسبوع؛ وصور اللقاءات في assets/lesson-v2/unit/am
    PANX = {'week': l_week}; corner = corner0
    def sheet(p): return sheet0(p)
    def pic_of(k):
        k = k[3:]; D = 'assets/lesson-v2/unit/am/'; s = re.sub(r'-lesson\w+$', '', k)
        return next(D + n + '.webp' + '?v=2' * (n == 'adab-lesson3') for n in (k, s, 'unit') if os.path.exists(D + n + '.webp'))
