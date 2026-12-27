"""صفحات الطباعة لدروس «علّمني ربي» بالتصميم المعتمد (2026-12-14). تُشغَّل: python -X utf8 tools/lesson-v2/print.py
النصوص منقولة حرفيًّا من الصفحات السابقة (محفوظة في git)."""
import palette, math
V='12'; SUB='allamni'; N='١٢٣٤٥٦'
row=next(s for s in palette.SUB if s[0]==SUB)
ROOT=f'--act:{row[5]};--leaf:{row[6]}'
UNIT='أنا مؤمن · علّمني ربي'
def page(f,title,h1,p,btn,body,extra='',cls=''):
    t=f'''<!DOCTYPE html>
<html lang="ar" dir="rtl" style="{ROOT}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><link rel="icon" href="brand/logo-ghars.webp">
<link rel="stylesheet" href="assets/lesson-v2/print.css?v={V}"></head><body>
<div class="bar"><h1>{h1}</h1><p>{p}</p>{extra}<button class="go" onclick="print()">{btn}</button></div>
<main><div class="a4"><div class="p {cls}">{body}</div></div></main></body></html>'''
    open(f,'w',encoding='utf-8',newline='\n').write(t)
dots=lambda i:'<i class="dots" aria-hidden="true">'+''.join('<b class="on"></b>' if j==i else '<b></b>' for j in range(6))+'</i>'
R=['الإيمانُ بالله','الإيمانُ بالملائكة','الإيمانُ بالكتب','الإيمانُ بالرسل','الإيمانُ باليوم الآخر','الإيمانُ بالقدر']
FULL=R[:5]+['الإيمانُ بالقدر خيرِه وشرِّه']
O=['الأوّل','الثاني','الثالث','الرابع','الخامس','السادس']
page('amn-allamni-lesson1-cards.html',f'بطاقات أركان الإيمان الستّة · {UNIT}','بطاقات أركان الإيمان الستّة',
 f'{UNIT} · بطاقات العرض والمراجعة — بطاقاتُ أركان الإيمان الستّة — تعرضها المعلمة ويرفعها الطفلُ في لعبة المراجعة. اطبعيها ثمّ قُصّيها على الخطّ المتقطّع.','طباعة البطاقات',
 '<div class="grid">'+''.join(f'<article class="c"><span class="n">{N[i]}</span><h2><small>الركن {O[i]}</small>{x}</h2>{dots(i)}</article>' for i,x in enumerate(FULL))+'</div>',
 '<p class="ay">﴿آمَنَ الرَّسُولُ بِمَا أُنزِلَ إِلَيْهِ مِن رَّبِّهِ وَالْمُؤْمِنُونَ ۚ كُلٌّ آمَنَ بِاللَّهِ وَمَلَائِكَتِهِ وَكُتُبِهِ وَرُسُلِهِ﴾ <small>[البقرة ٢٨٥]</small></p>')
page('amn-allamni-lesson1-arkan-cards.html',f'بطاقات ترتيب أركان الإيمان الستّة · {UNIT}','بطاقات ترتيب أركان الإيمان الستّة',
 f'{UNIT} · بطاقات ترتيب ولعب — تُقصّ وتُخلط؛ يرتّبها الطفلُ من ١ إلى ٦ في لعبة الكرة/الترتيب، ويذكر عند كلِّ بطاقةٍ ركنَها.','طباعة البطاقات',
 '<div class="grid">'+''.join(f'<article class="c"><span class="n">{N[i]}</span><h2>{x}</h2></article>' for i,x in enumerate(R))+'</div>',
 '<p>عددُ أركان الإيمان ستّة — نعدّها بأصابعنا.</p>','play')
def sheet(f,corner,name,lead,body,les='الإيمان بالله'):
    page(f,f'ورقة طباعة — {corner} · {name} · {UNIT}',name,f'{UNIT} · {les} · {corner}','طباعة الورقة',
     f'<header><img src="brand/logo-ghars.webp" alt="نادي غرس القيم"><p>{UNIT} · {les}<br>{corner}</p><div class="nm">الاسم: ..............................<br>التاريخ: ..... / .....</div></header><h2>{name}</h2><p class="ld">{lead}</p>{body}','','w')
