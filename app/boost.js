/* GIP 슈퍼앱 '오늘 1분' — 미션·출석 불꽃·지킨 돈 통장·자랑 카드·릴레이 추천·음성 찾기·이어 쓰기. 모든 기록은 이 기기에만 저장 */
(function(){
var D=document,LS=(function(){try{return window.localStorage}catch(e){return{getItem:function(){return null},setItem:function(){},removeItem:function(){}}}})(),K='gip-day',S={st:0,last:'',days:[],done:{},sv:[],code:''};
function q(i){return D.getElementById(i)}
function esc(t){return String(t==null?'':t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
try{S=Object.assign(S,JSON.parse(LS.getItem(K)||'{}'))}catch(e){}
function save(){try{LS.setItem(K,JSON.stringify(S))}catch(e){}}
function ymd(d){d=d||new Date();return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
function won(n){return Math.round(n).toLocaleString('ko-KR')+'원'}
if(!S.code){S.code=(Date.now().toString(36)+Math.random().toString(36).slice(2,6)).slice(-8);save()}
var PL=null;
function plans(cb){if(PL)return cb(PL);fetch('plans.json?v=11').then(function(r){return r.json()}).then(function(j){PL=j.plans;cb(PL)}).catch(function(){cb([])})}
function prof(){try{return (JSON.parse(LS.getItem('gip-sapp')||'{}').pf)||{}}catch(e){return{}}}
/* 날짜가 정해진 신고·납부 일정(매년 같은 날짜, 주말·공휴일이면 다음 영업일로 미뤄짐) */
var CAL=[[1,10,'원천세·4대보험료 납부(매월 10일)'],[1,25,'부가가치세 2기 확정 신고·납부'],[2,10,'원천세·4대보험료 납부'],[3,10,'원천세·4대보험료 납부'],[3,31,'법인세 신고(12월 결산 법인)'],[4,10,'원천세·4대보험료 납부'],[4,25,'부가가치세 1기 예정(법인)'],[5,10,'원천세·4대보험료 납부'],[5,31,'종합소득세 신고·납부'],[6,10,'원천세·4대보험료 납부'],[7,10,'원천세·4대보험료 납부'],[7,25,'부가가치세 1기 확정 신고·납부'],[8,10,'원천세·4대보험료 납부'],[9,10,'원천세·4대보험료 납부'],[10,10,'원천세·4대보험료 납부'],[10,25,'부가가치세 2기 예정(법인)'],[11,10,'원천세·4대보험료 납부'],[11,30,'종합소득세 중간예납'],[12,10,'원천세·4대보험료 납부']];
function nextDue(){var t=new Date(),y=t.getFullYear(),best=null;for(var k=0;k<2;k++)CAL.forEach(function(c){var d=new Date(y+k,c[0]-1,c[1]);var dd=Math.ceil((d-new Date(t.getFullYear(),t.getMonth(),t.getDate()))/864e5);if(dd>=0&&(!best||dd<best.dd))best={dd:dd,n:c[2],d:d}});return best}
function hash(s){var h=0;for(var i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))|0;return Math.abs(h)}
var IND={mfg:/제조|공장|원자재|품질|인증|수출/,shop:/판매|상점|쇼핑|주문|재고|쿠폰|택배|리뷰/,food:/메뉴|식|배달|위생|가게|손님/,it:/AI|자동|앱|홈페이지|데이터|코딩|콘텐츠|영상/,care:/돌봄|요양|보육|교육|학원|시니어|부모/};
function mission(cb){plans(function(P){var p=prof(),day=ymd(),re=IND[p.ind]||null,pool=P.filter(function(x){return !re||re.test(x.n+x.d)});if(pool.length<20)pool=P;var a=pool[hash(day+(p.ind||''))%pool.length],b=pool[hash('b'+day+(p.ind||''))%pool.length],c=pool[hash('c'+day)%pool.length];cb([a,b,c].filter(Boolean))})}
function streak(){var t=ymd(),y=ymd(new Date(Date.now()-864e5));if(S.last===t)return;S.st=(S.last===y)?S.st+1:1;S.last=t;if(S.days.indexOf(t)<0)S.days.push(t);S.days=S.days.slice(-400);save()}
function badge(n){return n>=100?'백일 사장님':n>=30?'한 달 개근':n>=7?'일주일 불꽃':n>=3?'사흘 연속':'첫 불꽃'}
function total(){return S.sv.reduce(function(a,x){return a+(+x.v||0)},0)}
function render(){var box=q('dayBox');if(!box)return;streak();var nd=nextDue(),t=ymd(),dn=(S.done[t]||[]);
 mission(function(M){
 box.innerHTML=
 '<div class="g2">'+
 '<div class="card"><h3 class="dh">🔥 연속 <b>'+S.st+'</b>일 · '+badge(S.st)+'</h3><p class="note" style="margin:0 0 10px">하루 한 번 열면 불꽃이 이어집니다. 3·7·30·100일에 배지가 바뀝니다.</p>'+
 (nd?'<div class="due"><b>'+(nd.dd===0?'오늘':'D-'+nd.dd)+'</b> '+esc(nd.n)+' <small>('+(nd.d.getMonth()+1)+'월 '+nd.d.getDate()+'일, 주말·공휴일이면 다음 영업일)</small></div>':'')+
 '<h3 class="dh" style="margin-top:14px">오늘의 1분 미션 3개 <small>('+dn.length+'/3)</small></h3><ol class="ms">'+M.map(function(x,i){var on=dn.indexOf(x.n)>=0;return '<li><label><input type="checkbox" data-ms="'+esc(x.n)+'"'+(on?' checked':'')+'> <b>'+esc(x.n)+'</b></label><small>'+esc(x.d)+'</small><span class="act"><button type="button" class="chip" data-find="'+esc(x.n)+'">열기</button> <button type="button" class="chip" data-tell="'+esc(x.n)+'">친구에게</button></span></li>'}).join('')+'</ol>'+
 '<p class="note" style="margin:6px 0 0">업종을 할 일 보드에서 골라 두면 미션이 업종에 맞춰집니다. 미션은 날마다 바뀝니다.</p></div>'+
 '<div class="card"><h3 class="dh">💰 지킨 돈 통장 <b>'+won(total())+'</b></h3><p class="note" style="margin:0 0 8px">앱을 써서 아낀 돈·받은 지원금·피한 과태료를 대표님이 직접 적어 두는 통장입니다. 적은 금액만 더합니다.</p>'+
 '<form id="svF" class="svf"><label for="svN">무엇으로</label><input id="svN" maxlength="40" placeholder="예) 과태료 미리 막기"><label for="svV">금액(원)</label><input id="svV" inputmode="numeric" maxlength="12" placeholder="예) 300000"><button class="go" type="submit" style="border:0">적기</button></form>'+
 '<ul class="svl">'+S.sv.slice(-5).reverse().map(function(x){return '<li>'+esc(x.d)+' · '+esc(x.n)+' <b>'+won(x.v)+'</b></li>'}).join('')+'</ul>'+
 '<h3 class="dh" style="margin-top:14px">📸 자랑 카드</h3><p class="note" style="margin:0 0 8px">불꽃·미션·지킨 돈을 한 장 그림으로 만들어 카톡·인스타에 올립니다. 이름은 넣지 않습니다.</p><button type="button" class="go" id="cardBtn" style="border:0">자랑 카드 만들기</button> <a id="cardDl" class="go lt" hidden download="gip-오늘1분.png">그림 저장</a><canvas id="cardCv" width="1080" height="1080" style="display:none"></canvas><img id="cardImg" alt="자랑 카드 미리보기" style="display:none;width:100%;max-width:320px;border-radius:14px;margin-top:10px">'+
 '</div></div>'+
 '<div class="card" style="margin-top:16px"><h3 class="dh">🤝 사장님 릴레이 추천</h3><p class="note" style="margin:0 0 8px">아래 내 추천 링크로 옆 가게·거래처에 알려 주세요. 링크로 들어온 분이 앱을 열면 "추천받아 오셨네요" 안내와 함께 업종 맞춤 미션이 바로 뜹니다. 추천 혜택(패밀리 패스 기간 연장 등)은 결제 오픈 때 조건과 함께 이곳에 안내합니다(예정).</p>'+
 '<div class="refb"><input id="refU" readonly aria-label="내 추천 링크" value="'+esc(location.origin+'/app/?ref='+S.code+'#day')+'"><button type="button" class="go" id="refC" style="border:0">링크 복사</button><button type="button" class="go lt" id="refS" style="border:0">바로 보내기</button></div></div>';
 })}
function card(){var c=q('cardCv'),x=c.getContext('2d'),t=ymd(),dn=(S.done[t]||[]).length;
 var g=x.createLinearGradient(0,0,1080,1080);g.addColorStop(0,'#0b3d2e');g.addColorStop(1,'#14532d');x.fillStyle=g;x.fillRect(0,0,1080,1080);
 x.fillStyle='#fbbf24';x.font='bold 54px sans-serif';x.fillText('GIP 슈퍼앱 · 오늘 1분',80,140);
 x.fillStyle='#fff';x.font='bold 150px sans-serif';x.fillText('🔥 '+S.st+'일',80,360);
 x.font='bold 56px sans-serif';x.fillText(badge(S.st),80,450);
 x.font='48px sans-serif';x.fillText('오늘 미션 '+dn+' / 3 완료',80,600);
 x.fillText('지킨 돈 통장 '+won(total()),80,680);
 x.fillStyle='#fbbf24';x.font='bold 44px sans-serif';x.fillText('사장님도 1분이면 됩니다',80,860);
 x.fillStyle='#d1fae5';x.font='40px sans-serif';x.fillText('www.gipax.kr/app',80,940);x.fillText(t,760,940);
 var u=c.toDataURL('image/png');q('cardImg').src=u;q('cardImg').style.display='block';var a=q('cardDl');a.href=u;a.hidden=false;
 if(navigator.canShare&&c.toBlob)c.toBlob(function(b){try{var f=new File([b],'gip-오늘1분.png',{type:'image/png'});if(navigator.canShare({files:[f]}))navigator.share({files:[f],text:'오늘도 1분 챙겼습니다 · www.gipax.kr/app'}).catch(function(){})}catch(e){}})}
function tell(n){var u=location.origin+'/app/?ref='+S.code+'&p='+encodeURIComponent(n),tx='사장님, 이거 한번 써 보세요 — 「'+n+'」 (GIP 슈퍼앱, 무료 상품부터)';if(navigator.share)navigator.share({title:n,text:tx,url:u}).catch(function(){});else{try{navigator.clipboard.writeText(tx+' '+u)}catch(e){}alert('링크를 복사했습니다. 카톡에 붙여 넣으세요.')}}
function find(n){var i=q('q');if(!i)return;i.value=n;var b=q('qBtn');b&&b.click()}
D.addEventListener('change',function(e){var m=e.target.closest('[data-ms]');if(!m)return;var t=ymd(),a=S.done[t]||[],n=m.dataset.ms,k=a.indexOf(n);if(m.checked&&k<0)a.push(n);if(!m.checked&&k>=0)a.splice(k,1);S.done[t]=a;var ks=Object.keys(S.done).sort().slice(-60),o={};ks.forEach(function(z){o[z]=S.done[z]});S.done=o;save();render()});
D.addEventListener('click',function(e){var b;
 if(b=e.target.closest('[data-find]')){find(b.dataset.find);return}
 if(b=e.target.closest('[data-tell]')){tell(b.dataset.tell);return}
 if(e.target.id==='cardBtn'){card();return}
 if(e.target.id==='refC'){var i=q('refU');i.select();try{navigator.clipboard.writeText(i.value)}catch(x){D.execCommand&&D.execCommand('copy')}e.target.textContent='복사했습니다';return}
 if(e.target.id==='refS'){if(navigator.share)navigator.share({title:'GIP 슈퍼앱',text:'사장님 하루 1분 챙김 앱 — 무료 상품부터 써 보세요',url:q('refU').value}).catch(function(){});else q('refC').click()}});
D.addEventListener('submit',function(e){if(e.target.id!=='svF')return;e.preventDefault();var n=q('svN').value.trim(),v=parseInt(q('svV').value.replace(/[^0-9]/g,''),10);if(!n||!(v>0)||v>1e10){q('svV').focus();return}S.sv.push({d:ymd().slice(5),n:n,v:v});S.sv=S.sv.slice(-500);save();render()});
/* 음성으로 찾기 */
(function(){var R=window.SpeechRecognition||window.webkitSpeechRecognition,i=q('q');if(!R||!i)return;var b=D.createElement('button');b.type='button';b.className='pill';b.id='micBtn';b.textContent='🎤 말로 찾기';b.setAttribute('aria-label','말로 찾기');i.parentNode.insertBefore(b,q('qBtn'));b.addEventListener('click',function(){try{var r=new R();r.lang='ko-KR';r.interimResults=false;b.textContent='듣는 중…';r.onresult=function(ev){i.value=ev.results[0][0].transcript;q('qBtn').click()};r.onend=function(){b.textContent='🎤 말로 찾기'};r.start()}catch(x){b.textContent='🎤 말로 찾기'}})})();
/* 친구가 보낸 앱 링크(?p=) 바로 열기 + 추천 환영 */
(function(){var m=location.search.match(/[?&]p=([^&#]+)/),r=/[?&]ref=/.test(location.search);if(r){var w=D.createElement('div');w.className='welcome';w.setAttribute('role','status');w.innerHTML='<div class="w">👋 추천받아 오셨네요. <b>오늘 1분</b> 탭에서 업종 맞춤 미션 3개부터 해 보세요.</div>';var h=D.querySelector('.hero');h&&h.parentNode.insertBefore(w,h)}if(m)setTimeout(function(){find(decodeURIComponent(m[1]))},600)})();
window.GIPDAY=render;
})();
