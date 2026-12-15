"""بطاقات «صح / خطأ» لنشاط «إجابة الدعوة وآداب الزيارة». تُشغَّل: python -X utf8 tools/lesson-v2/print_adab.py
العبارات من آداب الزيارة في ملفّ المعلمة، ونصّها معتمد 2026-12-15. الرسوم أدوات فقط، ولا يدلّ لونها على الجواب."""
import palette
r=next(s for s in palette.SUB if s[0]=='adab'); UNIT='أنا مؤمن · أدب واقتداء'
W,D,L,S='#E3C7A6','#8A5A36','#F6ECDF','#B98658'   # خشب · بنّيّ · كريميّ · ظلّ
g=lambda b:f'<svg viewBox="0 0 120 90" aria-hidden="true">{b}</svg>'
R=lambda x,y,w,h,c,q=2:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{q}" fill="{c}"/>'
floor=R(14,84,92,2.4,S,1.2)
ART=dict(
 door=g(R(36,6,48,79,D,3)+R(41,11,38,74,W,1)+R(46,17,28,24,L)+R(46,47,28,31,L)+f'<circle cx="74.5" cy="46" r="2.4" fill="{D}"/>'+floor),
 open=g(R(36,6,48,79,D,3)+R(41,11,38,74,L,1)+f'<path d="M79 11 104 20V88L79 85Z" fill="{W}"/><path d="M85 22 98 26V45L85 43Z M85 51 98 53V78L85 77Z" fill="{L}"/><circle cx="99.5" cy="50" r="2.2" fill="{D}"/>'+floor),
 salam=g(f'<path d="M14 8H106a8 8 0 0 1 8 8V58a8 8 0 0 1-8 8H50L34 82V66H14a8 8 0 0 1-8-8V16a8 8 0 0 1 8-8Z" fill="{W}"/><text x="60" y="44" text-anchor="middle" font-family="AlAwwal" font-weight="700" font-size="17.5" fill="#241C18">السلامُ عليكم</text>'),
 loud=g(f'<path d="M44 26H76a7 7 0 0 1 7 7V53a7 7 0 0 1-7 7H62L52 71V60H44a7 7 0 0 1-7-7V33a7 7 0 0 1 7-7Z" fill="{W}"/><g fill="none" stroke="{D}" stroke-width="4.4" stroke-linecap="round"><path d="M91 32q7 11 0 22M101 23q13 20 0 40M111 14q19 29 0 58M29 32q-7 11 0 22M19 23q-13 20 0 40M9 14q-19 29 0 58"/></g>').replace('0 0 120 90','-6 0 132 90'),
 chair=g(R(36,6,7,79,D,3)+R(77,50,7,35,D,3)+R(36,10,7,42,D)+R(40,14,6,34,W)+R(34,46,52,9,W,4)+R(36,40,48,8,S,4)+R(42,66,36,4,D)+floor),
 drawer=g(R(16,8,88,74,D,4)+R(21,13,78,19,W)+R(21,58,78,19,W)+R(21,35,78,20,'#4A2C18')+f'<path d="M27 39H93L101 47V66H19V47Z" fill="{L}"/>'+R(15,47,90,21,W)+''.join(f'<circle cx="60" cy="{y}" r="2.6" fill="{D}"/>' for y in(22.5,57.5,72))+R(22,82,8,5,D,1)+R(90,82,8,5,D,1)),
 clock=g(f'<circle cx="60" cy="45" r="39" fill="{D}"/><circle cx="60" cy="45" r="33" fill="{L}"/>'+''.join(f'<rect x="58.6" y="15" width="2.8" height="{6 if a%90==0 else 3.4}" rx="1.2" fill="{S}" transform="rotate({a} 60 45)"/>' for a in range(0,360,30))+f'<path d="M60 45V23M60 45 76 54" stroke="{D}" stroke-width="4" stroke-linecap="round"/><circle cx="60" cy="45" r="3.6" fill="{D}"/>'),
 dates=g(f'<ellipse cx="60" cy="66" rx="50" ry="15" fill="{S}"/><ellipse cx="60" cy="62" rx="50" ry="15" fill="{W}"/><ellipse cx="60" cy="61" rx="38" ry="10" fill="{L}"/>'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="11" ry="6.4" fill="{c}" transform="rotate({a} {x} {y})"/><path d="M{x-5} {y-2}q5-2.5 9 0" stroke="{W}" stroke-width="1.2" fill="none" stroke-linecap="round" transform="rotate({a} {x} {y})"/>' for x,y,a,c in((40,57,-18,'#5A3218'),(80,57,16,'#5A3218'),(60,60,0,'#6B3C1E'),(50,47,14,'#6B3C1E'),(71,47,-12,'#5A3218'),(60,37,4,'#6B3C1E')))))
A=[('أطرقُ البابَ برفق.',1,'door',''),('أدخلُ البيتَ دون أن أستأذن.',0,'open','نستأذنُ أوّلًا، وندخلُ إذا أُذن لنا.'),('أبدأُ زيارتي بتحيّة الإسلام.',1,'salam',''),('أرفعُ صوتي في بيت المضيف.',0,'loud','نخفضُ أصواتنا في بيوت الناس.'),
   ('أجلسُ حيث يُجلسني صاحبُ البيت.',1,'chair',''),('أفتحُ الأدراجَ وأنظرُ ما فيها.',0,'drawer','لا نتجسّسُ على أهل البيت ولا نفتّشُ في أغراضهم.'),('أُطيلُ الزيارةَ عند المضيف.',0,'clock','لا نُطيلُ حتى لا نُثقلَ على صاحب البيت.'),('أشكرُ صاحبَ البيت عند خروجي.',1,'dates','')]
N='١٢٣٤٥٦٧٨'
MARK=['<path d="M34 34 66 66M66 34 34 66"/>','<path d="M30 52 44 66 71 35"/>']
ic=lambda ok:f'<svg class="mk m{ok}" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="48"/>{MARK[ok]}</svg>'
T=['خطأ','صح']
p1='<div class="grid r2 pad">'+''.join(f'<article class="c">{ic(k)}<h2>{T[k]}</h2></article>' for k in(1,0,1,0))+'</div>'
p2='<div class="grid m4 say">'+''.join(f'<article class="c"><b class="no">{N[i]}</b>{ART[a]}<h2>{t}</h2></article>' for i,(t,_,a,_w) in enumerate(A))+'</div>'
p3=f'<header><img src="brand/logo-ghars.webp" alt="نادي غرس القيم"><p>{UNIT} · إجابة الدعوة وآداب الزيارة<br>ورقة المعلمة</p></header><h2>إجابات بطاقات «صح / خطأ»</h2><p class="ld">تقرأ المعلمةُ العبارة، ويرفع الطفلُ بطاقته، ثمّ تسأله: لماذا؟</p><ol class="key">'+''.join(f'<li><b class="no">{N[i]}</b><div>{t}{f"<small>{w}</small>" if w else ""}</div><span class="a{k}">{ic(k)}{T[k]}</span></li>' for i,(t,k,_a,w) in enumerate(A))+'</ol>'
CSS='''.pad .c{align-items:center;text-align:center;gap:calc(5*var(--u));padding:calc(8*var(--u))!important}.pad .c h2{margin:0;font-size:calc(22*var(--u));line-height:1.3}
.mk{display:block;width:calc(84*var(--u));height:auto;fill:none;stroke:#fff;stroke-width:9;stroke-linecap:round;stroke-linejoin:round}.mk circle{stroke:none}.m1 circle{fill:#5F8F4C}.m0 circle{fill:#B23A3C}
.say .c{align-items:center;text-align:center;justify-content:center;gap:calc(3*var(--u));padding:calc(5*var(--u)) calc(8*var(--u));border-bottom:calc(.3*var(--u)) dashed var(--cut)}.say .c:nth-last-child(-n+2){border-bottom:0}
.say .c svg{width:calc(52*var(--u));height:calc(39*var(--u));overflow:visible}.say .c h2{margin:0;font-size:calc(8.4*var(--u));line-height:1.5}
.no{font:700 calc(6.4*var(--u))/1 'AlAwwal';color:var(--act)}.say .no{position:absolute;top:calc(6*var(--u));inset-inline-start:calc(8*var(--u))}
.key{list-style:none;flex:1;display:flex;flex-direction:column;margin-top:calc(6*var(--u))}.key li{flex:1;display:flex;align-items:center;gap:calc(7*var(--u));border-top:calc(.3*var(--u)) solid #DDD5CC;font:700 calc(6.2*var(--u))/1.5 'AlAwwal'}
.key div{flex:1}.key small{display:block;font:400 calc(4.9*var(--u))/1.6 'Saudi';color:var(--mut)}.key span{display:flex;align-items:center;gap:calc(3*var(--u));width:calc(30*var(--u))}.key .mk{width:calc(10*var(--u));stroke-width:11}.a1{color:#3F6B2F}.a0{color:#9C2C2F}'''
h=f'''<!DOCTYPE html>
<html lang="ar" dir="rtl" style="--act:{r[5]};--leaf:{r[6]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>بطاقات «صح / خطأ» — آداب الزيارة · {UNIT}</title><link rel="icon" href="brand/logo-ghars.webp">
<link rel="stylesheet" href="assets/lesson-v2/print.css?v=12"><style>{CSS}</style></head><body>
<div class="bar"><h1>بطاقات <span style="white-space:nowrap">«صح / خطأ»</span> في آداب الزيارة</h1><p>{UNIT} · ثلاث أوراق: بطاقات يرفعها الأطفال (الورقة تكفي طفلين، فتُطبع بعددهم)، وبطاقات العبارات، وورقة الإجابات للمعلمة. تُقصّ البطاقات على الخطّ المتقطّع.</p><button class="go" onclick="print()">طباعة الأوراق</button></div>
<main><div class="a4"><div class="p">{p1}</div></div><div class="a4"><div class="p">{p2}</div></div><div class="a4"><div class="p w">{p3}</div></div></main></body></html>'''
open('amn-adab-lesson2-cards.html','w',encoding='utf-8',newline='\n').write(h)