sheet('amn-print-a1a.html','ركن أكتشف ما حولي','التفكّر في خلق الله','انظرْ حولك إلى بديع خلق الله وتعجّبْ من إتقانه، ثمّ أجبْ وارسمْ.',
 '<ul class="qs"><li>ما أجملُ مخلوقٍ رأيتَه اليوم؟</li><li>من الذي خلقه وأتقن صنعه؟ ( الله )</li><li>ماذا تقول حين ترى بديعَ خلق الله؟ ( سبحان الله )</li></ul><div class="dr">ارسمْ هنا</div>')
sheet('amn-print-a1b.html','ركن أقرأ لأتعلّم','ترتيب أركان الإيمان','قُصَّ بطاقاتِ الأركان في الأسفل، ثمّ ألصقها في الخانات مرتّبةً من ١ إلى ٦.',
 '<div class="sl">'+''.join(f'<div class="s"><span>{x}</span></div>' for x in N)+'</div><p class="cl">قُصَّ البطاقاتِ وألصقها مرتّبة</p><div class="tl">'+''.join(f'<div class="t">{FULL[i]}</div>' for i in(3,0,5,2,4,1))+'</div>')
# الدرس الثاني: الملَك وعمله. شكل الوصلة عند خطّ القصّ يختلف في كلّ زوج، فيتحقّق الطفل من مطابقته بنفسه
M2=[('جبريل','الوحي'),('ميكائيل','المطر والنبات'),('إسرافيل','النفخ في الصور')]; L2='الإيمان بالملائكة'
page('amn-allamni-lesson2-cards.html',f'بطاقات — الملائكة وأعمالهم · {UNIT}','بطاقات الملائكة وأعمالهم',
 f'{UNIT} · بطاقات مطابقة — يطابق الطفلُ اسمَ الملَك بعمله (النصف والنصف). اطبعيها وقُصّيها.','طباعة البطاقات',
 '<div class="grid">'+''.join(f'<article class="c k{i}"><h2><small>{k}</small>{t}</h2></article>' for i,m in enumerate(M2) for k,t in zip(('ملَك','عملُه'),m))+'</div>',cls='half')
sheet('amn-allamni-lesson2-print-a.html','ركن أقرأ لأتعلّم','مطابقة الملائكة وأعمالها','صِلْ بخطٍّ بين اسم الملَك وعمله الذي وكّله الله به.',
 '<div class="mt">'+''.join(f'<div><h3>{h}</h3>'+''.join(f'<p>{x}</p>' for x in c)+'</div>' for h,c in(('الملَك',[m[0] for m in M2]),('عملُه',[M2[i][1] for i in(2,0,1)])))+'</div>',L2)
sheet('amn-allamni-lesson2-print-b.html','ركن أكتشف ما حولي','نعمة المطر والنبات','تفكّرْ في المطرِ والنباتِ من حولك، ثمّ أجبْ وارسمْ ما تشاهده.',
 '<ul class="qs"><li>من الذي أنزل المطر؟ ( الله )</li><li>ماذا ينبت بعد نزول المطر؟</li><li>أيُّ ملَكٍ وكّله الله بالمطر والنبات؟ ( ميكائيل )</li></ul><div class="dr">ارسمْ هنا</div>',L2)

# ---------- الدروس ٣–٩ ومراجعة المنتصف
def cards(n,h,p,items,extra='',cls='',name=None):
    """items: (سطر صغير، الكلمة). الخانة الفارغة في صفحة الخمس بطاقات تحمل الشعار"""
    g=''.join(f'<article class="c k{i//2}"><h2><small>{k}</small>{t}</h2></article>' for i,(k,t) in enumerate(items))
    if len(items)%2: g+='<div class="c e"><img src="brand/logo-ghars.webp" alt=""></div>'
    page(f'amn-{SUB}-lesson{n}-cards.html',f'بطاقات — {name or h} · {UNIT}','بطاقات '+h,f'{UNIT} · {p}','طباعة البطاقات',f'<div class="grid{" r4" if len(items)>6 else " r2" if len(items)<5 else ""}">{g}</div>',extra and (extra if extra[0]=='<' else f'<p>{extra}</p>'),cls)
def star(x,y,q):
    k=lambda a,d:f'{x+d*math.cos(a):.2f} {y+d*math.sin(a):.2f}'
    return 'M'+'L'.join(k(math.pi/8*i,q if i%2==0 else q*.765) for i in range(16))+'Z'
