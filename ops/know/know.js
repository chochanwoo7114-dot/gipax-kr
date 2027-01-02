/* 내 경험을 상품으로. 적은 내용은 이 기기에서만 본다 */
(function(){'use strict';var D=document,R=D.getElementById('sell');if(!R)return;
var L=[['세무|세금|부가세|종소세','세금 신고를 대신하거나 남의 세금을 상담해 주는 일은 세무사만 할 수 있습니다. 준비물 챙기기와 장부 정리까지로 좁히세요.'],['법률|소송|계약서 검토|고소|변호','사건마다 법률 상담을 하고 돈을 받는 일은 변호사만 할 수 있습니다. 겪은 차례와 준비물을 알려 주는 데서 멈추세요.'],['노무|해고|산재|임금 체불','신고와 진정을 대신하는 일은 공인노무사나 변호사의 일입니다. 서류 정리와 교육까지로 좁히세요.'],['주식|투자|코인|종목|재테크|펀드','돈을 받고 여러 사람에게 투자 조언을 하려면 금융위원회에 유사투자자문업을 신고해야 합니다. 한 사람씩 맞춰 주는 조언은 등록한 투자자문업자만 할 수 있습니다.'],['치료|다이어트|질병|복약|약국|통증|병원','진단과 치료로 들리는 말은 쓸 수 없습니다. 생활 습관과 기록하는 법까지로 좁히세요.'],['부동산|경매|분양','사고파는 것을 이어 주고 돈을 받는 일은 공인중개사만 할 수 있습니다. 보는 법을 가르치는 데서 멈추세요.']];
var DM={w:'공장에서 불량을 줄이는 일',a:'직원 20명 아래 부품 공장 대표',e:'불량이 왜 나는지 그날 안에 찾기',y:'28',p:'불량 원인 찾는 순서표',h:'3'};
function plan(v){var y=Math.max(0,Math.min(60,+v.y||0)),h=Math.max(0,+v.h||0),w=v.w||DM.w,a=v.a||DM.a,e=v.e||DM.e,p=v.p||DM.p;
var s=[['무료','질문 하나에 제대로 답하기','"'+e+'"에서 가장 먼저 볼 것 세 가지를 글이나 1분 영상으로 적습니다','0원'],
['처음 사는 것','한 장 점검표',p+'. 예시 하나를 채워서 드립니다','1만 원 아래'],
['가장 많이 팔 것','서식과 예시 한 벌',p+'에 빈 서식, 채운 예시 둘, 자주 틀리는 곳을 더합니다','3만~5만 원'],
['직접 봐 주는 것','한 시간 자문','손님 자료를 미리 받아 보고, 끝나면 한 장으로 적어 드립니다','10만 원부터'],
['회사에 파는 것','반나절 교육','그 회사의 실제 자료로 함께 풀어 봅니다. 계약서와 견적서로 받습니다','50만 원부터']];
var g=L.filter(function(x){return new RegExp(x[0]).test(w+' '+e+' '+p)}).map(function(x){return x[1]});
var m=Math.floor(h*4.3*10)/10,cap=Math.max(1,Math.floor(h*4.3/3));
var ask='안녕하세요. '+(y?y+'년 동안 ':'')+w+'을 해 온 ○○○입니다.\n"'+e+'"를 돕는 '+p+'를 만들고 있습니다.\n팔려는 연락이 아니라 여쭙는 글입니다.\n1. 요즘 이 일로 막힌 적이 있으세요?\n2. 그때 어떻게 하셨어요?\n3. 이런 것이 있었다면 돈을 내고 쓰셨을까요? 안 쓰셨다면 까닭이 궁금합니다.';
var pg='제목: '+e+', 이 한 장으로 시작하세요\n\n누구에게 맞나요\n'+a+'\n\n누구는 사지 마세요\n이미 잘되고 있는 분, 대신 해 주기를 바라는 분\n\n무엇을 받나요\n'+p+', 빈 서식, 채운 예시 둘\n\n누가 만들었나요\n'+(y?w+' '+y+'년':w)+'. 확인할 수 있는 경력이나 결과 하나를 여기에 적으세요\n\n얼마인가요\n처음에는 3만 원대 하나만 겁니다\n\n환불은요\n받지 못했거나 설명과 다르면 돌려드립니다. 파일을 연 뒤의 기준을 미리 적으세요\n\n약속하지 않는 것\n매출이나 합격, 결과를 보장하지 않습니다';
return {s:s,g:g,ask:ask,pg:pg,m:m,cap:cap}}
if(typeof module!=='undefined')module.exports={plan:plan,L:L,DM:DM};
var $=function(i){return D.getElementById(i)},K='gipax-sell',F=['w','a','e','y','p','h'];
function el(t,c,x){var e=D.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function run(){var v={};F.forEach(function(k){v[k]=$('sl-'+k).value.trim()});var r=plan(v),b=$('sl-s');b.textContent='';
r.s.forEach(function(x){var l=el('li'),a=el('div');a.append(el('small','',x[0]),el('b','',x[1]),el('span','',x[2]));l.append(a,el('strong','',x[3]));b.append(l)});
var n=$('sl-g');n.textContent='';n.hidden=!r.g.length;r.g.forEach(function(x){n.append(el('p','',x))});
$('sl-t').textContent=r.m?'한 주에 '+v.h+'시간이면 한 달에 '+r.m+'시간입니다. 한 시간 자문은 준비와 정리까지 세 시간쯤 들어, 한 달에 '+r.cap+'건까지만 받으세요. 더 벌려면 자문을 늘리지 말고 한 벌을 파세요.':'한 주에 낼 수 있는 시간을 적으면 몇 건까지 받을 수 있는지 나옵니다.';
$('sl-ask').textContent=r.ask;$('sl-pg').textContent=r.pg;try{localStorage.setItem(K,JSON.stringify(v))}catch(e){}}
try{var s=JSON.parse(localStorage.getItem(K)||'null');if(s)F.forEach(function(k){if(typeof s[k]==='string')$('sl-'+k).value=s[k]})}catch(e){}
$('sl-f').addEventListener('input',run);$('sl-f').addEventListener('submit',function(e){e.preventDefault()});
R.querySelectorAll('[data-cp]').forEach(function(b){b.onclick=function(){navigator.clipboard.writeText($(b.dataset.cp).textContent).then(function(){$('sl-o').textContent='복사했습니다.'},function(){$('sl-o').textContent='복사하지 못했습니다. 글을 길게 눌러 복사해 주세요.'})}});run()})();
