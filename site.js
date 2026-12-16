document.documentElement.classList.add('js');
(function(){
  var box=document.getElementById('gloss'),on=null;
  function show(r){
    if(on)on.classList.remove('on');
    if(!r||r===on){on=null;box.hidden=true;return}
    on=r;r.classList.add('on');box.textContent='';
    var rt=r.querySelector('rt').textContent,b=document.createElement('b');
    b.lang='zh-Hans';b.textContent=r.firstChild.textContent;
    box.append(b,rt+' · '+r.dataset.g);box.hidden=false;
    var q=r.getBoundingClientRect(),W=document.documentElement.clientWidth,bw=box.offsetWidth,bh=box.offsetHeight;
    var x=Math.max(8,Math.min(W-bw-8,q.left+q.width/2-bw/2)),below=q.bottom+10+bh<innerHeight;
    box.style.left=x+scrollX+'px';box.style.top=(below?q.bottom+10:q.top-bh-26)+scrollY+'px';
  }
  document.addEventListener('click',function(e){
    var b=e.target.closest('button[data-t]');
    if(b){
      var a=b.closest('article'),c=b.dataset.t==='pin'?'nopin':'tr',v=a.classList.toggle(c);
      b.textContent=v?b.dataset.b:b.dataset.a;return;
    }
    show(e.target.closest('ruby'));
  });
  document.addEventListener('keydown',function(e){
    if(e.key==='Escape')show(null);
    if(e.key==='Enter'&&e.target.matches&&e.target.matches('ruby'))show(e.target);
  });
})();