def svg(h,b): return f'<svg class="ink" viewBox="0 0 180 {h}" aria-hidden="true">{b}</svg>'
def word(t,x,y,z): return f'<text x="{x}" y="{y}" font-size="{z}">{t}</text>'
def big(t,y,z):
    """الكلام مفرّغ ليلوّنه الطفل؛ | تفصل السطرين"""
    L=t.split('|')
    return ''.join(word(l,90,y+(i-(len(L)-1)/2)*z*1.5,z) for i,l in enumerate(L))
def frame(t,z=25,H=176):
    nx,ny=10,10; sx=(180-18)/(nx-1); sy=(H-18)/(ny-1); d=''
    for i in range(nx):
        for j in range(ny):
            if i in(0,nx-1) or j in(0,ny-1): d+=star(9+i*sx,9+j*sy,7.6)
    return svg(H,f'<path d="{d}"/><rect x="21" y="21" width="138" height="{H-42}" rx="4"/>'+big(t,H/2+z*.3,z))
BASKET='<path d="M18 40H162M14 30h152a4 4 0 0 1 4 4v8a4 4 0 0 1-4 4H14a4 4 0 0 1-4-4v-8a4 4 0 0 1 4-4ZM17 46l12 {b}a10 10 0 0 0 10 8h102a10 10 0 0 0 10-8L163 46M48 30C50 -6 130 -6 132 30M57 30C60 6 120 6 123 30"/>'
CHEST='<path d="M12 46V28A18 18 0 0 1 30 10H150A18 18 0 0 1 168 28V46ZM12 46H168V{b}a6 6 0 0 1-6 6H18a6 6 0 0 1-6-6ZM32 10V46M148 10V46M81 38h18v14a4 4 0 0 1-4 4H85a4 4 0 0 1-4-4Z"/>'
def decor(f,name,lead,les,art):
    sheet(f,'ركن فنوني الجميلة',name,lead,f'<div class="art">{art}</div><p class="cl">لوّنْ وزيّنْ</p>',les)
def into(f,name,lead,les,art,label,items):
    """الطفل يلصق داخل السلّة أو الصندوق؛ الرسم خلفيّة والمساحة فارغة"""
    sheet(f,'ركن أقرأ لأتعلّم',name,lead,f'<div class="art in">{art}<b>{label}</b></div><p class="cl">قُصَّ البطاقاتِ وألصقها داخل السلّة</p><div class="tl six">'+''.join(f'<div class="t">{x}</div>' for x in items)+'</div>',les)
A=lambda n,x:f'amn-allamni-{n}-print-{x}.html'
# ٣
B3=[('القرآن','محمد ﷺ'),('التوراة','موسى'),('الإنجيل','عيسى')]; les='الإيمان بالكتب'
cards(3,'الكتبُ وأنبياؤها','بطاقات مطابقة — يطابق الطفلُ الكتابَ بنبيّه (ويُركَّز مع الروضة على القرآن). اطبعيها وقُصّيها.',[(k,t) for m in B3 for k,t in zip(('كتاب','نبيُّه'),m)],cls='half')
sheet(A('lesson3','a'),'ركن أقرأ لأتعلّم','تعظيم المصحف','القرآنُ كلامُ الله، نعظّمه ونتأدّب معه. ضعْ ✓ أمام الأدب الصحيح.',
 '<ul class="ck">'+''.join(f'<li>{x}</li>' for x in('أمسكُ المصحفَ على طهارة','أضعه في مكانٍ عالٍ نظيف','أنصتُ لتلاوته باحترام','لا أضع عليه شيئًا'))+'</ul>',les)
