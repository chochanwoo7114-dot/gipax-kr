/* 24개국 공통 앱 19개. Z(나라 설정)와 X24(언어별 글)는 앞에서 읽는다. */
(function(){var c=Z.c,def=Z.langs[0][0],DV=Z.ex;
function cur(){var o={};Z.langs.forEach(function(x){o[x[0]]=x[0]});return L(o)}
function ll(){var l=cur();return l=='ko'?def:l}
function X(k,l,a){var s=(X24[l]||{})[k];if(s==null)s=(X24[l]||{})['common.'+k.split('.')[1]];s=s==null?'':s;return a?s.replace(/\{(\w)\}/g,function(m,x){return a[x]==null?'':a[x]}).replace(/\.\u200f?\./g,'.'):s}
function O(k){var o={};Z.langs.forEach(function(x){o[x[0]]=X(k,x[0])});return o}
function M(n,l){n=Math.round((n||0)*100)/100;var d=Z.dec?(n%1?2:0):0;return new Intl.NumberFormat(Z.locs[l]||Z.loc,{style:'currency',currency:Z.cur,minimumFractionDigits:d,maximumFractionDigits:d}).format(n)}
function N(n,l,d){return(+n).toLocaleString(Z.locs[l]||Z.loc,{maximumFractionDigits:d==null?1:d})}
function D(s,l){return U.date(s,Z.locs[l]||Z.loc)}
function mo(n,l){return X('common.mo',l,{n:N(n,l,0)})}
function emi(p,y,n){n=Math.max(1,n);var r=y/1200;return r?p*r/(1-Math.pow(1+r,-n)):p/n}
function irr(p,m,n){var a=0,b=1,i,r,v;for(i=0;i<80;i++){r=(a+b)/2;v=r?m*(1-Math.pow(1+r,-n))/r:m*n;v>p?a=r:b=r}return(a+b)/2}
function pay(b,y,m){var r=y/1200,i=0,t=0,x;while(b>.01&&i<1200){x=b*r;if(m<=x)return null;t+=x;b=b+x-m;i++}return b>.01?null:{n:i,t:t}}
var A=function(n){return function(U){return U.add(U.today,n)}};
var to=['to','t','@to'],nm=['nm','t','@common.sample'],days=['days','n',14];
var F={deposit:[['x','n',DV.dep,'amt'],['k','n',DV.ded],['d','d',A(-30)],['a','t','@v'],to,nm,days],
wages:[['x','n',DV.wage,'amt'],['w','t','@v'],to,nm,days],
overtime:[['h','n',DV.ovn+5],['n','n',DV.ovn],['w','n',DV.hr],['x','n',DV.ovx],['g','n',Math.round(DV.ovn*DV.hr)],to,nm,days],
repair:[['i','t','@v'],['d','d',A(-7)],['a','t','@deposit.v',"deposit.a"],to,nm,days],
refund:[['i','t','@v'],['x','n',DV.gad,'amt'],['d','d',A(-3)],['w','n',DV.ret],['y','t','@z'],to,nm,days],
cancel:[['i','t','@v'],['f','n',DV.sub],['d','d',A(14)],to,nm,days],
card:[['b','n',DV.gad*20],['y','n',DV.cardy],['m','n',DV.gad*1],['n','n',DV.gad*2]],
loan:[['a','n',DV.car],['d','n',DV.car/5],['y','n',DV.cary],['n','n',48]],
rate:[['a','n',DV.gad*12],['m','n',DV.gad*1.1],['n','n',12]],
split:[['b','n',DV.bill],['t','n',DV.tip],['ppl','n',3]],
room:[['a','n',DV.rent],['x','n',16],['y','n',11],['b','n',DV.rent/8]],
unit:[['a','n',DV.ua],['b','n',500],['c','n',DV.uc],['d','n',900]],
commute:[['k','n',15],['d','n',20],['f','n',Z.unit=='km'?7:11],['g','n',DV.gas],['e','n',Z.unit=='km'?16:26],['h','n',DV.kwh],['t','n',DV.pass]],
power:[['w','n',1500],['h','n',5],['g','n',DV.kwh]],
move:[['d','d',A(56)]],supply:[['ppl','n',4],['d','n',3]],
scam:[['x','n',DV.gad*5,'amt'],['d','d',A(0)],['w','t','@v'],to,nm,days],
save:[['g','n',DV.gad*40],['h','n',DV.gad*4],['n','n',12]],
iou:[['x','n',DV.gad*12,'amt'],['a','t','@z'],nm].concat(Z.noint?[]:[['y','n',0]],[['d','d',A(0)],['n','n',6]])}[APP];
function key(k){return k.indexOf('.')>0?k:APP+'.'+k}
function lab(f){var k=f[3]||f[0];return O(k.indexOf('.')>0?k:X24[def][APP+'.'+k]!=null?APP+'.'+k:'common.'+k)}
function dtx(s,l){s=s.slice(1);return s=='to'?X('common.toex',l):X(key(s),l)}
/* 글: 화면이 한국어여도 그 나라 말로 만든다 */
function letter(v,body,e,noBy){var l=ll(),g=function(k){return X('common.'+k,l)};return X(APP+'.name',l)+'\n\n'+g('dt')+': '+D(U.today,l)+'\n'+g('to')+': '+v.to+'\n'+g('fr')+': '+v.nm+'\n\n'+body+'\n\n'+X('common.by',l,{d:D(e,l)})+'\n\n'+g('end')+'\n\n'+v.nm}
function tl(v){var l=cur();return[[U.today,X('common.send',l)],[U.add(U.today,v.days),X('common.chk',l)]]}
var C={
deposit:function(v,l,e){var m=Math.max(0,v.x-v.k),f=function(q){return{m:M(m,q),x:M(v.x,q),k:M(v.k,q),d:D(v.d,q),e:D(e,q),a:v.a}};return{h:X('deposit.r',l,f(l)),r:[[X('common.amt',l),M(v.x,l)],[X('deposit.k',l),M(v.k,l)]],tl:tl(v),b:f}},
wages:function(v,l,e){var f=function(q){return{m:M(v.x,q),e:D(e,q),w:v.w}};return{h:X('wages.r',l,f(l)),r:[[X('wages.w',l),v.w]],tl:tl(v),b:f}},
overtime:function(v,l,e){var o=Math.max(0,v.h-v.n),u=Math.min(v.h,v.n)*v.w+o*v.w*v.x,m=Math.max(0,u-v.g),f=function(q){return{h:N(v.h,q),o:N(o,q),u:M(u,q),g:M(v.g,q),m:M(m,q)}},s=m>0.5*Z.tiny;return{m:s?'late':'',h:X(s?'overtime.r1':'overtime.r0',l,f(l)),r:[[X('overtime.o',l),N(o,l)],[X('overtime.u',l),M(u,l)],[X('overtime.g',l),M(v.g,l)]],tl:s?tl(v):[],b:s?f:null}},
repair:function(v,l,e){var f=function(q){return{a:v.a,i:v.i,d:D(v.d,q),e:D(e,q)}};return{h:X('repair.r',l),r:[[X('repair.i',l),v.i],[X('repair.d',l),D(v.d,l)]],tl:tl(v),b:f}},
refund:function(v,l){var z=U.add(v.d,v.w),k=z>=U.today,f=function(q){return{i:v.i,d:D(v.d,q),m:M(v.x,q),y:v.y,e:D(z,q)}};return{m:k?'':'late',h:X(k?'refund.r1':'refund.r0',l,f(l)),r:[[X('refund.d',l),D(v.d,l)],[X('common.amt',l),M(v.x,l)]],tl:tl(v).concat(k?[[z,X('refund.r1',l,f(l))]]:[]),b:f}},
cancel:function(v,l){var f=function(q){return{i:v.i,d:D(v.d,q),m:M(v.f*12,q)}};return{h:X('cancel.r',l,f(l)),r:[[X('cancel.f',l),M(v.f,l)]],tl:tl(v).concat([[v.d,X('cancel.d',l)]]),b:f}},
card:function(v,l){var p=pay(v.b,v.y,v.m),q=v.n>v.m?pay(v.b,v.y,v.n):null,r=[];if(p)r.push([X('card.i',l),M(p.t,l)]);if(q){r.push([X('card.u',l),mo(q.n,l)]);if(p)r.push([X('card.s',l),M(p.t-q.t,l)])}if(!r.length)r.push([X('card.b',l),M(v.b,l)]);return{m:p?'':'late',h:p?X('card.r',l,{n:mo(p.n,l)}):X('card.r0',l),r:r}},
loan:function(v,l){var p=Math.max(0,v.a-v.d),n=Math.max(1,Math.round(v.n)),m=emi(p,v.y,n);return{h:X('loan.r',l,{m:M(m,l)}),r:[[X('loan.i',l),M(Math.max(0,m*n-p),l)],[X('loan.t',l),M(m*n+Math.min(v.d,v.a),l)]]}},
rate:function(v,l){var n=Math.max(1,Math.round(v.n)),x=v.m*n-v.a,k=x>0.005*v.a/100&&v.a>0;return{h:k?X('rate.r',l,{y:N(irr(v.a,v.m,n)*1200,l)}):X('rate.r0',l),r:[[X('common.sum',l),M(v.m*n,l)],[X('rate.x',l),M(Math.max(0,x),l)]]}},
split:function(v,l){var s=v.b*v.t/100,n=Math.max(1,Math.round(v.ppl));return{h:X('split.r',l,{m:M((v.b+s)/n,l)}),r:[[X('split.s',l),M(s,l)],[X('common.sum',l),M(v.b+s,l)]]}},
room:function(v,l){var t=v.x+v.y||1,a=v.a*v.x/t+v.b/2,b=v.a+v.b-a;return{h:X('room.r',l,{m:M(a,l)}),r:[[X('room.s',l),M(b,l)],[X('common.sum',l),M(v.a+v.b,l)]]}},
unit:function(v,l){var a=v.a/(v.b||1)*100,b=v.c/(v.d||1)*100,k=Math.abs(a-b)<1e-9;return{h:k?X('unit.r0',l):X(a<b?'unit.r1':'unit.r2',l,{p:N((1-Math.min(a,b)/Math.max(a,b))*100,l)}),r:[[X('unit.x',l),M(a,l)],[X('unit.y',l),M(b,l)]]}},
commute:function(v,l){var k=v.k*2*v.d*12/100,o=[[1,k*v.f*v.g],[2,k*v.e*v.h],[3,v.t*12]],b=o.slice().sort(function(a,b){return a[1]-b[1]})[0];return{h:X('commute.r',l,{x:X('commute.c'+b[0],l)}),r:o.map(function(x){return[X('commute.c'+x[0],l),M(x[1],l)]})}},
power:function(v,l){var k=v.w*Math.min(24,v.h)*30/1000;return{h:X('power.r',l,{m:M(k*v.g,l)}),r:[[X('power.u',l),N(k,l)+' kWh'],[X('power.y',l),M(k*v.g*365/30,l)]]}},
move:function(v,l){return{h:X('move.r',l,{n:N(Math.max(0,U.diff(U.today,v.d)),l,0)}),r:[[X('move.d',l),D(v.d,l)]],tl:[-56,-49,-28,-21,-14,-1,0,3].map(function(n,i){return[U.add(v.d,n),X('move.s'+(i+1),l)]})}},
supply:function(v,l){var p=Math.max(1,Math.round(v.ppl)),d=Math.max(1,Math.round(v.d)),n=p*d*3;return{h:X('supply.r',l,{n:N(n,l,0)}),r:[[X('supply.b',l),N(Math.ceil(n/2),l,0)],[X('supply.a',l),N(p*d*3,l,0)]],tl:[[U.mon(U.today,6),X('supply.t',l)]],ex:[1,2,3,4,5].map(function(i){return X('supply.l'+i,l)})}},
scam:function(v,l){var f=function(q){return{d:D(v.d,q),m:M(v.x,q),w:v.w}};return{m:'late',h:X('scam.r',l),r:[[X('common.amt',l),M(v.x,l)]],tl:[1,2,3,4].map(function(i){return[U.today,X('scam.s'+i,l)]}).concat([[U.add(U.today,1),X('scam.s5',l)],[U.add(U.today,7),X('scam.s6',l)]]),b:f,call:X('scam.c',ll(),f(ll()))}},
save:function(v,l){var x=Math.max(0,v.g-v.h),n=Math.max(1,v.n);return{h:x?X('save.r',l,{m:M(x/n,l)}):X('save.r0',l),r:[[X('save.l',l),M(x,l)],[X('save.w',l),M(x/n*12/52,l)]]}},
iou:function(v,l){var n=Math.max(1,Math.round(v.n)),y=v.y||0,m=emi(v.x,y,n),t=U.mon(v.d,n),q=ll();return{h:X('iou.r',l,{m:M(m,l)}),r:[[X('common.sum',l),M(m*n,l)],[X('iou.t',l),D(t,l)]],tl:[[U.mon(v.d,1),X('iou.r',l,{m:M(m,l)})],[t,X('iou.t',l)]],doc:X('iou.name',q)+'\n\n'+X('iou.b',q,{a:v.a,d:D(v.d,q),l:v.nm,x:M(v.x,q),i:y?X('iou.bi',q,{y:N(y,q)}):'',m:M(m,q),n:N(n,q,0),f:D(U.mon(v.d,1),q),t:D(t,q)}).replace(/  +/g,' ')+'\n\n'+[v.a,v.nm].map(function(w){return X('iou.s',q)+': ______________________\n'+w}).join('\n\n')}}
};
var hasQ=Z.langs.every(function(x){return X24[x[0]][APP+'.q']});
window.T={id:c+'-'+APP,def:def,loc:Z.loc,cur:Z.cur,dec:Z.dec,share:Z.share,hl:Z.hl,dl:Z.locs,langs:Z.langs,
f:F.map(function(f){var t=f[1],s=t=='t'&&f[2];return{k:f[0],t:t,d:s?dtx(s,def):f[2],tk:s,l:function(){var o=lab(f);for(var k in o)o[k]=o[k].replace(/\{u\}/g,Z.unit=='km'?(k=='ar'?'كم':'km'):'miles');return o}(),w:t=='t'}}),
sync:function(v){var q=ll();F.forEach(function(f){if(f[1]!='t')return;if(Z.langs.some(function(x){return x[0]!='ko'&&v[f[0]]==dtx(f[2],x[0])}))v[f[0]]=dtx(f[2],q)})},
calc:function(v){var l=cur(),e=U.add(U.today,v.days||14),r=C[APP](v,l,e);r.tl=r.tl||[];r.s='';
if(!r.doc)r.doc=r.b?letter(v,X(APP+'.b',ll(),r.b(ll())),e):X(APP+'.name',l)+'\n'+r.h+'\n\n'+r.r.map(function(x){return x[0]+': '+x[1]}).concat(r.ex||[]).join('\n')+(r.tl.length?'\n\n'+r.tl.map(function(x){return D(x[0],l)+': '+x[1]}).join('\n'):'')+'\n\ngipax.kr/local/'+c+'/'+SLUG;return r},
x:Z.x(O),no:(hasQ?[O(APP+'.q')]:[]).concat([O('frame.gen')]),
ct:Z.ct.map(function(x){return[O('frame.c'+x[0]),x[1],x[2]]})}})();
