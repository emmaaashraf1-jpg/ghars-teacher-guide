/* تنقّل الصفحات الجانبيّة: تبويبات بحسب رابط الصفحة (‎.tabs) أو تتبّع موضع القراءة */
(function(){
 var B=document.body,S=[].slice.call(document.querySelectorAll('.sec[id]')),A=[].slice.call(document.querySelectorAll('[data-nav] a'));
 function mark(id){A.forEach(function(a){var o=a.hash==='#'+id;a.classList.toggle('on',o);o?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current');
  if(o){var m=a.closest('.mob>div');if(m)m.scrollTo({left:a.offsetLeft-(m.clientWidth-a.offsetWidth)/2})}})}
 if(B.classList.contains('tabs')){
  var first=true,show=function(){var id=location.hash.slice(1),c=S.filter(function(s){return s.id===id})[0]||S[0];
   S.forEach(function(s){s.hidden=s!==c});mark(c.id);
   if(!first||location.hash)document.querySelector('.shell').scrollIntoView({behavior:'instant'});first=false};
  addEventListener('hashchange',show);
  document.addEventListener('click',function(e){var a=e.target.closest('a[href^="#"]');if(a&&a.hash===location.hash)show()});
  show();
 }else if(A.length){var t,f=function(){t=0;var c=S[0];S.forEach(function(s){if(s.getBoundingClientRect().top<innerHeight*.35)c=s});mark(c.id)};
  addEventListener('scroll',function(){t=t||requestAnimationFrame(f)},{passive:true});f()}
})();
