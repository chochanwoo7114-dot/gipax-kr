(function(){
var $=function(i){return document.getElementById(i)},won=function(n){return Math.round(n).toLocaleString('ko-KR')+'원'};
var P={
떡집:['떡 빚고 가져가기','내가 빚은 떡 한 상자',90,9000,8,35000],
빵집:['식빵 굽는 아침','갓 구운 식빵 하나',120,8000,6,45000],
카페:['내 입맛 커피 찾기','직접 고른 원두 한 봉지',60,7000,6,30000],
꽃집:['계절 꽃다발 만들기','내가 묶은 꽃다발',60,18000,6,45000],
도자기공방:['내 밥그릇 빚기','구워서 보내 주는 그릇 하나',90,10000,6,45000],
방앗간:['참기름 짜는 날','내가 짠 참기름 한 병',50,15000,8,30000],
양조장:['술 빚는 집 한 바퀴','시음과 작은 술 한 병',70,9000,10,30000],
수선집:['낡은 옷 고쳐 입기','내 손으로 고친 옷 한 벌',90,4000,5,35000],
목공소:['나무 도마 깎기','내 도마 하나',120,16000,5,55000],
농장:['오늘 딴 채소 한 바구니','직접 딴 채소',60,8000,15,20000],
사진관:['가족사진 직접 찍어 보기','인화한 사진 두 장',60,5000,4,40000],
다른가게:['우리 가게 하루 체험','가져가는 것 하나',60,8000,6,30000]};
var F=['shop','kind','nm','tk','mi','mt','mx','pr','hr','fx','fe','wh','hw'],K='gipax-oneday';
function v(i){return $(i).value.trim()}
function num(i,lo,hi){var n=parseFloat(String($(i).value).replace(/[^0-9.]/g,''));if(!isFinite(n))n=0;return Math.min(hi,Math.max(lo,n))}
function get(){return{shop:v('shop')||'우리 가게',nm:v('nm')||'하루 체험',tk:v('tk'),mi:Math.round(num('mi',10,600)),mt:num('mt',0,1e7),mx:Math.round(num('mx',1,500)),pr:num('pr',0,1e7),hr:num('hr',0,1e6),fx:num('fx',0,1e8),fe:num('fe',0,50),wh:v('wh')||'날짜는 함께 정합니다',hw:v('hw')||'댓글이나 전화'}}
function calc(d){var one=d.pr*(1-d.fe/100)-d.mt,base=d.fx+d.hr*(d.mi+60)/60,at=function(n){return one*n-base};
 var min=one>0?Math.max(1,Math.ceil(base/one-1e-9)):0,half=Math.max(1,Math.ceil(d.mx/2)),want=Math.ceil((base/half+d.mt)/(1-d.fe/100)/1000-1e-9)*1000;
 return{one:one,base:base,min:min,half:half,full:at(d.mx),hv:at(half),want:want,ok:one>0&&min<=d.mx}}
var tab=0,T=['모집 글','단골 문자','신청 답장','전날 안내','끝난 뒤 글'];
function txt(d,c,i){var n=c.ok?c.min:0,h=Math.floor(d.mi/60),m=d.mi%60,t=(h?h+'시간':'')+(h&&m?' ':'')+(m?m+'분':''),tk=d.tk?'\n가져가는 것: '+d.tk:'';
 return[
 d.nm+'\n\n'+d.shop+'에서 직접 해 봅니다. 처음이어도 옆에서 알려 드려요.\n\n걸리는 시간: '+t+tk+'\n한 번에 받는 사람: '+d.mx+'명\n요금: 한 사람 '+won(d.pr)+'\n날짜: '+d.wh+'\n\n'+(n?n+'명이 모이면 열고, 모이지 않으면 열지 않습니다. 그때는 받은 돈을 모두 돌려드려요.\n\n':'')+'함께하고 싶은 분은 '+d.hw+'로 알려 주세요.',
 '(광고) '+d.shop+'\n단골손님께 먼저 알려 드립니다. '+d.nm+' 자리를 '+d.mx+'명만 받아요.\n날짜: '+d.wh+'\n요금: '+won(d.pr)+'\n신청: '+d.hw+'\n무료 수신거부 [번호를 넣으세요]',
 d.nm+' 신청 잘 받았습니다.\n지금은 자리를 맡아 둔 상태예요. '+(n?n+'명이 모이면 ':'')+'날짜를 확정해 알려 드리겠습니다.\n먹으면 안 되는 음식이나 몸이 불편한 곳이 있으면 미리 말씀해 주세요.',
 '내일은 '+d.nm+' 하는 날입니다.\n장소: '+d.shop+' [주소를 넣으세요]\n걸리는 시간: '+t+'\n편한 옷으로 오시고 10분 먼저 도착해 주세요. 못 오시게 되면 오늘 안에 알려 주세요.',
 '오늘 '+d.nm+' 자리에 와 주셔서 고맙습니다.\n좋았던 점 하나, 아쉬운 점 하나만 답장으로 알려 주세요. 다음에는 그 말씀대로 고쳐 놓겠습니다.\n다음 날짜를 먼저 받고 싶으면 "다음"이라고 보내 주세요.'][i]}
function draw(){var d=get(),c=calc(d),r=$('res');
 $('tk-s').textContent=d.shop;$('tk-n').textContent=d.nm;$('tk-w').textContent=d.wh;$('tk-p').textContent=won(d.pr);$('tk-m').textContent=c.ok?c.min+'명이 모이면 엽니다':'요금을 다시 정하세요';
 if(c.one<=0)r.innerHTML='<p class="big bad">한 명 올 때마다 '+won(-c.one)+' 손해</p><p>재료비와 수수료가 요금보다 큽니다. 요금을 <b>'+won(c.want)+'</b>쯤으로 올리거나 재료를 줄이세요.</p>';
 else if(!c.ok)r.innerHTML='<p class="big bad">다 차도 '+won(-c.full)+' 모자랍니다</p><p>'+c.min+'명이 와야 본전인데 자리는 '+d.mx+'개입니다. 절반만 와도 본전이 되는 요금은 <b>'+won(c.want)+'</b>입니다.</p>';
 else r.innerHTML='<p class="big">'+c.min+'명부터 남습니다</p><table><tr><th>'+d.mx+'명이 다 오면</th><td>'+(c.full<0?'손해 ':'남는 돈 ')+won(Math.abs(c.full))+'</td></tr><tr><th>절반인 '+c.half+'명이 오면</th><td>'+(c.hv<0?'손해 ':'남는 돈 ')+won(Math.abs(c.hv))+'</td></tr><tr><th>한 번 열 때 드는 돈</th><td>'+won(c.base)+'</td></tr></table>'+(c.hv<0?'<p>절반만 와도 본전이 되게 하려면 요금을 <b>'+won(c.want)+'</b>으로 정하세요.</p>':'');
 $('out').textContent=txt(d,c,tab);card(d,c);
 if($('keep').checked)save()}
function wrap(x,s,w){var o=[],l='';s.split(' ').forEach(function(a){var p=l?l+' '+a:a;if(x.measureText(p).width<=w){l=p;return}if(l)o.push(l);l='';Array.from(a).forEach(function(ch){if(x.measureText(l+ch).width>w){o.push(l);l=''}l+=ch})});if(l)o.push(l);return o}
function card(d,c){var k=$('cv'),x=k.getContext('2d'),W=1080,H=1350,f=function(z,b){x.font=(b?'400 ':'500 ')+z+'px '+(b?'"Do Hyeon",':'')+'"Gothic A1","Noto Sans KR",sans-serif'};
 x.fillStyle='#0d5c63';x.fillRect(0,0,W,H);x.fillStyle='#fffdf3';x.fillRect(70,70,W-140,H-140);
 x.fillStyle='#0d5c63';for(var i=0;i<2;i++){x.beginPath();x.arc(i?W-70:70,880,42,0,7);x.fill()}
 x.strokeStyle='#0d5c63';x.lineWidth=5;x.setLineDash([18,16]);x.beginPath();x.moveTo(130,880);x.lineTo(W-130,880);x.stroke();x.setLineDash([]);
 x.textBaseline='top';x.fillStyle='#0d5c63';f(46);x.fillText(wrap(x,d.shop,820)[0]||'',130,140);
 var z=128,L;do{f(z,1);L=wrap(x,d.nm,820);z-=8}while(L.length>3&&z>60);x.fillStyle='#16302f';var y=230;L.slice(0,4).forEach(function(s){x.fillText(s,130,y);y+=(z+8)*1.16});
 y+=26;f(44);x.fillStyle='#33504e';[d.tk?'가져가는 것  '+d.tk:'','걸리는 시간  '+d.mi+'분','자리  '+d.mx+'명'].forEach(function(s){if(!s)return;wrap(x,s,820).slice(0,2).forEach(function(q){if(y<800){x.fillText(q,130,y);y+=62}})});
 f(92,1);x.fillStyle='#0d5c63';x.fillText(won(d.pr),130,930);f(42);x.fillStyle='#16302f';y=1050;
 [c.ok?c.min+'명이 모이면 엽니다':'',d.wh,'신청  '+d.hw].forEach(function(s){if(!s)return;var q=wrap(x,s,820);if(y<1240){x.fillText(q[0]+(q.length>1?'…':''),130,y);y+=60}})}
function save(){var o={};F.forEach(function(i){o[i]=$(i).value});try{localStorage.setItem(K,JSON.stringify(o))}catch(e){}}
function preset(){var p=P[$('kind').value];['nm','tk','mi','mt','mx','pr'].forEach(function(i,n){$(i).value=typeof p[n]=='number'&&n!=2&&n!=4?p[n].toLocaleString('ko-KR'):p[n]})}
Object.keys(P).forEach(function(k){$('kind').add(new Option(k=='다른가게'?'다른 가게':k=='도자기공방'?'도자기 공방':k,k))});
preset();try{var o=JSON.parse(localStorage.getItem(K)||'null');if(o){F.forEach(function(i){if(typeof o[i]=='string')$(i).value=o[i]});if(!$('kind').value)$('kind').value='떡집';$('keep').checked=true}}catch(e){}
T.forEach(function(t,i){var b=document.createElement('button');b.type='button';b.textContent=t;b.setAttribute('aria-pressed',i==0);b.onclick=function(){tab=i;[].forEach.call($('tabs').children,function(z,n){z.setAttribute('aria-pressed',n==i)});$('cm').textContent='';draw()};$('tabs').appendChild(b)});
$('kind').addEventListener('change',function(){preset();draw()});
F.forEach(function(i){if(i!='kind')$(i).addEventListener('input',draw)});
$('keep').addEventListener('change',function(){if(this.checked)save();else try{localStorage.removeItem(K)}catch(e){}});
$('cp').onclick=function(){var s=$('out').textContent,ok=function(){$('cm').textContent='복사했습니다. [ ] 안을 채워 보내세요.'},no=function(){var r=document.createRange();r.selectNodeContents($('out'));var g=getSelection();g.removeAllRanges();g.addRange(r);$('cm').textContent='글을 골라 두었습니다. 길게 눌러 복사하세요.'};if(navigator.clipboard)navigator.clipboard.writeText(s).then(ok,no);else no()};
$('sv').onclick=function(){$('cv').toBlob(function(b){var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='체험_모집_카드.png';a.click();setTimeout(function(){URL.revokeObjectURL(a.href)},4e3);$('sm').textContent='그림을 내려받았습니다.'})};
draw();if(document.fonts)Promise.all([document.fonts.load('400 90px "Do Hyeon"','가'),document.fonts.load('500 44px "Gothic A1"','가')]).then(draw,function(){});
window.__oneday=calc;
})();
