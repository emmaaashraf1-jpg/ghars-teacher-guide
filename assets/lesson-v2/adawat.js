/* مكتبات الأدوات: بحث داخل القسم، وتكبير الصورة، وطباعة بطاقة وحدها */
(function(){
 var N=function(t){return t.normalize('NFD').replace(/[ً-ٰٟـ]/g,'').replace(/[أإآٱ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي').replace(/[٠-٩]/g,function(d){return '٠١٢٣٤٥٦٧٨٩'.indexOf(d)}).toLowerCase()};
 document.querySelectorAll('.sk input').forEach(function(i){var s=i.closest('.sec'),no=s.querySelector('.no');
  i.addEventListener('input',function(){var q=N(i.value).split(/\s+/).filter(Boolean).map(function(w){return w.length>4?w.replace(/^(و?ال|و)/,''):w}),any=false;
   s.querySelectorAll('.gr').forEach(function(g){var h=N(g.querySelector('h3').textContent),c=0;
    g.querySelectorAll('.it').forEach(function(e){var t=h+' '+N(e.textContent),ok=q.every(function(w){return t.indexOf(w)>-1});e.hidden=!ok;e.style.display=ok?'':'none';c+=ok});g.hidden=!c;any=any||c});no.hidden=!!any})});
 var d=document.querySelector('.zm');
 document.addEventListener('click',function(e){var b=e.target.closest('[data-zoom]'),c=e.target.closest('[data-card]');
  if(b){var m=b.querySelector('img'),z=d.querySelector('img');z.src=m.src;z.alt=m.alt;d.querySelector('p').textContent=m.alt;d.showModal()}
  else if(d.open&&(e.target===d||e.target.closest('.zm button')))d.close();
  if(c){var k=c.closest('.adc');k.classList.add('pr');document.body.classList.add('one-card');print();document.body.classList.remove('one-card');k.classList.remove('pr')}});
})();
