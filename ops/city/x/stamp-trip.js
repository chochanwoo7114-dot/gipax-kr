(function(){'use strict';var $=function(i){return document.getElementById(i)},K='gip-trip',EX={n:'우리 동네 한 바퀴',p:[{n:'오래된 나무 앞'},{n:'전통시장 입구'},{n:'강가 쉼터'}]},c=null,s={},ask=null;
function el(t,x,k){var e=document.createElement(t);if(x!=null)e.textContent=x;if(k)e.className=k;return e}
function enc(o){var b=new TextEncoder().encode(JSON.stringify(o)),t='';b.forEach(function(x){t+=String.fromCharCode(x)});return btoa(t).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'')}
function dec(t){t=atob(t.replace(/-/g,'+').replace(/_/g,'/'));return JSON.parse(new TextDecoder().decode(Uint8Array.from(t,function(x){return x.charCodeAt(0)})))}
function ok(o){if(!o||!Array.isArray(o.p))return null;var p=o.p.slice(0,20).map(function(x){var y={n:String(x.n||'').slice(0,40)};if(isFinite(x.a)&&isFinite(x.o)&&Math.abs(x.a)<=90&&Math.abs(x.o)<=180&&x.a!=null&&x.o!=null){y.a=+x.a;y.o=+x.o}return y}).filter(function(x){return x.n});return{n:String(o.n||'이름 없는 길').slice(0,40),p:p}}
function load(){try{var d=JSON.parse(localStorage.getItem(K)||'null');if(d){c=ok(d.c);s=d.s||{}}}catch(e){}}
function keep(){try{localStorage.setItem(K,JSON.stringify({c:c,s:s}))}catch(e){}}
load();var m=location.hash.match(/^#c=([\w-]+)$/);if(m){try{var q=ok(dec(m[1]));if(q&&q.p.length){if(!c||enc(q)!=enc(c)){s={}}c=q;keep()}}catch(e){say('길 주소를 읽지 못했습니다. 주소가 잘리지 않았는지 보세요.')}}
if(!c)c=ok(EX);
function say(t){$('ms').textContent=t}
function dist(a,b,x,y){var r=Math.PI/180,h=Math.pow(Math.sin((x-a)*r/2),2)+Math.cos(a*r)*Math.cos(x*r)*Math.pow(Math.sin((y-b)*r/2),2);return 12742000*Math.asin(Math.min(1,Math.sqrt(h)))}
function where(f){if(!navigator.geolocation)return say('이 기기는 위치를 알려 주지 못합니다.');say('위치를 찾고 있습니다.');navigator.geolocation.getCurrentPosition(function(p){f(p.coords.latitude,p.coords.longitude,p.coords.accuracy)},function(e){say(e.code==1?'위치 사용이 꺼져 있습니다. 주소창 옆 자물쇠에서 위치를 허용해 주세요.':'위치를 찾지 못했습니다. 하늘이 보이는 곳에서 다시 눌러 주세요.')},{enableHighAccuracy:true,timeout:15000,maximumAge:0})}
function put(i){s[i]=new Date().toISOString();keep();draw();say(c.p[i].n+'에 도장을 찍었습니다.')}
function tap(i){var p=c.p[i];if(s[i]){return}if(p.a==null)return put(i);where(function(a,o,r){var d=dist(a,o,p.a,p.o);if(d<=150+Math.min(100,r||0))put(i);else say(p.n+'까지 '+(d>=1000?(d/1000).toFixed(1)+'km':Math.round(d/10)*10+'m')+' 남았습니다. 150m 안에서 찍을 수 있습니다.')})}
function day(t){var d=new Date(t);return isNaN(d)?'':(d.getMonth()+1)+'월 '+d.getDate()+'일'}
function draw(){$('tn').textContent=c.n;var n=c.p.filter(function(x,i){return s[i]}).length;$('ct').textContent=c.p.length?(n==c.p.length?'모두 찍었습니다. 완주를 축하합니다.':c.p.length+'곳 가운데 '+n+'곳을 찍었습니다.'):'아래에서 장소를 넣어 주세요.';var u=$('st');u.textContent='';c.p.forEach(function(p,i){var l=el('li'),b=el('button',null,s[i]?'on':'');b.type='button';b.append(el('i',s[i]?'찍음':String(i+1)),el('b',p.n),el('small',s[i]?day(s[i]):p.a==null?'눌러서 찍기':'가까이 가서 누르기'));b.setAttribute('aria-pressed',!!s[i]);b.onclick=function(){tap(i)};l.append(b);u.append(l)});
$('cn1').value=c.n;var e=$('ed');e.textContent='';c.p.forEach(function(p,i){var l=el('li'),x=el('button','빼기','ln');x.type='button';x.setAttribute('aria-label',p.n+' 빼기');x.onclick=function(){c.p.splice(i,1);s={};keep();draw()};l.append(el('span',(i+1)+'. '+p.n+(p.a==null?' (위치 없음)':' (위치 있음)')),x);e.append(l)});
$('done').hidden=!n;$('doc').textContent=c.n+' 걷기 기록\n\n'+c.p.map(function(p,i){return(s[i]?'[찍음] ':'[    ] ')+p.n+(s[i]?'  '+day(s[i]):'')}).join('\n')+'\n\n'+c.p.length+'곳 가운데 '+n+'곳'}
function add(a,o){var n=$('pn').value.trim();if(!n){say('장소 이름을 먼저 적어 주세요.');return $('pn').focus()}if(c.p.length>=20)return say('한 길에 20곳까지 넣을 수 있습니다.');var p={n:n.slice(0,40)};if(a!=null){p.a=+a.toFixed(5);p.o=+o.toFixed(5)}c.p.push(p);$('pn').value='';keep();draw();say('넣었습니다: '+p.n)}
$('ah').onclick=function(){if(!$('pn').value.trim())return add();where(function(a,o){add(a,o)})};$('an').onclick=function(){add()};
$('cn1').oninput=function(){c.n=this.value.slice(0,40)||'이름 없는 길';$('tn').textContent=c.n;keep()};
$('nw').onclick=function(){c={n:'새 길',p:[]};s={};keep();draw();$('cn1').focus();say('빈 길을 열었습니다. 이름과 장소를 넣으세요.')};
$('rs').onclick=function(){if(ask){clearTimeout(ask);ask=null;this.textContent='도장 모두 지우기';s={};keep();draw();return say('도장을 지웠습니다.')}var b=this;b.textContent='한 번 더 누르면 지웁니다';ask=setTimeout(function(){ask=null;b.textContent='도장 모두 지우기'},4000)};
function copy(t,y){(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){say(y)},function(){say('복사하지 못했습니다. 글을 길게 눌러 복사해 주세요.')})}
$('lk').onclick=function(){if(!c.p.length)return say('장소를 먼저 넣어 주세요.');var u=location.origin+location.pathname+'#c='+enc(c);$('lu').value=u;$('lb').hidden=false;$('qr').textContent='';try{var q=qrcode(0,'L');q.addData(u);q.make();$('qr').innerHTML=q.createSvgTag({cellSize:4,margin:16,scalable:true})}catch(e){$('qr').textContent='장소가 많아 QR로는 담지 못합니다. 주소로 보내 주세요.'}copy(u,'길 주소를 복사했습니다.')};
$('dc').onclick=function(){copy($('doc').textContent,'기록을 복사했습니다.')};$('pr').onclick=function(){print()};
addEventListener('hashchange',function(){location.reload()});draw()})();
