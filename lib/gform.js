/* GIP 신규 홈 공통 접수 — 우리 접수기. 사용: <form data-gform="홈 이름"> + 필수 칸 required + 동의 체크 [data-agree] + 결과 [data-msg] */
(function(){
  var INBOX='https://script.google.com/macros/s/AKfycbxnUP6X57M3JTer8jl56So7u6NucBsU-rota2gJB8LC4-Cr-9x_79cWO_TGRRC6S2Kstg/exec';
  function init(f){
    f.noValidate=true;var home=f.getAttribute('data-gform'), msg=f.querySelector('[data-msg]'), btn=f.querySelector('button[type=submit]'), label=btn?btn.textContent:'';
    f.addEventListener('submit',function(e){
      e.preventDefault(); if(msg){msg.className='gf-msg';msg.textContent='';}
      var hp=f.querySelector('[name=_honey]'); if(hp&&hp.value) return;
      var req=[].slice.call(f.querySelectorAll('[required]'));
      for(var i=0;i<req.length;i++){var el=req[i];
        if(el.type==='checkbox'?!el.checked:!String(el.value).trim()){var lb=f.querySelector('label[for="'+el.id+'"]');if(msg){msg.className='gf-msg er';msg.textContent=el.type==='checkbox'?'개인정보 수집 안내에 동의해 주세요.':((lb?lb.textContent.replace(/\s*\(.*\)/,''):'필수')+' 칸을 채워 주세요.');}el.focus();return;}}
      var data={_subject:'[GIP 접수]['+home+'] '+((f.querySelector('[data-title]')||{}).value||''),_template:'table',_captcha:'false','접수 홈':home,'접수 페이지':location.href};
      [].forEach.call(f.elements,function(el){if(!el.name||el.name.charAt(0)==='_'||el.type==='submit')return;if((el.type==='radio'||el.type==='checkbox')&&!el.checked)return;var lb=f.querySelector('label[for="'+el.id+'"]');var k=el.getAttribute('data-k')||(lb?lb.textContent.trim():el.name);data[k]=data[k]?data[k]+', '+el.value:el.value;});
      try{var rf=JSON.parse(localStorage.getItem('gip-ref')||'{}').c;if(rf)data['소개한 파트너']=rf;}catch(e){}
      if(btn){btn.disabled=true;btn.textContent='보내는 중';}
      fetch(INBOX,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8','Accept':'application/json'},body:JSON.stringify(data)})
        .then(function(r){return r.json()}).then(function(j){if(j&&(j.success===true||j.success==='true')){if(msg){msg.className='gf-msg ok';msg.textContent=f.getAttribute('data-ok')||'접수했습니다. 영업일 기준 2일 안에 담당자가 연락드립니다.';}f.reset();}else throw 0;})
        .catch(function(){if(msg){msg.className='gf-msg er';msg.textContent='보내지 못했습니다. 잠시 뒤 다시 누르시거나 02-783-3114로 전화 주세요.';}})
        .then(function(){if(btn){btn.disabled=false;btn.textContent=label;}});
    });
  }
  function go(){[].forEach.call(document.querySelectorAll('form[data-gform]'),init);}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
