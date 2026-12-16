document.documentElement.classList.add('js');
(function(){
  var D=document,$=function(i){return D.getElementById(i)},box=$('gloss'),on=null;
  function show(r){
    if(on)on.classList.remove('on');
    if(!r||r===on){on=null;box.hidden=true;return}
    on=r;r.classList.add('on');box.textContent='';
    var rt=r.querySelector('rt').textContent,b=D.createElement('b');
    b.lang='zh-Hans';b.textContent=r.firstChild.textContent;
    box.append(b,rt+' · '+r.dataset.g);box.hidden=false;
    var q=r.getBoundingClientRect(),W=D.documentElement.clientWidth,bw=box.offsetWidth,bh=box.offsetHeight;
    var x=Math.max(8,Math.min(W-bw-8,q.left+q.width/2-bw/2)),below=q.bottom+10+bh<innerHeight-($('bar')?90:0);
    box.style.left=x+scrollX+'px';box.style.top=(below?q.bottom+10:q.top-bh-26)+scrollY+'px';
  }
  D.addEventListener('click',function(e){show(e.target.closest('ruby'))});
  D.addEventListener('keydown',function(e){
    if(e.key==='Escape')show(null);
    if(e.key==='Enter'&&e.target.matches&&e.target.matches('ruby'))show(e.target);
  });
  if(!$('bar'))return;

  /* ---------- reader ---------- */
  var ed=D.body.className,bar=$('bar'),A=new Audio(),S=[0.5,0.75,1,1.25],art,ws,st,end,k,cur=-1,touched=0,loaded='';
  A.preload='none';
  function get(n,d){try{var v=localStorage.getItem(n);return v===null?d:JSON.parse(v)}catch(e){return d}}
  function set(n,v){try{localStorage.setItem(n,JSON.stringify(v))}catch(e){}}
  var read=get('read-'+ed,{}),sp=get('speed',1),pin=get('pinyin',true),tr=false;
  if(S.indexOf(sp)<0)sp=1;
  function ticks(){
    D.querySelectorAll('[data-id]').forEach(function(a){if(a!==art)a.classList.toggle('rd-ok',!!read[a.dataset.id])});
    var m=$('mark'),v=!!read[art.dataset.id];m.setAttribute('aria-pressed',v);m.textContent=v?'✓ '+m.dataset.b:m.dataset.a;
  }
  function view(){
    art.classList.toggle('nopin',!pin);art.classList.toggle('tr',tr);
    $('py').setAttribute('aria-pressed',pin);$('tr').setAttribute('aria-pressed',tr);$('spd').textContent=String(sp)+'×';A.playbackRate=sp;
  }
  function fmt(s){s=Math.floor(s||0);return Math.floor(s/60)+':'+('0'+s%60).slice(-2)}
  function init(){
    art=$('reader');ws=art.querySelectorAll('.zh ruby');st=art.dataset.w.split(',').map(Number);end=+art.dataset.e;k=1;cur=-1;
    A.pause();loaded='';bar.querySelector('.er').hidden=true;$('tm').textContent=fmt(end/100);bar.querySelector('.pg i').style.width=0;ticks();view();
  }
  /* some recordings were slowed after the word times were made: stretch the times to fit */
  A.addEventListener('loadedmetadata',function(){var q=A.duration*100/end;k=q>1.15&&q<2?q:1;A.playbackRate=sp});
  function state(){var p=!A.paused&&!A.ended,b=$('play');bar.classList.toggle('on-air',p);b.setAttribute('aria-label',p?b.dataset.b:b.dataset.a);if(p)requestAnimationFrame(tick)}
  ['play','pause','ended'].forEach(function(x){A.addEventListener(x,state)});
  A.addEventListener('ended',function(){if(cur>=0)ws[cur].classList.remove('now');cur=-1});
  A.addEventListener('error',function(){if(loaded){bar.querySelector('.er').hidden=false;loaded='';state()}});
  function paint(){
    var t=A.currentTime*100/k,lo=0,hi=st.length-1,n=-1;
    while(lo<=hi){var m=lo+hi>>1;if(st[m]<=t+2){n=m;lo=m+1}else hi=m-1}
    if(n!==cur){
      if(cur>=0)ws[cur].classList.remove('now');
      cur=n;
      if(n>=0){var w=ws[n],r;w.classList.add('now');r=w.getBoundingClientRect();
        if(!A.paused&&Date.now()-touched>3500&&(r.bottom>innerHeight-130||r.top<10))scrollTo({top:scrollY+r.top-innerHeight*.3,behavior:'smooth'});}
    }
    $('tm').textContent=fmt(A.currentTime)+' / '+fmt(A.duration||end/100);
    bar.querySelector('.pg i').style.width=100*A.currentTime/(A.duration||end/100)+'%';
  }
  function tick(){if(A.paused)return;paint();requestAnimationFrame(tick)}
  ['wheel','touchmove'].forEach(function(x){addEventListener(x,function(){touched=Date.now()},{passive:true})});
  function toggle(){
    if(!A.paused){A.pause();return}
    bar.querySelector('.er').hidden=true;
    if(!loaded){loaded=A.src=art.dataset.a}
    A.playbackRate=sp;var p=A.play();if(p)p.catch(function(){});
  }
  function go(u,push){
    fetch(u).then(function(r){if(!r.ok)throw 0;return r.text()}).then(function(h){
      var n=new DOMParser().parseFromString(h,'text/html'),x=n.getElementById('reader');if(!x)throw 0;
      show(null);art.replaceWith(D.importNode(x,true));
      D.querySelector('.tabs').innerHTML=n.querySelector('.tabs').innerHTML;bar.querySelector('.bt').innerHTML=n.querySelector('.bt').innerHTML;
      D.title=n.title;if(push)history.pushState(1,'',u);init();
      var id=art.dataset.id;D.querySelectorAll('.free a,.side a[data-id]').forEach(function(a){
        if(a.dataset.id===id){a.setAttribute('aria-current','page');var d=a.closest('details');if(d)d.open=true}else a.removeAttribute('aria-current')});
      scrollTo({top:art.getBoundingClientRect().top+scrollY-12,behavior:'auto'});
    }).catch(function(){location.href=u});
  }
  D.addEventListener('click',function(e){
    if(e.target.closest('#play'))return toggle();
    if(e.target.closest('#spd')){sp=S[(S.indexOf(sp)+1)%S.length];set('speed',sp);return view()}
    if(e.target.closest('#py')){pin=!pin;set('pinyin',pin);return view()}
    if(e.target.closest('#tr')){tr=!tr;return view()}
    if(e.target.closest('#mark')){var i=art.dataset.id;if(read[i])delete read[i];else read[i]=1;set('read-'+ed,read);return ticks()}
    var g=e.target.closest('.pg');if(g&&loaded&&A.duration){var r=g.getBoundingClientRect();A.currentTime=A.duration*(e.clientX-r.left)/r.width;return paint()}
    var a=e.target.closest('.free a,.side a[data-id],.pn a');
    if(a&&!e.ctrlKey&&!e.metaKey&&!e.shiftKey&&!e.button){e.preventDefault();go(a.href,true)}
  });
  addEventListener('popstate',function(){go(location.href,false)});
  init();
})();