decor(A('lesson3','b'),'تزيين حامل المصحف','لوّنْ وزيّنْ إطارَ حامل المصحف بألوانٍ جميلة تعظيمًا لكلام الله.',les,frame('القرآنُ|كلامُ الله',34))
# ٤
P4=['نوح','إبراهيم','موسى','عيسى','محمد ﷺ']; les='الإيمان بالرسل'
cards(4,'أولو العزم من الرسل','بطاقات ترتيب — يرتّبها الطفلُ من أوّلهم نوحٍ إلى خاتمهم محمدٍ ﷺ.',list(zip(('الأوّل','ثمّ','ثمّ','ثمّ','الخاتم'),P4)),'أولو العزم خمسةٌ من الرسل.','mid')
sheet(A('lesson4','a'),'ركن أقرأ لأتعلّم','ترتيب أولي العزم','قُصَّ بطاقاتِ الأنبياء، ثمّ ألصقها مرتّبةً من أوّلهم نوحٍ إلى خاتمهم محمدٍ ﷺ.',
 '<div class="sl v5">'+''.join(f'<div class="s"><span>{x}</span></div>' for x in N[:5])+'</div><p class="cl">قُصَّ البطاقاتِ وألصقها مرتّبة</p><div class="tl v5">'+''.join(f'<div class="t">{P4[i]}</div>' for i in(3,0,4,2,1))+'</div>',les)
decor(A('lesson4','b'),'تزيين بطاقة خاتم النبيّين','لوّنْ وزيّنْ هذه البطاقةَ محبّةً للنبيّ ﷺ واقتداءً به.',les,frame('محمدٌ|رسولُ اللهِ ﷺ',29))
# ٥
P5=['إماطة الأذى','صدقة','مساعدة','كلمة طيّبة','ذِكر الله']; les='الإيمان باليوم الآخر'
cards(5,'أعمالٌ تُدخل الجنّة','بطاقات فرز — يفرزها الطفلُ في سلّة «يُحبّها الله» ليفوزَ بالجنّة.',[('عمل',x) for x in P5],cls='mid')
into(A('lesson5','a'),'فرز الأعمال الصالحة','قُصَّ بطاقاتِ الأعمال، وألصقها في سلّة «يُحبّها الله» لتفوزَ بالجنّة.',les,svg(128,BASKET.format(b=70)),'يُحبّها الله',P5)
path=[(150,170),(115,175),(80,171),(47,159),(27,136),(50,115),(84,112),(118,108),(148,93),(122,76),(92,70)]
decor(A('lesson5','b'),'تلوين درب الفوز بالجنّة','لوّنْ خطواتِ الدرب خطوةً خطوة؛ كلُّ عملٍ صالحٍ يقرّبك من الجنّة.',les,
 svg(187,''.join(f'<ellipse cx="{x}" cy="{y}" rx="{15.5-i*.3:.1f}" ry="{11-i*.25:.1f}" transform="rotate({(-8,3,9,22,-14,-12,0,-6,-24,14,4)[i]} {x} {y})"/>' for i,(x,y) in enumerate(path))+big('دربُ الفوز|بالجنّة',36,20)))
