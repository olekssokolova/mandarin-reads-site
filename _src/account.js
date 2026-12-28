/* Sign-in with the app's own account (Firebase e-mail + password); paid stories come through reads-web-gate. */
(function(){
  var D=document,C=JSON.parse(D.getElementById('acfg').textContent),T=C.t,K='acc-'+C.ed,B=D.getElementById('acct'),dlg,mode='in',me=null,idt=null,idx=0,prem=null;
  var RULES={mr:['/account-rules.html','Account rules'],ck:['/ru/account-rules.html','Правила аккаунта'],vi:['/vi/account-rules.html','Quy định về tài khoản'],ko:['/ko/account-rules.html','계정 이용 규칙']}[C.ed];
  var ID='https://identitytoolkit.googleapis.com/v1/accounts:',GATE='https://reads-web-gate.oleks-sokolova.workers.dev';
  function load(){try{return JSON.parse(localStorage.getItem(K))}catch(e){return null}}
  function save(v){try{v?localStorage.setItem(K,JSON.stringify(v)):localStorage.removeItem(K)}catch(e){}}
  function el(t,a,kids){var e=D.createElement(t);for(var k in a||{}){if(k==='text')e.textContent=a[k];else if(k==='on')e.addEventListener('click',a[k]);else if(a[k]!==null&&a[k]!==false)e.setAttribute(k,a[k])}(kids||[]).forEach(function(c){if(c)e.append(c)});return e}
  function post(u,b){return fetch(u,{method:'POST',headers:{'content-type':'application/json','x-firebase-locale':C.lang},body:JSON.stringify(b)}).catch(function(){throw 'NET'}).then(function(r){return r.json().then(function(j){if(!r.ok)throw (j.error&&j.error.message)||'X';return j})})}
  function msg(e){e=String(e);var m=T.err;return /EMAIL_NOT_FOUND|INVALID_PASSWORD|INVALID_LOGIN/.test(e)?m.BAD:/TOO_MANY/.test(e)?m.TOO_MANY:m[e.split(' ')[0]]||m.X}
  function token(){
    if(idt&&Date.now()<idx)return Promise.resolve(idt);
    return post('https://securetoken.googleapis.com/v1/token?key='+C.key,{grant_type:'refresh_token',refresh_token:me.rt}).then(function(j){
      idt=j.id_token;idx=Date.now()+(+j.expires_in-120)*1000;me.rt=j.refresh_token;me.uid=j.user_id;save(me);return idt
    },function(e){if(/TOKEN_EXPIRED|USER_DISABLED|USER_NOT_FOUND|INVALID_REFRESH/.test(e))out();throw e});
  }
  function gate(p){return token().then(function(t){return fetch(GATE+p,{headers:{authorization:'Bearer '+t}})}).then(function(r){if(!r.ok)throw r.status;return r.json()})}
  function check(){prem=null;return gate('/me/'+C.ed).then(function(j){prem=j.premium},function(){prem='?'}).then(function(){paint();if(prem===true)lessons();if(prem===true&&window.READER)window.READER.unlock({gate:gate,uid:me.uid,more:T.more,load:T.load})})}
  /* paid audio lessons: the app's content gate checks the subscription again for every request */
  function lessons(){D.querySelectorAll('.lk').forEach(function(b){b.replaceWith(el('audio',{controls:'',preload:'none',src:b.dataset.lk+'&uid='+encodeURIComponent(me.uid),'aria-label':b.dataset.t}))})}
  function out(){me=idt=null;prem=null;save(null);var h=/#s=/.test(location.hash);paint();if(h)location.href=location.pathname;else if(D.querySelector('.px,audio[src*="&uid="]'))location.reload()}
  function paint(){
    B.lastChild.textContent=me?T.acc:T.sin;B.classList.toggle('in',!!me);
    if(dlg&&dlg.open)body();
  }
  function body(){
    var b=dlg.querySelector('.ab');b.textContent='';
    if(me){
      b.append(el('h2',{text:T.acc}),el('p',{class:'as',text:T.as_}),el('p',{class:'ae',text:me.em}),
        el('p',{class:'st'+(prem===true?' ok':''),role:'status',text:prem===null?T.wait:prem===true?T.prem:prem==='?'?T.unk:T.free}),
        prem===false&&C.play?el('a',{class:'btn',href:C.play,text:T.app}):null||'',
        el('p',{class:'ar'},[el('button',{type:'button',text:T.out,on:out}),el('a',{href:C.del,text:T.dele}),RULES?el('a',{href:RULES[0],text:RULES[1]}):null]));return}
    var reg=mode==='up',er=el('p',{class:'ax',role:'alert'}),em=el('input',{type:'email',id:'aem',name:'email',autocomplete:'username',required:'',inputmode:'email'}),pw=el('input',{type:'password',id:'apw',name:'password',autocomplete:reg?'new-password':'current-password',required:'',minlength:reg?6:null}),go=el('button',{type:'submit',class:'btn',text:reg?T.create:T.sin});
    var f=el('form',{method:'post',novalidate:''},[el('label',{for:'aem',text:T.em}),em,el('label',{for:'apw',text:T.pw}),pw,reg?el('p',{class:'ah',text:T.min}):null,er,go]);
    f.addEventListener('submit',function(e){
      e.preventDefault();er.className='ax';er.textContent='';
      if(!em.value.trim()||!em.checkValidity()){er.textContent=T.err.INVALID_EMAIL;em.focus();return}
      if(!pw.value||reg&&pw.value.length<6){er.textContent=reg?T.err.WEAK_PASSWORD:T.err.BAD;pw.focus();return}
      go.disabled=true;
      post(ID+(reg?'signUp':'signInWithPassword')+'?key='+C.key,{email:em.value.trim(),password:pw.value,returnSecureToken:true}).then(function(j){
        me={em:j.email,uid:j.localId,rt:j.refreshToken};idt=j.idToken;idx=Date.now()+(+j.expiresIn-120)*1000;save(me);prem=null;paint();check();
      }).catch(function(x){er.textContent=msg(x);go.disabled=false});
    });
    var links=el('p',{class:'ar'},[T.noreg?el('span',{text:T.noreg}):el('button',{type:'button',class:'ln',text:reg?T.toin:T.toreg,on:function(){var v=em.value;mode=reg?'in':'up';body();D.getElementById('aem').value=v}}),
      reg?null:el('button',{type:'button',class:'ln',text:T.forgot,on:function(){
        er.className='ax';if(!em.value.trim()||!em.checkValidity()){er.textContent=T.need;em.focus();return}
        post(ID+'sendOobCode?key='+C.key,{requestType:'PASSWORD_RESET',email:em.value.trim()}).then(function(){er.className='ax good';er.textContent=T.sent.replace('{}',em.value.trim())},function(x){
          if(/EMAIL_NOT_FOUND/.test(x)){er.className='ax good';er.textContent=T.sent.replace('{}',em.value.trim())}else er.textContent=msg(x)});
      }})]);
    b.append(el('h2',{text:reg?T.create:T.sin}),el('p',{class:'ai',text:T.intro}),f,links);
    b.append(el('p',{class:'ah'},[el('a',{href:C.sp,text:C.spt})]));if(RULES)b.append(el('p',{class:'ah'},[el('a',{href:RULES[0],text:RULES[1]})]));
    if(reg){var s=T.agree.split('{}'),g=el('p',{class:'ah'});g.append(s[0],el('a',{href:C.priv,text:T.pp}),s[1]);b.append(g)}
  }
  function open(){
    if(!dlg){dlg=el('dialog',{id:'adlg',class:'adlg'},[el('button',{type:'button',class:'axx','aria-label':T.close,text:'×',on:function(){dlg.close()}}),el('div',{class:'ab'})]);
      D.body.append(dlg);dlg.addEventListener('click',function(e){if(e.target===dlg)dlg.close()})}
    if(!dlg.open)dlg.showModal();body();
    if(me&&(prem==='?'||prem===false))check();
  }
  B.addEventListener('click',open);
  D.querySelectorAll('.lk button').forEach(function(b){b.addEventListener('click',open)});
  me=load();paint();if(me)check();
})();
