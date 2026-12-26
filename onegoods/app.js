(function(){var $=function(i){return document.getElementById(i)},CK=[["go", "공급처에 가 보거나 견본을 받아 한 달 써 보세요."], ["pf", "공급처에 시험 성적서와 인증서를 달라고 하고, 발급한 곳에 진짜인지 물어보세요."], ["ad", "광고 문장을 한 줄씩 적고 옆에 근거 자료 이름을 쓰세요. 빈칸인 문장은 지우세요."], ["ex", "우리 지역이나 온라인에서만이라도 독점으로 팔 수 있는지 공급처에 물어보세요."], ["nm", "특허정보 검색 서비스 키프리스에서 같은 이름이 있는지 찾아보세요."]],k=0,mine=0;
function n(i,mx){var v=parseFloat(String($(i).value).replace(/[^0-9.]/g,""));v=isFinite(v)?v:0;return Math.min(v,mx||1e9)}
function man(x){x=Math.round(x);var e=Math.floor(x/1e4),r=x%1e4;return (e?e.toLocaleString("ko-KR")+"억"+(r?" ":""):"")+(r||!e?r.toLocaleString("ko-KR")+"만":"")+" 원"}
function days(c,net){return net>=0?Infinity:Math.max(0,Math.floor(c/-net*30))}
function dt(d){return d===Infinity?"줄지 않음":d>=720?Math.floor(d/365)+"년 넘게":d+"일"}
function calc(){var c=n("c"),f=n("f"),s=n("s"),m=1-n("v",100)/100,t=n("t",100)/100,q=n("q"),N=Math.max(1,Math.round(n("n",24)))||1,a=s*m-f,b=s*(1-t)*m-f,need=Math.max(0,-b)*N;return{c:c,q:q,N:N,a:a,b:b,d1:days(c,a),d2:days(c,b),d3:days(Math.max(0,c-q),b),cap:Math.max(0,c-need),need:need}}
function draw(){var x=calc(),g=$("g").value.trim()||"새 상품",R=[["지금 이대로",x.d1],["가장 큰 판매처가 끊기면",x.d2],["물량을 사고 나서 끊기면",x.c<x.q?-1:x.d3]],goal=x.N*30;
$("run").innerHTML=R.map(function(r){var d=r[1],w=d<0?0:Math.min(100,d/180*100),o=d<0?"통장 돈보다 큼":dt(d),inb=w>45;return '<div class="r"><span>'+r[0]+'</span><div class="tr"><i class="'+(d<goal?"bad":"")+'" style="width:'+w+'%"></i><b style="'+(inb?"left:0;color:#fff":"left:"+w+"%")+'">'+o+'</b></div></div>'}).join("")+'<div class="ax" aria-hidden="true"><span>1달</span><span>2달</span><span>3달</span><span>4달</span><span>5달</span><span>6달</span></div>';
$("run").setAttribute("aria-label",R.map(function(r){return r[0]+" "+(r[1]<0?"통장 돈보다 큼":dt(r[1]))}).join(", "));
var ok=x.q<=x.cap,h='<p class="v">'+(x.cap<1?"지금은 새로 들여오지 마세요":ok?"이 물량은 버틸 수 있습니다":man(Math.floor(x.cap))+"까지만 들여오세요")+'</p>';
if(x.b>=0){if(x.cap>=1)h+="<p>가장 큰 판매처가 끊겨도 고정비는 채워집니다. 통장 돈 "+man(x.c)+" 안에서 정하면 됩니다.</p>"}else h+="<p>가장 큰 판매처가 끊기면 한 달에 "+man(-x.b)+"이 모자랍니다. "+x.N+"달을 버티려면 "+man(x.need)+"은 남겨 두어야 합니다.</p>";
if(!ok&&x.cap>=1)h+="<p>사려는 "+man(x.q)+"보다 "+man(x.q-Math.floor(x.cap))+" 적습니다. 나눠 받거나, 팔린 만큼 값을 치르는 조건을 먼저 물어보세요.</p>";
if(x.cap<1)h+="<p>"+(x.need>x.c?"통장 돈이 "+man(x.need-x.c)+" 모자랍니다.":"통장에 들여올 돈이 없습니다.")+" 판매처를 하나 더 늘리거나 고정비를 줄인 뒤에 다시 계산하세요. 공급처에는 견본만 부탁하세요.</p>";
if(x.a<0)h+="<p><b>지금도 한 달에 "+man(-x.a)+"씩 줄고 있습니다.</b> 새 상품보다 이 숫자를 먼저 고쳐야 합니다.</p>";
if(n("t",100)>=50)h+="<p>매출의 절반 이상이 한 곳에서 나옵니다. 새 상품은 그 판매처가 아닌 곳에서 먼저 팔아 보세요.</p>";
$("r").innerHTML=h;$("r").className="res"+(ok&&x.cap>=1?"":" bad");
var A=n("a"),B=n("b"),ms=CK.filter(function(y){return !$(y[0]).checked}),z=A&&B?A/B:0,p=z>=1.05?(z>=1.95?(Math.round(z*10)/10)+"배":Math.round((z-1)*100)+"%")+(z>=1.95?" 비쌉니다":" 더 비쌉니다"):z&&z<=.95?Math.round((1-z)*100)+"% 쌉니다":z?"값이 비슷합니다":"두 값을 적어 주세요";
h='<p class="v">'+(ms.length?"근거 5가지 중 "+(5-ms.length)+"가지":"근거가 다 있습니다")+'</p><p>비슷한 상품과 견주면 '+p+(z?".":"")+(z>=1.95&&ms.length>2?" 까닭을 보여 주지 못하면 팔기 어렵습니다. 광고보다 근거를 먼저 만드세요.":"")+"</p>";
h+=ms.length?"<h3>먼저 할 일</h3><ol>"+ms.slice(0,3).map(function(y){return "<li>"+y[1]+"</li>"}).join("")+"</ol>":"<p>이제 광고를 시작해도 됩니다. 그래도 첫 물량은 위에서 나온 금액을 넘기지 마세요.</p>";
$("r2").innerHTML=h;$("r2").className="res"+(ms.length>2?" bad":"");if(!mine)txt()}
function txt(){var x=calc(),g=$("g").value.trim()||"새 상품",cap=Math.min(x.q||x.cap,Math.floor(x.cap)),ms=CK.filter(function(y){return !$(y[0]).checked}).map(function(y){return y[0]}),L=[];
if(!k){L.push("견본을 먼저 받아 볼 수 있을까요? 값과 배송비를 알려 주세요.");if(cap>=1)L.push("첫 주문은 "+man(cap)+" 안에서 하려고 합니다. 가장 적게 살 수 있는 수량을 알려 주세요.");L.push("팔린 만큼만 값을 치르거나, 안 팔린 물건을 돌려드리는 조건이 되나요?");if(ms.indexOf("pf")>=0)L.push("시험 성적서와 인증서 사본을 보내 주세요. 발급한 곳에 제가 확인해도 될까요?");if(ms.indexOf("ex")>=0)L.push("우리 지역이나 온라인에서만이라도 저만 팔 수 있는 조건이 있나요?");if(ms.indexOf("ad")>=0)L.push("광고에 써도 되는 말과 쓰면 안 되는 말을 알려 주세요.");
$("o").value="안녕하세요. (가게 이름)의 (이름)입니다.\n"+g+"에 관심이 있어 조건을 여쭙니다.\n\n"+L.map(function(y,i){return (i+1)+". "+y}).join("\n")+"\n\n(날짜)까지 답을 주시면 그 주에 첫 주문을 정하겠습니다.\n연락처: (전화번호)"}
else $("o").value="안녕하세요. (가게 이름)의 (이름)입니다.\n(날짜)에 드리기로 한 대금 (금액)원이 늦어지게 되어 먼저 말씀드립니다.\n\n까닭: (한 문장으로 적으세요)\n\n1. (날짜)까지 (금액)원을 먼저 드리겠습니다.\n2. 남은 (금액)원은 (날짜)까지 드리겠습니다.\n3. 날짜를 지키기 어려워지면 하루 전에 제가 먼저 전화드리겠습니다.\n\n직접 찾아뵙고 말씀드리고 싶습니다. (요일)이나 (요일) 가운데 언제가 편하신가요?\n기다려 주셔서 고맙습니다.\n연락처: (전화번호)"}
document.querySelector("main").addEventListener("input",function(e){if(e.target.id==="o"){mine=1;return}draw()});
$("ps").addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var v=b.dataset.v.split(",");["c","f","s","v","t","q","n"].forEach(function(i,j){$(i).value=v[j]});draw()});
$("tb").addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;k=+b.dataset.k;mine=0;[].forEach.call($("tb").children,function(c){var on=c===b;c.setAttribute("aria-pressed",on);c.className="b"+(on?"":" o")});txt()});
$("cp").addEventListener("click",function(){var o=$("o");(navigator.clipboard?navigator.clipboard.writeText(o.value):Promise.reject()).then(function(){$("m").textContent="복사했습니다. 괄호 안을 채워 보내세요."}).catch(function(){o.focus();o.select();$("m").textContent="글을 골라 두었습니다. 복사해서 쓰세요."})});draw()})();