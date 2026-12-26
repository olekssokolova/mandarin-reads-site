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
  /* ---------- Spotify player: loaded only when tapped ---------- */
  D.addEventListener('click',function(e){
    var b=e.target.closest('.spl');if(!b)return;
    var f=D.createElement('iframe');f.className='spf';f.title=b.querySelector('b').textContent;
    f.allow='autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture';
    f.src='https://open.spotify.com/embed/show/'+b.dataset.sp;b.replaceWith(f);f.focus();
  });
  /* ---------- videos: open in a window ---------- */
  D.addEventListener('click',function(e){
    var b=e.target.closest('.vc');if(!b||!b.dataset.v)return;
    var d=$('vdlg'),p=$('play'),v=D.createElement('video'),x;
    if(p&&p.closest('.on-air'))p.click();
    if(!d){d=D.createElement('dialog');d.id='vdlg';x=D.createElement('button');x.type='button';x.className='axx';x.textContent='×';x.setAttribute('aria-label','×');x.onclick=function(){d.close()};d.append(x);D.body.append(d);
      d.addEventListener('click',function(q){if(q.target===d)d.close()});d.addEventListener('close',function(){var o=d.querySelector('video');if(o){o.pause();o.remove()}o=d.querySelector('.yl');if(o)o.remove()})}
    v.src=b.dataset.v;v.poster=b.dataset.p;v.controls=true;v.playsInline=true;v.setAttribute('aria-label',b.getAttribute('aria-label'));d.append(v);if(b.dataset.y){x=D.createElement('a');x.className='yl';x.href=b.dataset.y;x.target='_blank';x.rel='noopener';x.textContent=b.dataset.yt;x.onclick=function(){v.pause()};d.append(x)}d.showModal();x=v.play();if(x)x.catch(function(){});
  });
  /* entries with a release time: shown from that minute on */
  function due(){D.querySelectorAll('[data-d]').forEach(function(x){if(Date.now()>=Date.parse(x.dataset.d)){x.hidden=false;x.removeAttribute('data-d')}})}
  due();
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
    due();art=$('reader');ws=art.querySelectorAll('.zh ruby');st=art.dataset.w.split(',').map(Number);end=+art.dataset.e;k=1;cur=-1;
    A.pause();loaded='';bar.querySelector('.er').hidden=true;$('tm').textContent=fmt(end/100);bar.querySelector('.bc').style.visibility=end>1?'':'hidden';bar.querySelector('.pg i').style.width=0;ticks();view();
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
  /* ---------- paid stories (after sign-in, see account.js) ---------- */
  var P=null;
  function mk(t,c,x){var e=D.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
  function unlock(p){
    if(P){P=p;return}P=p;
    var J=JSON.parse($('rcfg').textContent);P.J=J;
    fetch(J.lib).then(function(r){return r.json()}).then(function(L){
      P.L=L;P.by={};
      function link(id,h,x){var a=mk('a','px');a.dataset.id=id;a.href='#s='+id;if(h)a.append(mk('i','',h));a.append(x);return a}
      D.querySelectorAll('.side details[data-s]').forEach(function(d){
        var ap=d.querySelector('.ap');(L.s[d.dataset.s]||[]).forEach(function(e){P.by[e[0]]={s:d.dataset.s,n:e[1],t:e[2]};d.append(link(e[0],J.ep.replace('{}',e[1]),e[2]))});if(ap)ap.remove()});
      if(L.m.length){var m=mk('details','more'),q=mk('div','ml');m.append(mk('summary','',P.more+' ('+L.m.length+')'),q);
        L.m.forEach(function(e){P.by[e[0]]={t:e[2]};var a=link(e[0],'',e[2]),b=mk('b','',e[1]);b.lang='zh-Hans';a.prepend(b);q.append(a)});D.querySelector('.free').append(m)}
      ticks();var h=location.hash.match(/^#s=([\w-]+)$/);if(h)paid(h[1],false);
    }).catch(function(){});
  }
  window.READER={unlock:unlock};
  function paid(id,push){
    if(!P||!P.by[id])return;
    P.gate('/text/'+ed+'/'+id).then(function(t){
      var J=P.J,o=P.by[id],u='?uid='+encodeURIComponent(P.uid),a=mk('article'),W=[],q=0,j=0,wt=t.word_timing||[[0,1,0,0]],n=0;
      a.id='reader';a.dataset.id=id;a.dataset.a=J.gate+'audio/'+(t.audio_key||id)+'.m4a'+u;a.dataset.e=Math.round(wt[wt.length-1][3]/10)||1;
      var im=mk('img','cover');im.alt='';im.width=1000;im.height=433;im.src=J.gate+'images/'+id+'.jpg'+u;im.onerror=function(){im.remove()};a.append(im);
      if(o.s)a.append(mk('p','ser',J.ep.replace('{}',o.n)));
      var h=mk('h2','tt',t.title_zh);h.lang='zh-Hans';var sb=mk('p','sub');a.append(h,sb);
      t.sentences.forEach(function(x){
        var s=mk('div','s'),z=mk('p','zh');z.lang='zh-Hans';
        x.phrases.forEach(function(f){f.words.forEach(function(w){
          while(j<wt.length-1&&wt[j][1]<=q)j++;var b=wt[j];
          if(w.py){var y=mk('ruby','',w.h);y.tabIndex=0;y.dataset.g=(w[J.hv]?w[J.hv]+' · ':'')+(w.gl||'');y.append(mk('rt','',w.py));z.append(y);n+=(w.h.match(/[一-鿿]/g)||[]).length;
            W.push(Math.round((b[2]+(b[3]-b[2])*Math.max(0,Math.min(1,(q-b[0])/Math.max(1,b[1]-b[0]))))/10))}
          else z.append(mk('span','p',w.h));
          q+=w.h.length})});
        s.append(z,mk('p','en',x[J.k]));a.append(s)});
      sb.textContent=o.t+' · '+n+' '+J.chars;a.dataset.w=W.join(',');
      if(t['note_'+J.k]){var v=mk('aside');v.append(mk('h3','',J.note),mk('p','',t['note_'+J.k]));a.append(v)}
      var old=$('mark'),m=old.cloneNode(false),g=mk('p','done');g.append(m);a.append(g);
      show(null);art.replaceWith(a);
      var bt=bar.querySelector('.bt b');bt.textContent=t.title_zh;D.title=t.title_zh+' · '+o.t;
      if(push)history.pushState(1,'','#s='+id);init();here(id);
    }).catch(function(){var e=bar.querySelector('.er');e.textContent=P.load;e.hidden=false});
  }
  function here(id){
    D.querySelectorAll('.free a,.side a[data-id]').forEach(function(a){
      if(a.dataset.id===id){a.setAttribute('aria-current','page');var d=a.closest('.side details');if(d)d.open=true}else a.removeAttribute('aria-current')});
    scrollTo({top:art.getBoundingClientRect().top+scrollY-12,behavior:'auto'});
  }
  function go(u,push){
    var x=u.split('#s=')[1];if(x)return paid(x,push);
    fetch(u).then(function(r){if(!r.ok)throw 0;return r.text()}).then(function(h){
      var n=new DOMParser().parseFromString(h,'text/html'),x=n.getElementById('reader');if(!x)throw 0;
      show(null);art.replaceWith(D.importNode(x,true));
      D.querySelector('.tabs').innerHTML=n.querySelector('.tabs').innerHTML;bar.querySelector('.bt').innerHTML=n.querySelector('.bt').innerHTML;
      D.title=n.title;if(push)history.pushState(1,'',u);init();
      here(art.dataset.id);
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