# ٦
P6=['صلاة','صدقة','برّ الوالدين','صدق','رحمة']; les='نعيم الجنّة'
cards(6,'أعمالٌ تُوصّلني إلى الجنّة','بطاقات جمع الحسنات — يجمعها الطفلُ في «كنز الحسنات» ليفوزَ بالجنّة.',[('عمل',x) for x in P6],cls='mid')
into(A('lesson6','a'),'جمع الحسنات','قُصَّ بطاقاتِ الأعمال، واجمعها في «كنز الحسنات» لتفوزَ بنعيم الجنّة.',les,svg(128,CHEST.format(b=118)),'كنزُ الحسنات',P6)
chest=svg(172,CHEST.format(b=160)+f'<path d="{"".join(star(x,28,8) for x in(45,64,116,135))}{"".join(star(x,y,9) for y in(66,150) for x in(24,46,68,90,112,134,156) if not(y==66 and x==90))}"/>'+word('كنزُ الحسنات',90,118,27))
decor(A('lesson6','b'),'تزيين صندوق كنز الحسنات','لوّنْ وزيّنْ صندوقَ الحسنات؛ كلّما عملتَ خيرًا امتلأ صندوقُك.',les,chest)
# ٧
P7=['نزل المطر','مرضتُ قليلًا','تأجّلت الرحلة','غاب صديقي','انكسرت لُعبتي']; les='الإيمان بالقدر'
cards(7,'قدّرها اللهُ… فأرضى','بطاقات مواقف — يختار الطفلُ لكلّ موقفٍ استجابةَ الرضا والصبر.',[('موقف',x) for x in P7],'قدّرها اللهُ فأرضى وأصبر.','mid')
into(A('lesson7','a'),'فرز مواقف الرضا','قُصَّ بطاقاتِ المواقف، وضعها في سلّة «أرضى بقدر الله» وقلْ: قدّرها اللهُ فأرضى.',les,svg(128,BASKET.format(b=70)),'أرضى بقدر الله',P7)
weave=''.join(f'M{17+(y-46)/9.3:.1f} {y}H{163-(y-46)/9.3:.1f}' for y in(62,78,132,148))+''.join(f'M{x} {a}V{a+16}' for a,o in((46,0),(62,9),(132,0),(148,9)) for x in range(36+o,150,18))
decor(A('lesson7','b'),'تزيين سلّة الرضا','لوّنْ وزيّنْ سلّةَ «أرضى بقدر الله» بألوانٍ جميلةٍ هادئة.',les,svg(174,BASKET.format(b=112)+f'<path d="{weave}"/>'+word('أرضى بقدرِ الله',90,113,24)))
# ٨
P8=[('نزل المطر','نبت الزرع'),('شربتُ الدواء','شُفيت'),('تأجّلت الرحلة','سلِمنا'),('نمتُ مبكّرًا','قوِيت'),('صبرتُ','أُجرت')]; les='كلُّ ما كتبه الله خير'
cards(8,'لعلّه خير','بطاقات مطابقة — يُطابق الطفلُ أمرًا كرِهه بالخير الذي ظهر فيه.',[(k,t) for m in P8[:4] for k,t in zip(('كرهناه','الخير فيه'),m)],'كلُّ ما كتبه اللهُ خير.','half')
sheet(A('lesson8','a'),'ركن أقرأ لأتعلّم','مطابقة «لعلّه خير»','صِلْ بخطٍّ بين الأمر الذي كرهناه والخير الذي ظهر فيه.',
 '<div class="mt m5">'+''.join(f'<div><h3>{h}</h3>'+''.join(f'<p>{x}</p>' for x in c)+'</div>' for h,c in(('كرهناه',[m[0] for m in P8]),('الخيرُ فيه',[P8[i][1] for i in(2,4,0,1,3)])))+'</div>',les)
decor(A('lesson8','b'),'تلوين لوحة «لعلّه خير»','لوّنْ وزيّنْ هذه اللوحةَ، وتذكّرْ أنّ كلَّ ما كتبه اللهُ خير.',les,frame('لعلّه خير',40))
# المراجعتان
for f,les,lead in((A('lesson9','b'),'مراجعة أركان الإيمان الستّة','لوّنْ كلَّ خانةٍ من خانات أركان الإيمان الستّة، واذكرْ ركنَها.'),(A('midreview','b'),'مراجعة المنتصف','لوّنْ خاناتِ الأركان التي تعلّمناها، واذكرْ كلَّ ركن.')):
    sheet(f,'ركن فنوني الجميلة','لوحة أركان الإيمان',lead,'<div class="sx">'+''.join(f'<div><svg viewBox="0 0 60 40" aria-hidden="true">{word(N[i],30,31,36)}</svg><p>{R[i]}</p></div>' for i in range(6))+'</div>',les)
