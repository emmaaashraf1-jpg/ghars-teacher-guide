# -*- coding: utf-8 -*-
"""الدليل التعريفيّ — الكرّاسة كاملة: الغلاف والفهرس (gen27) + الفصول صفحاتٍ مزدوجة تُقسَّم تلقائيًّا. يكتب intro-guide.html من tools/intro-book/intro-guide-source.html
التشغيل من جذر الموقع: python -X utf8 tools/intro-book/gen29.py ."""
import sys, os, json, re, subprocess
ROOT = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable, '-X', 'utf8', os.path.join(HERE, 'gen27.py'), ROOT], check=True)
src = open(os.path.join(HERE, 'gen28.py'), encoding='utf-8').read()
L = {'sys': sys}; exec(src[:src.index("def label(")], L)
an = L['an']

def lesson_blocks():
    b = []
    st = ''.join(f'<div class="sx"><b>{a}</b><span>{c}</span></div>' for a, c in L['STATS'])
    b.append(f'<div class="blk"><span class="kk">{L["KICK"]} · تنفيذٌ يوميّ</span><h1>{L["TITLE"]}</h1><p class="dd">{L["DESC"]}</p><div class="sts">{st}</div></div>')
    b.append(f'<div class="blk"><figure class="ph" style="background-image:url({L["IMG"]})"></figure></div>')
    sh = lambda k, h, p='': f'<div class="blk keep sh"><span class="sk">{k}</span><h2>{h}</h2>{f"<p class=sp>{p}</p>" if p else ""}</div>'
    b.append(sh(L['ST_K'], L['ST_H'], L['ST_P']))
    b += [f'<div class="blk stp"><i>{an(i+1)}</i><div><b>{t}</b><p>{p}</p></div></div>' for i, (t, p) in enumerate(L['STEPS'])]
    b.append(sh(L['PG_K'], L['PG_H']))
    P = L['PAGE']
    b += [f'<div class="blk pgg">' + ''.join(f'<div class="pi"><b>{t}</b><p>{p}</p></div>' for t, p in P[i:i+2]) + '</div>' for i in range(0, len(P), 2)]
    b.append(f'<div class="blk dur"><b>{L["DUR_B"]}</b> {L["DUR"]}</div>')
    b.append(sh(L['CY_K'], L['CY_H']))
    b += [f'<div class="blk cy"><b>{t}</b><p>{p}</p></div>' for t, p in L['CYC']]
    b.append(sh(L['NT_K'], L['NT_H']))
    b += [f'<div class="blk nt"><span>{k}</span><b>{t}</b><p>{p}</p></div>' for k, t, p in L['NOTES']]
    b.append(f'<div class="blk kf">{L["KAFF"]}</div>')
    return b

src26 = open(os.path.join(HERE, 'gen26.py'), encoding='utf-8').read(); N26 = {'__file__': os.path.join(HERE, 'gen26.py'), 'sys': sys}
exec(src26[:src26.index("def label(")], N26); CH = N26['CH']
def nxt(id):
    i = [c['id'] for c in CH].index(id); return CH[i+1] if i+1 < len(CH) else None
import importlib.util as IU
_sp=IU.spec_from_file_location('gen30',os.path.join(HERE,'gen30.py'));G30=IU.module_from_spec(_sp);_sp.loader.exec_module(G30)
CHAPS = {'start': G30.build(ROOT), 'vision': G30.build_vision(ROOT), 'components': G30.build_components(ROOT), 'subjects': G30.build_subjects(ROOT), 'annual-plan': G30.build_annual(ROOT), 'dayflow': G30.build_dayflow(ROOT), 'fitness': G30.build_fitness(ROOT), 'lesson': G30.build_lesson2(ROOT), 'ask': G30.build_ask(ROOT), 'signals': G30.build_signals(ROOT), 'corners': G30.build_corners(ROOT), 'songs': G30.build_songs(ROOT), 'manners': G30.build_manners(ROOT), 'assessment': G30.build_assessment(ROOT), 'scope': G30.build_scope(ROOT), 'unit': G30.build_unit(ROOT), 'nutrition': G30.build_nutrition(ROOT), 'rules': G30.build_rules(ROOT)}
for _b in range(len(CHAPS['subjects']['blocks'])): CHAPS['subjects']['blocks'][_b]=CHAPS['subjects']['blocks'][_b].replace('ثلاث ملاحظات','ملاحظتان')
for k,v in CHAPS.items():
    n = nxt(k); v['next'] = {'id': n['id'], 'num': n['num'], 'title': n['title'], 'img': n['img']} if n else None

