/* خزانة المعلمة والفهارس: تبويب بحسب رابط الصفحة، وبحث في الأقسام كلّها معًا لا يتأثّر بالتشكيل ولا بصورة الرقم */
(function(){
 var $=function(s,r){return [].slice.call((r||document).querySelectorAll(s))},S=$('.sec[id]'),A=$('[data-nav] a'),q=document.getElementById('q'),n=document.getElementById('n'),E=document.getElementById('empty'),D=$('details'),was=null;
 function nz(t){return t.toLowerCase().replace(/[ؐ-ًؚ-ٰٟـۖ-ۭ]/g,'').replace(/[أإآٱ]/g,'ا').replace(/ى/g,'ي').replace(/ة/g,'ه').replace(/ؤ/g,'و').replace(/ئ/g,'ي').replace(/[٠-٩]/g,function(d){return '٠١٢٣٤٥٦٧٨٩'.indexOf(d)}).replace(/[^ء-ي0-9a-z]+/g,' ')}
 var I=$('.it').map(function(e){return {e:e,t:' '+nz(e.dataset.s+' '+e.textContent)+' '}}),G=$('.un,.v,.va,.g');
 function cur(){var id=decodeURIComponent(location.hash.slice(1));return S.filter(function(s){return s.id===id})[0]||S[0]}
 function tab(){var c=cur();S.forEach(function(s){s.hidden=s!==c});A.forEach(function(a){var o=a.hash==='#'+c.id;a.classList.toggle('on',o);o?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current');
  var m=o&&a.closest('.mob>div');if(m)m.scrollTo({left:a.offsetLeft-(m.clientWidth-a.offsetWidth)/2})})}
 function ar(x){return String(x).replace(/\d/g,function(d){return '٠١٢٣٤٥٦٧٨٩'[d]})}
 function run(){
  var w=nz(q.value).trim().split(' ').filter(Boolean),on=w.length>0;document.body.classList.toggle('q',on);
  if(on&&!was)was=D.map(function(d){return d.open});
  // الرقم يُطابَق كاملًا: «٣» لا تأتي بـ«٣٣»
  w=w.map(function(x){return /^\d+$/.test(x)?' '+x+' ':x});
  var k=0;I.forEach(function(i){var ok=w.every(function(x){return i.t.indexOf(x)>=0});i.e.hidden=!ok;k+=ok});
  G.forEach(function(g){g.hidden=on&&!g.querySelector('.it:not([hidden])')});
  if(on){var few=k<=40;D.forEach(function(d){d.open=few&&!d.hidden});S.forEach(function(s){s.hidden=!s.querySelector('.it:not([hidden])')})}
  else{if(was){D.forEach(function(d,i){d.open=was[i]});was=null}tab()}
  E.hidden=!on||k>0;n.textContent=on&&k?(k===1?'نتيجة واحدة':k===2?'نتيجتان':ar(k)+(k%100>=3&&k%100<=10?' نتائج':' نتيجة')):'';
 }
 q.addEventListener('input',run);q.addEventListener('keydown',function(e){if(e.key==='Escape'){q.value='';run()}});
 function go(){if(q.value){q.value='';run()}else tab();document.getElementById('main').scrollIntoView({behavior:'instant',block:'start'})}
 document.addEventListener('click',function(e){var a=e.target.closest('[data-nav] a');if(a&&a.hash===location.hash){e.preventDefault();go()}});
 addEventListener('hashchange',go);tab();if(q.value)run();
})();
