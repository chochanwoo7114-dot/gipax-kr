/* node ops/govkit/field/test.js : 셈을 손으로 푼 답과 맞춰 본다 */
var F=require('./data.js'),C=require('./core.js'),A=require('assert'),n=0,eq=function(a,b,m){n++;A.deepStrictEqual(a,b,m)},T='2027-01-02',c=function(k,L,s){return C.check(k,L,s,T)},ms=function(r,i){return r.r[i].m.map(function(x){return x[0]})};
// 글: 모두 다섯 말, 자리표 {0}이 말마다 같다
var ph=function(s){return(s.match(/\{\d\}/g)||[]).sort().join()};function five(a,w){n++;A(Array.isArray(a)&&a.length===5&&a.every(function(x){return typeof x==='string'&&x.trim()}),w);a.forEach(function(x){A.equal(ph(x),ph(a[0]),w)})}
Object.keys(F.U).forEach(function(k){five(F.U[k],k)});Object.keys(F.M).forEach(function(k){five(F.M[k],k)});eq(F.K.length,6);
F.K.forEach(function(k){five(k.n,k.k);five(k.w,k.k);five(k.z,k.k);k.p.forEach(function(x){five(x,k.k)});eq(k.p.length,3);if(k.s)five(k.s[1],k.k);k.f.forEach(function(f){five(f[2],k.k+f[0]);if(Array.isArray(f[1]))f[1].forEach(function(o){five(k.o[o],o)})})});
// 좌표 읽기
eq(C.pts('6.731842, 38.410256').p[0],[6.731842,38.410256,6]);eq(C.pts('6,731842 38,410256').p[0],[6.731842,38.410256,6]);eq(C.pts('6,731842; 38,410256').p[0],[6.731842,38.410256,6]);eq(C.pts('-15.5 28.123456').p[0][2],1);eq(C.pts('hello\n1.123456,2.123456').bad,1);eq(C.pts('6 38').p[0][2],0);
var P=function(o){return Object.assign({id:'P1',who:'F1',cc:'et',g:'coffee',ha:1.2,xy:'6.731842, 38.410256',lot:'L1',kg:100},o)};
eq(ms(c('PLOT',[P()]),0),[]);eq(ms(c('PLOT',[P({xy:''})]),0),['noc']);eq(ms(c('PLOT',[P({xy:'6.73, 38.41'})]),0),['dec']);eq(ms(c('PLOT',[P({xy:'138.410256, 6.731842'})]),0),['rng']);eq(ms(c('PLOT',[P({ha:4.1})]),0),['pol']);eq(ms(c('PLOT',[P({ha:4})]),0),[]);eq(ms(c('PLOT',[P({ha:9,g:'cattle'})]),0),[]);eq(ms(c('PLOT',[P({cc:'Ethiopia'})]),0),['iso']);
var sq='6.700000,38.400000\n6.700000,38.402000\n6.702000,38.402000\n6.702000,38.400000',bow='6.700000,38.400000\n6.702000,38.402000\n6.700000,38.402000\n6.702000,38.400000',ha=C.area(C.ring(C.pts(sq).p)),hand=.002*110574*.002*111320*Math.cos(6.701*Math.PI/180)/1e4;
n++;A(Math.abs(ha-hand)<.001,ha+' '+hand);eq(ms(c('PLOT',[P({xy:sq,ha:4.9})]),0),[]);eq(ms(c('PLOT',[P({xy:sq,ha:9})]),0),['siz']);eq(ms(c('PLOT',[P({xy:bow,ha:4.9})]),0),['crs']);eq(ms(c('PLOT',[P({xy:sq.split('\n').slice(0,3).join('\n')})]),0),['few']);
eq(c('PLOT',[P(),P({lot:'L2',kg:50}),P({id:'P2'}),P({id:'P3',xy:''})]).p,[3,2,350]);eq(ms(c('PLOT',[P(),P({id:'P2'})]),1),['dup']);
var g=C.geo([P(),P({lot:'L2'}),P({id:'P4',xy:sq,ha:4.9}),P({id:'P3',xy:''})]);eq([g.n,g.out],[2,1]);eq(g.j.features[0].geometry,{type:'Point',coordinates:[38.410256,6.731842]});eq(g.j.features[0].properties.ProducerCountry,'ET');var r=g.j.features[1].geometry.coordinates[0];eq(r.length,5);eq(r[0],r[4]);eq(r[0],[38.4,6.7]);eq(C.geo([P(),P({id:'P2',lot:'L2'})],'L2').n,1);eq(C.ring([[6.7318429,38.4102569,7]]),[[6.731842,38.410256]]);eq(C.ring([[-6.7318429,-38.4,7]]),[[-6.731842,-38.4]]);
// 우물
var W=[{id:'a',ppl:100,day:'2026-12-20',st:'yes'},{id:'b',ppl:250,day:'2026-12-28',st:'no',brk:'2026-12-23',part:'seal'},{id:'c',ppl:40,day:'2026-11-01',st:'yes'}],w=c('WELL',W,30);eq(w.p,['2 / 3 (67%)',250,1]);eq(w.r[1].m,[['brk',10,250,'seal']]);eq(w.r[2].m,[['chk',62]]);eq(w.r[1].w>w.r[2].w,true);eq(ms(c('WELL',[{id:'a',day:'2027-02-01',st:'yes'}],30),0),['nds']);
// 약: 100일(3.289달) 뒤 끝나는 400개를 한 달 100개씩 쓰면 329개 쓰고 71개 남는다
var M=c('MED',[{id:'ORS',qty:400,use:100,exp:'2027-04-12'}],2);eq(M.r[0].m,[['lef',71]]);eq(M.p,[0,0,1]);M=c('MED',[{id:'ORS',qty:50,use:100,exp:'2027-12-31'},{id:'ors ',qty:30,use:100,exp:'2026-12-31'}],2);eq(ms(M,0),['low']);eq(M.r[0].m[0][1],.5);eq(ms(M,1),['exp']);eq(M.p,[1,1,0]);
// 먼저 끝나는 것부터: 3달 쓸 300개 뒤에 여섯 달째 끝나는 600개 → 600-(600-300)=약 300 남음(182일 5.987달 → 쓸 수 있는 598.7-300=298.7, 남음 301)
M=c('MED',[{id:'z',qty:600,use:100,exp:'2027-07-03'},{id:'z',qty:300,use:100,exp:'2027-04-12'}],2);eq(M.r[0].m,[['lef',301]]);eq(ms(M,1),[]);
// 영수증
var E=function(o){return Object.assign({id:'A',who:'C',a:101,b:160,x:0,fee:50,got:3000},o)},e=c('FEE',[E()]);eq(e.p,[3000,3000,0]);e=c('FEE',[E({x:2,got:2500})]);eq(e.r[0].m,[['sho',2900,2500,400]]);e=c('FEE',[E(),E({a:171,b:180,got:500})]);eq(e.r[1].m,[['gap',161,170]]);e=c('FEE',[E(),E({a:160,b:169,got:500})]);eq(e.r[1].m,[['lap',160]]);eq(ms(c('FEE',[E({b:90})]),0),['ord']);eq(ms(c('FEE',[E({got:3100})]),0),['ove']);eq(ms(c('FEE',[E(),E({id:'B',a:300,b:300,got:50})]),1),[]);
// 저축: 상자 9,000 + 빌려 준 1,000 = 10,000, 몫 40개 → 250. 10몫 2,500 / 30몫 7,500-1,000=6,500
var B=c('BOX',[{id:'1',sh:10,ln:0},{id:'2',sh:30,ln:1000}],9000);eq(B.p,[250,9000,0]);eq(B.r.map(function(x){return x.m[0]}),[['pay',2500],['pay',6500]]);B=c('BOX',[{id:'1',sh:1,ln:900},{id:'2',sh:9,ln:0}],100);eq(B.r[0].m,[['owe',800]]);eq(B.r[1].m,[['pay',900]]);eq(B.p[1]+B.p[2],100);
for(var k=0;k<500;k++){var L=[],cash=Math.floor(Math.random()*1e6);for(var i=0;i<12;i++)L.push({id:i,sh:Math.floor(Math.random()*60),ln:Math.random()<.3?Math.floor(Math.random()*9e3):0});var q=c('BOX',L,cash);if(!L.some(function(x){return x.sh}))continue;n++;A(Math.abs(q.p[1]+q.p[2]-cash)<.02&&q.p[2]>=-.01&&q.p[2]<=12.01,JSON.stringify(q.p)+cash)}
// 사업
var K=c('WORK',[{id:'a',plan:40,did:25,due:'2026-12-31',prf:''},{id:'b',plan:10,did:10,due:'2026-12-01',prf:'x.jpg'},{id:'c',plan:5,did:0,due:'2027-03-01'}]);eq(K.p,['1 / 3',1,1]);eq(K.r[0].m,[['lat',2,62],['prf']]);eq(K.r[2].m,[]);
console.log('현장 장부 시험',n,'가지, 틀림 0');
