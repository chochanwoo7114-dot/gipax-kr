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
