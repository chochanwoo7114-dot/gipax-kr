/* 보내기 단추: 이 화면의 주소와 권하는 말만 보낸다. 적은 내용은 넣지 않는다 */
(function(){
var s=document.currentScript,t=(s&&s.dataset.t)||document.title,l=(s&&s.dataset.l)||'보낼 사람에게 보내기';
function put(){
  var b=document.querySelector('.paper .bt'),m=document.getElementById('msg');if(!b||document.getElementById('shr'))return;
  var k=document.createElement('button');k.type='button';k.className='ln';k.id='shr';k.textContent=l;b.append(k);
  var say=function(x){if(m)m.textContent=x;k.textContent=/복사/.test(x)?'주소를 복사했습니다':l;setTimeout(function(){k.textContent=l},3000)};
  k.onclick=async function(){
    var u=location.origin+location.pathname+'?from=share';
    if(navigator.share)try{await navigator.share({title:document.title,text:t,url:u});return}catch(e){if(e.name==='AbortError')return}
    try{await navigator.clipboard.writeText(t+' '+u);say('보낼 말과 주소를 복사했습니다. 대화방에 붙여 넣으세요.')}catch(e){say('이 주소를 보내세요: '+u)}
  };
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',put);else put();
})();
