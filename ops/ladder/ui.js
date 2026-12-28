/* 결제 센터를 홈 이름이 아니라 손님의 불편으로 묶어 보인다. ops/ladder/build.py 가 만든다. 직접 고치지 않는다.
   값, 이름, 살 수 있는지는 건드리지 않고 카드 자리만 옮긴다. 이 파일이 없어도 결제는 그대로 된다. */
(function(){
  var L=__D__,D=document,G=D.getElementById('groups');if(!G)return;var won=function(n){return n.toLocaleString('ko-KR')+'원'},P={};
  (window.GIPAX_PAY&&GIPAX_PAY.groups||[]).forEach(function(g){g.items.forEach(function(x){P[x.id]=x.price})});
  var mk=function(t,c,x){var e=D.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
  var TIP=['','적어 보내신 상황을 보고 먼저 할 일을 적어 드립니다.','받아서 바로 쓰는 파일과 책, 강의입니다.','자료를 보내 주시면 거기에 맞춰 만들어 드립니다.','기간을 정해 씁니다. 저절로 다시 결제되지 않습니다.','위의 작은 상품으로 맞는지 먼저 보고 고르세요. 결재에 쓸 견적서는 상품마다 뽑을 수 있습니다.'];
  G.insertAdjacentHTML('beforebegin','<style>.gl-c{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:8px;margin:0 0 26px;padding:0;list-style:none}.gl-c button{width:100%;min-height:54px;padding:8px 14px;text-align:left;background:#fff;border:2px solid #0b4d36;color:#10231b;font:700 16px/1.4 Pretendard,sans-serif;cursor:pointer}.gl-c [aria-pressed=true]{background:#0b4d36;color:#fff}#gl h2{font-size:24px;margin:0 0 12px;letter-spacing:-.02em}#groups .grp{margin:0;border-bottom:1px solid #cbd5e1;padding:18px 0}#groups .grp .grp-h{border:0;margin:0;padding:0}#groups .grp .grp-h h2{font-size:20px;line-height:1.45}.gl-b{margin:2px 0 10px;color:#475569}.gl-a{display:flex;flex-wrap:wrap;gap:8px}.gl-a a,.gl-a button{display:inline-flex;align-items:center;min-height:44px;padding:6px 16px;font:700 15px/1.4 Pretendard,sans-serif;text-decoration:none;cursor:pointer;border:2px solid #0b4d36;background:#fff;color:#0b4d36}.gl-a a:first-child{background:#ffe14d;border-color:#ffe14d;color:#10231b}.gl-s{margin:22px 0 8px}.gl-s h3{margin:0;font-size:18px}.gl-s p{margin:2px 0 0;color:#475569;font-size:15px}</style><section id="gl"><h2>무엇이 불편하세요?</h2><ul class="gl-c"></ul></section>');
  var S={},cur='',late=0,K={},ul=D.querySelector('.gl-c');
  function open(id,on){var s=S[id];if(!s)return;if(on&&!s.b.isConnected)s.s.append(s.b);s.b.hidden=!on;if(!on&&late)s.b.remove();s.t.setAttribute('aria-expanded',on);s.t.textContent=on?'접기':s.l}
  L.c.forEach(function(c){
    var n=0;Object.keys(L.g).forEach(function(id){
      var d=L.g[id],s=D.getElementById(id);if(d[0]!==c[0]||!s||!s.classList.contains('grp'))return;n++;
      var h=s.querySelector('.grp-h h2'),lk=s.querySelector('.grp-h a'),note=s.querySelector('.grp-note'),grid=s.querySelector('.grid'),cards=[].slice.call(grid.children),br=h.textContent;
      h.textContent=d[1];var bl=mk('p','gl-b',d[2]+'. '+br);s.querySelector('.grp-h').after(bl);
      var min=Math.min.apply(null,cards.map(function(k){return P[k.id]||1e9})),a=mk('div','gl-a'),f=mk('a','',d[4]==='무료 도구 열기'?'무료로 해 보기':'무료: '+d[4]),t=mk('button');f.href=d[3];t.type='button';a.append(f,t);bl.after(a);if(lk)lk.remove();
      var b=mk('div');b.append(note);for(var k=1;k<6;k++){var q=cards.filter(function(x){return L.s[x.id]===k}).sort(function(x,y){return P[x.id]-P[y.id]});if(!q.length)continue;var w=mk('div','gl-s'),r=mk('div','grid');w.append(mk('h3','',L.t[k]),mk('p','',TIP[k]));q.forEach(function(x){r.append(x)});b.append(w,r)}
      if(grid.children.length)b.append(grid);else grid.remove();
      if(L.g[d[5]]&&D.getElementById(d[5])){var z=mk('p','gl-b'),y=mk('a','','이 일을 끝낸 분이 다음에 겪는 일: '+L.g[d[5]][1]);y.href='#'+d[5];y.style.cssText='display:inline-block;padding:10px 0';y.onclick=function(e){e.preventDefault();show('');open(d[5],1);D.getElementById(d[5]).scrollIntoView({block:'start'})};z.append(y);b.append(z)}
      s.append(b);s.dataset.c=c[0];S[id]={s:s,b:b,t:t,l:'상품 '+cards.length+'개, '+won(min)+'부터'};open(id,0);t.setAttribute('aria-label',d[1]+' 상품 열고 닫기');t.onclick=function(){open(id,b.hidden||!b.isConnected)};cards.forEach(function(k){K[k.id]=id});G.append(s)
    });
    if(!n)return;var li=mk('li'),bt=mk('button','',c[1]);bt.type='button';bt.dataset.c=c[0];bt.setAttribute('aria-pressed',false);bt.onclick=function(){show(cur===c[0]?'':c[0])};li.append(bt);ul.append(li)
  });
  function show(c){cur=c;[].forEach.call(ul.querySelectorAll('button'),function(b){b.setAttribute('aria-pressed',b.dataset.c===c)});[].forEach.call(G.children,function(s){s.hidden=!!c&&s.dataset.c!==c&&s.id!=='gppl'})}
  function hash(){var i=location.hash.length>1?decodeURIComponent(location.hash.slice(1)):'',g=S[i]?i:K[i];if(!g)return;show('');open(g,1);setTimeout(function(){var h=D.getElementById(i);if(h)h.scrollIntoView({block:i===g?'start':'center'})},80)}
  hash();addEventListener('hashchange',hash);addEventListener('load',function(){setTimeout(function(){late=1;Object.keys(S).forEach(function(i){if(S[i].b.hidden)S[i].b.remove()})},0)});window.GPXLADDER={open:open,show:show,data:L};
})();
