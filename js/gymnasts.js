/* Jamnastics — cartwheeling gymnasts with catchphrase signs. Canvas, no deps. */
(function(){
  var stage=document.getElementById('gym-stage'); if(!stage) return;
  var btn=document.querySelector('.express');
  var cv=document.createElement('canvas'); cv.setAttribute('aria-hidden','true');
  cv.style.cssText='position:absolute;inset:0;width:100%;height:100%;pointer-events:none';
  stage.appendChild(cv);
  var ctx=cv.getContext('2d');
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  var PHRASES=["Movement that builds confidence!","Let's get jamming!","Build skills. Build strength. Build confidence.","One little step at a time","Every athlete has a place","Cartwheels into confidence!","Stronger, braver, more confident","The smallest step can be the biggest victory","One place to belong","Stay for the happy high-fives!","Ready to roll, jump, and fly?","Flip into something awesome!"];
  var phraseIdx=0; function nextPhrase(){var p=PHRASES[phraseIdx%PHRASES.length];phraseIdx++;return p}
  var W=0,H=0,DPR=1,S=1,ground=0,cx=0,btnHalf=110;
  function resize(){
    DPR=Math.min(window.devicePixelRatio||1,2);
    W=stage.clientWidth;H=stage.clientHeight;cv.width=W*DPR;cv.height=H*DPR;
    var r=btn?btn.getBoundingClientRect():{left:W/2-110,right:W/2+110,bottom:innerHeight-22};
    cx=(r.left+r.right)/2;btnHalf=(r.right-r.left)/2;
    ground=H-(innerHeight-r.bottom)-2;
    S=W<420?0.72:W<700?0.85:W<1100?1.15:1.32;
    kids.forEach(function(k){k.home=homeX(k.side);if(k.state==='show'||k.state==='salute'||k.state==='raise'||k.state==='reach'||k.state==='landing'||k.state==='lower'){k.x=k.home}});
  }
  function signW(){return 128*S}
  function homeX(side){
    var gap=(W<420?34:W<700?50:72)*S+btnHalf;
    var x=cx+side*gap, sw=signW()/2+6;
    return Math.max(sw,Math.min(W-sw,x));
  }
  // ---------- poses ----------
  var P={
    stand:{a:[12,12],e:[8,8],l:[4,4],k:[0,0]},
    star:{a:[150,150],e:[0,0],l:[38,38],k:[0,0]},
    salute:{a:[152,152],e:[-4,-4],l:[5,5],k:[0,0]},
    reach:{a:[28,28],e:[45,45],l:[6,6],k:[6,6]},
    sign:{a:[165,165],e:[12,12],l:[6,6],k:[0,0]}
  };
  function lerp(a,b,t){return a+(b-a)*t}
  function mix(p,q,t){var o={};['a','e','l','k'].forEach(function(n){o[n]=[lerp(p[n][0],q[n][0],t),lerp(p[n][1],q[n][1],t)]});return o}
  function ease(t){return t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2}
  function easeOut(t){return 1-Math.pow(1-t,3)}
  var D=Math.PI/180;
  function dir(th,sg){return [sg*Math.sin(th*D),Math.cos(th*D)]}
  // skeleton points in body frame (origin hip, y down). side index 0=left(-1),1=right(+1)
  function skeleton(pose){
    var o={};
    [[-1,0],[1,1]].forEach(function(s){var sg=s[0],i=s[1];
      var sh=[sg*6.5,-28],d1=dir(pose.a[i],sg),el=[sh[0]+d1[0]*14,sh[1]+d1[1]*14],d2=dir(pose.a[i]+pose.e[i],sg),ha=[el[0]+d2[0]*13.5,el[1]+d2[1]*13.5];
      var hp=[sg*4,-1],d3=dir(pose.l[i],sg),kn=[hp[0]+d3[0]*16,hp[1]+d3[1]*16],d4=dir(pose.l[i]-pose.k[i],sg),ft=[kn[0]+d4[0]*16,kn[1]+d4[1]*16];
      o[i]={sh:sh,el:el,ha:ha,hp:hp,kn:kn,ft:ft};
    });
    o.head=[0,-40];return o;
  }
  // ---------- kids ----------
  var LOOKS=[
    {skin:'#F2C9A8',skinD:'#D9A67F',hair:'#6B3E26',hairD:'#4A2919',leo1:'#7B4FC9',leo2:'#14A5A5',sleeves:true,style:'pony',border:'#7B4FC9'},
    {skin:'#A86B48',skinD:'#80492C',hair:'#2A1A14',hairD:'#140b07',leo1:'#14A5A5',leo2:'#2FB67C',sleeves:false,style:'puffs',border:'#149B9B'}
  ];
  function Kid(side,look,delay){
    this.side=side;this.look=look;this.home=0;this.x=side<0?-80:W+80;this.rot=0;this.pose=P.stand;this.state='wait';this.t=0;this.until=delay;
    this.sign=0;this.signText='';this.nextText='';this.flip=1;this.dip=0;this.pony=0;this.shown=0;
  }
  Kid.prototype.go=function(st,dur){this.state=st;this.t=0;this.dur=dur||0};
  Kid.prototype.startRoll=function(from,to){
    this.from=from;this.to=to;var dist=Math.abs(to-from);this.revs=Math.max(1,Math.round(dist/(215*S)));
    this.rdir=to>from?1:-1;this.go('roll',Math.max(1.1,dist/(330*S)));this.x=from;this.pose=P.star;
  };
  Kid.prototype.update=function(dt){
    this.t+=dt;var k=this,u=k.dur?Math.min(1,k.t/k.dur):1;
    switch(k.state){
      case 'wait': if(k.t>=k.until){k.home=homeX(k.side);k.startRoll(k.side<0?-70*S:W+70*S,k.home)} break;
      case 'roll':
        var p=easeOut(u);k.x=lerp(k.from,k.to,p);k.rot=k.rdir*k.revs*360*p;
        var e0=Math.min(1,k.t/0.25);k.pose=mix(k.out?P.stand:P.salute,P.star,ease(e0));
        if(u>=1){k.rot=0;if(k.out){k.go('wait');k.until=2.5+Math.random()*3.5;k.out=false;k.x=-999}else k.go('landing',.45)}
        break;
      case 'landing': k.pose=mix(P.star,P.salute,ease(u));k.dip=Math.sin(u*Math.PI)*5;if(u>=1){k.dip=0;k.go('salute',.75)} break;
      case 'salute': if(u>=1)k.go('reach',.45);break;
      case 'reach': k.pose=mix(P.salute,P.reach,ease(u));if(u>=1){k.signText=nextPhrase();k.go('raise',.65)} break;
      case 'raise': k.pose=mix(P.reach,P.sign,ease(u));k.sign=ease(u);if(u>=1){k.shown=1;k.go('show',3.4)} break;
      case 'show':
        k.flip=1;var ft=k.dur-k.t;
        if(k.shown<3&&ft<0.5){var f=1-ft/0.5;k.flip=Math.abs(Math.cos(f*Math.PI));if(f>=.5&&!k.swapped){k.signText=nextPhrase();k.swapped=true}}
        if(u>=1){k.swapped=false;if(k.shown<3){k.shown++;k.go('show',3.4)}else k.go('lower',.55)}
        break;
      case 'lower': k.pose=mix(P.sign,P.stand,ease(u));k.sign=1-ease(u);if(u>=1){k.sign=0;k.go('idle',.6)} break;
      case 'idle': if(u>=1){k.out=true;k.startRoll(k.x,k.side<0?-70*S:W+70*S);k.pose=P.stand} break;
    }
    // ponytail lag follows world-down
    var target=-k.rot;k.pony+= (target-k.pony)*Math.min(1,dt*9);
  };
  Kid.prototype.draw=function(){
    if(this.x<-200||this.state==='wait')return;
    var k=this,L=k.look,pose=k.pose,sk=skeleton(pose),r=k.rot*D,c=Math.cos(r),s=Math.sin(r);
    var C=[0,-14];
    function w(p){var x=p[0]-C[0],y=p[1]-C[1];return [x*c-y*s,x*s+y*c]}
    var low=-1e9,pts=[sk[0].ft,sk[1].ft,sk[0].ha,sk[1].ha,sk.head];
    pts.forEach(function(p,i){var q=w(p);var rad=i<2?3.2:i<4?2.6:11;if(q[1]+rad>low)low=q[1]+rad});
    var ox=k.x,oy=ground-low*S+k.dip*S;
    // shadow
    ctx.save();ctx.fillStyle='rgba(76,41,41,0.14)';ctx.beginPath();ctx.ellipse(k.x,ground+1,22*S,4*S,0,0,Math.PI*2);ctx.fill();ctx.restore();
    ctx.save();ctx.translate(ox,oy);ctx.scale(S,S);ctx.rotate(r);ctx.translate(-C[0],-C[1]);
    ctx.lineCap='round';ctx.lineJoin='round';
    function limb(a,b,cc,w1,col,colD){ctx.strokeStyle=colD;ctx.lineWidth=w1+1.6;ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.lineTo(cc[0],cc[1]);ctx.stroke();ctx.strokeStyle=col;ctx.lineWidth=w1;ctx.stroke()}
    // legs
    [0,1].forEach(function(i){var g=sk[i];limb(g.hp,g.kn,g.ft,7,L.skin,L.skinD);
      ctx.fillStyle=L.skin;ctx.strokeStyle=L.skinD;ctx.lineWidth=.8;ctx.beginPath();ctx.arc(g.ft[0],g.ft[1],3.3,0,Math.PI*2);ctx.fill();ctx.stroke()});
    // neck
    limb([0,-27],[0,-30],[0,-31],4.5,L.skin,L.skinD);
    // leotard
    var gr=ctx.createLinearGradient(0,-30,0,2);gr.addColorStop(0,L.leo1);gr.addColorStop(1,L.leo2);
    ctx.fillStyle=gr;ctx.strokeStyle='rgba(40,20,30,.35)';ctx.lineWidth=.9;
    ctx.beginPath();ctx.moveTo(-8.5,-28.5);ctx.quadraticCurveTo(-3,-31,0,-29);ctx.quadraticCurveTo(3,-31,8.5,-28.5);
    ctx.quadraticCurveTo(8,-14,7.6,-3);ctx.lineTo(1.5,3.2);ctx.quadraticCurveTo(0,4,-1.5,3.2);ctx.lineTo(-7.6,-3);ctx.quadraticCurveTo(-8,-14,-8.5,-28.5);ctx.closePath();ctx.fill();ctx.stroke();
    // leotard sparkle stripe
    ctx.strokeStyle='rgba(255,255,255,.55)';ctx.lineWidth=1.3;ctx.beginPath();ctx.moveTo(-7,-20);ctx.quadraticCurveTo(0,-12,7,-22);ctx.stroke();
    ctx.fillStyle='rgba(255,255,255,.85)';[[-3,-17],[3.5,-19.5],[0,-14.5]].forEach(function(p){ctx.beginPath();ctx.arc(p[0],p[1],.75,0,7);ctx.fill()});
    // head + hair
    var hx=sk.head[0],hy=sk.head[1];
    if(L.style==='pony'){ // ponytail drawn behind head, swinging toward world-down
      ctx.save();ctx.translate(hx+4,hy-8);ctx.rotate((k.pony*D)*0.15+0.5+Math.sin(Date.now()/300)*0.05);
      ctx.fillStyle=L.hair;ctx.strokeStyle=L.hairD;ctx.lineWidth=.8;ctx.beginPath();ctx.moveTo(0,0);ctx.bezierCurveTo(9,2,11,10,6,18);ctx.bezierCurveTo(4,11,1,6,-2,3);ctx.closePath();ctx.fill();ctx.stroke();
      ctx.fillStyle=L.border;ctx.beginPath();ctx.arc(0.5,1,2.2,0,7);ctx.fill();ctx.restore();
    } else {
      ctx.fillStyle=L.hair;ctx.strokeStyle=L.hairD;ctx.lineWidth=.8;[-1,1].forEach(function(sg){ctx.beginPath();ctx.arc(hx+sg*9,hy-8.5,5.6,0,7);ctx.fill();ctx.stroke()});
      ctx.fillStyle='#F2B33D';[-1,1].forEach(function(sg){ctx.beginPath();ctx.arc(hx+sg*6.2,hy-6.6,1.6,0,7);ctx.fill()});
    }
    ctx.fillStyle=L.skin;ctx.strokeStyle=L.skinD;ctx.lineWidth=1;ctx.beginPath();ctx.arc(hx,hy,10.6,0,Math.PI*2);ctx.fill();ctx.stroke();
    // hair cap
    ctx.fillStyle=L.hair;ctx.beginPath();ctx.arc(hx,hy,10.8,Math.PI*1.02,Math.PI*1.98);ctx.quadraticCurveTo(hx+5,hy-6,hx-1,hy-4.5);ctx.quadraticCurveTo(hx-6,hy-4,hx-11,hy-1);ctx.closePath();ctx.fill();
    // face
    ctx.fillStyle='#2b1a1a';[-1,1].forEach(function(sg){ctx.beginPath();ctx.ellipse(hx+sg*3.9,hy+.5,1.25,1.6,0,0,7);ctx.fill()});
    ctx.fillStyle='#fff';[-1,1].forEach(function(sg){ctx.beginPath();ctx.arc(hx+sg*3.9+.45,hy-.1,.45,0,7);ctx.fill()});
    ctx.fillStyle='rgba(240,110,120,.38)';[-1,1].forEach(function(sg){ctx.beginPath();ctx.ellipse(hx+sg*6.6,hy+3.6,2,1.3,0,0,7);ctx.fill()});
    ctx.strokeStyle='#5a2a2a';ctx.lineWidth=1.1;ctx.beginPath();ctx.arc(hx,hy+3.2,3.3,.15*Math.PI,.85*Math.PI);ctx.stroke();
    // sign
    if(k.sign>0.01&&k.signText){
      var a=sk[0].ha,b=sk[1].ha,mx=(a[0]+b[0])/2,my=Math.min(a[1],b[1]);
      ctx.save();ctx.translate(mx,my+3.5);var sc=k.sign;ctx.scale(sc*k.flip,sc);ctx.rotate(Math.sin(Date.now()/700+k.side)*0.03);
      ctx.font='700 17px Caveat, "Bitter", cursive';
      var lines=wrap(k.signText,112),bw=128,lh=17,bh=lines.length*lh+16;
      ctx.shadowColor='rgba(76,41,41,.25)';ctx.shadowBlur=6;ctx.shadowOffsetY=2;
      rr(-bw/2,-bh,bw,bh,8);ctx.fillStyle='#FFFDF7';ctx.fill();ctx.shadowColor='transparent';
      ctx.lineWidth=2.2;ctx.strokeStyle=L.border;ctx.stroke();
      ctx.fillStyle='#4C2929';ctx.textAlign='center';ctx.textBaseline='middle';
      lines.forEach(function(t,i){ctx.fillText(t,0,-bh+8+lh/2+i*lh+1)});
      ctx.restore();
    }
    // arms (on top)
    [0,1].forEach(function(i){var g=sk[i];
      if(L.sleeves)limb(g.sh,g.el,g.ha,5.6,L.leo1,'rgba(40,20,40,.45)');else limb(g.sh,g.el,g.ha,5.4,L.skin,L.skinD);
      ctx.fillStyle=L.skin;ctx.strokeStyle=L.skinD;ctx.lineWidth=.8;ctx.beginPath();ctx.arc(g.ha[0],g.ha[1],2.9,0,7);ctx.fill();ctx.stroke()});
    ctx.restore();
  };
  function rr(x,y,w,h,r){ctx.beginPath();ctx.moveTo(x+r,y);ctx.arcTo(x+w,y,x+w,y+h,r);ctx.arcTo(x+w,y+h,x,y+h,r);ctx.arcTo(x,y+h,x,y,r);ctx.arcTo(x,y,x+w,y,r);ctx.closePath()}
  function wrap(t,max){var words=t.split(' '),out=[],cur='';words.forEach(function(wd){var tr=cur?cur+' '+wd:wd;if(ctx.measureText(tr).width>max&&cur){out.push(cur);cur=wd}else cur=tr});if(cur)out.push(cur);return out}
  var kids=[new Kid(-1,LOOKS[0],1.0),new Kid(1,LOOKS[1],1.6)];
  resize();addEventListener('resize',resize);
  function render(){ctx.setTransform(DPR,0,0,DPR,0,0);ctx.clearRect(0,0,W,H);kids.forEach(function(k){k.draw()})}
  function staticMode(){
    kids.forEach(function(k){k.x=k.home=homeX(k.side);k.pose=P.sign;k.sign=1;k.state='static';k.signText=nextPhrase()});
    render();setInterval(function(){kids.forEach(function(k){k.signText=nextPhrase()});render()},7000);
    addEventListener('resize',function(){kids.forEach(function(k){k.x=homeX(k.side)});render()});
  }
  var last=0;
  function loop(ts){var dt=last?Math.min(.05,(ts-last)/1000):0;last=ts;kids.forEach(function(k){k.update(dt)});render();requestAnimationFrame(loop)}
  var start=function(){if(reduce)staticMode();else requestAnimationFrame(loop)};
  if(document.fonts&&document.fonts.load){document.fonts.load('700 17px Caveat').then(start,start)}else start();
})();
