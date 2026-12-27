"""لقاءات «المركزين» الأربعة: صفحة واحدة بلا تبويبات، بقالب «القارب» نفسه (الغلاف ومسار اليوم والغصن والخطوات).
النصّ كلّه من tools/lesson-v2/src/amn-markaz-*.html حرفيًّا؛ يُستدعى من آخر build.py."""
import re, os, runpy, sys, tempfile, shutil, html as H
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
rd=lambda p:open(p,encoding='utf-8').read()
NS=lambda t:f'<i class="ns">{t}</i>'
AR='٠١٢٣٤٥٦٧٨٩'; an=lambda n:''.join(AR[int(c)] for c in str(n)); num=lambda s:int(''.join(str(AR.index(c)) for c in s))
X6=[(1250-i*210.4)/14.48 for i in range(6)]
PAGES=[
 dict(f='amn-markaz-lugha-lesson1',s='markaz-lugha',n='1',day=5,alt='صينيّة عليها الحروف الستّة مرتّبة من اليمين، وتحتها بعض صور الكلمات تنتظر الفرز',
  at=[(x,30.6,NS(t),5.4) for x,t in zip(X6,('نَ','رَ','فَ','صَ','حَ','ذَ'))]),
 dict(f='amn-markaz-math-lesson1',s='markaz-math',n='1',day=6,alt='بطاقات الأعداد من ٥ إلى ١٠ مرتّبة من اليمين، وتحت كلّ عدد خرزات بعدده',
  at=[(x,30.6,t,5) for x,t in zip(X6,('٥','٦','٧','٨','٩','١٠'))]),
 dict(f='amn-markaz-lugha-lesson2',s='markaz-lugha',n='2',day=7),
 dict(f='amn-markaz-math-lesson2',s='markaz-math',n='2',day=8,alt='المجسّمات الأربعة من اليمين: مكعّب وهرم ومخروط وكرة، وتحت كلٍّ بطاقة اسمه',
  at=[(50+v/4.15*50,82.6,t,2.9) for v,t in zip((2.95,.98,-.98,-2.95),('مكعّب','هرم','مخروط','كرة'))]),
]
def say(h): # كلام المعلمة بين «» في سطرٍ واحد مميّز، خارج الوسوم
    return re.sub(r'«([^«»<>]{6,})»',lambda m:m[0] if 'بمساعدة' in m[1] else f'<q class="say">{m[0]}</q>',h)
def lis(h): return re.findall(r'(?s)<li>(.*?)</li>',h)
def head(t,icon,first=''): return f'<div class="sec-head{first}"><div class="num"><i class="gi" data-i="{icon}" data-size="22"></i></div><h2>{t}</h2><div class="rule"></div></div>'

def train(tools):
    """قطار المواضع من كلمات اللقاء نفسها: لكلّ حرف ثلاث كلمات، موضعه فيها أوّل ثمّ وسط ثمّ آخر"""
    li=next(x for x in tools if 'مشكولة' in x); names=re.search(r'مكتوبٌ عليها \(([^)]+)\)',tools[0])[1].split(' · '); cars=[[],[],[]]
    for trio,c in re.findall(r'(\S+ · \S+ · \S+) \((.)\)',li):
        for k,w in enumerate(trio.split(' · ')):
            base=[m.start() for m in re.finditer(r'[ء-ي]',w)]; i=base[k]; assert w[i]==c and len(base)==3,(w,c)
            j=i+1
            while j<len(w) and 'ً'<=w[j]<='ْ': j+=1
            cars[k].append(w[:i]+'<b>'+w[i:j]+'</b>'+w[j:])
    assert [len(x) for x in cars]==[6,6,6]
    return '<div class="mk-train" role="img" aria-label="قطار المواضع: '+' ثمّ '.join(names)+'"><svg class="eng" viewBox="0 0 150 190" aria-hidden="true"><path d="M12 150V44a10 10 0 0 1 10-10h44a10 10 0 0 1 10 10v36h44a18 18 0 0 1 18 18v52Z"/><rect class="w" x="26" y="50" width="36" height="32" rx="6"/><path d="M104 80V52h18v28Z"/><circle class="r" cx="42" cy="160" r="22"/><circle class="r" cx="108" cy="160" r="22"/><circle class="h" cx="42" cy="160" r="7"/><circle class="h" cx="108" cy="160" r="7"/></svg>'+''.join(f'<div class="car"><div class="box"><small>{n}</small>'+''.join(f'<span class="ns">{w}</span>' for w in c)+'</div></div>' for n,c in zip(names,cars))+'</div>'