html = open(os.path.join(HERE, '_base.html'), encoding='utf-8').read()

# صفحات الفصل داخل الكرّاسة + أداة القياس + المقلِّب
html = html.replace('<div class="half right"></div>', '''<div class="half right"></div>
  <div class="chap" id="chap"><div class="pg cp cL" id="cpL"></div><div class="pg cp cR" id="cpR"></div></div>
  <button class="tocb" id="tocb">الفهرس</button>''', 1)
html = html.replace('<div class="mob">', '''<div class="pn" id="pn"><button id="pN" aria-label="الصفحة التالية">‹</button><span id="pC"></span><button id="pP" aria-label="الصفحة السابقة">›</button></div>
<div class="pg cp meas" id="meas"></div>
<div class="mob">
  <section class="mchap" id="mchap"><button class="mtocb" id="mtocb">→ الفهرس</button><div id="mbody"></div></section>''', 1)

CSS = r'''
/* ===== الفصول ===== */
.chap{position:absolute;inset:0;display:grid;grid-template-columns:1fr 1fr;z-index:20;opacity:0;pointer-events:none;transition:opacity .45s;perspective:2400px}
.book.chapter .chap{opacity:1;pointer-events:auto}
.book.chapter .ribs{opacity:0;pointer-events:none}
.cp{direction:rtl;padding:6% 7.5% 9%;box-shadow:0 30px 50px rgba(40,22,8,.4)}
.cL{border-radius:14px 0 0 14px;background:linear-gradient(270deg,#E9DEC8,var(--paper) 9%)}
.cR{border-radius:0 14px 14px 0;background:linear-gradient(90deg,#E9DEC8,var(--paper) 9%)}
.cp.turnN{animation:tN .75s cubic-bezier(.4,.1,.2,1)}@keyframes tN{from{transform:rotateY(-40deg);transform-origin:right center;filter:brightness(.82)}}
.cp.turnP{animation:tP .75s cubic-bezier(.4,.1,.2,1)}@keyframes tP{from{transform:rotateY(40deg);transform-origin:left center;filter:brightness(.82)}}
.fo{position:absolute;bottom:4.2%;inset-inline:7.5%;display:flex;justify-content:space-between;font-size:11.5px;color:#a39684;border-top:1px solid #EADFCB;padding-top:8px}
.meas{position:fixed;left:-9999px;top:0;visibility:hidden}
.tocb{position:absolute;left:-40px;top:9%;width:40px;height:110px;border:0;background:#1A9488;color:#fff;font:700 13px 'Saudi';writing-mode:vertical-rl;border-radius:6px 0 0 6px;cursor:pointer;box-shadow:-3px 3px 8px rgba(0,0,0,.2);opacity:0;pointer-events:none;transition:opacity .4s;direction:rtl}
.book.chapter~.tocb,.book.chapter .tocb{opacity:1;pointer-events:auto}
/* المقلِّب ثابت داخل الشريط العلويّ، فيبقى ظاهرًا مهما كان طول الشاشة */
.pn{position:fixed;top:12px;left:50%;transform:translateX(-50%);z-index:70;display:none;align-items:center;gap:16px;background:rgba(251,246,236,.95);border-radius:999px;padding:6px 10px;border:1px solid #E3DDD4;box-shadow:0 4px 12px rgba(40,22,8,.12)}
.desk.chapter .pn{display:flex}
.pn button{width:40px;height:40px;border-radius:50%;border:0;background:var(--teal);color:#fff;font-size:22px;cursor:pointer}.pn button:disabled{opacity:.3;cursor:default}
.pn span{font:700 14px 'Saudi';color:var(--ink);min-width:60px;text-align:center}
/* كتل المحتوى */
.blk{margin-bottom:12px}
.kk{font:700 13px 'Saudi';color:var(--c)}.dd{font-size:15.5px;line-height:1.95;color:#55605a;margin:10px 0 16px}
.cp h1,#mbody h1{font-size:clamp(28px,2.9vw,44px);color:var(--ink);margin-top:6px}
.sts{display:flex;gap:26px}.sx b{display:block;font:700 28px 'AlAwwal';color:var(--c)}.sx span{font-size:13px;color:#7a716b}
.ph{margin:14px 0 0;width:78%;aspect-ratio:4/3;border-radius:10px;background:center/cover;border:6px solid #fff;box-shadow:0 10px 22px rgba(40,25,10,.22);transform:rotate(-2.5deg)}
.sh{margin-top:6px}.sk{font:700 12px 'Saudi';color:var(--c)}.sh h2{font-size:24px;color:var(--ink);margin:3px 0 4px}.sp{font-size:14px;line-height:1.85;color:#6a6258}
.stp{display:flex;gap:14px;align-items:flex-start;padding:4px 0 10px;border-bottom:1px solid #EDE3D1;margin-bottom:8px}
.stp i{font:700 18px 'AlAwwal';font-style:normal;color:var(--c);width:24px;flex:none}.stp b{font-size:15.5px;color:var(--ink)}.stp p{font-size:13.5px;color:#6a6258;line-height:1.7}
.pgg{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.pi{border:1px solid #E6DAC5;border-radius:10px;padding:10px 13px;background:#fffdf8}.pi b{color:var(--ink);font-size:15px}.pi p{font-size:13px;color:#6a6258;line-height:1.7;margin-top:3px}
.dur{background:#F6EBD6;border-inline-start:3px solid var(--c);border-radius:8px;padding:12px 14px;font-size:13.5px;line-height:1.85}.dur b{color:#7A4E10}
.cy{display:flex;gap:12px;align-items:baseline;border-bottom:1px dashed #DCCDB4;padding-bottom:9px}.cy b{color:var(--c);font-size:16px;width:96px;flex:none}.cy p{font-size:14px}
.nt{background:#fffdf8;border:1px solid #E6DAC5;border-radius:12px;padding:14px 18px}.nt span{font:700 12px 'Saudi';color:#9a6a2a}.nt b{display:block;font:700 21px 'AlAwwal';color:var(--ink);margin:2px 0 5px}.nt p{font-size:14.5px;line-height:1.85}
.kf{font-family:'Amiri',serif;font-size:21px;line-height:2;color:var(--ink);text-align:center;padding:22px 6%;margin-top:14px;border-top:1px solid #E6DAC5;border-bottom:1px solid #E6DAC5}
.nx{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;text-align:center;color:var(--ink)}.nx span{font:700 13px 'Saudi';color:#9a8f80}.nx i{width:46%;aspect-ratio:1;border-radius:50%;background:center/cover;border:7px solid #fff;box-shadow:0 12px 26px rgba(40,25,10,.22);transition:transform .5s var(--ease)}.nx:hover i{transform:scale(1.04)}.nx small{font:700 14px 'Saudi';color:#C98A23;margin-top:8px}.nx b{font:700 26px 'AlAwwal'}.nx em{font-style:normal;width:44px;height:44px;border-radius:50%;background:var(--teal);color:#fff;display:grid;place-items:center;font-size:20px}
.mchap{display:none;background:var(--paper);border-radius:18px;padding:22px 22px 30px;box-shadow:0 20px 40px rgba(40,22,8,.35)}
.mob.chapter .mchap{display:block}.mob.chapter .mpr,.mob.chapter .mtoc{display:none}
.mtocb{border:0;background:#1A9488;color:#fff;font:700 13px 'Saudi';border-radius:999px;padding:7px 14px;margin-bottom:16px;cursor:pointer}
'''
html = html.replace('</style>', CSS + G30.CSS + "@font-face{font-family:'Amiri';src:url('assets/fonts/Amiri-Regular.woff2') format('woff2')}</style>", 1)

