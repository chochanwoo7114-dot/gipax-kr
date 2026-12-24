/* 우리 동네 앱 200 공통 도구. 칸 표시: '이름 종류 글자=처음값' (n 숫자, t 글, d 날짜, s 고르기, k 확인칸, a 긴 글) */
var DB={},A=function(id,g,n,h,f,c,o){DB[id]={g:g,n:n,h:h,f:f,c:c,o:o||{}}},HD='2026-12-25 2027-01-01 2027-02-06 2027-02-07 2027-02-08 2027-02-09 2027-03-01 2027-05-01 2027-05-03 2027-05-05 2027-05-13 2027-06-06 2027-07-17 2027-07-19 2027-08-15 2027-08-16 2027-09-14 2027-09-15 2027-09-16 2027-10-03 2027-10-04 2027-10-09 2027-10-11 2027-12-25 2027-12-27'.split(' ');
var pd=function(s){return new Date(s+'T00:00')},is=function(d){return isNaN(d)?'':d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)},TD=is(new Date()),P=function(s,n){var d=pd(s);n=Math.max(-36500,Math.min(36500,+n||0));d.setDate(d.getDate()+Math.round(n));return is(d)},MO=function(s,n){var d=pd(s),x=d.getDate();d.setDate(1);d.setMonth(d.getMonth()+n);d.setDate(Math.min(x,new Date(d.getFullYear(),d.getMonth()+1,0).getDate()));return is(d)},DF=function(a,b){return Math.round((pd(b)-pd(a))/864e5)},OFF=function(s){return pd(s).getDay()%6==0||HD.indexOf(s)>=0};
var BZ=function(s,n){n=Math.min(500,n);while(n>0){s=P(s,1);if(!OFF(s))n--}return s},BI=function(s,n){while(OFF(s))s=P(s,1);return n>1?BZ(s,n-1):s},PB=function(s,n){n=Math.min(500,n);while(n>0){s=P(s,-1);if(!OFF(s))n--}return s};
var N=function(n,d){return(isFinite(n)?+n:0).toLocaleString('ko-KR',{maximumFractionDigits:d==null?1:d})},W=function(n){return N(Math.round(n),0)+'원'},D=function(s){var d=pd(s);return isNaN(d)?'-':d.getFullYear()+'년 '+(d.getMonth()+1)+'월 '+d.getDate()+'일('+'일월화수목금토'[d.getDay()]+')'},DV=function(a,b){return b?a/b:0};
var J=function(w,a,b){w=String(w);var c=w.charCodeAt(w.length-1);return w+(c>=0xac00&&c<=0xd7a3&&(c-0xac00)%28?a:b)};
var CT=window.CITY||{},TO=function(){return CT.to?CT.to+' 귀하':'시장·군수·구청장 귀하'},CN=function(){return CT.n||'우리 시·군·구'};
/* 주민이 내는 글 */
var LT=function(t,b,v,to){return t+'\n\n받는 곳: '+(to||TO())+'\n날짜: '+D(TD)+'\n\n'+b+'\n\n이름: '+v.nm+' (서명)\n연락처: '+(v.ph||'')};
/* 부서에서 쓰는 글 */
var GM=function(t,x,to){return '수신: '+(to||'')+'\n제목: '+t+'\n\n'+x.map(function(a,i){return(i+1)+'. '+a}).join('\n\n')+'\n\n끝.'};
var ME=['nm t 이름=홍길동','ph t 연락처=010-0000-0000'];
/* 점검표: 'ㄱ|ㄴ' 항목마다 확인칸, 앞에 !를 붙이면 급한 것 */
var CK=function(id,g,n,h,items,o){o=o||{};var it=items.split('|'),f=(o.f||[]).concat(it.map(function(x,i){return'c'+i+' k '+x.replace(/^!/,'')}));A(id,g,n,h,f,function(v){var no=it.filter(function(x,i){return!v['c'+i]}),u=no.filter(function(x){return x[0]=='!'});no=no.map(function(x){return x.replace(/^!/,'')});return{m:u.length?'late':'',h:no.length?'남은 것 '+no.length+'가지':'모두 확인했습니다',s:u.length?'급한 것부터: '+u[0].slice(1):no.length?'표시하지 않은 것이 아래 글에 모입니다.':(o.ok||'이 표를 저장해 두세요.'),r:[['확인한 것',it.length-no.length+' / '+it.length]],tl:o.t?o.t(v):[],doc:n+'\n'+D(TD)+(o.d?'\n'+o.d(v):'')+'\n\n아직 남은 것\n'+(no.map(function(x){return'[ ] '+x}).join('\n')||'없음')+'\n\n확인한 것\n'+(it.filter(function(x,i){return v['c'+i]}).map(function(x){return'[v] '+x.replace(/^!/,'')}).join('\n')||'없음')}},o)};
/* 순서표: 기준 날짜에서 앞뒤로 */
var SC=function(id,g,n,h,lb,d,rows,o){o=o||{};A(id,g,n,h,['d d '+lb+'='+d].concat(o.f||[]),function(v){var x=DF(TD,v.d),t=rows.map(function(a){return[P(v.d,a[0]),a[1]]}),nx=t.slice().sort(function(a,b){return a[0]<b[0]?-1:1}).filter(function(a){return a[0]>=TD})[0];return{h:x>=0?x+'일 남았습니다':-x+'일 지났습니다',s:nx?'다음 할 일: '+nx[1]+' ('+D(nx[0])+')':'모든 날짜가 지났습니다.',r:o.r?o.r(v):[],tl:t}},o)};
var LS=function(s){return String(s||'').split(/[,\n]/).map(function(x){return x.trim()}).filter(Boolean)};
/* 시각: '09:30' 을 분으로, 분을 시각으로 */
var TM=function(s){var m=String(s||'').match(/(\d{1,2})\s*[:시]\s*(\d{0,2})/)||String(s||'').match(/^\s*(\d{1,2})()\s*$/);return m?Math.min(1439,+m[1]*60+(+m[2]||0)):0},HM=function(n){n=Math.round(n);var d=Math.floor(n/1440);n=((n%1440)+1440)%1440;return(d>0?'다음 날 ':d<0?'전날 ':'')+('0'+Math.floor(n/60)).slice(-2)+':'+('0'+n%60).slice(-2)};
/* 중소기업 앱 공통 도구. 형식은 ops/city/lib.js 와 같다. */
var U='u t 대학=우리 대학',MW=10700,SUM=function(a){return a.reduce(function(x,y){return x+y},0)},PC=function(a,b,d){return N(DV(a,b)*100,d==null?1:d)+'%'},NL=function(s){return LS(s).map(function(x){return +String(x).replace(/[^\d.-]/g,'')||0})},CL=function(x,a,b){return Math.min(b,Math.max(a,x))},PR=function(s){return String(s||'').split('\n').map(function(l){var m=l.match(/^(.*?)[:,\s]+([\d.,]+)\s*\D*$/);return m?[m[1].trim(),+m[2].replace(/,/g,'')||0]:null}).filter(Boolean)},BL=function(a){return a.map(function(x){return'- '+x}).join('\n')},NO=function(a){return a.map(function(x,i){return(i+1)+'. '+x}).join('\n')};
/* 글 만들기: 빈칸을 알려 주고 글자 수를 센다 */
var WR=function(id,g,n,h,f,b,o){o=o||{};A(id,g,n,h,f,function(v){var d=b(v),e=f.map(function(x){return x.match(/^(\w+) ([ta]) ([^=]*)/)}).filter(function(m){return m&&!String(v[m[1]]||'').trim()}).map(function(m){return m[3].trim()});return{m:e.length?'late':'',h:e.length?'빈칸 '+e.length+'개를 채워 주세요':(o.h||'보낼 글이 준비됐습니다'),s:e.length?e.join(', '):(o.s||'아래 글을 복사해 쓰세요.'),r:[['글자 수',N(d.length,0)+'자']].concat(o.r?o.r(v):[]),tl:o.t?o.t(v):[],doc:d}},o)};
/* 상위 순위 */
var TOP=function(s){return PR(s).sort(function(a,b){return b[1]-a[1]})};
var KS=['한국장학재단','kosaf.go.kr','https://www.kosaf.go.kr'],AI5='학문적 진실성, 인간 중심성과 책임성, 투명성과 신뢰성, 공정성, 정보 보호 및 보안';

