/* 혁신 앱 1,000: 셈과 판단만 한다. 화면은 a.js. 시험은 test.js */
var C1=(function(){'use strict';
var p2=function(n){return('0'+n).slice(-2)},iso=function(d){return d.getFullYear()+'-'+p2(d.getMonth()+1)+'-'+p2(d.getDate())};
function day(s){var m=/^(\d{4})-(\d\d)-(\d\d)$/.exec(s||'');if(!m)return null;var d=new Date(+m[1],m[2]-1,+m[3]);return iso(d)===s?d:null}
function add(s,n){var d=day(s);return d?iso(new Date(d.getFullYear(),d.getMonth(),d.getDate()+n)):''}
function gap(a,b){var x=day(a),y=day(b);return x&&y?Math.round((Date.UTC(y.getFullYear(),y.getMonth(),y.getDate())-Date.UTC(x.getFullYear(),x.getMonth(),x.getDate()))/864e5):null}
function week(s){return '일월화수목금토'[day(s).getDay()]}
/* 쉬는 날(토, 일)이면 앞 금요일로 당긴다. 공휴일은 모르므로 화면에서 알린다 */
function work(s){var d=day(s).getDay();return add(s,d===6?-1:d===0?-2:0)}
function num(v){var n=parseFloat(String(v==null?'':v).replace(/[,\s]/g,''));return isFinite(n)?n:0}
function won(n){if(!isFinite(n))return '셈할 수 없음';var r=Math.round(n*100)/100;return (Object.is(r,-0)?0:r).toLocaleString('ko-KR')}
var sp=function(s,c){return s.split(c).map(function(x){return x.trim()})};
function parse(k,p){var a=sp(p,';'),o={k:k};
if(k==='F'){o.f=sp(a[0],',');o.s=sp(a[1],'>');o.d=+a[2]}
if(k==='C'){o.i=sp(a[0],',').map(function(x){var m=/^([^=]+)=(-?[\d.]+)(.*)$/.exec(x);if(!m)throw Error('칸 '+x);return[m[1],+m[2],m[3]]});o.r=[];a.slice(1).forEach(function(x){if(x[0]==='?'){var m=/^\?(.+?)\?(.+):(.+)$/.exec(x);if(!m)throw Error('판단 '+x);o.j=[m[1],m[2],m[3]]}else{var y=x.indexOf(':'),q=x.lastIndexOf(':');if(y<1||q<=y)throw Error('식 '+x);o.r.push([x.slice(0,y).trim(),x.slice(y+1,q).trim(),x.slice(q+1).trim()])}})}
if(k==='K')o.i=sp(a[0],'/');
if(k==='T'){o.f=sp(a[0],',').map(function(x){var y=sp(x,'=');return[y[0],y[1]||'']});o.t=a.slice(1).join('; ')}
if(k==='R'){o.c=sp(a[0],',').map(function(x){var y=x.split('*');return[y[0],+y[1]]});o.i=sp(a[1],',')}
if(k==='S'){o.b=a[0];o.i=a.slice(1).map(function(x){var m=/^(-?\d+) (.+)$/.exec(x);if(!m)throw Error('날 '+x);return[+m[1],m[2]]})}
if(k==='D')o.i=a.map(function(x){var y=sp(x,'>');return[y[0],sp(y[1],'/')]});
if(k==='O'){o.t=a[0];o.p=sp(a[1],',');o.i=sp(a[2],'/');o.h=+a[3]}
if(k==='E')o.i=a.map(function(x){var y=x.split('=');return[y[0],sp(y[1],'+').map(function(z){var w=z.split('@');return[w[0].trim(),(w[1]||'').trim()]})]});
if(k==='M'){o.m=a[0];o.h=sp(a[1],',');o.x=a[2];o.y=a[3]||''}
if(k==='G'){o.p=sp(a[0],',');o.i=sp(a[1],',')}
if(k==='L'){var m=/^(.+?)\[(.*)\]$/.exec(a[0]),c=/^([<>])(-?[\d.]+)$/.exec(a[1]);if(!m||!c)throw Error('기록 '+p);o.n=m[1];o.u=m[2];o.o=c[1];o.v=+c[2];o.t=a[2];o.x=sp(a[3],',').map(Number)}
return o}
/* 셈: 글자는 정해 둔 것만 받는다 */
function ev(s,v){if(!/^(?:max|min|ceil|round|floor|abs|r\d|[a-j]|[\d.]+|[-+*\/(),<>=?:&|! ]|)+$/.test(s))throw Error('식 '+s);var n='abcdefghij'.split(''),i,A=[],N=[];for(i=0;i<10;i++){N.push(n[i]);A.push(v.a[i]||0)}for(i=1;i<7;i++){N.push('r'+i);A.push(v.r[i-1]||0)}
return Function.apply(null,N.concat(['max','min','ceil','round','floor','abs'],'"use strict";return ('+s+')')).apply(null,A.concat([Math.max,Math.min,Math.ceil,Math.round,Math.floor,Math.abs]))}
function calc(o,a){var v={a:a,r:[]};o.r.forEach(function(x){v.r.push(Number(ev(x[1],v)))});var bad=v.r.some(function(x){return !isFinite(x)});return{r:v.r,bad:bad,j:o.j&&!bad?(ev(o.j[0],v)?o.j[1]:o.j[2]):'',ok:o.j&&!bad?!!ev(o.j[0],v):null}}
function fill(t,v){return t.replace(/\{(\d+)\}/g,function(_,i){return v[i-1]||'____'})}
function rank(o,g){var mx=o.c.reduce(function(s,c){return s+c[1]*5},0);return g.map(function(x){return{n:x.n,s:o.c.reduce(function(s,c,i){return s+c[1]*(+x.v[i]||0)},0),m:mx}}).sort(function(a,b){return b.s-a.s})}
function plan(o,b){return o.i.map(function(x){var d=add(b,x[0]);return{d:work(d),n:x[1],mv:work(d)!==d}})}
function late(c,t){return c.s<c.z&&c.u<t}
function rows(t){return String(t||'').split(/\n/).map(function(l){return l.split(/\t|,/).map(function(x){return x.trim()})}).filter(function(r){return r.some(Boolean)})}
var key=function(s){return String(s||'').replace(/[\s\-().·]/g,'').replace(/^(주식회사|주|㈜)|(주식회사|㈜)$/g,'').toLowerCase()};
function table(o,A,B){var a=rows(A),b=rows(B),out=[],h=o.h.slice(),m={};
if(o.m==='dup'){a.forEach(function(r){var k=key(r[0]);(m[k]=m[k]||[]).push(r)});Object.keys(m).forEach(function(k){if(m[k].length>1)m[k].forEach(function(r){out.push(r)})});return{h:h,r:out,t:'겹친 줄 '+out.length+'개, 겹친 이름 '+Object.keys(m).filter(function(k){return m[k].length>1}).length+'개'}}
if(o.m==='sum'){var T=0,w=0;a.forEach(function(r){var n=num(r[r.length-1]);if(!/\d/.test(r[r.length-1]))w++;m[r[0]]=(m[r[0]]||0)+n;T+=n});Object.keys(m).sort(function(x,y){return m[y]-m[x]}).forEach(function(k){out.push([k,won(m[k]),T?Math.round(m[k]/T*1000)/10+'%':'0%'])});return{h:[h[0],h[h.length-1],'비율'],r:out,t:'모두 '+won(T)+(w?', 숫자가 없는 줄 '+w+'개는 0으로 셈':'')}}
if(o.m==='miss'){var s={};b.forEach(function(r){s[key(r[0])]=1});a.forEach(function(r){if(!s[key(r[0])])out.push(r)});return{h:h,r:out,t:'전체 '+a.length+'곳 가운데 빠진 곳 '+out.length+'곳'}}
var q={};b.forEach(function(r){q[key(r[0])]=r});a.forEach(function(r){var y=q[key(r[0])];if(!y)out.push(['한쪽에만 있음',r[0],r.slice(1).join(' '),'없음']);else{if(r.slice(1).join('|')!==y.slice(1).join('|'))out.push(['다름',r[0],r.slice(1).join(' '),y.slice(1).join(' ')]);delete q[key(r[0])]}});Object.keys(q).forEach(function(k){out.push(['한쪽에만 있음',q[k][0],'없음',q[k].slice(1).join(' ')])});return{h:['결과',h[0],'첫째 표','둘째 표'],r:out,t:'맞지 않는 줄 '+out.length+'개'}}
/* 나누기: 맡은 수가 가장 적은 사람에게. 못 하는 사람은 뺀다. turn 을 올리면 시작하는 사람이 바뀐다 */
function share(p,i,turn,no){no=no||{};var n={},q=p.slice();q.forEach(function(x){n[x]=0});q=q.slice(turn%q.length).concat(q.slice(0,turn%q.length));return i.map(function(j){var c=q.filter(function(x){return !no[x]});if(!c.length)return[j,'맡을 사람 없음'];var b=c.reduce(function(x,y){return n[y]<n[x]?y:x});n[b]++;return[j,b]})}
function log(o,v,x){var l=x[x.length-1],n=0,i;if(l==null)return{t:'아직 기록이 없습니다.',n:0,over:false};var hit=function(y){return o.o==='>'?y>v:y<v};for(i=x.length-1;i>=0&&hit(x[i]);i--)n++;var av=x.reduce(function(a,b){return a+b},0)/x.length;return{over:hit(l),n:n,av:av,t:hit(l)?'기준을 벗어났습니다'+(n>1?'. '+n+'번 이어졌습니다':''):'기준 안입니다'}}
/* 명령판: 주소와 회신 줄. 글을 그대로 담으므로 개인정보를 적지 않게 화면에서 알린다 */
function b64(s){return btoa(unescape(encodeURIComponent(s))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'')}
function un(s){return decodeURIComponent(escape(atob(s.replace(/-/g,'+').replace(/_/g,'/'))))}
function pack(x){return b64(JSON.stringify([x.id,x.t,x.p,x.i,x.u]))}
function open(s){try{var a=JSON.parse(un(s));if(!/^[a-z0-9]{4,12}$/.test(a[0])||typeof a[1]!=='string'||!Array.isArray(a[2])||!Array.isArray(a[3])||a[2].length>60||a[3].length>20||!a[2].concat(a[3]).every(function(x){return typeof x==='string'&&x.length<200}))return null;return{id:a[0],t:a[1].slice(0,400),p:a[2],i:a[3],u:String(a[4]).slice(0,20)}}catch(e){return null}}
var ST=['아직','받음','하는 중','끝남','못 함'];
function reply(x,d,s,m,w){return '[회신] '+x.id+' | '+d+' | '+ST[s]+' | '+w+' | '+String(m||'').replace(/[|\n]/g,' ').slice(0,120)}
function take(x,t){var n=0;String(t).split('\n').forEach(function(l){var m=/\[회신\]\s*([a-z0-9]+)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.*?)\s*\|\s*(.*)$/.exec(l);if(!m||m[1]!==x.id||x.p.indexOf(m[2])<0||ST.indexOf(m[3])<1)return;var o=x.a[m[2]];if(o&&o.w>m[4])return;x.a[m[2]]={s:ST.indexOf(m[3]),w:m[4],m:m[5]};n++});return n}
function merge(a,b){var m={};a.concat(b).forEach(function(x){var o=m[x.id];if(!o||(x.e||0)>(o.e||0))m[x.id]=x});return Object.keys(m).map(function(k){return m[k]})}
function csv(r){return '\ufeff'+r.map(function(l){return l.map(function(v){v=String(v==null?'':v);if(/^[=+\-@\t]/.test(v)&&!/^-?[\d.,]+%?$/.test(v))v="'"+v;return '"'+v.replace(/"/g,'""')+'"'}).join(',')}).join('\r\n')}
var SEC=/\d{6}\s*-?\s*[1-8]\d{6}|\d{4}[ -]?\d{4}[ -]?\d{4}[ -]?\d{4}/;
return{iso:iso,day:day,add:add,gap:gap,week:week,work:work,num:num,won:won,parse:parse,calc:calc,fill:fill,rank:rank,plan:plan,late:late,rows:rows,table:table,share:share,log:log,pack:pack,open:open,reply:reply,take:take,merge:merge,csv:csv,ST:ST,SEC:SEC}})();
if(typeof module!=='undefined')module.exports=C1;
