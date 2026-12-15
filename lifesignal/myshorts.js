/* 내 운세 쇼츠 만들기 — 브라우저에서 세로 영상 생성(서버 전송 없음) */
(function(){
var DATA=[{"a": "쥐", "nick": "재롱이", "hook": "쥐띠, 2027년엔 말 한마디가 돈이다", "rel": "원진 · 해(害)", "star": 3, "t": ["양(未)과 쥐(子)는 서로 껄끄러운 원진 관계예요.", "오해만 줄이면 실속은 챙기는 해입니다."], "money": "큰 투자보다 새는 돈 막기가 먼저예요. 계약서는 두 번 읽으세요.", "love": "가까운 사람과의 말다툼이 운을 깎아요. 먼저 사과하는 쪽이 이깁니다.", "tip": "행운 색 파랑 · 북쪽 · 메모하는 습관"}, {"a": "소", "nick": "우직이", "hook": "소띠, 2027년은 판이 흔들린다", "rel": "충(沖) · 축미충", "star": 3, "t": ["소(丑)와 양(未)이 정면으로 부딪히는 충의 해예요.", "이사·이직 같은 변화가 몰려올 수 있어요."], "money": "변동이 큰 해라 무리한 확장은 쉬어 가세요. 현금 여유가 방패입니다.", "love": "고집을 조금만 내려놓으면 관계가 오히려 단단해져요.", "tip": "행운 색 노랑 · 건강검진 먼저 · 서두르지 않기"}, {"a": "호랑이", "nick": "범식이", "hook": "호랑이띠, 2027년은 내가 키운 만큼 돌아온다", "rel": "목생화(木生火)", "star": 4, "t": ["호랑이(寅)의 나무 기운이 정미년의 불(丁)을 살려 줘요.", "남을 돕는 일이 결국 내 이름을 키우는 해입니다."], "money": "나가는 돈이 늘 수 있지만 사람에게 쓴 돈은 되돌아와요.", "love": "먼저 손 내미는 리더십이 인기를 부릅니다.", "tip": "행운 색 초록 · 동쪽 · 아침 운동"}, {"a": "토끼", "nick": "토순이", "hook": "토끼띠, 2027년 귀인이 줄을 선다", "rel": "반합(半合) · 해묘미", "star": 5, "t": ["토끼(卯)와 양(未)은 해묘미 삼합의 짝이에요.", "사람 복이 붙는 해, 협업이 큰 열매를 맺습니다."], "money": "동업·제휴 제안이 들어오면 꼼꼼히 따져 볼 가치가 있어요.", "love": "소개팅·모임 운이 좋아요. 인연이 자연스럽게 이어집니다.", "tip": "행운 색 연두 · 동쪽 · 모임에 얼굴 비추기"}, {"a": "용", "nick": "용용이", "hook": "용띠, 2027년은 기반을 다지는 해", "rel": "토(土) 동기 · 무난", "star": 4, "t": ["용(辰)과 양(未)은 같은 흙의 기운을 나눠요.", "화려한 도약보다 기반을 넓히는 데 유리한 해입니다."], "money": "부동산·자격증처럼 오래 가는 곳에 공을 들이면 좋아요.", "love": "말보다 행동으로 보여 줄 때 신뢰가 쌓입니다.", "tip": "행운 색 황토 · 중앙 · 계획표 쓰기"}, {"a": "뱀", "nick": "사르르", "hook": "뱀띠, 2027년 판이 내 쪽으로 기운다", "rel": "방합(方合) · 사오미", "star": 5, "t": ["뱀(巳)·말(午)·양(未)은 여름 기운이 모이는 방합이에요.", "그동안 준비한 일이 빛을 보는 해입니다."], "money": "실력이 수입으로 이어지기 좋은 흐름이에요. 몸값을 다시 매겨 보세요.", "love": "열정이 넘치는 해, 다만 질투는 조심하세요.", "tip": "행운 색 빨강 · 남쪽 · 발표·도전"}, {"a": "말", "nick": "달리", "hook": "말띠, 2027년 최고의 짝꿍을 만난다", "rel": "육합(六合) · 오미합", "star": 5, "t": ["말(午)과 양(未)은 열두 띠 중 가장 잘 맞는 육합이에요.", "함께하는 일마다 손발이 척척 맞는 해입니다."], "money": "파트너와 함께하는 사업·프로젝트 운이 좋아요.", "love": "결혼·연애운 최상. 오래 망설인 고백이 있다면 올해예요.", "tip": "행운 색 주황 · 남쪽 · 함께 움직이기"}, {"a": "양", "nick": "몽실이", "hook": "양띠, 2027년은 내 해… 그래서 더 조심", "rel": "본명년(本命年)", "star": 3, "t": ["내 띠의 해가 다시 돌아온 본명년이에요.", "주목은 받지만 무리하면 탈이 나기 쉬운 해입니다."], "money": "보증·돈 빌려주기는 피하세요. 지키는 사람이 이깁니다.", "love": "나를 돌보는 시간이 관계도 살려요.", "tip": "행운 색 빨강 소품 · 충분한 휴식 · 건강 관리"}, {"a": "원숭이", "nick": "잔나비", "hook": "원숭이띠, 2027년 도와주는 손이 많다", "rel": "토생금(土生金)", "star": 4, "t": ["양(未)의 흙이 원숭이(申)의 쇠를 길러 주는 해예요.", "윗사람·선배의 지원이 들어오기 좋습니다."], "money": "배움에 쓴 돈이 수입으로 돌아오는 흐름이에요.", "love": "재치는 살리고 가벼운 말은 줄이면 인기가 올라요.", "tip": "행운 색 흰색 · 서쪽 · 공부·자격증"}, {"a": "닭", "nick": "꼬꼬댁", "hook": "닭띠, 2027년 꼼꼼함이 돈이 된다", "rel": "토생금(土生金)", "star": 4, "t": ["정미년의 흙 기운이 닭(酉)의 쇠를 받쳐 줘요.", "작은 일을 끝까지 챙기는 사람이 인정받는 해입니다."], "money": "정리·관리 능력이 평가받아요. 부업·자격 수당도 노려 보세요.", "love": "완벽함보다 따뜻한 말 한마디가 마음을 엽니다.", "tip": "행운 색 금색 · 서쪽 · 정리정돈"}, {"a": "개", "nick": "멍멍이", "hook": "개띠, 2027년엔 서류부터 확인하라", "rel": "형(刑) · 축술미 삼형", "star": 3, "t": ["개(戌)와 양(未)은 축술미 삼형으로 엮여요.", "규칙·서류·약속에서 실수가 나기 쉬운 해입니다."], "money": "계약·세금·보험 서류를 한 번 더 확인하면 큰 손해를 막아요.", "love": "의리는 지키되 남의 일에 휘말리지 마세요.", "tip": "행운 색 갈색 · 서북쪽 · 기록 남기기"}, {"a": "돼지", "nick": "복돌이", "hook": "돼지띠, 2027년 복이 굴러 들어온다", "rel": "삼합(三合) · 해묘미", "star": 5, "t": ["돼지(亥)·토끼·양은 해묘미 삼합의 한 식구예요.", "베푼 만큼 돌아오는 복덩이의 해입니다."], "money": "사람을 통한 재물 기회가 많아요. 소개받은 일을 눈여겨보세요.", "love": "따뜻한 성격이 빛나는 해, 좋은 인연이 가까이 있어요.", "tip": "행운 색 검정·남색 · 북쪽 · 나눔"}];
var W=540,H=960,DUR=12000;
function el(id){return document.getElementById(id)}
function wrap(ctx,t,x,y,maxW,lh){var out=[],line='';t.split('').forEach(function(ch){var tt=line+ch;if(ctx.measureText(tt).width>maxW&&line){out.push(line);line=ch}else line=tt});if(line)out.push(line);out.forEach(function(l,i){ctx.fillText(l,x,y+i*lh)});return out.length}
function svgImg(k){return new Promise(function(res){try{var s=(typeof animalSVG==='function')?animalSVG(k):'';if(!s){res(null);return}if(s.indexOf('xmlns')<0)s=s.replace('<svg','<svg xmlns="http://www.w3.org/2000/svg"');var im=new Image();im.onload=function(){res(im)};im.onerror=function(){res(null)};im.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(s)}catch(e){res(null)}})}
function frame(ctx,d,k,im,t,name){
 var g=ctx.createRadialGradient(W/2,H*.3,40,W/2,H*.3,700);g.addColorStop(0,'#8a1a24');g.addColorStop(1,'#3a0a11');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
 ctx.strokeStyle='rgba(233,185,73,.6)';ctx.lineWidth=2;ctx.beginPath();ctx.roundRect?ctx.roundRect(12,12,W-24,H-24,26):ctx.rect(12,12,W-24,H-24);ctx.stroke();
 ctx.textAlign='center';ctx.fillStyle='#e9b949';ctx.font='700 19px "Noto Sans KR",sans-serif';ctx.fillText('삶의 신호 · 2027 정미년 운세',W/2,48);
 var p=Math.min(1,t/800),z=.85+.15*p;ctx.save();ctx.globalAlpha=p;ctx.translate(W/2,250);ctx.scale(z,z);
 ctx.fillStyle='#fbf3e6';ctx.beginPath();ctx.arc(0,0,150,0,7);ctx.fill();ctx.lineWidth=6;ctx.strokeStyle='#e9b949';ctx.stroke();
 if(im){ctx.save();ctx.beginPath();ctx.arc(0,0,144,0,7);ctx.clip();ctx.drawImage(im,-144,-144,288,288);ctx.restore()}ctx.restore();
 ctx.globalAlpha=1;ctx.fillStyle='#ffe08a';ctx.font='900 26px "Noto Serif KR",serif';ctx.fillText(name?name+'님의':'나의',W/2,440);
 ctx.fillStyle='#fff';ctx.font='900 58px "Noto Serif KR",serif';ctx.fillText(d.a+'띠 2027',W/2,505);
 ctx.font='30px sans-serif';ctx.fillStyle='#ffd34d';ctx.fillText('★'.repeat(d.star)+'☆'.repeat(5-d.star),W/2,550);
 var parts=[['총운 · '+d.rel,d.t[0]+' '+d.t[1]],['재물운',d.money],['연애·관계',d.love],['개운 팁',d.tip]];
 var seg=Math.min(3,Math.floor(Math.max(0,t-1200)/2500)),lt=(t-1200)-seg*2500,a=t<1200?0:Math.min(1,lt/400);
 ctx.globalAlpha=a;ctx.fillStyle='rgba(0,0,0,.55)';ctx.beginPath();ctx.roundRect?ctx.roundRect(30,585,W-60,230,20):ctx.rect(30,585,W-60,230);ctx.fill();
 ctx.fillStyle='#e9b949';ctx.font='900 19px "Noto Sans KR",sans-serif';ctx.fillText(parts[seg][0],W/2,622);
 ctx.fillStyle='#fbeee2';ctx.font='700 24px "Noto Sans KR",sans-serif';wrap(ctx,parts[seg][1],W/2,665,W-110,36);ctx.globalAlpha=1;
 ctx.fillStyle='#e9b949';ctx.font='700 18px sans-serif';ctx.fillText('gipax.kr/lifesignal · 무료 사주',W/2,880);
 ctx.fillStyle='rgba(251,238,226,.7)';ctx.font='12px sans-serif';ctx.fillText('전통 띠 관계로 보는 재미용 참고 운세 · 입춘 기준',W/2,905);
}
function pickType(){var c=['video/mp4;codecs=avc1','video/mp4','video/webm;codecs=vp9','video/webm'];for(var i=0;i<c.length;i++)if(window.MediaRecorder&&MediaRecorder.isTypeSupported&&MediaRecorder.isTypeSupported(c[i]))return c[i];return ''}
async function make(){
 var k=+el('msA').value,d=DATA[k],name=(el('msN').value||'').trim().slice(0,8),cv=el('msC'),ctx=cv.getContext('2d'),M=el('msM'),btn=el('msGo');
 var im=await svgImg(k);var type=pickType();
 if(!type||!cv.captureStream){frame(ctx,d,k,im,DUR,name);M.textContent='이 브라우저는 영상 녹화를 지원하지 않아 이미지로 만들었습니다. [이미지 저장]을 누르세요.';el('msImg').hidden=false;return}
 btn.disabled=true;M.textContent='영상을 만드는 중입니다… (약 12초)';
 var st=cv.captureStream(30),rec=new MediaRecorder(st,{mimeType:type,videoBitsPerSecond:2500000}),chunks=[];
 rec.ondataavailable=function(e){if(e.data.size)chunks.push(e.data)};
 rec.onstop=function(){var b=new Blob(chunks,{type:type.split(';')[0]}),ext=type.indexOf('mp4')>=0?'mp4':'webm',f='삶의신호_'+d.a+'띠_2027운세.'+ext,u=URL.createObjectURL(b);
  var v=el('msV');v.src=u;v.hidden=false;var a=el('msDl');a.href=u;a.download=f;a.hidden=false;btn.disabled=false;
  M.textContent='완성! [영상 저장] 후 인스타 릴스·틱톡·스레드에 올려 보세요.'+(ext==='webm'?' (일부 앱은 webm 대신 mp4가 필요할 수 있습니다)':'');
  var sh=el('msSh');try{var file=new File([b],f,{type:b.type});if(navigator.canShare&&navigator.canShare({files:[file]})){sh.hidden=false;sh.onclick=function(){navigator.share({files:[file],title:d.a+'띠 2027 운세',text:'내 띠 2027 운세 → gipax.kr/lifesignal'}).catch(function(){})}}}catch(e){}};
 rec.start();var t0=performance.now();
 (function loop(){var t=performance.now()-t0;frame(ctx,d,k,im,Math.min(t,DUR),name);if(t<DUR)requestAnimationFrame(loop);else rec.stop()})();
}
function init(){var s=el('msA');if(!s)return;DATA.forEach(function(d,i){var o=document.createElement('option');o.value=i;o.textContent=d.a+'띠';s.appendChild(o)});
 el('msGo').addEventListener('click',make);
 el('msImg').addEventListener('click',function(){var a=document.createElement('a');a.href=el('msC').toDataURL('image/png');a.download='삶의신호_내운세.png';a.click()});
 var c=el('msC');c.getContext('2d');svgImg(0).then(function(im){frame(c.getContext('2d'),DATA[0],0,im,4000,'')})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