FILES={}; OLD=False; PIC=lambda n:f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{n}</svg>'
PRINT=PIC('<path d="M7 9V4h10v5"/><rect x="3.5" y="9" width="17" height="8" rx="2"/><path d="M7 14h10v6H7z"/><path d="M16.5 11.8h.01"/>'); EXT=PIC('<path d="M14 5h5v5M19 5l-8.5 8.5M18 13.5v4A1.5 1.5 0 0 1 16.5 19h-10A1.5 1.5 0 0 1 5 17.5v-10A1.5 1.5 0 0 1 6.5 6h4"/>')
BLANK=' target="_blank" rel="noopener"'
def extras(o):
    """ما يزيد في مراكز الوحدات الأقدم: خيارا الأركان، ومعاينة ورقة العمل، والملفّات"""
    GI=r'<i class="gi[^>]*></i>\s*'; b=re.sub(GI,'',o[o.index('<section class="mc-grid">'):])
    op=re.findall(r'<div[^>]*>(خيار[^<]*)<br/>([^<]*)</div>\s*<a href="([^"]+)"[^>]*>([^<]*)</a>',b); assert len(op)==2,op
    oh=re.search(r'(?:<span[^>]*></span>|<div[^>]*>)\s*([^<]*خياران[^<]*)</div>',b)[1].strip(); fl=re.search(r'<a href="((?:family|mk)-arkan[^"]+)"[^>]*>([^<]*)</a>',b).groups()
    opts=head(oh,'أركان')+f'<div class="opts2"><div class="optg">'+''.join(f'<div class="opt"><div class="oth"><span class="on">{an(i)}</span></div><b>{t.strip()}</b><small>{n.strip()}</small><a class="btn-print sm" href="{h}"{BLANK}>{PRINT} {x.strip()}</a></div>' for i,(n,t,h,x) in enumerate(op,1))+f'</div><a class="fulllink" href="{fl[0]}"{BLANK}>{fl[1].replace("↗","").strip()} {EXT}</a></div>'
    w,f=re.findall(r'(?s)<section class="mc-block">(.*?)</section>',b); T=lambda q:re.search(r'<h2>(.*?)</h2>',q)[1]
    bar,href,open_=re.search(r'<span>([^<]*)</span><a href="([^"]+)"[^>]*>([^<]*)</a>',w).groups(); wp=re.search(r'(?s)<p[^>]*>(.*?)</p>',w)[1]
    ws=head(T(w),'طباعة / PDF')+f'<div class="mk-ws"><div class="mk-wsb"><span>{bar}</span><a class="btn-print sm" href="{href}"{BLANK}>{PRINT} {open_.replace("↗","").strip()}</a></div><iframe src="{href}" title="{T(w)}" loading="lazy"></iframe></div><p class="mk-hint">{wp}</p>'
    ln=re.findall(r'<a href="([^"]+)"[^>]*>([^<]*)</a>',f); assert 'child-portfolio' in ln[-1][0] and len(ln)==len(re.findall('<a ',f))
    fp=re.search(r'(?s)<p[^>]*>(.*?)</p>',f)[1]
    fl=lambda q:'<ul class="mk-files">'+''.join(f'<li><a href="{h}"{BLANK}>{PRINT}<span>{t.replace("↗","").strip()}</span></a></li>' for h,t in q)+'</ul>'
    xt=re.search(r'(?s)<summary[^>]*>([^<]*)</summary>(.*?)</details>',f); more=re.findall(r'<a href="([^"]+)"[^>]*>([^<]*)</a>',xt[2]) if xt else []
    fs=head(T(f),'الوسائل والأدوات')+fl([q for q in ln if q not in more])+f'<p class="mk-hint">{fp}</p>'+(f'<h3 class="mk-more">{xt[1]}</h3>'+fl(more) if more else '')
    at=re.search(r'(?s)<h3>(أوراق العمل المرفقة[^<]*)</h3>(<ul>.*?</ul>)<p[^>]*>(.*?)</p>',b)   # ما في الورقة من أنشطة
    if at: ws+=f'<h3 class="mk-more">{at[1]}</h3><div class="mk-ind at">{at[2]}</div><p class="mk-hint">{at[3]}</p>'
    return opts,ws,fs