JS = r'''
const CHAPS=__CHAPS__;
const desk=document.getElementById('desk'),bk=document.getElementById('book'),meas=document.getElementById('meas'),cpL=document.getElementById('cpL'),cpR=document.getElementById('cpR'),pC=document.getElementById('pC'),mob=document.querySelector('.mob');
const AR='٠١٢٣٤٥٦٧٨٩',an=n=>String(n).replace(/\d/g,d=>AR[d]);
let cur=null,pages=[],sp=0;
function paginate(ch){const half=bk.querySelector('.half.left').getBoundingClientRect();meas.style.width=half.width+'px';meas.style.height=half.height+'px';const w=half.width;meas.style.padding=(w*.06)+'px '+(w*.075)+'px '+(w*.09)+'px';meas.style.setProperty('--c',ch.c);meas.style.setProperty('--cd',ch.cd||ch.c);meas.classList.toggle('v2p',!!ch.v2);
 const out=[];meas.innerHTML='';const tmp=document.createElement('div');
 const fits=()=>meas.scrollHeight<=meas.clientHeight+1;
 ch.blocks.forEach(h=>{tmp.innerHTML=h;const el=tmp.firstElementChild;meas.appendChild(el);
  if(!fits()&&meas.children.length>1){meas.removeChild(el);const carry=[];const last=meas.lastElementChild;if(last&&last.classList.contains('keep')&&meas.children.length>1){meas.removeChild(last);carry.push(last)}
   out.push(meas.innerHTML);meas.innerHTML='';carry.forEach(x=>meas.appendChild(x));meas.appendChild(el)}});
 out.push(meas.innerHTML);return out}
function foot(i,ch){return `<div class="fo"><span>${ch.num} · ${ch.title}</span><span>${an(i+1)}</span></div>`}
function show(dir){if(dir&&scrollY>0)scrollTo({top:0,behavior:'smooth'});const ch=CHAPS[cur];const r=pages[sp*2],l=pages[sp*2+1];
 cpR.innerHTML=(r||'')+foot(sp*2,ch);cpL.innerHTML=l!==undefined?l+foot(sp*2+1,ch):(ch.next?`<a class="nx" href="intro-guide.html#${ch.next.id}" data-id="${ch.next.id}"><span>الفصل التالي</span><i style="background-image:url(${ch.next.img})"></i><small>${ch.next.num}</small><b>${ch.next.title}</b><em>←</em></a>`:'');const nx=cpL.querySelector('.nx');if(nx)nx.onclick=e=>{if(openCh(nx.dataset.id,true))e.preventDefault()};
 [cpR,cpL].forEach(p=>{p.style.setProperty('--c',ch.c);p.style.setProperty('--cd',ch.cd||ch.c);p.classList.toggle('v2p',!!ch.v2)});cpR.parentNode.querySelectorAll('.chc').forEach(a=>a.onclick=e=>{if(openCh(a.dataset.id,true))e.preventDefault()});
 const n=Math.ceil(pages.length/2);pC.textContent=an(sp+1)+' / '+an(n);document.getElementById('pN').disabled=sp>=n-1;document.getElementById('pP').disabled=sp<=0;
 if(dir){const p=dir>0?cpL:cpR;p.classList.remove('turnN','turnP');void p.offsetWidth;p.classList.add(dir>0?'turnN':'turnP')}}
function openCh(id,push){if(!CHAPS[id])return false;cur=id;sp=0;
 if(matchMedia('(max-width:860px)').matches){document.getElementById('mbody').innerHTML=CHAPS[id].blocks.join('');const mb=document.getElementById('mbody');mb.style.setProperty('--c',CHAPS[id].c);mb.style.setProperty('--cd',CHAPS[id].cd||CHAPS[id].c);mb.classList.toggle('v2p',!!CHAPS[id].v2);mb.querySelectorAll('.chc').forEach(a=>a.onclick=e=>{if(openCh(a.dataset.id,true))e.preventDefault()});mob.classList.add('chapter');scrollTo(0,0)}
 else{bk.classList.add('open','chapter');desk.classList.add('chapter');pages=paginate(CHAPS[id]);show(1)}
 if(push)history.pushState({ch:id},'','#'+id);return true}
function closeCh(push){cur=null;bk.classList.remove('chapter');desk.classList.remove('chapter');mob.classList.remove('chapter');if(push)history.pushState({},'',location.pathname+location.search)}
document.querySelectorAll('.tl,.go').forEach(a=>a.addEventListener('click',e=>{const id=a.getAttribute('href').split('#')[1];if(openCh(id,true))e.preventDefault()}));
document.getElementById('pN').onclick=()=>{sp++;show(1)};document.getElementById('pP').onclick=()=>{sp--;show(-1)};
document.getElementById('tocb').onclick=document.getElementById('mtocb').onclick=()=>closeCh(true);
addEventListener('keydown',e=>{if(!cur)return;if(e.key==='ArrowLeft'&&!document.getElementById('pN').disabled){sp++;show(1)}if(e.key==='ArrowRight'&&!document.getElementById('pP').disabled){sp--;show(-1)}});
addEventListener('popstate',()=>{const id=location.hash.slice(1);if(CHAPS[id])openCh(id,false);else closeCh(false)});
let rt;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(()=>{if(cur&&!matchMedia('(max-width:860px)').matches){pages=paginate(CHAPS[cur]);sp=Math.min(sp,Math.ceil(pages.length/2)-1);show(0)}},200)});
if(CHAPS[location.hash.slice(1)])document.fonts.ready.then(()=>setTimeout(()=>openCh(location.hash.slice(1),false),900));
'''
html = html.replace('</body>', '<script src="brand/guide-icons.js?v=3"></script></body>', 1)
html = html.replace('</script>', JS.replace('__CHAPS__', json.dumps(CHAPS, ensure_ascii=False)) + '</script>', 1)