# ---------- قال رسولي
SUB='rasuli'; row=next(s for s in palette.SUB if s[0]==SUB); ROOT=f'--act:{row[5]};--leaf:{row[6]}'; UNIT='أنا مؤمن · قال رسولي'
pair=lambda k,v,P:[(a,t) for m in P for a,t in zip((k,v),m)]
cards(1,'علومُ حديث مراتب الدين','بطاقات مطابقة — يطابق الطفلُ كلَّ علمٍ ببطاقته (المتن · المصنّف · الراوي).',pair('علم','تعريفه',[('المتن','نصُّ الحديث'),('المصنّف','الإمام مسلم'),('الراوي','عمرُ بن الخطّاب رضي الله عنه')]),'حديثُ جبريل في مراتب الدين — رواه مسلم.','half')
# صفحةٌ ثانية: بطاقات معلومات الراوي لرفّ الكتب، من نصّ اللقاء، بالكلمات بلا تصوير
_f='amn-rasuli-lesson1-cards.html'; _h=open(_f,encoding='utf-8').read()
_h=_h.replace('</p><button','</p><p>وفي الصفحة الثانية بطاقاتُ معلومات الراوي عمر بن الخطاب رضي الله عنه، توضع على رفّ الكتب.</p><button').replace('</main>','<div class="a4"><div class="p mid"><div class="grid">'+''.join(f'<article class="c"><h2><small>{a}</small>{b}</h2></article>' for a,b in(('اسمه','عمرُ بن الخطّاب رضي الله عنه'),('لقبه','الفاروق'),('صحبته','صاحبُ النبيّ ﷺ'),('خلافته','ثاني الخلفاء الراشدين'),('بشارته','من العشرة المبشّرين بالجنّة'),('محبّته','كان النبيُّ ﷺ يحبُّه')))+'</div></div></div></main>')
open(_f,'w',encoding='utf-8',newline='\n').write(_h)
for n,h,p,P in((2,'بالله والملائكة','يطابق الطفلُ كلَّ ركنٍ باعتقاده الصحيح.',[('بالله','هو الربُّ الخالقُ المعبودُ وحده'),('بالملائكة','خلقٌ من نورٍ يعبدون الله ولا يَعصونه')]),
 (3,'بالكتب والرسل','يضع الطفلُ مصباحَ الاعتقاد المناسب لكلِّ ركن.',[('بالكتب','أنزلها اللهُ هدًى، وآخرُها القرآن'),('بالرسل','أرسلهم اللهُ مبشِّرين ومنذِرين، وخاتمُهم محمد ﷺ')]),
 (4,'باليوم الآخر والقدر','يضع الطفلُ لؤلؤةَ الاعتقاد في صدفة ركنِها.',[('باليوم الآخر','يومُ البعث والحساب والجزاء'),('بالقدر','خيرُه وشرُّه من الله بحكمته، ونرضى ونعمل')])):
    cards(n,'اعتقادُ الإيمان '+h,'بطاقات مطابقة — '+p,pair('الركن','اعتقاده',[('الإيمانُ '+a,b) for a,b in P]),cls='half')
SUB='ohb'; row=next(s for s in palette.SUB if s[0]==SUB); ROOT=f'--act:{row[5]};--leaf:{row[6]}'; UNIT='أنا مؤمن · أحبّك ربّي'
for n,h,p,k,P,x in((1,'آثارُ رحمة الله','بطاقات مشاهد — يعرض الطفلُ البطاقةَ ويقول عند كلٍّ: «من رحمة الله الرحمن».','رحمة',('المطر','الليل والنهار','الطعام','الوالدان','القرآن','رحمةُ الحيوان بصغيره'),'<p class="ay">﴿وَرَحْمَتِي وَسِعَتْ كُلَّ شَيْءٍ﴾ <small>[الأعراف ١٥٦]</small></p>'),
 (2,'مظاهرُ رحمة الله','بطاقات تفكّر — يتفكّر الطفلُ في كلِّ مظهرٍ ويحمد الله الرحمن عليه.','مظهر',('الشمسُ تُدفّئنا','الماءُ يَروينا','الأمُّ تَرحمنا','الطعامُ يغذّينا','النومُ يُريحنا','الشفاءُ بعد المرض'),''),
 (3,'رحمةُ الله الواسعة','بطاقات مشاهد — يربط الطفلُ كلَّ مشهدٍ برحمة الله، ويذكر تسخيرَ البحر والسفن.','مشهد',('البحرُ المسخَّر','السفينةُ تحملنا','المطرُ ينزل','السحابُ يُظلّل','النهرُ يجري','السمكُ رزق'),''),
 (4,'أعمالُ الرحمة','بطاقات اختيار — يختار الطفلُ عملًا يرحم به غيرَه، فينال به رحمةَ الله.','عمل',('يُطعم محتاجًا','يرفُق بحيوان','يساعد صغيرًا','يسقي عطشان','يرحم كبيرًا','يبتسم في وجه أخيه'),'«الرَّاحِمونَ يَرحمُهم الرَّحمن» (رواه الترمذي (١٩٢٤))')):
    cards(n,h,p,[(k,t) for t in P],x)