def prints(f):   # روابط بطاقات المركز وورقته إن وُجدت
    if not all(os.path.exists(f'{f}-{k}.html') for k in ('cards','print')): return ''   # مراكز العائلة روابطها في «ملفات مساعدة»
    sys.path.insert(0,HERE+'/am'); import cards_links; return cards_links.links(f)[0]
def body(o,L,V):
    sec=lambda a,z:o[o.index(a):o.index(z,o.index(a))]
    chips=dict((k,v.strip()) for k,v in re.findall(r'(?s)<div class="mc-chip"><strong>([^<]+)</strong>(.*?)</div>',o)); assert len(chips)==4
    cards={k:v for k,v in re.findall(r'(?s)<h3>([^<]+)</h3>(.*?)(?=<div class="mc-card|</section>)',o)}
    # ١) إشارة بدء اللقاء: الآية لوحة كاملة لا تُطوى
    sig=sec('<section class="mc-sig">','</section>'); g=lambda p:re.search(p,sig,re.S)[1].strip()
    ps=re.findall(r'(?s)<p>(.*?)</p>',sig); assert len(ps)==2
    ay,ref=re.search(r'(?s)class="mc-ayah">(.*?)\s*<span class="ref">([^<]+)',sig).groups()
    vid=g(r'(<video.*?</video>)').replace('preload="none"','preload="metadata"')
    sigcard=f'''<div class="opening"><div class="flow-card sig"><h3>{re.sub(r"<i.*?</i>","",g(r'mc-sig-head">(.*?)</div>')).strip()}</h3>
<div class="greet">{g(r'mc-sig-greet">(.*?)</div>')}</div><p>{ps[0]}</p><div class="sig-video">{vid}<div class="cap">{g(r'class="cap">(.*?)</div>')}</div></div>
<div class="ayah">{ay}<span class="cref">{ref}</span></div>
<p>{ps[1]}</p><div class="greet">{g(r'mc-sig-ans">(.*?)</div>')}</div></div></div>'''
    # ٢) المراحل الستّ وزمنها
    sk=next(k for k in cards if k.startswith('خطوات النشاط')); st=[re.fullmatch(r'(?s)(?:<b>)?(.+?) \(([٠-٩]+(?=د)|دقيقتان)د?\):(?:</b>)?\s*(.*)',x).groups() for x in lis(cards[sk])]
    st=[(t,m.replace('دقيقتان','٢'),x) for t,m,x in st]; assert len(st)==6; mins=sum(num(m) for _,m,_ in st)
    if mins!=30: print('!! مجموع الدقائق',L['f'],mins)
    old=OLD; sy=(lambda x:x) if old else say
    mx=max(num(m) for _,m,_ in st); strip=f'<ol class="mk-time"'+(f' style="--mx:{mx}"' if mx>9 else '')+'>'+''.join(f'<li style="--m:{num(m)}"><b>{t}</b><span><i>{m}</i> {"دقائق" if 3<=num(m)<=10 else "دقيقة"}</span></li>' for t,m,_ in st)+'</ol>'
    flow='<div class="flow">'+''.join(f'<div class="step"><b class="k">{t} ({m}د):</b> {sy(x)}</div>' for t,m,x in st)+'</div>'
    # ٣) الأهداف
    og=cards['الأهداف ونواتج التعلّم']; pt=re.findall(r'(?s)<p[^>]*>(.*?)</p><ul>(.*?)</ul>',og); assert (old and not pt) or [p for p,_ in pt][1:]==['معرفيّة','وجدانيّة','مهاريّة']
    obj=lambda u,c='':''.join(f'<div class="obj"><span class="n{c}">{an(i)}</span><span class="t">{x}</span></div>' for i,x in enumerate(lis(u),1))
    nn=lambda u:(lambda n:f'{an(n)} أهداف' if n>2 else 'هدفان' if n==2 else 'هدف')(len(lis(u)))
    ic=dict(re.findall(r'(?s)class="dom dom-(\w)"><div class="dom-h">(<span class="dic">.*?</span>)',rd('amn-lisani-lesson1.html')))
    if old and not pt:
        g0,*gs=lis(og); a,z=g0.split(':',1); pt=[(a.strip(),f'<li>{z.strip()}</li>')]
        goals=f'<div class="card"><div class="lbl">الأهداف ونواتج التعلّم</div><div class="obj-gen"><div class="obj-lead">{pt[0][0]}</div>{obj(pt[0][1])}</div>{obj("".join(f"<li>{x}</li>" for x in gs))}</div>'
    else: goals=f'<div class="card"><div class="lbl">الأهداف ونواتج التعلّم</div><div class="obj-gen"><div class="obj-lead">{pt[0][0]}</div>{obj(pt[0][1])}</div><div class="objgrid">'+''.join(f'<div class="dom dom-{k}"><div class="dom-h">{ic[k]}<b>{p}</b><small>{nn(u)}</small></div>{obj(u,c)}</div>' for k,c,(p,u) in zip('kvm',('',' o',' g'),pt[1:]))+'</div></div>'
    tools=lis(cards['الأدوات والكميات'])
    tcard='<div class="card chcard"><div class="lbl">الأدوات والكميات</div><ul class="checks">'+''.join(f'<li><label><input type="checkbox"><span>{x}</span></label></li>' for x in tools)+'</ul><p class="chhint">علّمي على ما جهّزتِه — للتذكير فقط ولا يُحفظ.</p></div>'
    bl=old or sec('<section class="mc-block">','</section>'); bh,bp,bn=('','','') if old else re.search(r'(?s)<h2>(.*?)</h2>\s*<p[^>]*>(.*?)</p>\s*<div class="mc-note"[^>]*>(.*?)</div>',bl).groups()
    side=f'<aside class="lside"><div class="side-title">حول المركز</div>{goals}{tcard}{"" if old else f'<div class="card"><div class="lbl">{bh}</div><p>{bp}</p><p>{bn}</p></div>'}<div class="card"><div class="lbl">الركن الداعم</div><p>{chips["الركن الداعم"]}</p></div></aside>'
    # ٤) شكل النشاط: صورة أو قطار، ومعه لوحة الحروف إن وُجدت
    if 'at' in L:
        w,h=Image.open(f'assets/lesson-v2/act/{L.get("pic",L["f"])}.webp').size
        fig=f'<div class="actim"><img src="assets/lesson-v2/act/{L.get("pic",L["f"])}.webp?v={V}" width="{w}" height="{h}" alt="آليّة تنفيذ النشاط: {L["alt"]}" loading="lazy">'+''.join(f'<span aria-hidden="true" style="left:{x:.2f}%;top:{y}%;font-size:{z}cqw">{t}</span>' for x,y,t,z in L['at'])+'</div>'
    elif not old: fig=train(tools)
    act='' if old and 'at' not in L else head('النشاط بلمحة','النشاط المصاحب')+f'<figure class="actful-impl{"" if "at" in L else " tr"}"><figcaption>آليّةُ التنفيذ بلمحة — هكذا يُهيَّأ النشاط</figcaption>{fig}</figure>'+prints(L['f'])
    bk=next((k for k in cards if k.startswith('لوحةُ')),None)
    if bk:
        b=cards[bk]; snd=re.findall(r'(?s)<div[^>]*>([^<>]+)</div><audio[^>]*>(.*?)</audio>',b); hint=re.search(r'<div[^>]*>([^<]+)</div>',b)[1]; rows=re.findall(r'(?s)<div style="border:1px.*?(?=<div style="border:1px|$)',b); assert len(rows)==6
        cell=[f'<li><b>{t}</b><audio controls preload="none" aria-label="{t}" style="flex:1;min-width:0;height:44px">{q}</audio></li>' for t,q in snd]; assert len(cell) in (0,6)
        for r in rows if not snd else ():
            t=[x.strip() for x in re.findall(r'>([^<>]+)<',r) if x.strip()]
            cell.append(f'<li><span class="ns big">{t[0]}</span><b>{t[1]}</b><span class="ns">{t[2]}</span></li>' if len(t)==3 else f'<li><b>{t[0]}</b><span class="ns shp">'+' · '.join(f'<i>{x}</i>' for x in t[1].split(' · '))+'</span></li>')
        act+=f'<div class="mk-board"><h3>{bk}</h3><p>{hint}</p><ul>{"".join(cell)}</ul></div>'
    # ٥) التقويم بأنواعه، ثمّ الرصد ومعياره
    ev=re.findall(r'(?s)<strong>([^<]+)</strong>\s*(.*?)(?=<br>|$)',chips['التقويم']); assert old or len(ev)==4
    dl=lambda rows,c:f'<dl class="mk-dl {c}">'+''.join(f'<div><dt>{a}</dt><dd>{say(b)}</dd></div>' for a,b in rows)+'</dl>'
    ind=lis(cards['المؤشّرات والتوثيق']); crit=[re.fullmatch(r'(?s)<b>(.*?)</b>\s*(.*)',x).groups() for x in ind if x.startswith('<b>')][-1:]; assert len(crit)==1 and ind[-1].startswith('<b>')   # المعيار آخر سطر
    evs=head('التقويم','مؤشر النجاح والتقويم')+(f'<p class="mk-ev">{chips["التقويم"]}</p>' if len(ev)!=4 else dl(ev,'q4'))+'<div class="mk-ind"><h3>المؤشّرات والتوثيق</h3><ul>'+''.join(f'<li>{x}</li>' for x in ind[:-1])+f'</ul><p class="mk-crit"><b>{crit[0][0]}</b> {crit[0][1]}</p></div>'
    # ٦) التمايز والتنبيه
    df=[re.fullmatch(r'(?s)<b>(.*?)</b>\s*(.*)',x).groups() for x in lis(cards['التمايز حسب حاجة الطفل'])]; assert len(df)==(4 if old else 5)
    note=re.search(r'(?s)</section>\s*<div class="mc-note"><strong>([^<]+)</strong>\s*(.*?)</div>',o).groups()
    dif=head('التمايز حسب حاجة الطفل','سير اللقاء')+dl(df,'df')+f'<aside class="mk-note"><b>{note[0]}</b><p>{note[1]}</p></aside>'
    opt,ws,fs=extras(o) if old else ('','','')
    return f'''<section class="panel v2 on" id="p1" aria-label="دليل المركز">
<header class="phead"><h2>دليل المركز كامل</h2><p>سير المركز خطوةً خطوة، من الإشارة إلى الإغلاق.</p></header>
<div class="pbody"><div class="lhero"><div class="lh focus"><div class="lh-lbl">المثير</div><div class="lh-q">{chips["المثير"]}</div></div><div class="lh key"><div class="lh-lbl">المعنى المركزي</div><div class="lh-t">{chips["المعنى المركزي"]}</div></div></div>
<div class="quick-sheet"><div class="qs-head"><div><b>{sk}</b></div><span class="qs-total">المدة: ٣٠ دقيقة</span></div>{strip}</div>
<div class="les">{side}{head("إشارة بدء اللقاء","إشارات اللقاءات")}{sigcard}<div class="mainflow">{head("سير النشاط","سير اللقاء"," first")}{"" if old else '<p class="legend"><q class="say">«هكذا»</q> يظهر كلامُ المعلمة للأطفال — تقوله بنصّه أو بمعناه.</p>'}{flow}</div></div>
{opt}{act}{evs}{dif}{ws}{fs}
<nav class="tfoot mk-foot" aria-label="الرجوع"><a class="tnav" href="{U["page"]}#d{L["day"]}"><small>جدول الوحدة</small><b>→ العودة إلى اليوم</b></a></nav></div></section>'''