# قرارات 12-19: أعداد مطابقة للموجود (المصدر فيه ١٧/٥/ثلاث، والصحيح ١٨/٤/ملاحظتان)
import re as _re
html = _re.sub(r'١٧((?:<[^>]+>|\s)*فصلًا)', r'١٨\1', html).replace('سبعة عشر فصلًا', 'ثمانية عشر فصلًا')
html = _re.sub(r'٥((?:<[^>]+>|\s)*مواطن الأثر)', r'٤\1', html)
# مساعد المعلمة للبحث — زرار ثابت + لوحة
SRCH_CSS = r"""
.gsb{position:fixed;top:19px;left:calc(max(0px,(100% - 1280px)/2) + 190px);z-index:90;display:flex;align-items:center;gap:7px;border:0;background:#1A9488;color:#fff;font:700 13px 'Saudi';border-radius:999px;padding:9px 16px;cursor:pointer;box-shadow:0 6px 16px rgba(10,50,45,.3);direction:rtl}
.gsb svg{width:16px;height:16px}
.gsp{position:fixed;inset:0;z-index:95;background:rgba(30,22,12,.45);display:none;align-items:flex-start;justify-content:center;padding:8vh 16px;direction:rtl}
.gsp.on{display:flex}
.gsw{width:min(620px,100%);max-height:80vh;overflow:auto;background:#FBF6EC;border-radius:20px;padding:20px 22px;box-shadow:0 30px 60px rgba(30,20,8,.4)}
.gsw .eb{font:700 12px 'Saudi';color:#1A9488}.gsw .ds{font-size:13.5px;line-height:1.9;color:#565f58;margin:6px 0 12px}
.gsw .bx{display:flex;gap:8px;background:#fff;border:1px solid #E6DAC5;border-radius:14px;padding:6px 6px 6px 12px;align-items:center}
.gsw .bx input{flex:1;border:0;outline:0;font:500 15px 'Saudi';background:none;color:#1F2A24;padding:6px 4px}
.gsw .bx button{border:0;background:#1A9488;color:#fff;font:700 13px 'Saudi';border-radius:10px;padding:8px 16px;cursor:pointer}
.gsw .chs{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}.gsw .chs button{border:1px solid #CFE6E2;background:#EEF7F5;color:#14685F;font:700 12px 'Saudi';border-radius:999px;padding:5px 12px;cursor:pointer}
.gsw .rs a{display:block;text-decoration:none;background:#fff;border:1px solid #EADFCB;border-radius:12px;padding:9px 14px;margin-top:8px;color:#1F2A24;cursor:pointer}
.gsw .rs a b{font:700 14.5px 'AlAwwal'}.gsw .rs a small{color:#9a8f80;font:700 11px 'Saudi';margin-inline-start:6px}.gsw .rs a p{font-size:12.5px;line-height:1.8;color:#6a6258;margin:3px 0 0}.gsw .rs mark{background:#FBE7B5;color:inherit;border-radius:3px}
.gsw .em{font-size:13px;color:#9a8f80;margin-top:10px}.gsw .x{float:left;border:0;background:none;font-size:22px;color:#9a8f80;cursor:pointer;line-height:1}
@media(max-width:860px){.gsb{top:auto;bottom:18px;left:18px}.pn{display:none!important}}
.gsp.on~*{}
"""
SRCH_HTML = """<button class="gsb" id="gsb" type="button"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"></circle><path d="M21 21l-4-4"></path></svg>مساعد البحث</button>
<div class="gsp" id="gsp"><div class="gsw"><button class="x" id="gsx" aria-label="إغلاق">×</button><span class="eb">مساعد المعلمة للبحث</span><p class="ds">اكتبي اسم مادة، ركن، قيمة، بطاقة، نموذج، مرجع إثرائي، أو كلمة من الدرس؛ فيعرض لك الدليل أقرب التبويبات ويقفز إليها مباشرة.</p>
<div class="bx"><input id="gsi" type="search" placeholder="مثال: أدب واقتداء، ركن المسكن، مراجع إثرائية، إشارات اللقاءات"><button type="button" id="gsg">بحث</button></div>
<div class="chs">""" + ''.join(f'<button type="button">{q}</button>' for q in ['أدب واقتداء','الأركان','اللياقة البدنية','إشارات اللقاءات','مراجع إثرائية','منظومة الوحي']) + """</div>
<div class="rs" id="gsr"><div class="em">ابدئي بالبحث أو اختاري كلمة جاهزة من الأزرار أعلاه.</div></div></div></div>"""
SRCH_JS = r"""
(function(){const P=document.getElementById('gsp'),I=document.getElementById('gsi'),R=document.getElementById('gsr');
const norm=t=>t.replace(/[\u064B-\u0652\u0640]/g,'').replace(/[أإآ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي');
const txt=h=>{const d=document.createElement('div');d.innerHTML=h;return (d.textContent||'').replace(/\s+/g,' ')};
const IDX=Object.entries(CHAPS).map(([id,c])=>{const bt=c.blocks.map(txt);return {id,c,bt,all:norm(c.title+' '+bt.join(' '))}});
function run(){const q=I.value.trim();if(!q){R.innerHTML='<div class="em">ابدئي بالبحث أو اختاري كلمة جاهزة من الأزرار أعلاه.</div>';return}
 const ws=norm(q).split(/\s+/).filter(Boolean);const hits=[];
 IDX.forEach(e=>{let sc=0;ws.forEach(w=>{const n=e.all.split(w).length-1;sc+=n;if(norm(e.c.title).includes(w))sc+=20});if(sc){let bi=e.bt.findIndex(b=>ws.some(w=>norm(b).includes(w)));let s=bi>=0?e.bt[bi]:'';const k=norm(s).indexOf(ws[0]);s=s.slice(Math.max(0,k-50),k+110);hits.push({e,sc,s,bi})}});
 hits.sort((a,b)=>b.sc-a.sc);
 R.innerHTML=hits.length?hits.slice(0,8).map(h=>`<a data-id="${h.e.id}" data-b="${h.bi}"><b>${h.e.c.title}</b><small>الفصل ${h.e.c.num}</small><p>${h.s?'…'+h.s+'…':''}</p></a>`).join(''):'<div class="em">لا توجد نتيجة مطابقة؛ جرّبي كلمة أخرى.</div>';
 R.querySelectorAll('a').forEach(a=>a.onclick=()=>{P.classList.remove('on');const id=a.dataset.id,bi=+a.dataset.b;openCh(id,true);
  if(bi>0&&!matchMedia('(max-width:860px)').matches){const key=txt(CHAPS[id].blocks[bi]).slice(0,40);const pi=pages.findIndex(pg=>txt(pg).includes(key));if(pi>0){sp=Math.floor(pi/2);show(1)}}
  else if(bi>0){const el=document.getElementById('mbody').children[bi];if(el)setTimeout(()=>el.scrollIntoView({behavior:'smooth',block:'start'}),100)}})}
document.getElementById('gsb').onclick=()=>{P.classList.add('on');setTimeout(()=>I.focus(),50)};
document.getElementById('gsx').onclick=()=>P.classList.remove('on');P.onclick=e=>{if(e.target===P)P.classList.remove('on')};
addEventListener('keydown',e=>{if(e.key==='Escape')P.classList.remove('on')});
document.getElementById('gsg').onclick=run;I.addEventListener('keydown',e=>{if(e.key==='Enter')run()});
P.querySelectorAll('.chs button').forEach(b=>b.onclick=()=>{I.value=b.textContent;run()});})();
"""
html = html.replace('</style>', SRCH_CSS + '</style>', 1).replace('<script src="brand/guide-icons.js', SRCH_HTML + '<script>' + SRCH_JS + '</script><script src="brand/guide-icons.js', 1)
# الفصول المبنيّة تُفتح داخل الكرّاسة؛ الباقي يذهب للدليل الحاليّ مؤقّتًا
# رأس الصفحة كالدليل الأصليّ: العنوان والأيقونات وmanifest
HEAD = """<title>الدليل التعريفي والتشغيلي لمنهج غرس القيم</title>
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="16x16" href="icons/favicon-16.png">
<link rel="icon" type="image/png" sizes="32x32" href="icons/favicon-32.png">
<link rel="icon" type="image/png" sizes="48x48" href="icons/favicon-48.png">
<link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png">
<link rel="manifest" href="manifest.json">
<meta name="theme-color" content="#1C8270">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="غرس القيم">"""
html = _re.sub(r'<title>.*?</title>\s*<link rel="icon" href="favicon.ico">', HEAD, html, count=1, flags=_re.S)
assert 'apple-touch-icon' in html
# خريطة الحِزم (tools/access/build-packages.mjs) لا ترى المسارات داخل JSON الفصول (علامات " مهرَّبة)؛
# فنسردها في <template> لا يحمّله المتصفّح، لتُنسب الصور والملفّات إلى حزمة platform.
_refs = sorted(set(_re.findall(r'(?:src|href|poster)=\\"([^"\\#?]+)', html) + _re.findall(r'url\(([^)\'"$]+\.(?:jpg|jpeg|png|webp|svg))\)', html)))
_refs = [r for r in _refs if not r.startswith(('http', '#', 'data:', 'mailto:'))]
# ===== ألسنة الفصول الثمانية عشر (معتمدة 12-20، ألوان المراحل) =====
# كلّ لسان صغير برقمه؛ المفتوح أو الواقف عليه الماوس يتمدّ للخارج باسم الفصل. على الجوّال شريط دوائر والمفتوحة باسمها.
_C = json.loads(re.search(r'const CHAPS=(\{.*?\});\n', html, re.S).group(1))
_PH = ['#0F5F57','#14766C','#1A9488','#2F9F93','#47AEA2', '#7A4E10','#8E5E15','#A66F1B','#B97E20','#C98A23','#D49A3E', '#3E1D0B','#4E240F','#5E2C14','#6C3418','#7D4426','#8E5537','#9E6648']
assert len(_C) == len(_PH) == 18
_T18 = [{'id': k, 'n': _C[k]['num'], 't': _C[k]['title'], 'k': _PH[i]} for i, k in enumerate(_C)]
_T18CSS = r"""
.ribs{display:none!important}
.t18{position:absolute;right:calc(100% - 2px);top:calc(9% + 124px);bottom:4%;display:flex;flex-direction:column;align-items:flex-end;gap:4px;z-index:2;opacity:0;pointer-events:none;transition:opacity .5s 1.2s;direction:ltr}
.book.open .t18{opacity:1;pointer-events:auto}
.t18 button{position:relative;flex:1 1 0;min-height:22px;max-height:30px;display:flex;align-items:center;justify-content:flex-start;gap:7px;direction:rtl;width:auto;max-width:42px;padding:0 9px;border:0;border-radius:10px 0 0 10px;background:var(--k);color:#fff;cursor:pointer;overflow:hidden;white-space:nowrap;box-shadow:-3px 2px 6px rgba(40,22,8,.22);transition:max-width .35s cubic-bezier(.2,.8,.2,1),max-height .25s,box-shadow .25s;text-shadow:0 1px 1px rgba(0,0,0,.25)}
.t18 button i{font:700 14px 'Saudi',sans-serif;font-style:normal;flex:none;min-width:20px;text-align:center}
.t18 button b{font:700 13px 'AlAwwal','Saudi',sans-serif;white-space:normal;line-height:1.3;text-align:right;opacity:0;width:var(--tw,170px);flex:none;transition:opacity .2s}
.t18 button.on,.t18 button:hover,.t18 button:focus-visible{max-width:calc(var(--tw,170px) + 56px);max-height:66px;flex:none;padding-block:7px;box-shadow:-6px 4px 12px rgba(40,22,8,.3);z-index:3}
.t18 button.on b,.t18 button:hover b,.t18 button:focus-visible b{opacity:1;transition-delay:.12s}
.t18 button.on::after{content:"";position:absolute;left:5px;top:50%;width:5px;height:5px;border-radius:50%;background:#fff;transform:translateY(-50%)}
.t18:hover button.on:not(:hover){max-width:42px;max-height:30px;flex:1 1 0;padding-block:0}
.t18:hover button.on:not(:hover) b{opacity:0}
.m18{position:sticky;top:0;z-index:5;display:flex;gap:6px;overflow-x:auto;padding:8px 2px 10px;margin:-6px -4px 10px;background:var(--paper);scrollbar-width:none}
.m18::-webkit-scrollbar{display:none}
.m18 button{flex:none;height:36px;min-width:36px;border-radius:999px;border:0;background:var(--k);color:#fff;font:700 14px 'Saudi',sans-serif;opacity:.6;cursor:pointer;display:flex;align-items:center;gap:8px;padding:0 11px;white-space:nowrap}
.m18 button b{display:none;font:700 13.5px 'AlAwwal','Saudi',sans-serif}
.m18 button.on{opacity:1;box-shadow:0 4px 10px rgba(40,22,8,.25)}.m18 button.on b{display:inline}
"""
_T18JS = r"""
(function(){const T=__T__;
const nav=document.createElement('nav');nav.className='t18';
nav.innerHTML=T.map(x=>`<button data-id="${x.id}" style="--k:${x.k}" title="${x.t}"><i>${x.n}</i><b>${x.t}</b></button>`).join('');
const fit=()=>{const L=document.getElementById('book').getBoundingClientRect().left;nav.style.setProperty('--tw',Math.max(84,Math.min(190,L-58))+'px')};fit();addEventListener('resize',fit);
document.getElementById('book').appendChild(nav);
const m=document.createElement('div');m.className='m18';m.innerHTML=T.map(x=>`<button data-id="${x.id}" style="--k:${x.k}">${x.n}<b>${x.t}</b></button>`).join('');
const mt=document.getElementById('mtocb');mt.after(m);
document.querySelectorAll('.t18 button,.m18 button').forEach(b=>b.onclick=()=>{openCh(b.dataset.id,true);if(matchMedia('(max-width:860px)').matches)scrollTo(0,document.getElementById('mchap').offsetTop-10)});
let last;setInterval(()=>{if(cur===last)return;last=cur;document.querySelectorAll('.t18 button,.m18 button').forEach(b=>b.classList.toggle('on',b.dataset.id===cur));const a=m.querySelector('.on');if(a)a.scrollIntoView({inline:'center',block:'nearest'})},250);})();
"""
html = html.replace('</style>', _T18CSS + '</style>', 1)
html = html.replace('</body>', '<script>' + _T18JS.replace('__T__', json.dumps(_T18, ensure_ascii=False)) + '</script></body>', 1)
html = html.replace('</body>', '<template id="book-refs">' + ''.join(f'<a href="{r}"></a>' for r in _refs) + '</template></body>', 1)
os.remove(os.path.join(HERE, '_base.html'))
open(os.path.join(ROOT, 'intro-guide.html'), 'w', encoding='utf-8').write(html)
print('v2 ok', len(html))
