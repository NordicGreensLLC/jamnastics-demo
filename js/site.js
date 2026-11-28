(function(){
  // mobile nav
  var t=document.querySelector('.nav-toggle'),n=document.querySelector('.nav');
  if(t&&n)t.addEventListener('click',function(){var o=n.classList.toggle('open');t.setAttribute('aria-expanded',o)});
  // reveal on scroll
  var els=document.querySelectorAll('.reveal');
  if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});els.forEach(function(e){io.observe(e)})}else els.forEach(function(e){e.classList.add('in')});
  // on the contact page the sticky button scrolls to the form
  var ex=document.querySelector('.express'),f=document.getElementById('interest-form');
  if(ex&&f)ex.addEventListener('click',function(e){e.preventDefault();f.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'});setTimeout(function(){var i=f.querySelector('input');i&&i.focus({preventScroll:true})},600)});
})();
