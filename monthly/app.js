(function(){
var $=function(i){return document.getElementById(i)},won=function(n){return Math.round(n).toLocaleString('ko-KR')+'원'};
// 상품, 한 달 값, 한 달 횟수, 한 번 재료비, 한 번 걸리는 분, 채울 고정비, 지금 손님, 매달 새 손님, 100명 중 그만두는 사람
var P={
빵집:['매주 식빵 한 봉지',26000,4,2200,5,900000,8,7,8],
꽃집:['격주 작은 꽃다발',39000,2,9000,15,800000,5,5,10],
반찬가게:['매주 반찬 네 가지',72000,4,9500,15,1200000,6,4,8],
카페:['한 달 커피 20잔',58000,20,900,2,900000,10,6,10],
세차장:['한 달 두 번 손세차',69000,2,4000,45,900000,4,3,7],
'에어컨·필터 청소':['달마다 필터 점검',29000,1,3000,40,800000,5,5,5],
미용실:['달마다 뿌리 정리',35000,1,3500,40,900000,6,5,8],
수선집:['한 달 세 벌 수선',25000,3,800,25,500000,4,3,8],
'컴퓨터·기기 수리':['우리 사무실 달마다 점검',88000,1,3000,90,900000,2,2,4],
청소업체:['매주 사무실 청소',240000,4,5000,120,1500000,2,1,4],
'공방·교실':['매주 한 번 정기반',110000,4,7000,30,1200000,6,3,9],
다른가게:['우리 가게 정기 이용',39000,2,4000,20,800000,5,4,8]};
var F=['shop','kind','nm','pr','ct','mt','mi','hr','fx','now','add','out1','fe','hw','pay'],K='gipax-monthly';
function v(i){return $(i).value.trim()}
function num(i,lo,hi){var n=parseFloat(String($(i).value).replace(/[^0-9.]/g,''));if(!isFinite(n))n=0;return Math.min(hi,Math.max(lo,n))}
function get(){return{shop:v('shop')||'우리 가게',nm:v('nm')||'정기 이용',pr:num('pr',0,1e8),ct:Math.round(num('ct',1,100)),mt:num('mt',0,1e8),mi:num('mi',0,6000),hr:num('hr',0,744),fx:num('fx',0,1e10),now:Math.floor(num('now',0,1e5)),add:num('add',0,1e5),out:num('out1',0,100),fe:num('fe',0,50),hw:v('hw')||'가게나 전화',auto:$('pay').value==='auto'}}
function calc(d){var one=d.pr*(1-d.fe/100)-d.mt*d.ct,min=d.mi*d.ct,cap=min>0?Math.floor(d.hr*60/min+1e-9):Infinity,need=one>0?Math.ceil(d.fx/one-1e-9):0,
 n=d.now,m=[],full=0;
 for(var i=0;i<12;i++){n=n*(1-d.out/100)+d.add;if(n>cap){n=cap;if(!full)full=i+1}m.push(Math.floor(n+1e-9))}
 var hit=0;for(i=0;i<12;i++)if(one>0&&m[i]>=need){hit=i+1;break}
 return{one:one,cap:cap,need:need,m:m,full:full,hit:hit,top:d.out>0?Math.floor(d.add/(d.out/100)+1e-9):Infinity,ph:min>0?one/(min/60):0,left:one*m[11]-d.fx,lose:d.now*d.out/100}}
var tab=0,T=['안내 글','단골에게 권하는 말','시작 확인 문자','다음 달 안내','그만둘 때 답장'];
function txt(d,i){var c='한 달 '+d.ct+'번',pay=d.auto?'한 달마다 자동으로 결제됩니다. 결제 전에 미리 알려 드립니다.':'한 달씩 따로 받습니다. 자동으로 다시 결제되지 않습니다.';
 return[
 d.nm+'\n\n'+d.shop+' 단골손님을 위한 정기 이용입니다.\n\n받는 것: '+d.nm+', '+c+'\n한 달 값: '+won(d.pr)+'\n돈 내는 방법: '+pay+'\n그만두기: 언제든 말씀하시면 됩니다. 받지 않은 만큼 계산해 돌려드립니다.\n\n신청은 '+d.hw+'로 해 주세요.',
 '자주 오시니까 말씀드려요. '+d.nm+', '+c+'에 '+won(d.pr)+'으로 정해 두시면 매번 따로 주문하지 않으셔도 됩니다. 한 달만 해 보시고 맞지 않으면 그만두셔도 괜찮아요.',
 d.shop+'입니다. '+d.nm+' 신청 감사합니다.\n시작하는 날: [날짜]\n받는 횟수: '+c+'\n받은 돈: '+won(d.pr)+'\n그만두거나 날짜를 바꾸실 때는 '+d.hw+'로 알려 주세요.',
 d.auto?d.shop+'입니다. [날짜]에 '+d.nm+' 다음 달 값 '+won(d.pr)+'이 결제됩니다.\n그만두시려면 그 전날까지 '+d.hw+'로 알려 주세요.\n지난달 받으신 횟수: [횟수]번':d.shop+'입니다. '+d.nm+' 이번 달이 [날짜]에 끝납니다.\n지난달 받으신 횟수: [횟수]번\n다음 달에도 받으시려면 '+d.hw+'로 알려 주세요. 답이 없으시면 여기서 마칩니다.',
 '알려 주셔서 고맙습니다. '+d.nm+'은 [날짜]로 마치겠습니다.\n받지 않으신 [횟수]번 값 [금액]원은 [날짜]까지 돌려드리겠습니다.\n아쉬웠던 점을 하나만 알려 주시면 고치겠습니다.'][i]}
function draw(){var d=get(),c=calc(d),r=$('res'),big,p='';
 var capT=c.cap===Infinity?'시간을 넣으면 나옵니다':c.cap.toLocaleString('ko-KR')+'명';
 if(c.one<=0){big='<p class="big bad">'+(c.one<0?'손님이 늘수록 손해입니다':'한 달 값을 정해 주세요')+'</p>';p=(c.one<0?'한 명마다 한 달에 '+won(-c.one)+'씩 모자랍니다.':'재료비와 수수료를 빼면 남는 돈이 없습니다.')+' 한 달 값을 올리거나 횟수를 줄이세요.'}
 else if(c.need>c.cap){big='<p class="big bad">시간이 먼저 모자랍니다</p>';p='고정비를 채우려면 '+c.need.toLocaleString('ko-KR')+'명이 필요한데, 쓸 수 있는 시간으로는 '+c.cap.toLocaleString('ko-KR')+'명까지 받을 수 있습니다. 값을 올리거나 한 번에 걸리는 시간을 줄이세요.'}
 else{big='<p class="big">정기 손님 '+c.need.toLocaleString('ko-KR')+'명이면 고정비가 채워집니다</p>';
  p=c.hit?(c.hit===1?'이대로면 첫 달부터 채워집니다.':'이대로면 '+c.hit+'달째에 채워집니다.'):(c.top<c.need?'지금처럼 들어오고 나가면 '+c.top.toLocaleString('ko-KR')+'명쯤에서 멈춥니다. 새 손님보다 그만두는 까닭부터 물어보세요.':'1년 안에는 채워지지 않습니다. 새 손님을 조금 더 모아야 합니다.')}
 r.innerHTML=big+'<p>'+p+'</p><table><tr><th>한 명이 한 달에 남기는 돈</th><td>'+(c.one<0?'손해 ':'')+won(Math.abs(c.one))+'</td></tr><tr><th>내 한 시간에 남는 돈</th><td>'+(c.ph?(c.ph<0?'손해 ':'')+won(Math.abs(c.ph)):'시간을 넣으세요')+'</td></tr><tr><th>내 시간으로 받을 수 있는 손님</th><td>'+capT+'</td></tr><tr><th>1년 뒤 정기 손님</th><td>'+c.m[11].toLocaleString('ko-KR')+'명</td></tr><tr><th>1년 뒤 고정비를 내고</th><td>'+(c.left<0?'모자란 돈 ':'남는 돈 ')+won(Math.abs(c.left))+'</td></tr></table>';
 var mx=Math.max(c.one>0?c.need:0,Math.max.apply(0,c.m),1)*1.14,h='';
 c.m.forEach(function(n,i){var ok=c.one>0&&n>=c.need;h+='<li class="'+(ok?'ok':'')+'"><span class="bar" style="height:'+Math.max(.5,n/mx*100).toFixed(1)+'%"><span class="n">'+n.toLocaleString('ko-KR')+'</span></span><span class="mo">'+(i+1)+'달째</span></li>'});
 $('bars').innerHTML=h;var ln=$('line');ln.hidden=!(c.one>0&&c.need>0);ln.style.bottom=(c.need/mx*100).toFixed(1)+'%';ln.textContent='고정비가 채워지는 '+c.need.toLocaleString('ko-KR')+'명';
 $('cap').textContent=c.full?c.full+'달째부터 내 시간이 가득 차서 더 받지 못하는 것으로 셌습니다.':'새 손님과 그만두는 손님을 넣어 셈한 예상입니다.';
 $('out').textContent=txt(d,tab);if($('keep').checked)save()}
function save(){var o={};F.forEach(function(i){o[i]=$(i).value});try{localStorage.setItem(K,JSON.stringify(o))}catch(e){}}
function preset(){var p=P[$('kind').value];['nm','pr','ct','mt','mi','fx','now','add','out1'].forEach(function(i,n){$(i).value=typeof p[n]=='number'?p[n].toLocaleString('ko-KR'):p[n]})}
Object.keys(P).forEach(function(k){$('kind').add(new Option(k==='다른가게'?'다른 가게':k,k))});
var had=0;try{var s=JSON.parse(localStorage.getItem(K)||'null');if(s&&typeof s=='object'){if(!P[s.kind])s.kind='빵집';F.forEach(function(i){if(typeof s[i]=='string')$(i).value=s[i].slice(0,60)});$('keep').checked=true;had=1}}catch(e){}
if(!had)preset();
T.forEach(function(t,i){var b=document.createElement('button');b.type='button';b.textContent=t;b.setAttribute('aria-pressed',i===0);b.onclick=function(){tab=i;[].forEach.call($('tabs').children,function(q,j){q.setAttribute('aria-pressed',j===i)});$('cm').textContent='';draw()};$('tabs').appendChild(b)});
F.forEach(function(i){$(i).addEventListener('input',function(){if(i==='kind')preset();draw()})});
$('keep').addEventListener('change',function(){if(this.checked)save();else try{localStorage.removeItem(K)}catch(e){}});
$('cp').onclick=function(){var t=$('out').textContent,m=$('cm'),ok=function(){m.textContent='복사했습니다. 대괄호 안을 채워 쓰세요.'},no=function(){var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();var y=0;try{y=document.execCommand('copy')}catch(e){}a.remove();y?ok():m.textContent='복사하지 못했습니다. 글을 길게 눌러 복사하세요.'};
 if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(ok,no);else no()};
draw();
})();
