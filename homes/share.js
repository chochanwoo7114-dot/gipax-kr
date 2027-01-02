/* 보내기와 휴대폰 첫 화면에 두기 단추.
   보내기 단추: 이 화면의 주소와 권하는 말만 보낸다. 적은 내용은 넣지 않는다 */
(function(){
var s=document.currentScript,t=(s&&s.dataset.t)||document.title,l=(s&&s.dataset.l)||'보낼 사람에게 보내기';
function put(){
  var b=document.querySelector('.paper .bt'),m=document.getElementById('msg');if(!b||document.getElementById('shr'))return;
  var k=document.createElement('button');k.type='button';k.className='ln';k.id='shr';k.textContent=l;b.append(k);
  var say=function(x){if(m)m.textContent=x;k.textContent=/복사/.test(x)?'주소를 복사했습니다':l;setTimeout(function(){k.textContent=l},3000)};
  k.onclick=async function(){
    var u=location.origin+location.pathname+'?utm_source=share&utm_medium=friend';
    if(navigator.share)try{await navigator.share({title:document.title,text:t,url:u});return}catch(e){if(e.name==='AbortError')return}
    try{await navigator.clipboard.writeText(t+' '+u);say('보낼 말과 주소를 복사했습니다. 대화방에 붙여 넣으세요.')}catch(e){say('이 주소를 보내세요: '+u)}
  };
}
/* 휴대폰 첫 화면에 두기: 휴대폰에서 둘 수 있을 때만 보인다. 이미 둔 사람에게는 보이지 않는다 */
var ask=null,ua=navigator.userAgent,ios=/iPhone|iPad|iPod/.test(ua)&&/Safari/.test(ua)&&!/CriOS|FxiOS|KAKAOTALK|NAVER|Instagram|FBAN|FBAV/.test(ua),phone=/Android|iPhone|iPad|iPod/.test(ua),on=navigator.standalone||(window.matchMedia&&matchMedia('(display-mode:standalone)').matches);
function pin(){
  var b=document.querySelector('.paper .bt'),m=document.getElementById('msg'),o=document.getElementById('pin');
  if(!b||!phone||on||!(ask||ios))return;
  if(!o){o=document.createElement('button');o.type='button';o.className='ln';o.id='pin';o.textContent='휴대폰 첫 화면에 두기';b.append(o)}
  o.onclick=function(){
    if(ask){ask.prompt();ask=null;o.remove();return}
    var t='아래쪽 공유 단추를 누르고 홈 화면에 추가를 고르세요.';if(m)m.textContent=t;o.textContent=t;
  };
}
addEventListener('beforeinstallprompt',function(e){if(!phone)return;e.preventDefault();ask=e;pin()});
addEventListener('appinstalled',function(){var o=document.getElementById('pin');if(o)o.remove()});
/* 첫 화면에 둔 사람이 열면 오늘 할 일 하나를 보인다. 날마다 번갈아 나온다 */
function today(){
  var a=((s&&s.dataset.d)||'').split('|').filter(Boolean),f=document.getElementById('fm');if(!on||!a.length||!f||document.getElementById('tdy'))return;
  var n=new Date(),i=Math.floor((n-n.getTimezoneOffset()*6e4)/864e5)%a.length,p=document.createElement('p');p.id='tdy';p.style.cssText='margin:0 0 16px;padding:14px 18px;border:2px solid currentColor;border-radius:8px;font-weight:700';p.textContent='오늘 할 일: '+a[i];f.insertBefore(p,f.firstChild);
}
function go(){put();pin();today()}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
