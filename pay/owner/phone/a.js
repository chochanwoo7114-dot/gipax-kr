/* 대표 휴대폰 잇기. 주소 뒤의 서명은 대표 메일에만 있다 */
(function(){
var API='https://script.google.com/macros/s/AKfycbxnUP6X57M3JTer8jl56So7u6NucBsU-rota2gJB8LC4-Cr-9x_79cWO_TGRRC6S2Kstg/exec',$=function(i){return document.getElementById(i)},c=location.hash.slice(1),url='',sure=0,n=0,tm;
function post(o){o._act='phone';return fetch(API,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify(o)}).then(function(r){return r.json()})}
function off(){$('m').textContent='연결이 끊겼습니다. 인터넷을 확인하고 다시 눌러 주세요.'}
function go(act){clearTimeout(tm);$('m').textContent='';post({c:c,act:act||''}).then(function(j){if(!j.success){$('ask').hidden=false;$('go').hidden=true;$('m').textContent=j.message||'다시 해 주세요.';return}
url=API+'?k='+j.key;$('go').hidden=false;$('st').textContent=j.seen?'이어졌습니다. 마지막 알림을 받은 때: '+j.seen:'아직 이어지지 않았습니다. 아래 차례대로 해 주세요.';if(act==='new'){$('m').textContent='새 주소로 바꿨습니다. MacroDroid의 주소 칸에 다시 붙여 넣어 주세요.'}if(!j.seen&&n++<60)tm=setTimeout(go,20000)},off)}
$('mk').onclick=function(){$('mk').disabled=true;post({}).then(function(){$('m').textContent='대표 메일로 보냈습니다. 휴대폰에서 그 메일을 열어 주세요.'},function(){$('mk').disabled=false;off()})};
$('cu').onclick=function(){navigator.clipboard.writeText(url).then(function(){$('c1').textContent='복사했습니다. 다른 사람에게 보내지 마세요.'},function(){$('c1').textContent='복사하지 못했습니다. 크롬에서 열어 주세요.'})};
$('ck').onclick=function(){go()};$('nw').onclick=function(){if(!sure){sure=1;$('nw').textContent='지금 주소를 못 쓰게 하려면 한 번 더 누르세요';return}sure=0;$('nw').textContent='휴대폰을 잃어버렸을 때: 새 주소로 바꾸기';go('new')};
if(c)go();else $('ask').hidden=false;
})();
