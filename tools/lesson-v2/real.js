/* أدوات الصفحة الحقيقيّة: حجم الخطّ، ورقة اليوم، تكبير الصور، وضبط الظهور داخل صفحة الوحدة */
(function(){
 var root=document.documentElement,sh=document.querySelector('.shell'),pn=document.getElementById('panels'),EM=root.classList.contains('embed');
 /* حجم الخطّ: المفتاح نفسه في بقيّة الدروس، فاختيار المعلمة ينتقل معها */
 var KEY='ghars-lesson-zoom',S=[.9,1,1.1,1.2,1.3],i=1;try{var k=S.indexOf(parseFloat(localStorage.getItem(KEY)));if(k>=0)i=k}catch(e){}
 var t=document.createElement('div');t.className='ltools';
 t.innerHTML='<div class="lzoom" role="group" aria-label="حجم الخطّ"><span>حجم الخطّ</span><button type="button" aria-label="تصغير الخطّ">−</button><output aria-live="polite"></output><button type="button" aria-label="تكبير الخطّ">+</button></div><button type="button" class="day">ورقة اليوم للطباعة</button>';
 pn.before(t);var b=t.querySelectorAll('.lzoom button'),o=t.querySelector('output');
 function ap(save){sh.style.zoom=S[i]===1?'':S[i];sh.style.setProperty('--z',S[i]);o.textContent=Math.round(S[i]*100).toLocaleString('ar-EG',{useGrouping:false})+'٪';b[0].disabled=!i;b[1].disabled=i===S.length-1;
  if(save){try{localStorage.setItem(KEY,S[i])}catch(e){}dispatchEvent(new Event('resize'))}}
 b[0].onclick=function(){if(i){i--;ap(1)}};b[1].onclick=function(){if(i<S.length-1){i++;ap(1)}};ap();
 /* ورقة اليوم: سؤال التركيز وجوهر اللقاء وورقة التدريس السريعة والتغذية الراجعة */
 t.querySelector('.day').onclick=function(){var on=document.querySelector('.panel.on'),was=on&&on.id;
  if(was!=='p1')window.ghShow('p1',false);
  setTimeout(function(){root.classList.add('pr-day');
   addEventListener('afterprint',function f(){removeEventListener('afterprint',f);root.classList.remove('pr-day');if(was&&was!=='p1')window.ghShow(was,false)});print()},was==='p1'?0:400)};
 /* تكبير الصور بضغطة */
 var ims=document.querySelectorAll('.gitem img,.step-media img,.actful-impl img');
 if(ims.length&&window.HTMLDialogElement&&!EM){var d=document.createElement('dialog');d.className='lbox';d.innerHTML='<img alt=""><button type="button" aria-label="إغلاق">×</button>';document.body.appendChild(d);d.onclick=function(){d.close()};
  ims.forEach(function(m){m.classList.add('lzimg');m.tabIndex=0;m.setAttribute('role','button');
   function op(){var w=m.closest('.actim'),x=(w||m).cloneNode(true),i=w?x.querySelector('img'):x;i.className='';i.removeAttribute('role');i.removeAttribute('tabindex');i.loading='eager';d.firstChild.replaceWith(x);d.showModal()}
   m.addEventListener('click',op);m.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();op()}})})}
 /* بطاقة علوم السورة تُكبَّر مثل الصور */
 var um=document.querySelector('.gitem-ulum .imgwrap'),uc=document.getElementById('ulumFlowCard');
 if(um&&uc&&d){um.tabIndex=0;um.setAttribute('role','button');um.setAttribute('aria-label','تكبير بطاقة علوم السورة');
  var uo=function(){var x=uc.cloneNode(true);x.removeAttribute('id');d.firstChild.replaceWith(x);d.showModal()};
  um.addEventListener('click',uo);um.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();uo()}})}
 /* التاريخ الهجريّ في تهيئة اليوم: المفتاح نفسه، ويُضبط يومين بحدّ أقصى */
 var hd=document.getElementById('kitabi-hijri-date');
 if(hd){var HK='gqKitabiHijriOffset',off=function(){try{return parseInt(localStorage.getItem(HK)||'0',10)||0}catch(e){return 0}},
  show=function(){var n=off(),x=new Date(),o={weekday:'long',day:'numeric',month:'long',year:'numeric'};x.setDate(x.getDate()+n);
   var s;['ar-SA-u-ca-islamic-umalqura','ar-SA-u-ca-islamic','ar-EG-u-ca-islamic'].some(function(c){try{s=new Intl.DateTimeFormat(c,o).format(x);return true}catch(e){}});
   hd.textContent=s||x.toLocaleDateString('ar-EG',o);
   var t=n.toLocaleString('ar-EG',{signDisplay:'always'});
   document.getElementById('kitabi-hijri-status').textContent=n?t:'';
   document.getElementById('kitabi-hijri-sub').textContent=n?'تم ضبط التاريخ '+t+' يوم حسب تقويم المركز.':'تاريخ اليوم الهجري بحسب تقويم المتصفح. راجعيه مع تقويم المركز عند الحاجة.'},
  put=function(n){try{localStorage.setItem(HK,Math.max(-2,Math.min(2,n)))}catch(e){}show()};
  window.kitabiAdjustHijri=function(k){put(off()+k)};window.kitabiResetHijri=function(){put(0)};show()}
 /* الإطار يتبع طول التبويب المفتوح صعودًا وهبوطًا */
 if(EM){var fit=function(){try{var f=window.frameElement,h=Math.ceil(document.body.getBoundingClientRect().height);if(f&&h>200&&Math.abs(f.offsetHeight-h)>1){f.style.minHeight='0';f.style.height=h+'px'}}catch(e){}};
  new ResizeObserver(fit).observe(document.body);addEventListener('load',fit)}
})();
