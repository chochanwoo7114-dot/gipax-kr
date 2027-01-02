/* 상품을 열면 제안서를 보인다. 만드는 곳 ops/offer/in.js. 결제 센터, 계좌이체 주문, 앱 화면, 상품이 있는 홈에서 부른다 */
(function(){
if(window.__gpxOffer||window.top!==window.self)return;window.__gpxOffer=1;var D=document,P=location.pathname,H=location.hostname,OWN=/(^|\.)gipax\.kr$/.test(H),B=OWN?'':'https://www.gipax.kr';if(!/^ko/i.test(D.documentElement.lang||'ko'))return;
function css(){if(D.getElementById('gpx-of'))return;var s=D.createElement('style');s.id='gpx-of';s.textContent='.gpx-of{display:block;width:100%;max-width:1160px;margin:28px auto;padding:0 16px;box-sizing:border-box;clear:both;grid-column:1/-1}.gpx-of .gpx-offer+.gpx-offer{margin-top:16px}.gpx-of>h2{margin:0 0 6px!important;font:700 26px/1.3 "Noto Sans KR",system-ui,sans-serif!important;color:#0a2450!important;letter-spacing:-.03em!important;background:none!important;text-align:left!important}.gpx-of>p{margin:0 0 14px!important;font:400 17px/1.6 "Noto Sans KR",system-ui,sans-serif!important;color:#38496b!important;text-align:left!important}.gpx-of .ch{display:flex;flex-wrap:wrap;gap:8px}.gpx-of .ch button{min-height:48px;padding:8px 16px;border:2px solid #0a2450;border-radius:0;background:#fff;color:#0a2450;font:700 16px/1.35 "Noto Sans KR",system-ui,sans-serif;text-align:left;cursor:pointer;word-break:keep-all}.gpx-of .ch button:hover,.gpx-of .ch button[aria-pressed=true]{background:#0a2450;color:#fff}.gpx-of .ch button:focus-visible{outline:3px solid #ffb020;outline-offset:2px}.gpx-of .sl{margin-top:16px}.gpx-of.bg{background:#fff;padding-top:26px;padding-bottom:26px}';D.head.append(s)}
function load(f){if(window.GPXOFFER)return f();var s=D.createElement('script');s.src=B+'/offer/view.js?v=1';s.onload=f;D.head.append(s)}
function box(c){css();var b=D.createElement('section');b.className='gpx-of'+(c?' '+c:'');b.setAttribute('aria-label','상품 제안서');return b}
function codes(){return decodeURIComponent(location.hash.slice(1)).split(',').filter(function(c){return /^[A-Z][A-Z0-9-]{2,40}$/.test(c)}).slice(0,12)}
/* 결제 센터와 계좌이체 주문: 주소의 상품 번호를 읽는다 */
function byHash(at,small,nobuy){var b=box();at(b);function go(){var L=codes();b.textContent='';if(!L.length)return;load(function(){L.forEach(function(c,i){window.GPXOFFER(c,{small:small||i>0,nobuy:nobuy}).then(function(n){if(n&&codes().indexOf(c)>=0){b.append(n);if(!small&&!i)setTimeout(function(){b.style.scrollMarginTop='84px';b.scrollIntoView({block:'start'})},700)}})})})}go();addEventListener('hashchange',go)}
if(OWN&&/^\/pay\/bank\//.test(P)){var f=D.getElementById('f');if(f)byHash(function(b){b.style.padding='0';f.before(b)},1,1);return}
if(OWN&&/^\/pay\/(index\.html)?$/.test(P)){var g=D.getElementById('groups');if(g)byHash(function(b){g.before(b)},0);return}
if(/^\/(pay|offer)\//.test(P)&&OWN)return;
/* 슬프고 급한 일의 화면에는 사라는 글을 넣지 않는다 */
if(/장례|부고|추모|사망|유족|자살|학대|폭력|성범죄|스토킹|실종/.test(D.title))return;
function foot(){var F=[].filter.call(D.querySelectorAll('footer'),function(x){return !x.closest('main,dialog')});return F.pop()}
function put(b){var k=D.getElementById('gip-desk'),f=k||foot();f?f.before(b):D.body.append(b)}
function J(u){return fetch(B+u).then(function(r){return r.json()})}
/* 앱 화면: 그 앱이 곧 상품이다 */
if(OWN&&/^\/(teum|univ|sme|relief)\/.+/.test(P)){J('/offer/app.json').then(function(A){var a=A[P+location.hash]||A[P];if(!a)for(var k in A)if(k.split('#')[0]===P){a=A[k];break}if(a)load(function(){window.GPXOFFER(a[1],{small:1,nobuy:1}).then(function(n){if(n){var b=box('bg');b.append(n);put(b)}})})}).catch(function(){});return}
/* 상품이 있는 홈: 아래쪽에 상품 이름을 놓고, 누르면 그 상품의 제안서가 펼쳐진다 */
J('/offer/home.json').then(function(M){var q=(OWN?'www.gipax.kr':H)+P.replace(/index\.html$/,'').replace(/\/$/,''),K=M[q]||M['www.'+q]||M[q.replace(/^www\./,'')];if(!K)return;load(function(){Promise.all(K.map(function(k){return window.GPXOFFER.get('/offer/d/'+k+'.json')})).then(function(G){
  var b=box('bg'),h=D.createElement('h2'),p=D.createElement('p'),c=D.createElement('div'),s=D.createElement('div'),L=[];h.textContent='사기 전에 읽는 제안서';p.textContent='궁금한 상품을 누르시면 무엇이 달라지는지와 강점 열 가지를 바로 보여 드립니다.';c.className='ch';s.className='sl';
  G.forEach(function(g){for(var k in g.i)L.push([k,g.i[k]])});var hn=L.length;L.sort(function(a,z){return a[1][2]-z[1][2]});function add(x){var t=D.createElement('button');t.type='button';t.textContent=x[1][0];t.setAttribute('aria-pressed','false');t.onclick=function(){[].forEach.call(c.children,function(o){o.setAttribute('aria-pressed',o===t)});window.GPXOFFER(x[0]).then(function(n){if(!n)return;s.textContent='';s.append(n);n.scrollIntoView({block:'nearest'})})};c.append(t)}
  L.slice(0,12).forEach(add);if(hn>12){var m=D.createElement('button');m.type='button';m.textContent='나머지 '+(hn-12)+'가지 더 보기';m.onclick=function(){m.remove();L.slice(12,130).forEach(add);if(hn>130){var a=D.createElement('button');a.type='button';a.textContent='모두 보기';a.onclick=function(){location.href='https://www.gipax.kr/offer/'};c.append(a)}};c.append(m)}
  b.append(h,p,c,s);put(b)})})}).catch(function(){});
})();