/* 짧게 쓰는 틀: c(v) 가 [결과, 설명, 표, 덧붙임] 을 돌려주면 저장할 글을 저절로 만든다 */
var Q=function(id,g,n,h,f,c,o){A(id,g,n,h,f,function(v){var x=c(v),e=x[3]||{},r=x[2]||[];return{h:x[0],s:x[1]||'',r:r,m:e.m?'late':'',tl:e.tl||[],doc:e.doc||(n+'\n'+D(TD)+'\n\n'+x[0]+(x[1]?'\n'+x[1]:'')+(r.length?'\n\n'+r.map(function(y){return y[0]+': '+y[1]}).join('\n'):'')+(e.x?'\n\n'+e.x:''))}},o)};
var LW=['법령 찾기','law.go.kr','https://www.law.go.kr'],LB=['고용노동부 상담 1350','moel.go.kr','https://www.moel.go.kr'],HT=['국세상담센터 126','hometax.go.kr','https://www.hometax.go.kr'],KS2=['안전보건공단','kosha.or.kr','https://www.kosha.or.kr'],BZI=['기업마당 지원사업','bizinfo.go.kr','https://www.bizinfo.go.kr'],TXN=['세법과 요율은 바뀔 수 있습니다. 신고 전에 세무사나 126에 확인하세요.'],LBN=['근로기준법의 일부 조항은 직원 5명 미만이면 적용이 다릅니다. 애매하면 1350이나 노무사에게 확인하세요.'],LGN=['법률 상담을 대신하지 않습니다. 금액이 크면 변호사와 확인하세요.'];
/* 원리금 균등 */
var PMT=function(p,y,n){var r=y/1200;return n<1?0:r?p*r/(1-Math.pow(1+r,-n)):p/n};
var RK=function(a){return a.map(function(x,i){return[(i+1)+'위 '+x[0],x[1]]})};
Q('sa-pack-cost','포','포장비 줄이기','포장에 드는 진짜 돈을 봅니다',['b n 상자(원)=700','f n 완충재(원)=250','t n 테이프와 송장(원)=90','m n 포장 시간(분)=4','w n 시급(원)=11000','n n 한 달 건수=1500','s n 줄일 시간(분)=1'],function(v){var l=v.m/60*v.w,t=v.b+v.f+v.t+l;return['한 건 '+W(t),'사람 시간이 '+PC(l,t)+'입니다.',[['한 달 포장비',W(t*v.n)],[v.s+'분 줄이면 한 달',W(v.s/60*v.w*v.n)],['상자 100원 싸지면 한 달',W(100*v.n)]]]});