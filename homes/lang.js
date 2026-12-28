/* 슈퍼 홈: 국기로 말 바꾸기, 대표 홈 200곳 갈래 고르기. 상호와 큰 제목은 tr.json 의 글을 쓰고 나머지는 GIPTR(gip-tr.js) 자동 번역이 맡는다 */
(function(){var D=document,A=function(s,r){return[].slice.call((r||D).querySelectorAll(s))},T=window.GIPTR,H=D.documentElement,q=D.getElementById('q'),R=D.getElementById('r'),tn=D.getElementById('tn'),J,U=null,L='ko';
function mem(k,v){try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}catch(e){return null}}
var gb=A('.gb button');function pick(g){gb.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.g===g)});A('.rg').forEach(function(s){s.hidden=g!=='-1'&&s.dataset.g!==g})}
gb.forEach(function(b){b.onclick=function(){pick(b.dataset.g)}});if(gb.length)pick('0');
if(!T||!tn)return;
function flag(c){A('.fb a[data-c]').forEach(function(a){if(a.dataset.c===c)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')})}
function text(e,t){e.textContent=t;e.classList.add('notranslate');e.setAttribute('translate','no');e.lang=L}
function set(c){return(J=J||fetch('/homes/tr.json?v=1').then(function(r){if(!r.ok)throw 0;return r.json()})).then(function(d){U=d.u[L];if(!U)return;H.classList.add('fx');
A('[data-t]').forEach(function(e){var k=e.dataset.t;text(e,k==='br'?'GIP SUPER HOME':k[0]==='c'?U[13+ +k.slice(1)]:U[+k].replace('{n}',e.dataset.n||'').replace(/(\d)([,.\u00a0 ])(?=\d{3})/g,'$1\u2060$2\u2060'))});if(q)q.placeholder=U[3];
A('.rp li').forEach(function(l){var m=l.querySelector('em');if(!m.dataset.k)m.dataset.k=m.textContent;if(L==='en')text(m,d.e[l.dataset.i-1])});
var f=D.querySelector('.fb a[data-c="'+c+'"]');text(tn,U[8]);if(L==='ar')tn.dir='rtl';else tn.removeAttribute('dir');[['/global/'+c+'/',U[9].replace('{c}',f.title)],['#ko',U[10]]].forEach(function(x){var a=D.createElement('a');a.href=x[0];a.textContent=x[1];if(x[0]==='#ko')a.onclick=function(e){e.preventDefault();ko()};tn.append(a)});
var m=D.getElementById('main');if(L==='ar')m.dir='rtl';else m.removeAttribute('dir')}).catch(function(){J=null})}
function ko(){mem('gip-cc','kr');T.go('ko')}
A('.fb a[data-c]').forEach(function(a){a.onclick=function(e){if(e.ctrlKey||e.metaKey||e.shiftKey)return;e.preventDefault();var l=a.dataset.l;if(l==='ko'){flag('kr');return ko()}mem('gip-cc',a.dataset.c);if(L!=='ko'&&(L==='en'||l==='en')&&L!==l){T.go(l);return location.reload()}L=l;flag(a.dataset.c);T.go(l);set(a.dataset.c)}});
L=T.cur();var c0=mem('gip-cc'),f0=D.querySelector('.fb a[data-c="'+c0+'"]');if(!f0||f0.dataset.l!==L)f0=D.querySelector('.fb a[data-l="'+(L==='en'?'en"][data-c="us':L)+'"]');c0=f0?f0.dataset.c:'kr';flag(c0);if(L!=='ko')set(c0);
/* 다른 말로 볼 때는 대표 홈 200곳에서 찾는다 */
function find(){var k=q.value.trim().toLowerCase();R.innerHTML='';if(!k)return;var z=A('.rp li').filter(function(l){return l.textContent.toLowerCase().indexOf(k)>=0});var p=D.createElement('p');text(p,z.length?U[12].replace('{k}',z.length):U[11]);R.append(p);if(!z.length)return;var u=D.createElement('ul');z.slice(0,30).forEach(function(l){var a=l.querySelector('a').cloneNode(true),n=D.createElement('li'),b=D.createElement('b'),s=D.createElement('span');b.className='notranslate';b.textContent=a.querySelector('b').textContent;s.textContent=a.querySelector('em').textContent;a.textContent='';a.append(b,s);n.append(a);u.append(n)});R.append(u)}
if(q){D.addEventListener('input',function(e){if(L!=='ko'&&U&&e.target===q){e.stopImmediatePropagation();find()}},true);D.addEventListener('submit',function(e){if(L!=='ko'&&U&&e.target.id==='f'){e.preventDefault();e.stopImmediatePropagation();find()}},true)}
/* 주소가 다른 우리 홈에는 고른 말을 주소에 붙여 보낸다 */
D.addEventListener('click',function(e){var a=L!=='ko'&&e.target.closest&&e.target.closest('main a[href^="https://"]');if(!a)return;var u=new URL(a.href);if(/(^|\.)gipax\.kr$/.test(u.hostname)||!/(^|\.)(bojo24\.co\.kr|policyfund\.co\.kr|globalinvestpartner\.com|ceo100portal\.kr|bizauto\.co\.kr|newsengineai\.com|gipguard\.kr|kidsmoneyai\.com|intelcore\.kr|baroapp\.kr|matgimai\.com|chochanwoo7114-dot\.github\.io)$/.test(u.hostname))return;u.searchParams.set('gtl',L);a.href=u.href},true);
})();
