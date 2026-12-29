/* 쇼츠 광고 문구: 널리 쓰이는 광고 구조 10가지에 내 상품을 넣는다. 특정 광고의 문장이나 화면은 베끼지 않는다. 화면과 ops/adfilm 이 함께 쓴다 */
(function(R){'use strict';
var C=['화장품','먹거리','카페','패션','전자제품','반려동물 용품','생활용품','책과 강의','지역 특산품','앱과 서비스'];
var W=['세안 뒤 당김','저녁마다 하는 반찬 고민','나른한 오후','옷장 앞에서 보내는 아침','충전과 선 걱정','입 짧은 우리 아이 걱정','늘 어질러지는 방','시작만 하고 멈춘 공부','산지를 모르고 사는 불안','손으로 하는 같은 일'];
var S=['씻고 난 저녁','온 식구가 모인 저녁','잠깐 쉬는 오후','주말 나들이 날','출근길 아침','산책 다녀온 뒤','불 끄기 전 밤','혼자 있는 저녁 한 시간','손님 오는 날','바쁜 월요일 아침'];
var G=['푸석한 날이 많은 분','밥상 차리는 분','커피 좋아하는 분','새 계절 옷 찾는 분','기기 바꿀 때가 된 분','반려동물과 사는 분','집을 새로 꾸미는 분','다시 배우고 싶은 분','고향 맛이 그리운 분','혼자 여러 일을 하는 분'];
var T=[
['불편 먼저','겪는 불편을 먼저 말하고 상품을 답으로 놓습니다',/불편|고민|힘들|지치|아직도|걱정|답답|스트레스|때문에|안 되/,['{W}, 아직 그대로인가요?','{W}, 이제 덜어 보세요','{W} 때문에 미루셨나요?','{W}부터 줄여 봅시다','{W}, 누구나 겪는 일입니다']],
['물음으로 시작','보는 사람이 속으로 대답하게 묻습니다',/\?|까요|나요|세요\?|혹시/,['이런 {C}, 찾고 계셨나요?','{N}, 들어 보셨나요?','{C} 고를 때 뭘 보세요?','아직 고르는 중이세요?','{C}, 왜 고르기 어려울까요?']],
['숫자로 세기','몇 가지인지 먼저 밝혀 끝까지 보게 합니다',/\d+\s*(가지|개|단계|초|분)|첫째|이유 (셋|세)/,['{N}, 볼 것 {n}가지','딱 {n}가지만 말할게요','{C} 고를 때 볼 {n}가지','15초, {n}가지면 됩니다','{n}가지만 보고 정하세요']],
['값 먼저','값을 앞에 놓고 그 안에 든 것을 보여 줍니다',/\d[\d,]*\s*원|할인|무료|세일|특가|가격/,['값부터 말할게요, {P}','{P}, 무엇이 들었을까요?','{P}에 받는 것','{N}, {P}입니다','값을 먼저 보여 드립니다']],
['쓰는 장면','상품을 쓰는 때를 떠올리게 합니다',/아침|저녁|주말|출근|퇴근|여행|집에서|오늘 밤|날에/,['{S}, {N}','{S}에 써 보세요','{S}, 이렇게 씁니다','{S:을} 떠올려 보세요','{S}에 꺼내 보세요']],
['가까이 보기','상품을 크게 보여 주고 말을 아낍니다',/자세히|가까이|보세요|확대|디테일|눈으로/,['가까이서 보세요','{N}, 자세히 보면','사진 그대로 보여 드립니다','앞모습부터 천천히','눈으로 먼저 고르세요']],
['자랑 하나로','가장 센 자랑 하나를 첫 문장으로 씁니다',/국산|직접|수제|당일|100|전통|정품|인증/,['{1}','{1}, 그래서 {N}','{2}, 먼저 말할게요','{3}, 챙겼습니다','{N}, 이 점이 다릅니다']],
['처음 인사','이름을 알리고 처음 보는 사람에게 말을 겁니다',/처음|소개|안녕|새로|출시|신제품|나왔/,['처음 보시는 분께','{N:이} 처음이라면','이름부터 소개합니다, {N}','처음 뵙겠습니다','{N:을} 소개합니다']],
['맞는 사람 부르기','누구에게 맞는지 불러 세웁니다',/분들?|님께|라면|엄마|아빠|직장인|사장님|선물/,['{G}이라면 보세요','{G}, 계신가요?','누구에게 맞을까요?','{G}께 보여 주세요','{G} 곁에 두세요']],
['한마디 부탁','보고 나서 할 일을 먼저 부탁합니다',/저장|기억|멈추|지금|클릭|누르|팔로우|신청/,['고르기 전에 이것부터','오늘은 이것만 기억하세요','넘기지 말고 15초만','저장해 두고 천천히 보세요','궁금하면 물어보세요']]];
function jo(w,k){var c=w.charCodeAt(w.length-1),b=c>=0xac00&&c<=0xd7a3?(c-0xac00)%28>0:/[013678LMNRlmnr]$/.test(w);return w+(k==='을'?(b?'을':'를'):b?'이':'가')}
function fill(t,o){var p=(o.pts||[]).filter(Boolean),i=o.cat||0,M={N:o.name||'이 상품',C:o.kind||C[i],W:o.pain||W[i],S:o.scene||S[i],G:o.who||G[i],P:o.price||'',n:p.length||3,1:p[0]||o.name,2:p[1]||p[0]||o.name,3:p[2]||p[0]||o.name};
if(t.indexOf('{P}')>=0&&!M.P)t=['값보다 먼저 볼 것','얼마일까요, 물어보세요','이 안에 든 것','{N}, 무엇이 들었을까요?'][T[3][3].indexOf(t)]||t;
return t.replace(/\{(\w)(?::(.))?\}/g,function(_,k,j){return j?jo(String(M[k]),j):M[k]})}
function guess(s){var f=String(s||'').trim().split(/\n/)[0].slice(0,60),k=[3,2,1,0,8,7,4,6,5,9];for(var i=0;i<k.length;i++)if(T[k[i]][2].test(f))return k[i];for(i=0;i<k.length;i++)if(T[k[i]][2].test(s))return k[i];return -1}
// n편의 순서: 구조가 이어서 겹치지 않게. 고른 구조가 있으면 그것을 다섯 번 앞세운다
function order(n,f,sk){var L=[],i,v;if(f>=0)for(v=0;v<5;v++)L.push([f,v]);for(v=0;v<5;v++)for(i=0;i<10;i++)if(i!==f)L.push([i,v]);if(f>=0){var a=L.slice(0,5),b=L.slice(5),o=[];while(a.length){o.push(a.shift());o.push(b.shift())}L=o.concat(b)}if(sk)L=L.filter(function(x){return sk.indexOf(x[0])<0});return L.slice(0,n)}
function points(d){var o=[];String(d||'').replace(/\([^)]*\)/g,'').split(/[,·+:]|\.\s/).forEach(function(x){x=x.trim().replace(/[.]$/,'');if(x.length>3&&x.length<=24&&o.length<3&&o.indexOf(x)<0&&!/따로 사면|께$|뜻|주시면|부가세/.test(x))o.push(x)});return o}
var TG=['화장품','먹거리','카페','패션','전자제품','반려동물','생활용품','공부','특산품','업무'];
function tags(o){var c=function(s){return String(s||'').replace(/[^0-9A-Za-z가-힣]/g,'')},L=[c(o.name),TG[o.cat||0],c((o.brand||'').split(/[,\s]/)[0]),'쇼츠'].filter(Boolean);return L.filter(function(x,i){return L.indexOf(x)===i&&x.length<16}).map(function(x){return'#'+x}).join(' ')}
function script(o,s,v){var h=o.say&&s===0?[o.say,'혹시 이런 일 겪고 계세요?','같은 일로 애쓰고 계신가요?','이 일부터 덜어 보세요','혼자 풀기 어려우셨죠?'][v]:fill(T[s][3][v],o),p=(o.pts||[]).filter(Boolean),k=v%Math.max(1,p.length),q=p.slice(k).concat(p.slice(0,k));if(s===6&&p.length>1)q=p;return{s:s,v:v,type:T[s][0],hook:h,pts:q,title:(h+(h.indexOf(o.name)<0?' | '+o.name:'')).slice(0,95),text:'[광고] '+h+'\n'+q.map(function(x){return'- '+x}).join('\n')+(o.price?'\n값: '+o.price:'')+(o.cta?'\n'+o.cta:'')+(o.brand?'\n'+o.brand:'')+'\n'+tags(o)}}
var X={C:C,T:T,fill:fill,guess:guess,order:order,script:script,points:points};if(typeof module!=='undefined'&&module.exports)module.exports=X;else R.SHC=X;
})(typeof window==='undefined'?globalThis:window);
