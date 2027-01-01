/* 대표의 입금 확인 화면. 주소 뒤의 서명은 대표 메일에만 있다. 보기만 해서는 처리되지 않는다 */
(function(){
var API='https://script.google.com/macros/s/AKfycbxnUP6X57M3JTer8jl56So7u6NucBsU-rota2gJB8LC4-Cr-9x_79cWO_TGRRC6S2Kstg/exec',D=document,$=function(i){return D.getElementById(i)},won=function(n){return Number(n).toLocaleString('ko-KR')+'원'},c=location.hash.slice(1),sure=0;
function el(t,c,x){var e=D.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function go(act){$('y').disabled=$('x').disabled=true;fetch(API,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify({_act:'owner',c:c,act:act||''})}).then(function(r){return r.json()}).then(function(j){$('y').disabled=$('x').disabled=false;
if(!j.success){$('h').textContent=j.message;return}var w=j.status==='입금 대기'||j.status==='기한 지남';
$('h').textContent=act==='pay'&&j.done?'처리했습니다':w?'통장에 들어왔나요?':'이 주문은 '+j.status+' 상태입니다';
$('p').textContent=act==='pay'&&j.done?(j.sent?'손님께 내려받기 메일을 보냈습니다.':'입금은 확인했지만 메일을 보내지 못했습니다. 손님은 주문 화면에서 바로 받을 수 있습니다.'):w?'입금자명과 금액이 아래와 똑같을 때만 누르세요.':j.status==='취소'?'손님은 내려받을 수 없습니다. 돈을 받으셨다면 통장에서 직접 돌려 드리세요.':'';
var a=[['입금자명',j.dep||'무료'],['금액',won(j.total)],['손님',j.name+', '+j.email],['현금영수증',j.receipt||'요청 없음'],['주문번호',j.no]];$('A').tBodies[0].replaceChildren.apply($('A').tBodies[0],a.map(function(x){var r=el('tr'),h=el('th','',x[0]);h.scope='row';r.append(h,el('td','',x[1]));return r}));
$('L').replaceChildren.apply($('L'),j.items.map(function(i){var l=el('li');l.append(el('b','',i[0]),el('span','p',won(i[1])));return l}));$('y').hidden=!w;$('x').hidden=j.status==='취소'},function(){$('y').disabled=$('x').disabled=false;$('h').textContent='연결이 끊겼습니다. 새로고침해 주세요.'})}
$('y').onclick=function(){go('pay')};$('x').onclick=function(){if(!sure){sure=1;$('x').textContent='정말 취소하려면 한 번 더 누르세요';return}go('cancel')};go();
})();
