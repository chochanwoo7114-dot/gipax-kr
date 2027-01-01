/* 세계 매물 줄 세우기: 붙여 넣은 매물을 국내에 들여온 값으로 다시 셈한다. 외부 사이트를 긁지 않고, 적은 것은 이 기기에만 둔다. */
(function(root){
var CUR={USD:1,EUR:1,JPY:100,CNY:1,KRW:1};
var ALIAS={'$':'USD','달러':'USD','US$':'USD','€':'EUR','유로':'EUR','¥':'JPY','엔':'JPY','円':'JPY','위안':'CNY','元':'CNY','RMB':'CNY','원':'KRW','₩':'KRW'};
/* 산업안전보건법: 들여오는 사람이 안전인증을 받거나(가) 자율안전확인을 신고할(나) 수 있는 기계 */
var CERT=[/프레스|press(?!ure)/i,/전단기|shear/i,/절곡기|절곡|bending|press ?brake/i,/크레인|crane|호이스트|hoist/i,/압력용기|pressure vessel/i,/롤러기|calender/i,/사출|injection/i,/고소작업|aerial|scissor lift|boom lift/i,/곤돌라|gondola/i];
var SELF=[/연삭|연마|grind/i,/로봇|robot/i,/혼합기|mixer/i,/파쇄|분쇄|crusher|shredder/i,/컨베이어|conveyor/i,/정비용 ?리프트|car lift/i,/선반|lathe|turning/i,/드릴|drill/i,/밀링|milling|머시닝|machining/i,/둥근톱|띠톱|대패|루타|saw/i,/인쇄기|printing/i];
function kind(n){n=String(n);if(CERT.some(function(r){return r.test(n)}))return 'cert';if(SELF.some(function(r){return r.test(n)}))return 'self';return ''}
function num(s){var m=String(s==null?'':s).replace(/[,\s]/g,'').match(/\d+(\.\d+)?/);return m?parseFloat(m[0]):0}
function cur(s){s=String(s||'').trim();var u=s.toUpperCase();if(CUR[u])return u;for(var k in ALIAS)if(s.indexOf(k)>=0)return ALIAS[k];for(var c in CUR)if(u.indexOf(c)>=0)return c;return ''}
function parse(t){var out=[],bad=[];
 String(t||'').split(/\r?\n/).forEach(function(l){var raw=l.trim();if(!raw||/^[|\s:\-–]+$/.test(raw))return;
  var c=raw.replace(/^\||\|$/g,'').split(raw.indexOf('|')>=0?'|':'\t').map(function(x){return x.trim()});
  if(c.length>1&&/^(이름|물건|매물|name)/i.test(c[0])&&!num(c[1]))return;
  if(c.length<2||!num(c[1])){bad.push(raw.slice(0,40));return}
  var w=cur(c[2])||cur(c[1]);
  if(!w){bad.push(raw.slice(0,40)+' (통화 없음)');return}
  var link=(raw.match(/https?:\/\/[^\s|<>"')\]]+/)||[''])[0];
  var y=parseInt((String(c[3]||'').match(/(19|20)\d\d/)||[0])[0],10)||0;
  out.push({n:c[0].slice(0,60),p:num(c[1]),c:w,y:y,w:/^https?:/.test(c[4]||'')?'':(c[4]||'').slice(0,20),u:link})});
 return {rows:out.slice(0,50),bad:bad,cut:Math.max(0,out.length-50)}}
/* o: fx{}, fee%, ship, duty%, dom, safe, spare%, vat(돌려받음 true), val(국내 값), sf%, goal% */
function cost(r,o){var fx=r.c==='KRW'?1:o.fx[r.c]/CUR[r.c],home=r.c==='KRW';
 var buy=r.p*(1+o.fee/100)*fx,ship=home?0:o.ship,cif=buy+ship,duty=home?0:cif*o.duty/100,vat=home?0:(cif+duty)*.1;
 var safe=home?0:o.safe,base=cif+duty+o.dom+safe,spare=base*o.spare/100,all=base+spare+(o.vat?0:vat);
 var net=o.val*(1-o.sf/100),left=net-all;
 /* 거꾸로: 바라는 만큼 남기려면 얼마까지 */
 var room=(net-o.val*o.goal/100),d=home?0:o.duty/100,v=(o.vat||home)?0:.1,sp=1+o.spare/100,k=(1+d)*(sp+v);
 var max=((room-(o.dom+safe)*sp)/k-ship)/((1+o.fee/100)*fx);
 return {buy:buy,cif:cif,duty:duty,vat:vat,spare:spare,all:all,left:left,max:Math.max(0,max),pre:base+spare+vat}}
function rank(rows,o){var ps=rows.map(function(r){return r.p*(r.c==='KRW'?1:o.fx[r.c]/CUR[r.c])}).sort(function(a,b){return a-b}),n=ps.length,mid=n?(n%2?ps[(n-1)/2]:(ps[n/2-1]+ps[n/2])/2):0;
 return rows.map(function(r){var c=cost(r,o),w=[],k=kind(r.n),krw=r.p*(r.c==='KRW'?1:o.fx[r.c]/CUR[r.c]);
  if(!r.u)w.push('주소 없음: 실제 매물인지 모릅니다');
  if(n>=3&&krw<mid*.5)w.push('다른 매물 값의 절반 아래: 사기나 고장부터 의심');
  if(r.c!=='KRW'&&k==='cert')w.push('안전인증 대상일 수 있음');
  if(r.c!=='KRW'&&k==='self')w.push('자율안전확인 신고 대상일 수 있음');
  if(!r.y)w.push('연식 모름');
  var g=o.val*o.goal/100,v=c.left<0?'bad':c.left<g||!r.u?'warn':'ok';
  return {r:r,c:c,w:w,v:v,t:v==='bad'?'사지 마세요':v==='warn'?(c.left<g?'남는 것이 적음':'주소부터 확인'):'살펴볼 만함'}}).sort(function(a,b){return b.c.left-a.c.left})}
var API={parse:parse,cost:cost,rank:rank,kind:kind,cur:cur};
if(typeof module!=='undefined'&&module.exports){module.exports=API;return}
root.UMW=API;
var D=document,$=function(i){return D.getElementById(i)},KEY='gip_um_world';if(!$('wd'))return;
var F=['wq','ws','wb','wa','wmode','fUSD','fEUR','fJPY','fCNY','wfee','wship','wduty','wdom','wsafe','wspare','wvat','wval','wsf','wgoal','wlist'];
var esc=function(s){return String(s).replace(/[&<>"']/g,function(c){return '&#'+c.charCodeAt(0)+';'})};
var won=function(v){var m=Math.round(Math.abs(v)/10000);return (v<0&&m?'-':'')+(m>=10000?Math.floor(m/10000).toLocaleString('ko-KR')+'억 '+(m%10000?(m%10000).toLocaleString('ko-KR')+'만 ':''):m.toLocaleString('ko-KR')+'만 ')+'원'};
var EX=F.reduce(function(a,i){a[i]=$(i).value;return a},{});
function ask(){var q=$('wq').value.trim()||'중고 설비';
 $('wask').value='아래 조건에 맞는, 지금 팔고 있는 매물을 여러 나라의 공개된 판매 화면에서 찾아 줘.\n\n'
 +'찾는 것: '+q+'\n규격과 조건: '+($('ws').value.trim()||'정하지 않음')+'\n예산: '+($('wb').value.trim()||'정하지 않음')+'\n나라: '+($('wa').value.trim()||'상관없음')+'\n\n'
 +'지킬 것\n1. 네가 실제로 열어 본 판매 화면만 적어. 못 찾으면 못 찾았다고 말해.\n2. 값을 짐작하지 마. 값이 없는 매물은 빼.\n3. 로그인이나 자동 수집을 막아 둔 곳은 들어가지 마.\n4. 이미 팔린 것은 빼.\n5. 설명 없이 아래 모양으로만 한 줄에 하나씩, 20개까지 적어.\n\n이름과 모델 | 값(숫자만) | 통화(USD, EUR, JPY, CNY, KRW) | 연식(네 자리) | 나라 | 판매 화면 주소'}
function opt(){var n=function(i){return num($(i).value)};return {fx:{USD:n('fUSD'),EUR:n('fEUR'),JPY:n('fJPY'),CNY:n('fCNY')},fee:n('wfee'),ship:n('wship'),duty:n('wduty'),dom:n('wdom'),safe:n('wsafe'),spare:n('wspare'),vat:$('wvat').value==='y',val:n('wval'),sf:$('wmode').value==='sell'?n('wsf'):0,goal:n('wgoal')}}
var last=[];
function draw(){ask();var sell=$('wmode').value==='sell';$('wvl').textContent=sell?'국내에서 팔릴 값(부가세 빼고, 원)':'국내에서 살 때 값(부가세 빼고, 원)';$('wsfb').hidden=!sell;
 var o=opt(),p=parse($('wlist').value);last=rank(p.rows,o);var b=last[0],h='';
 if(!last.length){$('wv').textContent='매물을 한 줄에 하나씩 붙여 넣으세요';$('wout').innerHTML='';}
 else{var good=last.filter(function(x){return x.v==='ok'}).length;
  $('wv').textContent=last.length+'개 가운데 살펴볼 만한 것 '+good+'개';
  h=last.map(function(x,i){var r=x.r,c=x.c,sym=r.p.toLocaleString('ko-KR')+' '+r.c;
   return '<li class="wi"><div class="wh"><span class="badge '+x.v+'">'+x.t+'</span> <b>'+esc(r.n)+'</b> <span class="note">'+[r.y||'',esc(r.w)].filter(Boolean).join(', ')+'</span></div>'
   +'<div class="wn"><span>매물 값<b>'+sym+'</b></span><span>들여온 값<b>'+won(c.all)+'</b></span><span>'+(c.left<0?'모자라는 돈':(sell?'남는 돈':'아끼는 돈'))+'<b>'+won(Math.abs(c.left))+'</b></span><span>이 값을 넘으면 그만<b>'+(c.max>0?Math.floor(c.max).toLocaleString('ko-KR')+' '+r.c:'값을 낮춰도 안 됨')+'</b></span></div>'
   +(x.w.length?'<p class="note">확인할 것: '+x.w.map(esc).join(', ')+'</p>':'')
   +(/\/\/example\.com/.test(r.u)?'<span class="note">예시 매물이라 판매 화면이 없습니다</span>':r.u?'<a href="'+esc(r.u)+'" target="_blank" rel="noopener noreferrer nofollow">판매 화면 열기</a>':'')+'</li>'}).join('');
  $('wout').innerHTML=h}
 var a=[];if(b)a.push('맨 위 매물을 들여오려면 먼저 준비할 돈은 '+won(b.c.pre)+'입니다.'+(b.r.c!=='KRW'?' 이 가운데 통관 때 내는 부가세가 '+won(b.c.vat)+(o.vat?'이고 나중에 돌려받습니다.':'입니다.'):''));
 if(p.bad.length)a.push('읽지 못한 줄 '+p.bad.length+'개: '+p.bad.slice(0,3).join(' / ')+'. 이름 | 값 | 통화 순서로 적어 주세요.');
 if(p.cut)a.push('50개까지만 봅니다. '+p.cut+'개를 뺐습니다.');
 $('wal').innerHTML=a.map(function(x){return '<p class="alert">'+esc(x)+'</p>'}).join('');
 try{localStorage.setItem(KEY,JSON.stringify(F.reduce(function(z,i){z[i]=$(i).value;return z},{})))}catch(e){}}
try{var s=JSON.parse(localStorage.getItem(KEY)||'null');if(s)F.forEach(function(i){if(typeof s[i]==='string')$(i).value=s[i]})}catch(e){}
F.forEach(function(i){$(i).addEventListener('input',draw);$(i).addEventListener('change',draw)});
function copy(t,b){var d=b.textContent,ok=function(){b.textContent='복사했습니다';setTimeout(function(){b.textContent=d},1600)};
 (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(ok).catch(function(){var x=$('wask');x.focus();x.select();b.textContent='Ctrl+C를 누르세요';setTimeout(function(){b.textContent=d},2500)})}
$('wcp').onclick=function(){copy($('wask').value,this)};
$('wclr').onclick=function(){$('wlist').value='';draw();$('wlist').focus()};
$('wex').onclick=function(){F.forEach(function(i){$(i).value=EX[i]});draw()};
$('wcsv').onclick=function(){if(!last.length)return;var q=function(v){v=String(v);if(/^[=+\-@]/.test(v)&&isNaN(v))v="'"+v;return '"'+v.replace(/"/g,'""')+'"'};
 var t='\ufeff'+[['판정','이름','매물 값','통화','연식','나라','들여온 값(원)','남거나 아끼는 돈(원)','이 값을 넘으면 그만','확인할 것','주소']].concat(last.map(function(x){return [x.t,x.r.n,x.r.p,x.r.c,x.r.y||'',x.r.w,Math.round(x.c.all),Math.round(x.c.left),Math.floor(x.c.max),x.w.join(', '),x.r.u]})).map(function(r){return r.map(q).join(',')}).join('\r\n');
 var l=D.createElement('a');l.href=URL.createObjectURL(new Blob([t],{type:'text/csv'}));l.download='세계_매물_비교.csv';l.click();setTimeout(function(){URL.revokeObjectURL(l.href)},2000)};
draw();
})(this);
