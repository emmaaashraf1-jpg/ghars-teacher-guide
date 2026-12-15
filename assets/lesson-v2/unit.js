/* صفحة الوحدة: التبويبات والأيّام والنوافذ وعلامة «تمّ» */
(function(){
 var D=document,$=function(s,r){return[].slice.call((r||D).querySelectorAll(s))},R=D.documentElement.dataset,U=R.unit||'mumin',KD=R.day||'gq-makhluq-day',KP='ghars-prog-'+U,main=D.getElementById('main');
 var get=function(k,d){try{return JSON.parse(localStorage.getItem(k))||d}catch(e){return d}},set=function(k,v){try{localStorage.setItem(k,typeof v=='string'?v:JSON.stringify(v))}catch(e){}};
 var ar=function(n){return String(n).replace(/\d/g,function(x){return'٠١٢٣٤٥٦٧٨٩'[x]})},day=1,tab='days';
 function center(b){var c=b&&b.parentNode;if(c&&c.scrollWidth>c.clientWidth){var r=b.getBoundingClientRect(),q=c.getBoundingClientRect();c.scrollLeft+=r.left+r.width/2-q.left-q.width/2}}
 function top(){var m=main.getBoundingClientRect().top+scrollY-(innerWidth>1000?100:60);scrollTo({top:m,behavior:scrollY>m?'instant':'smooth'})}
 function show(u,keep){tab=u;$('.pan').forEach(function(p){p.hidden=p.id!=='u-'+u});$('[data-u]').forEach(function(b){var on=b.dataset.u===u;b.classList.toggle('on',on);on?b.setAttribute('aria-current','page'):b.removeAttribute('aria-current');if(on&&b.closest('.mob'))center(b)});
  $('.dy').forEach(function(b){b.classList.toggle('on',u==='days'&&+b.dataset.d===day)});if(!keep){history.replaceState(null,'',u==='days'?'#d'+day:'#u-'+u);top()}}
 function go(d,keep){day=d;set(KD,String(d));$('.day').forEach(function(s){s.hidden=s.id!=='d'+d});show('days',keep);center(D.querySelector('.dy.on'))}
 function prog(){var p=get(KP,{}),L=$('.les[data-k]'),n=0;L.forEach(function(l){var on=!!p[l.dataset.k];n+=on;l.querySelector('.dn').setAttribute('aria-pressed',on)});
  $('.dy').forEach(function(b){b.classList.toggle('full',(function(k){return k.length&&k.every(function(l){return p[l.dataset.k]})})($('#d'+b.dataset.d+' .les[data-k]')))});
  var g=D.querySelector('.pg');g.style.setProperty('--p',n/L.length*100+'%');g.lastElementChild.textContent=D.querySelector('.pt').textContent='أنجزتِ '+ar(n)+' من '+ar(L.length)+' لقاءً';D.querySelector('[data-reset]').hidden=!n}
 D.addEventListener('click',function(e){var t=e.target,b;
  if(b=t.closest('.dn')){var p=get(KP,{}),k=b.parentNode.dataset.k;p[k]?delete p[k]:p[k]=1;set(KP,p);return prog()}
  if(b=t.closest('[data-reset]')){if(confirm('تصفير كل علامات الإنجاز لهذه الوحدة؟')){set(KP,{});prog()}return}
  if(t.closest('[data-teach]')){if(!tm)phase(0);T.showModal();return}
  if(b=t.closest('[data-t]')){if(b.dataset.t==='next'){if(ph<2)phase(ph+1)}else run(!tm);return}
  if(b=t.closest('#sr button')){var li=L0[+b.dataset.i];q.value='';sr.hidden=true;go(+li.closest('.day').id.slice(1));setTimeout(function(){var m=li.querySelector('a,button');li.scrollIntoView({block:'center',behavior:'smooth'});m.focus({preventScroll:true})},500);return}
  if(!t.closest('.sb'))sr.hidden=true;
  if(b=t.closest('button[data-d]'))return go(+b.dataset.d);
  if(b=t.closest('button[data-u]'))return show(b.dataset.u);
  if(b=t.closest('[data-sheet]')){var s=D.getElementById(b.dataset.sheet);s.showModal();s.scrollTop=0;D.documentElement.style.overflow='hidden';return}
  if(b=t.closest('.x'))return b.closest('dialog').close();
  if(t.tagName==='DIALOG')return t.close();
  if(t.closest('[data-print]'))return print();
  if(t.closest('.up'))scrollTo({top:0,behavior:'smooth'})});
 $('dialog').forEach(function(d){d.addEventListener('close',function(){D.documentElement.style.overflow='';$('audio',d).forEach(function(a){a.pause()})})});
 /* البحث في لقاءات الأيّام وفتراتها؛ يتجاهل التشكيل والهمزات */
 var q=D.getElementById('q'),sr=D.getElementById('sr'),L0=$('.les,.rt'),nz=function(s){return s.replace(/[\u064B-\u0652\u0670\u0640]/g,'').replace(/[أإآٱ]/g,'ا').replace(/ى/g,'ي').replace(/ة/g,'ه').trim().toLowerCase()};
 q.addEventListener('input',function(){var k=nz(q.value);sr.textContent='';sr.hidden=!k;if(!k)return;
  var f=L0.map(function(l,i){var d=l.closest('.day'),s=l.querySelector('small').textContent,b=l.querySelector('b').textContent,h=d.querySelector('h2').textContent,les=l.matches('.les');return{i:i,b:b,s:(les?s+' · ':'')+d.querySelector('.ey').textContent.split(' · ')[0],t:nz(b+' '+(les?s+' '+h:'')),c:l.getAttribute('style')}}).filter(function(x){return x.t.indexOf(k)>=0}).sort(function(a,b){return(nz(a.b).indexOf(k)<0)-(nz(b.b).indexOf(k)<0)||a.i-b.i}).slice(0,8);
  if(!f.length){sr.textContent='لا نتائج لـ«'+q.value+'»';return}
  f.forEach(function(x){var e=D.createElement('button'),b=D.createElement('b'),s=D.createElement('small');e.type='button';e.dataset.i=x.i;if(x.c)e.setAttribute('style',x.c);b.textContent=x.b;s.textContent=x.s;e.append(b,s);sr.append(e)})});
 q.addEventListener('keydown',function(e){if(e.key==='Escape'){q.value='';sr.hidden=true}});
 /* المؤقّت: يُحسب من الساعة لا من عدد النبضات، فلا يتأخّر حين تكون الصفحة في الخلفيّة */
 var T=D.querySelector('.teach'),P=$('li',T),ph=0,left=0,end=0,tm=null,bt=T.querySelector('[data-t=go]'),say=T.querySelector('[aria-live]');
 function draw(){P.forEach(function(l,i){l.classList.toggle('on',i===ph);var s=i===ph?left:l.dataset.m*60,m=Math.floor(s/60),c=s%60;l.querySelector('time').textContent=ar((m<10?'0':'')+m+':'+(c<10?'0':'')+c)});T.querySelector('[data-t=next]').hidden=ph>1}
 function phase(i){ph=i;left=P[i].dataset.m*60;end=Date.now()+left*1000;draw()}
 function run(on){clearInterval(tm);tm=null;if(on){if(!left)phase(0);end=Date.now()+left*1000;tm=setInterval(tick,250)}bt.textContent=on?'إيقاف مؤقّت':'ابدئي المؤقّت'}
 function tick(){left=Math.max(0,Math.ceil((end-Date.now())/1000));if(!left){if(ph<2){say.textContent='انتهت '+P[ph].querySelector('b').textContent;phase(ph+1)}else{run(false);say.textContent='انتهى وقت اللقاء'}}draw()}
 var r=D.querySelector('.rail');function st(){D.documentElement.classList.toggle('stuck',scrollY>r.parentNode.querySelector('.hero').offsetHeight-60)}addEventListener('scroll',st,{passive:true});
 function route(){var h=location.hash.slice(1),m=/^d(\d+)$/.exec(h);if(m&&D.getElementById(h))go(+m[1],1);else{var d=+get(KD,1);go(d>=1&&d<=$('.dy').length?d:1,1);if(/^u-/.test(h)&&D.getElementById(h))show(h.slice(2),1)}}
 addEventListener('hashchange',function(){route();top()});addEventListener('storage',prog);route();prog();st();
 if(/^#(d\d|u-)/.test(location.hash))addEventListener('load',function(){setTimeout(function(){var s=D.documentElement.style;s.scrollBehavior='auto';st();scrollTo(0,main.getBoundingClientRect().top+scrollY-(innerWidth>1000?100:60));s.scrollBehavior=''},60)});
 if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js').catch(function(){});
})();