# ---------- كتابي المنير: النصوص تُقرأ من src/cards (الأصل)، وكلّ بطاقتين متطابقتين متجاورتان ولهما نصفا شكلٍ واحد
import re
SUB='kitabi'; row=next(s for s in palette.SUB if s[0]==SUB); ROOT=f'--act:{row[5]};--leaf:{row[6]}'; UNIT='أنا مؤمن · كتابي المنير'
def kitabi(n,kind,labels,per):
    f=f'amn-kitabi-lesson{n}-{kind}-cards.html'; s=open('tools/lesson-v2/src/cards/'+f,encoding='utf-8').read(); s=s[s.index('<body>'):]
    h1,p=re.search(r'<h1>(.*?)</h1><p>(.*?)</p>',s).groups()
    A,B=[re.findall(r'<div class="pc[^"]*">(.*?)</div>(?=\s*(?:<div class="pc|</div>))',g,re.S) for g in re.split(r'<div class="sec">',s)[1:]]
    assert len(A)==len(B)
    def inn(x,lab):
        w=re.search(r'class="w">([^<]*)',x); note=re.search(r'class="n">([^<]*)',x); sm=re.search(r'<small>([^<]*)</small>',x); t=w[1] if w else re.sub(r'\s*<small>.*','',x).strip()
        ay=bool(w) or '﴿' in t
        tail=f'<em>{note[1] if note else sm[1]}</em>' if note or sm else ''
        return f'<h2{" class=ay" if ay else ""}>{f"<small>{lab}</small>" if lab else ""}{t}{tail}</h2>',max(len(re.sub(r'[\u064B-\u0670]','',t)),1)
    pages=[]
    for k in range(0,len(A),per):
        g=''
        for i in range(k,min(k+per,len(A))):
            for x,lab in((A[i],labels[0]),(B[i],labels[1])):
                h,z=inn(x,lab); g+=f'<article class="c k{i}{" lg" if z>34 else ""}">{h}</article>'
        if len(A)-k<per: g+='<div class="c e"><img src="brand/logo-ghars.webp" alt=""></div><div class="c e"></div>'*(per-len(A)+k)
        pages.append(f'<div class="grid m{per}">{g}</div>')
    page(f,f'{h1} · {UNIT}',h1,p,'طباعة البطاقات','</div></div><div class="a4"><div class="p half mt2">'.join(pages),cls='half mt2')
kitabi(2,'words',('اللفظ',''),4); kitabi(3,'words',('المجموعة الأولى','المجموعة الثانية (المتشابهة)'),4)
kitabi(4,'match',('الآية','عملها'),5); kitabi(5,'match',('الآية','معناها'),5); kitabi(6,'match',('الآية','معناها'),3)
kitabi(7,'match',('الآية','المخلوق'),3); kitabi(8,'match',('الآية','معناها'),5); kitabi(9,'match',('الآية','معناها'),5); kitabi(10,'match',('المحطّة','موضوعها'),3)
# علوم السورة: لوحة العرض، ثمّ كلّ عنوان وجوابه، وكلّ بطاقة ورقة A4 بالعرض
f='surah-ulum-naziat-cards.html'; s=open('tools/lesson-v2/src/cards/'+f,encoding='utf-8').read(); s=s[s.index('<body>'):]
h1=re.search(r'<h1>(.*?)</h1>',s)[1]; p=re.search(r'<p>(.*?)</p>',s)[1]; hint=re.search(r'<div class="hint">(.*?)</div>',s)[1]
board=s[s.index('<div class="bc-top">'):s.index('<div class="sec"><b>٢)')].rstrip().removesuffix('</div>').replace('<div class="bc-quote">”</div>','')
T,A=[re.findall(r'<div class="mcard '+c+r'"><div class="b">(.*?)</div><div class="cap">(.*?)</div>',s) for c in('title','ans')]
assert len(T)==len(A)==4
board=board.replace('class="t"','class="vt"').replace('class="a"','class="va"')
card=lambda i,c,x:f'<div class="a4"><div class="p ls q q{i} {c}"><h2{" class=num" if x[0]=="٤٦" else " class=w2" if " " in x[0] else ""}><small>{x[1]}</small>{x[0]}</h2></div></div>'
page(f,f'{h1} · {UNIT}',h1,p,'طباعة البطاقات',board+'</div></div><div class="two"><div>'+''.join(card(i,'tt',T[i])+card(i,'an',A[i]) for i in range(4)),f'<p>{hint}</p><style>@page{{size:A4 landscape!important}}</style>','ls bd')
print('تمّت صفحات الطباعة')