U=dict(p='amn',name='وحدة أنا مؤمن',page='unit-mumin.html',key='gq-makhluq-day')
def build(V,wr,UM=None):
    global PAGES,OLD
    if UM:
        OLD=not hasattr(UM,'MARKAZ')   # مراكز الوحدات الأقدم أقلّ تفصيلًا
        FILES.update(UM.FILES); U.update(UM.U); U['name']='وحدة '+UM.U['name']; at={q['f']:q for q in UM.LESSONS}; PAGES=[]
        for k,f in UM.FILES.items():
            if not k.startswith('markaz') or not (OLD or k in UM.MARKAZ): continue
            s,n=k.rsplit('-',1); q=dict({} if OLD else UM.MARKAZ[k],f=f[:-5] if f.endswith('.html') else f,s=s,n=n); p=getattr(UM,'MARKAZ_PIC',{}).get(q['f'])
            if p: q.update(pic=p,alt=at[p]['alt'],at=[(*c[:2],*c[-2:]) for c in at[p]['at']])
            PAGES.append(q)
    d=tempfile.mkdtemp(); argv=sys.argv; sys.argv=['gen_boat.py',d,*((f'{HERE}/{U["p"]}/lessons.json',f'{HERE}/{U["p"]}/days.json') if UM else (HERE+'/gen/amn.json',HERE+'/gen/days.json'))]; os.mkdir(d+'/_boat')
    G=runpy.run_path(HERE+'/gen/gen_boat.py'); sys.argv=argv; shutil.rmtree(d)
    K=lambda f:f'<link rel="stylesheet" href="assets/lesson-v2/{f}?v={V}">'; J=lambda f,x='':f'<script src="assets/lesson-v2/{f}?v={V}"{x}></script>'
    lost={}
    import palette
    tpl=rd(FILES['lisani-1'] if UM else 'amn-lisani-lesson1.html'); credit=re.search(r'(?s)<div class="gq-dev-credit">.*?</footer>',tpl)[0]; gs=re.search(r"(?s)<script>if\(!document\.documentElement\.classList\.contains\('embed'\)\).*?</script>(?=<script src=\"assets/lesson-v2/motion)",tpl)[0]
    hv=re.search(r'(?s)<div class="h[vp][ "].*?</div>',tpl)[0]
    for L in PAGES:
        o=rd(f'{HERE}/src/{L["f"]}.html'); x=next(q for q in G['L'] if q['subj']==L['s'] and str(q['n'])==L['n']); h=G['page'](x)
        L.setdefault('day',G['day_of'](x)); assert G['day_of'](x)==L['day']
        g=lambda p:re.search(p,o,re.S)[1].strip()
        ttl=re.search(r'<h1>(?:وحدة )?'+U['name'][5:]+r' — ([^<]+)<br/>(?:(لقاء تطبيقي [٠-٩]+): )?((?:[^<(]|\([^)]*\)(?= و))+?)\s*(?:\(([^)]+)\))?</h1>',o).groups()
        if '(' in ttl[2] and ttl[3]: ttl=(*ttl[:2],f'{ttl[2]} ({ttl[3]})',None)   # «حرفا التاء (ت) والهاء (هـ)» عنوان واحد
        bd=g(r'class="c-badge">([^<]+)').split(' · '); assert bd[0]==ttl[0]
        hero=h[h.index('<header class="hero">'):h.index('<nav class="tabs-m"')]
        hero=re.sub(r'(?s)<video.*?</video>',hv,hero)
        hero=re.sub(r'(<span class="tg"><i></i>)[^<]*',lambda m:m[1]+bd[0]+' · '+(ttl[1] or bd[1]),hero,count=1)
        hero=re.sub(r'(?s)(<h1>).*?(</h1>)\s*<p>.*?</p>',lambda m:m[1]+ttl[2]+m[2]+'\n  <p'+(' class="ns"' if L['n']=='1' and 'lugha' in L['f'] and (not UM or OLD) else '')+f'>{ttl[3]}</p>' if ttl[3] else m[1]+ttl[2]+m[2],hero,count=1)
        mt=[q.split(':',1) for q in g(r'class="c-meta">([^<]+)').split(' · ')]; loc=re.search(r'<dt>موضعه</dt><dd>([^<]+)',hero)[1]
        rows=[(a.strip(),b.strip()) for a,b in (q for q in mt if len(q)==2)]; rows.insert(1,('المدّة',g(r'class="c-dur">المدة: ([^<]+)'))); rows.insert(2,('موضعه',loc)); rows+=[tuple(q[0].split(' ',1)) for q in mt if UM and not OLD and len(q)==1 and q[0].startswith('الأسبوع ')]
        hero=re.sub(r'(?s)<dl class="hmeta">.*?</dl>','<dl class="hmeta">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in rows)+'</dl>',hero)
        def leaf(m):
            k=palette.norm(m[3].split('·')[-1]); return m[1]+palette.LEAF[k]+m[2]+m[3]
        hero,c=re.subn(r'(style="(?:--c|--pc):)#[0-9A-Fa-f]{6}(">(?:(?!</small>).)*?<small>)([^<]+)',leaf,hero); assert c>3,c
        nav2=re.search(r'(?s)<div class="nav2">.*?</div>',h)[0]
        page=f'''<!DOCTYPE html>
<html data-s="{L["s"]}" class="mkz" lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{ttl[2]} · {bd[0]} · {U["name"]}</title>{K("base.css")}<script src="brand/guide-icons.js?v=3"></script><script>if(self!==top)document.documentElement.classList.add('embed')</script>{K("guide.css")}{K("tabs.css")}{K("real.css")}{K("subjects.css")}{K("theme.css")}{K("hero/lake.css")+K("hero/photo.css") if UM else K("hero/hero.css")}{K("markaz.css")}</head><body>
{hero}<div class="shell">
 <aside class="side" aria-label="فهرس المركز"><span class="lbl">فهرس المركز</span><button class="ltab on" type="button" data-p="p1" aria-controls="p1"><span>دليل المركز كامل</span></button><nav class="sub open" data-for="p1" aria-label="أقسام المركز"></nav>{nav2}</aside>
 <main><div id="panels">{body(o,L,V)}</div></main></div>
<footer><div class="foot">{U["name"]} · {bd[0]} · {(ttl[1] or bd[1])} — {ttl[2]} · نادي غرس القيم لضيافة الأطفال</div>
{credit}
{J("base.js")}{J("guide.js")}{J("real.js")}{gs}{J("motion.js"," defer")}{'<script src="assets/unit-photo/unit-photo.js?v=2" defer></script>' if UM else J("hero/hero.js"," defer")}</body></html>'''
        page=page.replace('"../','"')
        if UM: page=re.sub(r'href="((?:kitabi|lisani|ohb|adab|rasuli|maharati|allamni|markaz-lugha|markaz-math)-\d+)\.html',lambda m:'href="'+FILES[m[1]],page).replace('href="unit.html','href="'+U['page'])
        else: page=re.sub(r'href="(kitabi|lisani|ohb|adab|rasuli|maharati|allamni|markaz-lugha|markaz-math)-(\d+)\.html',r'href="amn-\1-lesson\2.html',page).replace('href="allamni-4.5.html','href="amn-allamni-midreview.html').replace('href="unit.html','href="unit-mumin.html')
        a='onclick="event.preventDefault();var h=this.href;'; assert page.count(a)==1
        page=page.replace(a,a+f"try{{localStorage.setItem('{U["key"]}','{L['day']}')}}catch(e){{}}")
        assert '_boat' not in page
        W=lambda t:set(re.sub(r'[^\wً-ْٰ\s]',' ',H.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?s)<(style|script|svg)\b.*?</\1>|<!--.*?-->',' ',t[t.index('<body'):])))).split())
        z=W(o)-W(page.replace('<b>','').replace('</b>',''))
        if z: lost[L['f']]=z
        wr(L['f']+'.html',page); print(L['f'],len(page))
    print('كلمات غابت عن المركزين:',lost)
