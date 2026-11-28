/* Jamnastics interest form: playful UX + celebration.
   DEMO MODE: nothing is sent. To go live, set LIVE=true and allow docs.google.com in the CSP;
   answers map onto the existing "Founding Families Interest List" Google Form fields below. */
(function(){
  var LIVE=false;
  var GFORM='https://docs.google.com/forms/d/e/1FAIpQLSfrIJhnmijgz0wEIWmpJVOYZwY4_xsiFpxtK8q66DI464S16g/formResponse';
  var MAP={parent:'entry.765460114',email:'entry.197174016',phone:'entry.875407925',program:'entry.727305639',days:'entry.1065928687',town:'entry.1422665322',age:'entry.242306633'};
  var form=document.getElementById('jam-form');if(!form)return;
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  var state={age:[],program:[],excited:[],days:[]};
  form.querySelectorAll('.chips').forEach(function(g){
    var name=g.dataset.name,single=g.hasAttribute('data-single');
    g.querySelectorAll('button').forEach(function(b){b.setAttribute('aria-pressed','false');
      b.addEventListener('click',function(){
        var on=b.getAttribute('aria-pressed')!=='true';
        if(single)g.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed','false')});
        b.setAttribute('aria-pressed',on?'true':'false');
        state[name]=[].slice.call(g.querySelectorAll('[aria-pressed="true"]')).map(function(x){return x.dataset.v});
        if(name==='age')suggest();
        if(name==='days')g.parentNode.querySelector('.err').classList.remove('show');
        progress();
      });
    });
  });
  var SUG={'Walking – 2':'Walkers','2':'Walkers','3':'Walkers','4':'Tigers','5':'Sharks','6':'School-Age','7':'School-Age','8':'School-Age','9':'School-Age','10-12':'School-Age','Teen':'JAMP','Adult':'JAMP'};
  var NOTE={'3':'Walkers (up to 3.5) or Frogs (3.5–4) would be perfect. We’ll help you pick!','4':'Frogs (3.5–4) or Tigers (4–5), depending on their birthday!','5':'Tigers (4–5) or Sharks (5–6), so much fun either way!','Teen':'School-Age or our adaptive JAMP program, both welcome teens!','Adult':'Our adaptive JAMP program welcomes adults of all abilities!'};
  function suggest(){
    var tip=document.getElementById('age-tip');form.querySelectorAll('.prog-pick button').forEach(function(b){b.classList.remove('suggest')});
    var a=state.age[0];if(!a){tip.hidden=true;return}
    var p=SUG[a];var b=form.querySelector('.prog-pick button[data-v="'+p+'"]');if(b)b.classList.add('suggest');
    if(a==='3'){var f=form.querySelector('.prog-pick button[data-v="Frogs"]');f&&f.classList.add('suggest')}
    if(a==='4'||a==='5'){var x=form.querySelector('.prog-pick button[data-v="'+(a==='4'?'Frogs':'Tigers')+'"]');x&&x.classList.add('suggest')}
    if(a==='Teen'){var s=form.querySelector('.prog-pick button[data-v="School-Age"]');s&&s.classList.add('suggest')}
    var nm=(form.child.value.trim()||'your gymnast');
    tip.textContent='✨ Psst! For '+nm+', '+(NOTE[a]||p+' sounds like a perfect fit!');tip.hidden=false;
  }
  var MSGS=['Let’s get started! 🤸','Ooh, great start! ⭐','Look at you go! 🎈','Halfway to a happy dance! 💃','Almost there, keep flipping! 🚀','Ready to stick the landing! 🎉'];
  function progress(){
    var done=0,total=7;
    if(form.child.value.trim())done++; if(state.age.length)done++; if(state.program.length)done++; if(state.days.length)done++;
    if(form.parent.value.trim())done++; if(validEmail())done++; if(form.phone.value.replace(/\D/g,'').length>=10)done++;
    document.getElementById('prog').style.width=Math.max(4,done/total*100)+'%';
    document.getElementById('prog-msg').textContent=MSGS[Math.min(MSGS.length-1,Math.round(done/total*(MSGS.length-1)))];
  }
  function validEmail(){return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(form.email.value.trim())}
  form.addEventListener('input',function(e){var f=e.target.closest('.field');f&&f.classList.remove('bad');if(e.target.name==='child'&&state.age.length)suggest();progress()});
  form.addEventListener('submit',function(e){
    e.preventDefault();var bad=[];
    function chk(el,ok){var f=el.closest('.field');f.classList.toggle('bad',!ok);if(!ok)bad.push(el)}
    chk(form.parent,!!form.parent.value.trim());chk(form.email,validEmail());chk(form.phone,form.phone.value.replace(/\D/g,'').length>=10);
    var dErr=form.querySelector('.err[data-for="days"]');if(!state.days.length){dErr.classList.add('show');bad.unshift(form.querySelector('[data-name="days"] button'))}
    if(bad.length){bad[0].scrollIntoView({behavior:reduce?'auto':'smooth',block:'center'});bad[0].focus({preventScroll:true});return}
    var data={child:form.child.value.trim(),age:state.age.join(', '),program:state.program.join(', '),excited:state.excited.join(', '),days:state.days.join(', '),parent:form.parent.value.trim(),town:form.town.value.trim(),email:form.email.value.trim(),phone:form.phone.value.trim(),message:form.message.value.trim(),news:form.news.checked};
    if(LIVE){var fd=new URLSearchParams();Object.keys(MAP).forEach(function(k){var v=data[k];if(k==='program'){v=[data.program,data.child&&('Child: '+data.child),data.excited&&('Excited for: '+data.excited),data.message&&('Note: '+data.message)].filter(Boolean).join(' | ')}fd.append(MAP[k],v||'')});fetch(GFORM,{method:'POST',mode:'no-cors',body:fd}).catch(function(){})}
    celebrate(data);
  });
  function esc(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function celebrate(d){
    var nm=d.child||'your gymnast';
    document.getElementById('yay').textContent='Woohoo! We can’t wait to meet '+nm+'! 🤸';
    var pills=[];if(d.age)pills.push('🎂 Age '+d.age);if(d.program)d.program.split(', ').forEach(function(p){pills.push('⭐ '+p)});if(d.excited)pills.push('💖 '+d.excited);if(d.days)pills.push('🗓️ '+d.days);if(d.town)pills.push('📍 '+d.town);
    document.getElementById('recap').innerHTML=pills.map(function(p){return '<span class="pill">'+esc(p)+'</span>'}).join('');
    var body=['Hi Coach Jess!','',"We'd love to join the Jamnastics Founding Families interest list.",'','Parent/guardian: '+d.parent,'Email: '+d.email,'Phone: '+d.phone,'Town: '+(d.town||'-'),"Child's name: "+(d.child||'-'),"Child's age: "+(d.age||'-'),'Programs: '+(d.program||'-'),'Excited to try: '+(d.excited||'-'),'Preferred days/times: '+d.days,'News & updates: '+(d.news?'Yes':'No'),'','Note: '+(d.message||'-'),'',"Let's get jamming!"].join('\n');
    document.getElementById('mailto').href='mailto:jamnastics2025@gmail.com?subject='+encodeURIComponent('Founding Families interest: '+(d.child||d.parent))+'&body='+encodeURIComponent(body);
    form.hidden=true;var s=document.getElementById('success');s.hidden=false;
    document.getElementById('form-card').scrollIntoView({behavior:reduce?'auto':'smooth',block:'start'});s.focus({preventScroll:true});
    if(!reduce)confetti();
  }
  document.getElementById('again').addEventListener('click',function(){
    form.reset();form.querySelectorAll('[aria-pressed="true"]').forEach(function(b){b.setAttribute('aria-pressed','false')});
    form.querySelectorAll('.suggest').forEach(function(b){b.classList.remove('suggest')});document.getElementById('age-tip').hidden=true;
    state={age:[],program:[],excited:[],days:[]};
    ['parent','email','phone','town'].forEach(function(n){});document.getElementById('success').hidden=true;form.hidden=false;progress();form.child.focus();
  });
  function confetti(){
    var c=document.getElementById('confetti'),x=c.getContext('2d'),dpr=Math.min(2,devicePixelRatio||1);
    c.width=innerWidth*dpr;c.height=innerHeight*dpr;x.scale(dpr,dpr);
    var cols=['#7FE8FF','#149B9B','#7B4FC9','#2FB67C','#E0761F','#F2B33D','#4C2929'],P=[];
    for(var i=0;i<170;i++){var left=i%2===0;P.push({x:left?0:innerWidth,y:innerHeight*.65,vx:(left?1:-1)*(4+Math.random()*9),vy:-(8+Math.random()*11),r:Math.random()*6.28,vr:(Math.random()-.5)*.3,w:6+Math.random()*7,h:4+Math.random()*5,c:cols[i%cols.length],shape:Math.random()<.3})}
    var t0=performance.now();
    (function f(ts){var el=(ts-t0)/1000;x.clearRect(0,0,innerWidth,innerHeight);
      P.forEach(function(p){p.vy+=.32;p.vx*=.985;p.x+=p.vx;p.y+=p.vy;p.r+=p.vr;x.save();x.translate(p.x,p.y);x.rotate(p.r);x.globalAlpha=Math.max(0,1-el/3.2);x.fillStyle=p.c;if(p.shape){x.beginPath();x.arc(0,0,p.w/2.4,0,7);x.fill()}else x.fillRect(-p.w/2,-p.h/2,p.w,p.h);x.restore()});
      if(el<3.3)requestAnimationFrame(f);else x.clearRect(0,0,innerWidth,innerHeight)})(t0);
  }
  progress();
})();
