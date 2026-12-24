/* 대학 앱 300 공통 도구. 형식은 ops/city/lib.js 와 같다. */
var U='u t 대학=우리 대학',MW=10700,SUM=function(a){return a.reduce(function(x,y){return x+y},0)},PC=function(a,b,d){return N(DV(a,b)*100,d==null?1:d)+'%'},NL=function(s){return LS(s).map(function(x){return +String(x).replace(/[^\d.-]/g,'')||0})},CL=function(x,a,b){return Math.min(b,Math.max(a,x))},PR=function(s){return String(s||'').split('\n').map(function(l){var m=l.match(/^(.*?)[:,\s]+([\d.,]+)\s*\D*$/);return m?[m[1].trim(),+m[2].replace(/,/g,'')||0]:null}).filter(Boolean)},BL=function(a){return a.map(function(x){return'- '+x}).join('\n')},NO=function(a){return a.map(function(x,i){return(i+1)+'. '+x}).join('\n')};
/* 글 만들기: 빈칸을 알려 주고 글자 수를 센다 */
var WR=function(id,g,n,h,f,b,o){o=o||{};A(id,g,n,h,f,function(v){var d=b(v),e=f.map(function(x){return x.match(/^(\w+) ([ta]) ([^=]*)/)}).filter(function(m){return m&&!String(v[m[1]]||'').trim()}).map(function(m){return m[3].trim()});return{m:e.length?'late':'',h:e.length?'빈칸 '+e.length+'개를 채워 주세요':(o.h||'보낼 글이 준비됐습니다'),s:e.length?e.join(', '):(o.s||'아래 글을 복사해 쓰세요.'),r:[['글자 수',N(d.length,0)+'자']].concat(o.r?o.r(v):[]),tl:o.t?o.t(v):[],doc:d}},o)};
/* 상위 순위 */
var TOP=function(s){return PR(s).sort(function(a,b){return b[1]-a[1]})};
var KS=['한국장학재단','kosaf.go.kr','https://www.kosaf.go.kr'],AI5='학문적 진실성, 인간 중심성과 책임성, 투명성과 신뢰성, 공정성, 정보 보호 및 보안';
