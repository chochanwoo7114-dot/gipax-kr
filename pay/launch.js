/* 런칭 기념 무료와 계좌이체 표시 (2027-01-01 대표 지시). baroapp.kr/shared/gip-bug.js 가 모든 홈에서 부른다.
   1만 원 미만 상품 값 밑에 '런칭 기념 무료', 결제 센터와 장바구니에 계좌이체 단추, 상품이 있는 화면에 저작권 한 줄.
   값은 상품으로 가는 칸 안에서만 찾는다. 계산기 결과나 통계 숫자에는 붙이지 않는다. 끄기: window.GPX_LAUNCH_OFF=1 */
(function(){
if(window.__gpxLaunch||window.GPX_LAUNCH_OFF)return;window.__gpxLaunch=1;
var D=document,P=location.pathname,OWN=/(^|\.)gipax\.kr$/.test(location.hostname)||/^(localhost|127\.)/.test(location.hostname),B=(OWN?'':'https://www.gipax.kr')+'/pay/bank/',FREE=10000,T='런칭 기념 무료',RT='이 상품의 저작권은 국회일보사 소유입니다. 무단 복제 시 처벌을 받을 수 있습니다.';
if(/^\/pay\/(bank|get|shop|success|fail)/.test(P))return;
/* 상품을 열면 제안서(ops/offer). 2027-01-03 대표 지시 */if(window.top===window.self&&!/^\/offer\//.test(P)){var of=D.createElement('script');of.src=(OWN?'':'https://www.gipax.kr')+'/offer/in.js?v=2';of.async=true;D.head.appendChild(of)}
if(!/^ko/i.test(D.documentElement.lang||'ko'))return;
var css=D.createElement('style');css.textContent='.gpx-fr{display:block!important;width:max-content;max-width:100%;margin:2px 0 0;color:#b3261e;background:none;font-size:14px;line-height:1.4;font-weight:700;letter-spacing:0;text-decoration:none;white-space:nowrap}.gpx-dk{color:#ffd9a0}.gpx-rt{display:block;font-size:13px;line-height:1.5;color:#4a5668;font-weight:400;margin:6px 0 0}#gpx-rt{max-width:1200px;margin:24px auto;padding:12px 20px;font-size:14px;line-height:1.6;color:#333;background:#fff;text-align:center;box-sizing:border-box}.gpx-bk{display:inline-flex!important;align-items:center;justify-content:center;min-height:46px;margin:8px 0 0;padding:8px 18px;border:0;border-radius:8px;background:#14233b!important;color:#fff!important;font-weight:700;font-size:16px;text-decoration:none!important;box-sizing:border-box}';D.head.append(css);
function el(t,c,x){var e=D.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
var N=/^(?:월|1년|낱개|값)?\s*(\d{1,3}(?:,\d{3})*|\d{3,7})원(?:부터)?$/,SEL='a[href^="/"],a[href^="#"],a[href*="gipax.kr/"],a[href*="baroapp.kr/"],[data-add],#goods li,#pb';
function dark(e){var c=getComputedStyle(e).color.match(/\d+/g);return c&&(+c[0]*299+ +c[1]*587+ +c[2]*114)/1000>170}
/* 상품 칸 안에서 글자가 값 하나뿐인 자리 */
function mark(box){if(box.__fr)return;box.__fr=1;if(box.closest('header,nav,footer,#gpx-app,#groups'))return;var w=D.createTreeWalker(box,4),n,L=[];while(n=w.nextNode()){var t=n.nodeValue.trim();if(t.length<3||t.length>14)continue;var m=N.exec(t);if(m)L.push([n.parentElement,+m[1].replace(/,/g,'')])}
L.forEach(function(x){var e=x[0];if(!(x[1]>=900&&x[1]<FREE)||e.closest('s,del,.tag,select,button')||e.textContent.trim().length>16)return;if(e.nextElementSibling&&e.nextElementSibling.classList.contains('gpx-fr'))return;var f=el('small','gpx-fr',T);if(dark(e))f.classList.add('gpx-dk');/^(TD|TH|LI)$/.test(e.tagName)||e===box||/flex|grid/.test(getComputedStyle(e.parentElement).display)?e.append(f):e.after(f);any=1})}
var any=0,ids='';
function code(h){var m=/\/pay\/(?:bank\/)?#([A-Z0-9-]{3,40})$/.exec(h||'');return m?m[1]:''}
function can(c){return ids.indexOf(' '+c+' ')>=0||/^(TEUM|RLF|UNIV|SME|APP|KIT)-/.test(c)}
function load(u,k){return new Promise(function(r){var s=D.createElement('script');s.src=u;s.onload=s.onerror=function(){r()};D.head.append(s)})}
function scan(){D.querySelectorAll(SEL).forEach(mark)}
function pay(){ /* 결제 센터: 카드 결제가 열리기 전에는 계좌이체 단추를 앞에 둔다 */
  D.querySelectorAll('#groups .card').forEach(function(c){if(c.__bk)return;c.__bk=1;var b=c.querySelector('button[data-id]'),p=c.querySelector('.p'),n=p?parseInt(p.textContent.replace(/[^\d].*$/,function(z){return''}).replace(/,/g,''),10):0,t=p&&/^([\d,]+)원/.exec(p.textContent.trim());if(!b||!t)return;n=+t[1].replace(/,/g,'');
    if(n<FREE)p.append(el('small','gpx-fr',T));if(can(c.id)){var a=el('a','gpx-bk',n<FREE?'무료로 받기':'계좌이체로 사기');a.href='/pay/bank/#'+c.id;b.after(a);if(b.disabled)b.style.display='none'}c.append(el('small','gpx-rt',RT))});
  var q=D.querySelector('.consult');if(q&&!q.__bk){q.__bk=1;var w=window.GIPAX_PAY,h=decodeURIComponent(location.hash.slice(1)),g=w&&w.groups.filter(function(g){return g.id===h||g.items.some(function(i){return i.id===h})})[0];if(g){var s=g.items.slice().sort(function(a,b){return a.price-b.price});q.querySelectorAll('li').forEach(function(l,i){var x=s[i];if(!x||!can(x.id)||l.textContent.indexOf(x.name)<0)return;if(x.price<FREE)l.append(el('small','gpx-fr',T));var a=el('a','',x.price<FREE?' 무료로 받기':' 계좌이체로 사기');a.href='/pay/bank/#'+x.id;a.style.cssText='display:inline-block;padding:6px 4px;font-weight:700;color:#0b4fa8';if(x.id===h)l.style.background='#fff3d6';l.append(a)});q.append(el('small','gpx-rt',RT))}}
}
function cart(){var b=D.getElementById('cb'),o=D.getElementById('cl');if(!b||!o)return;var a=el('a','gpx-bk','계좌이체로 주문하기'),n=el('small','gpx-rt','');a.style.width='100%';a.style.margin='14px 0 6px';
  var f=D.getElementById('c3').closest('dl');f.after(a,n);function up(){var L=[].map.call(o.querySelectorAll('input[data-id]:checked'),function(c){return c.dataset.id}),z=L.filter(function(c){return!can(c)});a.href='/pay/bank/#'+L.join(',');a.style.display=L.length&&!z.length?'':'none';n.textContent=!L.length?'':z.length?'주문을 확인한 뒤 만드는 상품이 '+z.length+'개 들어 있습니다. 아래로 주문 요청을 보내시면 견적서와 계좌를 메일로 보내 드립니다.':'1만 원 미만 상품은 '+T+'라서 입금하실 금액에서 빠집니다. 계좌와 입금자명은 다음 화면과 메일로 알려 드립니다.'}
  o.addEventListener('change',up);new MutationObserver(up).observe(o,{childList:true});D.getElementById('ca').addEventListener('change',function(){setTimeout(up)});up()}
function foot(){if(D.getElementById('gpx-rt')||!(any||D.querySelector('a[href*="/pay/#"],a[href*="/pay/bank/#"],#gpx-app')))return;var p=el('p','',RT);p.id='gpx-rt';var f=[].filter.call(D.querySelectorAll('footer'),function(x){return!x.closest('main')}).pop();f?f.before(p):D.body.append(p)}
function go(){var c=D.getElementById('cf')&&/\/global\/cart\//.test(P),y=/^\/pay\/(index\.html)?$/.test(P);if(c||y)load((OWN?'':'https://www.gipax.kr')+'/pay/bank/ids.js?v=0101a').then(function(){ids=window.GPXBANKIDS||'';if(y){pay();var q;new MutationObserver(function(){clearTimeout(q);q=setTimeout(pay,60)}).observe(D.getElementById('groups'),{childList:true,subtree:true});addEventListener('hashchange',function(){location.reload()})}else cart()});
  if(y)return;scan();foot();var t;new MutationObserver(function(){clearTimeout(t);t=setTimeout(function(){scan();foot()},250)}).observe(D.body,{childList:true,subtree:true})}
D.readyState==='loading'?D.addEventListener('DOMContentLoaded',go):go();
})();
