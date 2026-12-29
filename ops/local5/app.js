(function(){'use strict';var D=document,$=function(i){return D.getElementById(i)},K='gip-local-'+T.id,lang=T.def,rec=[],last;
function iso(d){return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
function dt(s){return new Date(s+'T00:00')}
var U={iso:iso,dt:dt,today:iso(new Date()),add:function(s,n){var d=dt(s);n=Math.max(-36500,Math.min(36500,+n||0));d.setDate(d.getDate()+n);return iso(d)},mon:function(s,n){n=Math.max(-1200,Math.min(1200,+n||0));var d=dt(s),x=d.getDate();d.setDate(1);d.setMonth(d.getMonth()+n);d.setDate(Math.min(x,new Date(d.getFullYear(),d.getMonth()+1,0).getDate()));return iso(d)},diff:function(a,b){return Math.round((dt(b)-dt(a))/864e5)},
biz:function(s,n){n=Math.min(500,n);var d=dt(s);while(n>0){d.setDate(d.getDate()+1);if(d.getDay()%6)n--}return iso(d)},
money:function(n){return new Intl.NumberFormat(T.loc,{style:'currency',currency:T.cur,maximumFractionDigits:T.dec||0}).format(n||0)},
date:function(s,l){return isNaN(dt(s))?'-':dt(s).toLocaleDateString(l||{en:'en-US',es:'es-US',ko:'ko-KR',zh:'zh-CN',ja:'ja-JP',hi:'hi-IN',id:'id-ID'}[lang]||T.loc,{year:'numeric',month:'long',day:'numeric'})}};
var C='\u3001-\u30ff\u3400-\u9fff\uff01-\uff60\u201c\u201d',Z=T.def=='zh'||T.def=='ja',R=function(a){return new RegExp(a,'g')},R1=R('\\(([^()\\n]*['+C+'][^()\\n]*)\\)'),R2=R('(['+C+'])\\(([^()\\n]*)\\)'),R3=R('(['+C+'])[ ]?([,:?!;])[ ]?'),R4=R('([%\\w])([,:?!;])[ ]?(?=['+C+'])'),FW={',':'，',':':'：','?':'？','!':'！',';':'；'},Q=R('"([^"\\n]*['+C+'][^"\\n]*)"');
function P(s){s=String(s);if(Z)return s.replace(Q,'“$1”').replace(R1,'（$1）').replace(R2,'$1（$2）').replace(R3,function(m,a,b){return a+FW[b]}).replace(R4,function(m,a,b){return a+FW[b]});return s.replace(/(^|[^\d.,])1 (day|month|year|week|hour|chapter|share|receipt|step|overtime hour)s\b/g,'$11 $2')}
var L=function(o){return o==null?'':P(typeof o=='string'?o:o[lang]||o[T.def])};window.L=L;window.U=U;
function el(t,c,x){var e=D.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
var def={};T.f.forEach(function(x){def[x.k]=typeof x.d=='function'?x.d(U):x.t=='t'?P(x.d):x.d});var v=Object.assign({},def);
try{var s=JSON.parse(localStorage.getItem(K)||'null');if(s){lang=s.lang||lang;rec=Array.isArray(s.rec)?s.rec:[];T.f.forEach(function(x){if(s.v&&s.v[x.k]!=null)v[x.k]=s.v[x.k]})}}catch(e){}
var q=(location.search.match(/[?&]l=(\w+)/)||[])[1];if(T.langs.some(function(x){return x[0]==q}))lang=q;
function keep(){try{localStorage.setItem(K,JSON.stringify({lang:lang,v:v,rec:rec},function(k,x){return typeof x=='string'&&/01[016789]-?\d{3,4}-?\d{4}|@[\w-]+\.\w/.test(x)?isNaN(k)?undefined:x.replace(/01[016789]-?\d{3,4}-?\d{4}|[\w.+-]+@[\w-]+\.[\w.]+/g,'(연락처)'):x}))}catch(e){}}
function form(){var f=$('fm');f.textContent='';T.f.forEach(function(x){if(x.g)f.append(el('h3','',L(x.g)));var w=el('div','fd'+(x.w?' wide':'')),l=el('label','',L(x.l)),i;l.htmlFor='f-'+x.k;
if(x.t=='s'){i=el('select');x.o.forEach(function(o){var p=el('option','',L(o[1]));p.value=o[0];i.append(p)})}else{i=el('input');i.type={n:'number',d:'date',k:'checkbox'}[x.t]||'text';if(x.t=='n'){i.min=0;i.step='any';i.inputMode='decimal'}}
i.id='f-'+x.k;if(x.t=='k'){i.checked=!!v[x.k];w.className+=' ck';w.append(i,l)}else{i.value=v[x.k];w.append(l,i)}if(x.h)w.append(el('small','',L(x.h)));
i.addEventListener(x.t=='k'||x.t=='s'?'change':'input',function(){v[x.k]=x.t=='k'?i.checked:i.value;run()});f.append(w)})}
function val(){var o={};T.f.forEach(function(x){var y=v[x.k];o[x.k]=x.t=='n'?Math.min(1e13,Math.max(0,+y||0)):x.t=='d'?(/^\d{4}-\d\d-\d\d$/.test(y)&&!isNaN(dt(y))?y:def[x.k]):y});return o}
function run(){var o=T.calc(val());last=o;$('oh').textContent=P(o.h);$('os').textContent=P(o.s);$('res').dataset.m=o.m||'';var r=$('or');r.textContent='';o.r.forEach(function(x){var d=el('div');d.append(el('dt','',P(x[0])),el('dd','',P(x[1])));r.append(d)});
var t=$('tl');t.textContent='';o.tl.slice().sort(function(a,b){return a[0]<b[0]?-1:a[0]>b[0]?1:0}).forEach(function(x){var i=el('li',x[0]<U.today?'past':x[0]==U.today?'now':'');var m=el('time','',U.date(x[0]));m.dateTime=x[0];i.append(m,el('span','',P(x[1])));t.append(i)});
var tw=$('tlw');if(tw)tw.hidden=$('ic').hidden=!o.tl.length;$('os').hidden=!o.s;$('doc').textContent=P(o.doc);$('call').textContent=P(o.call||'');$('callb').hidden=!o.call;keep()}
function rl(){var u=$('rl');u.textContent='';rec.forEach(function(x,n){var i=el('li'),b=el('button','ln',L(S.del));b.type='button';b.onclick=function(){rec.splice(n,1);rl();keep()};i.append(el('b','',U.date(x[0])),el('span','',x[1]+(x[2]?' / '+x[2]:'')),b);u.append(i)});$('rn').hidden=!!rec.length}
var S=window.S;
function stat(){D.documentElement.lang={zh:'zh-CN'}[lang]||lang;D.querySelectorAll('[data-t]').forEach(function(e){var k=e.dataset.t;e.textContent=L(T.x[k]||S[k])});var n=$('no');n.textContent='';T.no.forEach(function(x){n.append(el('li','',L(x)))});var c=$('ct');c.textContent='';T.ct.forEach(function(x){var i=el('li'),a=el('a','',x[1]);a.href=x[2];if(/^http/.test(x[2])){a.target='_blank';a.rel='noopener'}i.append(el('span','',L(x[0])),a);c.append(i)});
D.querySelectorAll('a[href*="/local/"]').forEach(function(a){if(/^\/local\/\w\w\//.test(a.pathname))a.href=a.pathname+(lang=='ko'?'?l=ko':'')});var gp=D.querySelector('.gp');if(!gp.dataset.h)gp.dataset.h=gp.getAttribute('href');gp.href=lang=='ko'?'/homes/':lang=='es'?'/world/es/':T.def!='en'&&lang=='en'?'/world/':T.id=='five-day-fraud-kit'&&lang=='en'?'/world/':gp.dataset.h;D.querySelectorAll('.lg button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.l==lang)})}
function all(){stat();form();run();rl()}
T.langs.forEach(function(x){var b=el('button','',x[1]);b.type='button';b.dataset.l=x[0];b.lang=x[0];b.onclick=function(){lang=x[0];all()};D.querySelector('.lg').append(b)});
function say(t){$('msg').textContent=L(t)}
function copy(e){var t=e.textContent;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){say(S.copied)},function(){var r=D.createRange();r.selectNodeContents(e);var g=getSelection();g.removeAllRanges();g.addRange(r);say(S.sel)})}
function save(n,t,y){var a=el('a');a.href=URL.createObjectURL(new Blob([t],{type:y}));a.download=n;a.click();setTimeout(function(){URL.revokeObjectURL(a.href)},2000)}
$('cp').onclick=function(){copy($('doc'))};$('cc').onclick=function(){copy($('call'))};$('pr').onclick=function(){print()};
$('sv').onclick=function(){save(T.id+'.txt','\ufeff'+$('doc').textContent.replace(/\n/g,'\r\n'),'text/plain;charset=utf-8')};
$('sh').onclick=function(){var t=$('doc').textContent;if(T.share=='line')open('https://line.me/R/msg/text/?'+encodeURIComponent(t.slice(0,1500)),'_blank','noopener');else if(T.share=='wa')open('https://wa.me/?text='+encodeURIComponent(t),'_blank','noopener');else location.href='mailto:?subject='+encodeURIComponent(t.split('\n')[0])+'&body='+encodeURIComponent(t)};if(!T.share)$('sh').hidden=true;
$('ic').onclick=function(){var z=function(s){return s.replace(/-/g,'')},o=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//GIPAX//LOCAL'];last.tl.filter(function(x){return x[0]>=U.today}).forEach(function(x,i){o.push('BEGIN:VEVENT','UID:'+T.id+i+z(x[0])+'@gipax.kr','DTSTAMP:'+z(U.today)+'T000000Z','DTSTART;VALUE=DATE:'+z(x[0]),'SUMMARY:'+P(x[1]).replace(/([,;\\])/g,'\\$1'),'BEGIN:VALARM','ACTION:DISPLAY','DESCRIPTION:'+T.id,'TRIGGER:-P1D','END:VALARM','END:VEVENT')});o.push('END:VCALENDAR');save(T.id+'.ics',o.join('\r\n'),'text/calendar;charset=utf-8')};
$('rs').onclick=function(){v=Object.assign({},def);all()};
$('rf').addEventListener('submit',function(e){e.preventDefault();var a=$('r1').value.trim();if(!a)return $('r1').focus();rec.unshift([U.today,a.slice(0,120),$('r2').value.trim().slice(0,80)]);rec=rec.slice(0,40);$('r1').value=$('r2').value='';rl();keep()});
$('fm').addEventListener('submit',function(e){e.preventDefault()});all();
var P;addEventListener('beforeinstallprompt',function(e){e.preventDefault();P=e;$('in').hidden=false});$('in').onclick=function(){P&&P.prompt()};
if('serviceWorker' in navigator&&location.protocol=='https:')navigator.serviceWorker.register('/local/sw.js').catch(function(){})})();
