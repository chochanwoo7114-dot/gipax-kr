(function(){'use strict';var D0=document,$=function(i){return D0.getElementById(i)},id=D0.body.dataset.id,a=DB[id],K='gip-city-'+id,Q=new URLSearchParams(location.search),rec=[],last;
var F=a.f.map(function(x){var m=x.match(/^(\w+) ([ntdsak]) ([^=]*)=?([\s\S]*)$/);return{k:m[1],t:m[2],l:m[3],d:m[4]}});
function first(x){return x.t=='d'?(/^-?\d+$/.test(x.d)?P(TD,+x.d):x.d||TD):x.t=='s'?x.d.split('/')[0]:x.t=='k'?x.d=='1':x.d}
var def={};F.forEach(function(x){def[x.k]=first(x);var q=Q.get('v.'+x.k);if(q!=null)def[x.k]=q});var v=Object.assign({},def);
function el(t,c,x){var e=D0.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function get(k){try{return localStorage.getItem(k)}catch(e){return null}}function set(k,x){try{localStorage.setItem(k,x)}catch(e){}}
var s=null;try{s=JSON.parse(get(K)||'null')}catch(e){}if(s){rec=Array.isArray(s.rec)?s.rec:[];if(!location.search.match(/v\./))F.forEach(function(x){if(s.v&&s.v[x.k]!=null)v[x.k]=s.v[x.k]})}
function keep(){set(K,JSON.stringify({v:v,rec:rec}))}
function city(n){var c=CITIES[n];Object.keys(CT).forEach(function(k){delete CT[k]});if(c){CT.n=c[1]||c[0];CT.to=c[2];CT.i=n}$('cn').textContent=c?CT.n:'우리 동네 고르기';var h=$('ch');h.href=c?'/city/'+n+'/':'/city/';h.textContent=c?CT.n+' 화면 보기':'243곳에서 고르기'}
var cid=Q.get('c')||get('gip-city');
Object.keys(CITIES).reduce(function(p,n){var c=CITIES[n],o=el('option','',c[1]||c[0]);o.value=n;if(!p[c[0]]){p[c[0]]=el('optgroup');p[c[0]].label=c[0];$('cs').append(p[c[0]])}p[c[0]].append(o);return p},{});
$('cs').value=CITIES[cid]?cid:'';city($('cs').value);$('cs').onchange=function(){city(this.value);set('gip-city',this.value);run()};if(CITIES[cid])set('gip-city',cid);
function form(){var f=$('fm');f.textContent='';F.forEach(function(x){var w=el('div','fd'+(x.t=='a'||x.t=='k'?' wide':'')),l=el('label','',x.l),i;l.htmlFor='f-'+x.k;
if(x.t=='s'){i=el('select');x.d.split('/').forEach(function(o){var p=el('option','',o);p.value=o;i.append(p)})}else if(x.t=='a'){i=el('textarea');i.rows=3}else{i=el('input');i.type={n:'number',d:'date',k:'checkbox'}[x.t]||'text';if(x.t=='n'){i.step='any';i.min=0;i.inputMode='decimal'}}
i.id='f-'+x.k;if(x.t=='k'){i.checked=!!v[x.k];w.className+=' ck';w.append(i,l)}else{i.value=v[x.k];w.append(l,i)}
i.addEventListener(x.t=='k'||x.t=='s'?'change':'input',function(){v[x.k]=x.t=='k'?i.checked:i.value;run()});f.append(w)})}
function val(){var o={};F.forEach(function(x){var y=v[x.k];o[x.k]=x.t=='n'?Math.min(1e13,Math.max(0,+y||0)):x.t=='d'?(/^\d{4}-\d\d-\d\d$/.test(y)&&!isNaN(new Date(y))?y:def[x.k]):x.t=='k'?!!y:String(y==null?'':y)});return o}
function run(){var o=a.c(val());last=o;$('oh').textContent=o.h;$('os').textContent=o.s||'';$('os').hidden=!o.s;$('res').dataset.m=o.m||'';var r=$('or');r.textContent='';(o.r||[]).forEach(function(x){var d=el('div');d.append(el('dt','',x[0]),el('dd','',x[1]));r.append(d)});
var tl=(o.tl||[]).filter(function(x){return x[0]&&!isNaN(new Date(x[0]))}).sort(function(x,y){return x[0]<y[0]?-1:x[0]>y[0]?1:0});last.tl=tl;$('tw').hidden=!tl.length;$('ic').hidden=!tl.length;var t=$('tl');t.textContent='';tl.forEach(function(x){var i=el('li',x[0]<TD?'past':x[0]==TD?'now':''),m=el('time','',D(x[0]));m.dateTime=x[0];i.append(m,el('span','',x[1]));t.append(i)});
last.d=o.doc||(a.n+'\n'+D(TD)+'\n\n'+o.h+(o.s?'\n'+o.s:'')+((o.r||[]).length?'\n\n'+o.r.map(function(x){return x[0]+': '+x[1]}).join('\n'):'')+(tl.length?'\n\n'+tl.map(function(x){return D(x[0])+'  '+x[1]}).join('\n'):''));$('doc').textContent=last.d;keep()}
function rl(){var u=$('rl');u.textContent='';rec.forEach(function(x,n){var i=el('li'),b=el('button','ln','지우기');b.type='button';b.onclick=function(){rec.splice(n,1);rl();keep()};i.append(el('b','',D(x[0])),el('span','',x[1]),b);u.append(i)});$('rn').hidden=!!rec.length}
function say(t){$('msg').textContent=t}
function save(n,t,y){var e=el('a');e.href=URL.createObjectURL(new Blob([t],{type:y}));e.download=n;e.click();setTimeout(function(){URL.revokeObjectURL(e.href)},2000)}
$('cp').onclick=function(){(navigator.clipboard?navigator.clipboard.writeText(last.d):Promise.reject()).then(function(){say('복사했습니다.')},function(){var r=D0.createRange();r.selectNodeContents($('doc'));var g=getSelection();g.removeAllRanges();g.addRange(r);say('글을 골라 두었습니다. 복사를 눌러 주세요.')})};
$('wd').onclick=function(){var l=last.d.split('\n'),t=l.shift()||a.n;save(a.n+'.docx',docx(t,{},l.map(function(x){return['p',x]}),{font:'맑은 고딕',size:11,line:150,m:22,foot:'gipax.kr/city'}),'application/vnd.openxmlformats-officedocument.wordprocessingml.document');say('워드 파일을 내려받았습니다. 한글에서도 열립니다.')};
$('pr').onclick=function(){print()};if(navigator.share){$('sh').hidden=false;$('sh').onclick=function(){navigator.share({title:a.n,text:last.d}).catch(function(){})}}
$('ic').onclick=function(){var z=function(s){return s.replace(/-/g,'')},o=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//GIPAX//CITY'];last.tl.filter(function(x){return x[0]>=TD}).forEach(function(x,i){o.push('BEGIN:VEVENT','UID:'+id+i+z(x[0])+'@gipax.kr','DTSTAMP:'+z(TD)+'T000000Z','DTSTART;VALUE=DATE:'+z(x[0]),'SUMMARY:'+x[1].replace(/([,;\\])/g,'\\$1'),'BEGIN:VALARM','ACTION:DISPLAY','DESCRIPTION:'+a.n,'TRIGGER:-P1D','END:VALARM','END:VEVENT')});o.push('END:VCALENDAR');save(a.n+'.ics',o.join('\r\n'),'text/calendar;charset=utf-8')};
$('rs').onclick=function(){v=Object.assign({},def);form();run()};
$('cl').onclick=function(){F.forEach(function(x){v[x.k]=x.t=='k'?false:x.t=='s'?x.d.split('/')[0]:x.t=='d'?TD:''});form();run();$('fm').querySelector('input,select,textarea').focus()};
var big=get('gip-big')=='1';function bg(){D0.documentElement.classList.toggle('big',big);$('bg').setAttribute('aria-pressed',big)}bg();$('bg').onclick=function(){big=!big;set('gip-big',big?'1':'0');bg()};
if('speechSynthesis' in window){$('rd').hidden=false;$('rd').onclick=function(){if(speechSynthesis.speaking){speechSynthesis.cancel();this.textContent='소리로 듣기';return}var b=this,u=new SpeechSynthesisUtterance([a.n,last.h,last.s].concat((last.r||[]).map(function(x){return x.join(' ')}),last.tl.map(function(x){return D(x[0])+', '+x[1]})).join('. '));u.lang='ko-KR';u.rate=.95;u.onend=function(){b.textContent='소리로 듣기'};b.textContent='멈추기';speechSynthesis.speak(u)}}
$('rf').addEventListener('submit',function(e){e.preventDefault();var x=$('r1').value.trim();if(!x)return $('r1').focus();rec.unshift([TD,x.slice(0,160)]);rec=rec.slice(0,60);$('r1').value='';rl();keep()});$('fm').addEventListener('submit',function(e){e.preventDefault()});
form();run();rl();var I;addEventListener('beforeinstallprompt',function(e){e.preventDefault();I=e;$('in').hidden=false});$('in').onclick=function(){I&&I.prompt()};
if('serviceWorker' in navigator&&location.protocol=='https:')navigator.serviceWorker.register('/city/sw.js').catch(function(){})})();
(function(){var s=document.createElement('script');s.src='/lib/askai.js?v=1';document.body.appendChild(s)})();
