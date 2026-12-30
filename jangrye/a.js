(function(){'use strict';var $=function(i){return document.getElementById(i)},A=function(q){return[].slice.call(document.querySelectorAll(q))},N=function(e){return parseFloat(String(e.value).replace(/[^\d.]/g,''))||0},F=function(n){return(Math.round(n*10)/10).toLocaleString('ko-KR')},IT=["수의","관","염습과 입관 용품","상주 옷","접객 도우미","장례지도사","운구차와 버스","유골함","제단 꽃","영정 사진","제사 음식","일회용 그릇과 수건"],AV={hall:595,sj:510,gr:595},ex=0;
function calc(){var food=N($('a3'))*N($('a4'))/1e4,T={hall:N($('a1'))*($('a2').value===''?3:N($('a2')))+food+N($('a5')),sj:N($('b1'))+N($('b2'))+N($('b3'))+N($('b4')),gr:N($('c1'))+N($('c2'))+N($('c3'))},sum=0,k;
for(k in T){sum+=T[k];$('t-'+k).textContent=F(T[k])+'만 원';$('v-'+k).style.width=Math.min(100,T[k]/AV[k]*50)+'%';var g=T[k]-AV[k];$('w-'+k).textContent='전국 평균 '+AV[k]+'만 원'+(T[k]?Math.abs(g)<1?', 비슷합니다':', '+F(Math.abs(g))+'만 원 '+(g>0?'많음':'적음'):'')}
$('all').textContent=F(sum)+'만 원';var g=sum-1700;$('cmp').textContent='2025년 전국 평균은 1,700만 원입니다.'+(sum?(Math.abs(g)<1?' 평균과 비슷합니다.':' 평균보다 '+F(Math.abs(g))+'만 원 '+(g>0?'많습니다.':'적습니다.')):'');
$('tip').textContent=(ex?'예시로 넣은 숫자입니다. 받은 견적으로 바꾸세요. ':'')+(food?'손님 음식값이 '+F(food)+'만 원으로 장례식장 몫의 '+Math.round(food/T.hall*100)+'%입니다. 10명분을 덜 시키면 '+F(N($('a4'))/1e3)+'만 원이 줄어듭니다.':'')}
function dup(){var L=[],m=0;IT.forEach(function(n,i){var a=A('[data-a="'+i+'"]')[0],b=A('[data-b="'+i+'"]')[0],c=A('[data-c="'+i+'"]')[0],on=a.checked&&b.checked;a.closest('li').classList.toggle('hit',on);if(on){L.push([n,N(c)]);m+=N(c)}});
$('dr').textContent=L.length?'겹친 것 '+L.length+'가지'+(m?', '+F(m)+'만 원':'')+'입니다. 아래 글로 물어보세요.':'아직 겹친 것이 없습니다.';$('dr').classList.toggle('on',!!L.length);
var q1=N($('q1')),q2=N($('q2')),to=$('to').value.trim(),t=[(to||'○○장례식장')+' 담당자님께','','장례비 청구 내용을 확인하고 싶습니다.'],k=1;
if(q1&&q2&&q2>q1)t.push('',k+++'. 처음에 들은 견적은 '+F(q1)+'만 원인데 청구된 금액은 '+F(q2)+'만 원입니다. 늘어난 '+F(q2-q1)+'만 원이 어떤 항목인지, 누가 언제 주문했는지 알려 주세요.');
if(L.length)t.push('',k+++'. 아래 항목은 상조 상품에 이미 들어 있는데 따로 청구됐습니다. 이유를 알려 주시고, 겹친 것이면 빼 주세요.',L.map(function(x){return'   - '+x[0]+(x[1]?' '+F(x[1])+'만 원':'')}).join('\n'));
t.push('',k+++'. 임대료, 수수료, 장례용품을 항목별로 적은 거래명세서를 보내 주세요. 장사 등에 관한 법률 제29조에 따라 요청합니다.','',k+++'. 쓰지 않은 용품과 뜯지 않은 음식이 있으면 빼고 다시 계산해 주세요.','','답을 글로 받고 싶습니다. 고맙습니다.');$('txt').textContent=t.join('\n')}
A('.rope input').forEach(function(e){e.addEventListener('input',function(){ex=0;calc()})});A('.dp input').forEach(function(e){e.addEventListener('input',dup);e.addEventListener('change',dup)});['q1','q2','to'].forEach(function(i){$(i).addEventListener('input',dup)});
A('[data-c]').forEach(function(e){e.addEventListener('input',function(){if(N(e))A('[data-b="'+e.dataset.c+'"]')[0].checked=true;dup()})});
$('ex').onclick=function(){var v={a1:50,a2:3,a3:150,a4:25000,a5:40,b1:300,b2:120,b3:50,b4:60,c1:15,c2:450,c3:40};for(var k in v)$(k).value=v[k].toLocaleString('ko-KR');ex=1;calc()};
$('cl').onclick=function(){A('.rope input').forEach(function(e){e.value=''});ex=0;calc();$('a1').focus()};
$('cp').onclick=function(){var t=$('txt').textContent,o=function(m){$('cs').textContent=m};(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){o('복사했습니다. 문자나 메일에 붙여 넣으세요.')},function(){var r=document.createRange();r.selectNodeContents($('txt'));var s=getSelection();s.removeAllRanges();s.addRange(r);o('글을 골라 두었습니다. 길게 눌러 복사하세요.')})};
calc();dup()})();
