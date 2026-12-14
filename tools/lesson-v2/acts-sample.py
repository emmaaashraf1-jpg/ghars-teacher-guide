"""عيّنة تركيب الكلام على خلفيّات الأنشطة المولَّدة ← _new-acts.html. الإحداثيّات ببكسل الأصل 1448×1086."""
import html
W,H=1448,1086; B='assets/lesson-v2/act/base/'
def t(x,y,s,txt,rot=0,c=''): return f'<span style="left:{x/W*100:.2f}%;top:{y/H*100:.2f}%;font-size:{s}cqw'+(f';rotate:{rot}deg' if rot else '')+(f';color:{c}' if c else '')+f'">{txt}</span>'
def im(f,alt,inner): return f'<div class="im"><img src="{B}{f}.webp" alt="{alt}">{inner}</div>'
mark=lambda x,y,d:f'<svg viewBox="0 0 100 100" aria-hidden="true" style="left:{x/W*100:.2f}%;top:{y/H*100:.2f}%"><path d="{d}" fill="none" stroke="#FFFDF8" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SL=[1254,1043,832,621,410,197]; P=['بالله','بالملائكة','بالكتب','بالرسل','باليوم<br>الآخر','بالقدر']
A=[('قال رسولي · الله والملائكة','لوحة أركان الإيمان الستّة ورسالتا الاعتقاد',im('arkan-letters','لوحة أركان الإيمان الستّة ورسالتا الاعتقاد',
 ''.join(t(x,334,2.35,'الإيمانُ<br>'+p) for x,p in zip(SL,P))+t(1041,712,2.15,'وهو وحده<br>المستحقُّ للعبادة')+t(409,710,2.15,'خلقهم اللهُ من نورٍ<br>لا يعصونه'))),
('أحبّك ربّي · مقاطع الرحمة','شاشة عليها طائر وعُشّه، وبطاقة اسم الله الرحمن',im('screen','شاشة عليها طائر وعُشّه، وبطاقة اسم الله الرحمن',
 f'<img class="scr" src="assets/cards/mk-nest.jpg" alt="" style="left:{385/W*100:.2f}%;top:{364/H*100:.2f}%;width:{588/W*100:.2f}%;height:{394/H*100:.2f}%">'+t(1217,492,4.5,'الله<br>الرحمن',1))),
('أدب واقتداء · آداب الزيارة','بطاقة صح وبطاقة خطأ وعبارة من آداب الزيارة',im('right-wrong','بطاقة صح وبطاقة خطأ وعبارة من آداب الزيارة',
 mark(985,266,'M22 53 L42 73 L78 30')+mark(444,266,'M27 27 L73 73 M73 27 L27 73')+t(722,860,3.7,'أبدأ زيارتي<br>بتحية الإسلام')))] 
