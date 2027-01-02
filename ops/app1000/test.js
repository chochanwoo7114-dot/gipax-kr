/* node ops/app1000/test.js : 앱 1,000개의 내용과 셈을 모두 본다. 틀림 0이어야 한다 */
var C=require('./core.js'),fs=require('fs'),L9=process.env.APLIST,A=L9?JSON.parse(fs.readFileSync(L9,'utf8')):require('./load.js')(),bad=0,no=function(x,m){bad++;console.log('틀림',x.id||'',x.n||'',m)};
var c={},nm={},k={};A.forEach(function(x){c[x.g]=(c[x.g]||0)+1;k[x.k]=(k[x.k]||0)+1;if(nm[x.n])no(x,'이름 겹침 '+nm[x.n]);nm[x.n]=x.id});Object.keys(c).forEach(function(g){if(!L9&&c[g]!==100)no({},g+' '+c[g]+'개')});
try{JSON.parse(fs.readFileSync(__dirname+'/../../global/all-apps.json','utf8')).g.forEach(function(g){if(g[0].indexOf('혁신')===0)return;g[2].forEach(function(a){if(nm[a[0]])no({id:nm[a[0]],n:a[0]},'이미 있는 앱 '+a[2])})})}catch(e){no({},e.message)}
A.forEach(function(x){try{var o=C.parse(x.k,x.p),i;if(x.n.length>24)no(x,'이름이 길다 '+x.n.length);if(/[·—“”→]/.test(x.n+x.w+x.p))no(x,'쓰지 않는 기호');if(C.SEC.test(x.p.replace(/,/g,' | ')))no(x,'번호처럼 보임');
if(x.k==='F'){if(o.f.length!==3||o.s.length<2||!(o.d>0))no(x,'장부 꼴')}
else if(x.k==='C'){var r=C.calc(o,o.i.map(function(y){return y[1]}));if(r.bad)no(x,'셈할 수 없음 '+r.r);if(!o.j||!r.j)no(x,'판단 없음');[0,1,1e9].forEach(function(z){C.calc(o,o.i.map(function(){return z}))});var used=x.p.split(';').slice(1).join(' ');o.i.forEach(function(y,n){if(!new RegExp('(^|[^a-z])'+'abcdefghij'[n]+'([^a-z]|$)').test(used))no(x,'안 쓰는 칸 '+y[0])});
 var s={};for(i=0;i<3000;i++){var v=C.calc(o,o.i.map(function(y){return y[1]*Math.pow(10,Math.random()*3-1.5)}));s[v.j]=1}if(Object.keys(s).filter(Boolean).length<2)no(x,'판단이 늘 하나다');x.out=o.r.map(function(y,n){return y[0]+' '+C.won(r.r[n])+y[2]}).join(', ')+' → '+r.j}
else if(x.k==='K'){if(o.i.length<5)no(x,'항목 '+o.i.length)}
else if(x.k==='T'){var n=0;o.t.replace(/\{(\d+)\}/g,function(_,q){n=Math.max(n,+q)});if(n!==o.f.length)no(x,'칸 '+o.f.length+' 글 '+n);for(i=1;i<=n;i++)if(o.t.indexOf('{'+i+'}')<0)no(x,'빠진 칸 '+i)}
else if(x.k==='R'){if(o.c.length<3||o.i.length<3||o.c.some(function(y){return !(y[1]>0)}))no(x,'순위 꼴')}
else if(x.k==='S'){if(o.i.length<3)no(x,'날짜 수');var q=C.plan(o,'2027-06-16');if(q.some(function(y){return !y.d}))no(x,'날짜');for(i=1;i<o.i.length;i++)if(o.i[i][0]<o.i[i-1][0])no(x,'날 순서')}
else if(x.k==='D'){if(o.i.length!==3||o.i.some(function(y){return y[1].length<3}))no(x,'상황 꼴')}
else if(x.k==='O'){if(o.p.length<3||o.i.length<1||!(o.h>0))no(x,'명령 꼴');var z={id:'ab12',t:o.t,p:o.p,i:o.i,u:'2027-01-02 21:00',a:{}},y=C.open(C.pack(z));if(!y||y.t!==z.t||y.p.join()!==z.p.join())no(x,'주소');if(C.take(z,C.reply(z,o.p[1],3,'됨 | 끝','2027-01-02 20:00'))!==1||z.a[o.p[1]].s!==3)no(x,'회신')}
else if(x.k==='E'){if(o.i.length<3||o.i.some(function(y){return y[1].some(function(w){return !w[0]||!w[1]})}))no(x,'혜택 꼴')}
else if(x.k==='M'){var t=C.table(o,o.x.replace(/\//g,'\n'),o.y.replace(/\//g,'\n'));if(!t.r.length)no(x,'예시 결과가 빔');if(C.rows(o.x.replace(/\//g,'\n')).some(function(w){return w.length!==(o.m==='miss'?w.length:o.h.length)}))no(x,'표 칸')}
else if(x.k==='G'){if(o.p.length<3||o.i.length<3)no(x,'나누기 꼴');if(C.share(o.p,o.i,1,{}).length!==o.i.length)no(x,'나누기')}
else if(x.k==='L'){if(!o.u||!o.t||o.x.length<2||o.x.some(isNaN))no(x,'기록 꼴')}
else no(x,'모르는 방식')}catch(e){no(x,e.message)}});
/* 셈과 판단 자체 */
function eq(a,b,m){if(JSON.stringify(a)!==JSON.stringify(b))no({},m+' '+JSON.stringify(a))}
eq(C.work('2027-01-02'),'2027-01-01','토요일');eq(C.work('2027-01-03'),'2027-01-01','일요일');eq(C.add('2028-02-28',1),'2028-02-29','윤년');eq(C.gap('2027-01-01','2027-03-01'),59,'날 수');eq(C.day('2027-02-30'),null,'없는 날');eq(C.open('x'),null,'깨진 주소');eq(C.merge([{id:'a',e:1,v:1}],[{id:'a',e:2,v:2},{id:'b',e:1}]).length,2,'합치기');eq(C.merge([{id:'a',e:1,v:1}],[{id:'a',e:2,v:2}])[0].v,2,'나중 것');
eq(C.csv([['=1+1','-5','a"b']]).slice(1),'"\'=1+1","-5","a""b"','표 내보내기');eq(C.SEC.test('900101-1234567'),true,'주민번호');eq(C.SEC.test('010-1234-5678'),false,'전화');
if(process.argv[2]==='-v')A.filter(function(x){return x.out}).forEach(function(x){console.log(x.id,x.n,'|',x.out)});
console.log('앱',A.length,JSON.stringify(k),'틀림',bad);process.exit(bad?1:0);