# ── الدفعة الثانية: سلال الحروف بالصور · الكراسي · كتابي المنير. كلّ آية طوبقت بنصّ المصحف (دلائل) 2026-12-14
def ph(x,y,w,name): return f'<img class="wd" src="assets/lesson-v2/words/{name}.webp" alt="" style="left:{x/W*100:.2f}%;top:{y/H*100:.2f}%;width:{w/W*100:.2f}%">'
def basket(L,ws,out): return im('letter-basket',f'سلّة حرف {L} وفيها صور كلماته',t(970,880,5.6,L)+''.join(ph(x,y,196,w) for x,y,w in zip((1098,857,1098,857),(393,393,638,638),ws))+''.join(ph(x,553,188,w) for x,w in zip((436,194),out)))
def chairs(a,b): return im('command-chairs','كراسي وبطاقتا أمرين متتاليين',t(1084,858,4.2,a)+t(362,858,4,b))
q=lambda x:f'<b class="qr">﴿{x}﴾</b>'
PY=(213,390,564,738,915)
def pairs(alt,rows): return im('five-pairs',alt,''.join(t(1014,y+(5 if '<br>' in a else 0),2.75 if '<br>' not in a else 2.2,q(a))+t(432,y,3 if '<br>' in m else 3.6,m) for y,(a,m) in zip(PY,rows)))
def board(alt,lines,cards,z=2.25): return im('surah-board',alt,t(722,124,2.3,'سورة النازعات')+t(722,366,z,'<b class="qr bd">'+'<br>'.join(lines)+'</b>')+''.join(t(x,y,3.6,c) for (x,y),c in zip(((1193,782),(1193,929),(724,782),(724,929),(252,782),(252,929)),cards)))
n=lambda k:' <i>'+''.join('٠١٢٣٤٥٦٧٨٩'[int(c)] for c in str(k))+'</i> '
A+=[('لساني عربي · حرف النون','',basket('ن','najm nakhla nahla namla'.split(),('sahn','farasha'))),
('لساني عربي · حرف الفاء','',basket('ف','fakiha farasha faras far'.split(),('nakhla','hut'))),
('لساني عربي · حرف الصاد','',basket('ص','sakhra sarukh saqr sahn'.split(),('namla','hadiqa'))),
('لساني عربي · حرف الحاء','',basket('ح','hadiqa hamama hisan hut'.split(),('najm','sakhra'))),
('لساني عربي · الأوامر المتتالية (النون · الفاء · الحاء)','',chairs('نجلس','نضع يدنا<br>على الأرض')),
('لساني عربي · الأوامر المتتالية (الراء · الصاد · الذال)','',chairs('نقف','نضع يدنا<br>فوق رأسنا')),
('كتابي المنير · الألفاظ المتكرّرة','',board('لوحة من سورة النازعات وبطاقات ألفاظ متكرّرة',
 ['فَإِذَا جَاءَتِ الطَّامَّةُ الْكُبْرَىٰ'+n(34),'يَوْمَ يَتَذَكَّرُ الْإِنسَانُ مَا سَعَىٰ'+n(35),'وَبُرِّزَتِ الْجَحِيمُ لِمَن يَرَىٰ'+n(36)+'فَأَمَّا مَن طَغَىٰ'+n(37),'وَآثَرَ الْحَيَاةَ الدُّنْيَا'+n(38)+'فَإِنَّ الْجَحِيمَ هِيَ الْمَأْوَىٰ'+n(39),'وَأَمَّا مَنْ خَافَ مَقَامَ رَبِّهِ وَنَهَى النَّفْسَ عَنِ الْهَوَىٰ'+n(40),'فَإِنَّ الْجَنَّةَ هِيَ الْمَأْوَىٰ'+n(41)],
 ['يوم','طغى','الجحيم','الكبرى','المأوى','المأوى'])),
('كتابي المنير · الألفاظ المتشابهة','',board('لوحة من سورة النازعات وأزواج ألفاظ متشابهة',
 ['وَالنَّازِعَاتِ غَرْقًا'+n(1)+'وَالنَّاشِطَاتِ نَشْطًا'+n(2),'وَالسَّابِحَاتِ سَبْحًا'+n(3)+'فَالسَّابِقَاتِ سَبْقًا'+n(4),'فَالْمُدَبِّرَاتِ أَمْرًا'+n(5)+'يَوْمَ تَرْجُفُ الرَّاجِفَةُ'+n(6)],
 ['الناشطات','نشطًا','السابحات','سبحًا','السابقات','سبقًا'],3.3)),
('كتابي المنير · الآيات ١–٥','',pairs('خمس آيات وأعمال الملائكة فيها',[('وَالنَّازِعَاتِ غَرْقًا','تنزع أرواح<br>الكفّار'),('وَالنَّاشِطَاتِ نَشْطًا','تسلّ أرواح<br>المؤمنين'),('وَالسَّابِحَاتِ سَبْحًا','تسبح'),('فَالسَّابِقَاتِ سَبْقًا','تسبق'),('فَالْمُدَبِّرَاتِ أَمْرًا','تدبّر')])),
('كتابي المنير · الآيات ٦–١٤','',pairs('خمس آيات ومعانيها المبسّطة',[('يَوْمَ تَرْجُفُ الرَّاجِفَةُ','تهتزّ الأرض'),('تَتْبَعُهَا الرَّادِفَةُ','نفخة ثانية'),('قُلُوبٌ يَوْمَئِذٍ وَاجِفَةٌ','قلوب خائفة'),('فَإِنَّمَا هِيَ زَجْرَةٌ وَاحِدَةٌ','صيحة واحدة'),('فَإِذَا هُم بِالسَّاهِرَةِ','أحياء<br>على الأرض')])),
('كتابي المنير · الآيات ٢٧–٣٢','',pairs('خمس آيات والمخلوقات المذكورة فيها',[('أَأَنتُمْ أَشَدُّ خَلْقًا<br>أَمِ السَّمَاءُ ۚ بَنَاهَا','السماء'),('وَأَغْطَشَ لَيْلَهَا<br>وَأَخْرَجَ ضُحَاهَا','الليل والنهار'),('وَالْأَرْضَ بَعْدَ<br>ذَٰلِكَ دَحَاهَا','الأرض'),('أَخْرَجَ مِنْهَا مَاءَهَا<br>وَمَرْعَاهَا','الماء والنبات'),('وَالْجِبَالَ أَرْسَاهَا','الجبال')])),
('كتابي المنير · فرز الفريقين','',im('two-baskets','سلّتا أهل الجنّة وأهل النار وبطاقات صفات',t(1046,431,3.6,'أهل الجنّة')+t(410,431,3.6,'أهل النار')+''.join(t(x,y,3.05,c) for (x,y),c in zip(((1135,710),(724,710),(314,710),(1135,914),(724,914),(314,914)),['يُطيع اللهَ','يطغى ويعصي','يصلّي','يُقدّم اللعبَ<br>على الصلاة','يخاف ربَّه<br>ويترك المعصية','يتّبع هواه']))))]
fig=''.join(f'<figure>{x}<figcaption>{a}</figcaption></figure>' for a,_,x in A)
open('_new-acts.html','w',encoding='utf-8',newline='\n').write(f'''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>صور الأنشطة بعد التركيب</title><link rel="stylesheet" href="assets/lesson-v2/print.css"><style>
main,.bar{{max-width:1180px}}.g{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,440px),1fr));gap:44px 32px;margin-bottom:96px}}figcaption{{margin-top:12px;font:700 21px/1.5 'AlAwwal'}}
.im{{position:relative;container-type:inline-size;border-radius:14px;overflow:hidden}}.im>img:first-child{{display:block;width:100%}}.im span,.im svg{{position:absolute;translate:-50% -50%}}.im span{{white-space:nowrap;text-align:center;font-family:'AlAwwal';font-weight:700;line-height:1.45}}.im svg{{width:19%}}.wd{{position:absolute;translate:-50% -50%;border-radius:.5cqw}}@font-face{{font-family:Amiri;src:url(assets/lesson-v2/Amiri.woff2)}}.qr{{font-family:Amiri;font-weight:400;font-size:1.22em;line-height:1.55}}.bd{{font-size:1.1em;line-height:1.75}}.bd i{{font-style:normal;font-size:.62em;color:#8A6A3A}}.scr{{position:absolute;object-fit:cover;border-radius:.5cqw}}
h2{{font:700 clamp(26px,3.4vw,36px)/1.4 'AlAwwal';margin-bottom:8px}}.sub{{color:var(--mut);margin-bottom:24px;max-width:38em}}article{{border-top:1px solid #DDD5CC;padding:24px 0}}h3{{font:700 23px/1.5 'AlAwwal'}}summary{{cursor:pointer;min-height:44px;color:var(--act);font-weight:700;margin-top:8px}}pre{{white-space:pre-wrap;font:15px/1.7 system-ui;background:#fff;border-radius:12px;padding:20px;text-align:left}}.cp{{margin-top:12px;min-height:44px;padding:0 20px;border:0;border-radius:10px;background:var(--act);color:#fff;font:700 16px 'Saudi';cursor:pointer}}</style></head><body>
<div class="bar"><h1>صور الأنشطة بعد التركيب</h1><p>خلفيّاتك الثماني وصور الكلمات، وفوقها كلام كلّ درس. الكلام نصّ حقيقيّ يتعدّل من غير توليد.</p></div><main><div class="g">{fig}</div></main></body></html>''')
