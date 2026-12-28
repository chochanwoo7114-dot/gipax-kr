/* 모든 상품 카드에 똑같이 붙는 것 (수익 100, 2026-12-28): 회사 결재용 견적서, 함께 쓰는 상품, 보내기, 나중에 보기.
   값과 설명은 products.js 에 있는 것만 쓴다. 거짓 재촉(마감 임박, 몇 명 남음)은 만들지 않는다. 적은 회사 이름은 밖으로 보내지 않는다. */
(function(){
  var D=document,won=function(n){return Number(n).toLocaleString('ko-KR')+'원'},esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
  var today=function(){var d=new Date();return d.getFullYear()+'년 '+(d.getMonth()+1)+'월 '+d.getDate()+'일'};
  function seller(){return window.GIPAX_PAY&&GIPAX_PAY.seller||{name:'지팍스(GIPAX)',ceo:'조광진',bizNo:'882-01-04477',address:'서울 강남구 봉은사로 317, 2층 2426호(논현동, 아모제논현빌딩)',tel:'02-783-3114',email:'',mailOrderNo:'제2026-서울강남-07366호'}}
  /* 값은 부가세 포함. 공급가와 부가세를 나눠 적는다 */
  function split(t){var s=Math.round(t/1.1);return[s,t-s]}
  function sheet(items,co){
    var S=seller(),T=items.reduce(function(a,x){return a+x.price*(x.qty||1)},0),V=split(T);
    return '<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>견적서</title><style>body{font:400 15px/1.6 "Noto Sans KR",system-ui,sans-serif;color:#111;max-width:760px;margin:24px auto;padding:0 18px;word-break:keep-all}h1{font-size:30px;letter-spacing:.3em;text-align:center;margin:0 0 20px}.t{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap}.t>div{flex:1 1 280px}table{width:100%;border-collapse:collapse;margin:18px 0}th,td{border:1px solid #555;padding:8px 10px;text-align:left;vertical-align:top}th{background:#eef2f7}td.n,th.n{text-align:right;white-space:nowrap}.s{font-size:14px;color:#333}button{font:700 16px sans-serif;min-height:46px;padding:0 22px;border:0;border-radius:8px;background:#0b1f3a;color:#fff}@media print{button{display:none}body{margin:0}}</style></head><body><h1>견적서</h1><div class="t"><div><p><b style="font-size:19px">'+esc(co||'                    ')+'</b> 귀하</p><p>'+today()+'</p><p>아래와 같이 견적합니다.</p></div><div class="s"><b>공급자</b> '+esc(S.name)+', 대표 '+esc(S.ceo)+'<br>사업자등록번호 '+esc(S.bizNo)+'<br>통신판매업 '+esc(S.mailOrderNo||'')+'<br>'+esc(S.address)+'<br>전화 '+esc(S.tel)+'</div></div><table><tr><th>상품</th><th class="n">수량</th><th class="n">금액(부가세 포함)</th></tr>'+items.map(function(x){return'<tr><td><b>'+esc(x.name)+'</b>'+(x.desc?'<br><span class="s">'+esc(x.desc)+'</span>':'')+(x.id?'<br><span class="s">상품 번호 '+esc(x.id)+'</span>':'')+'</td><td class="n">'+(x.qty||1)+'</td><td class="n">'+won(x.price*(x.qty||1))+'</td></tr>'}).join('')+'<tr><th colspan="2">공급가</th><td class="n">'+won(V[0])+'</td></tr><tr><th colspan="2">부가세</th><td class="n">'+won(V[1])+'</td></tr><tr><th colspan="2">합계</th><td class="n"><b>'+won(T)+'</b></td></tr></table><p class="s">위 날짜의 누리집 게시 값으로 만들었습니다. 나중에 값이 바뀌면 주문하는 날의 게시 값을 따릅니다. 받는 때와 환불은 www.gipax.kr/pay/ 의 안내를 따릅니다. 도장이 필요하면 '+esc(S.tel)+' 로 알려 주세요.</p><p><button onclick="print()">인쇄하거나 PDF로 저장</button></p></body></html>';
  }
  function ask(items){
    var d=D.getElementById('gpp')||D.body.appendChild(Object.assign(D.createElement('dialog'),{id:'gpp'}));
    d.style.cssText='width:min(430px,92vw);border:0;border-radius:12px;padding:22px;font:400 16px/1.6 "Noto Sans KR",system-ui,sans-serif;color:#111';
    d.innerHTML='<form method="dialog"><h2 style="margin:0 0 6px;font-size:20px">견적서 만들기</h2><p style="margin:0 0 12px">'+esc(items.length>1?items[0].name+' 외 '+(items.length-1)+'개':items[0].name)+'</p><label for="gpc" style="font-weight:700">받는 회사나 기관 이름</label><input id="gpc" maxlength="40" placeholder="비워 두면 손으로 적을 수 있습니다" style="width:100%;min-height:46px;font-size:16px;padding:0 12px;margin:4px 0 8px;border:1px solid #64748b;border-radius:8px;box-sizing:border-box"><p style="margin:0 0 14px;font-size:14px;color:#334155">적은 이름은 이 화면에서만 쓰고 보내지 않습니다.</p><button value="ok" style="min-height:46px;padding:0 20px;border:0;border-radius:8px;background:#0b1f3a;color:#fff;font:700 16px sans-serif">견적서 열기</button> <button value="" style="min-height:46px;padding:0 16px;border:1px solid #64748b;border-radius:8px;background:#fff;font:700 16px sans-serif">닫기</button></form>';
    d.onclose=function(){if(d.returnValue!=='ok')return;d.returnValue='';var u=URL.createObjectURL(new Blob([sheet(items,D.getElementById('gpc').value.trim())],{type:'text/html'})),w=window.open(u,'_blank');if(!w){var a=D.createElement('a');a.href=u;a.download='견적서.html';a.click()}setTimeout(function(){URL.revokeObjectURL(u)},60000)};
    d.showModal();
  }
  window.GPXPLUS={quote:ask,sheet:sheet,split:split};
  var P=window.GIPAX_PAY,G=D.getElementById('groups');if(!P||!G)return;
  var K='gpx_later_v1',read=function(){try{return JSON.parse(localStorage.getItem(K)||'[]')}catch(e){return[]}},M={};
  P.groups.forEach(function(g){g.items.forEach(function(x){M[x.id]=[x,g]})});
  /* 함께 쓰는 상품: 같은 홈에서 값이 바로 위인 것, 없으면 바로 아래인 것 하나 */
  function mate(id){var x=M[id][0],L=M[id][1].items.filter(function(y){return y.id!==id&&!/-TENK$/.test(y.id)&&y.price!==x.price}),up=L.filter(function(y){return y.price>x.price}).sort(function(a,b){return a.price-b.price})[0];return up||L.sort(function(a,b){return b.price-a.price})[0]}
  var B='min-height:40px;padding:0 10px;margin:0;border:1px solid #94a3b8;border-radius:8px;background:#fff;color:#0b1f3a;font:700 14px "Noto Sans KR",sans-serif;cursor:pointer';
  G.querySelectorAll('.card[id]').forEach(function(c){
    var m=M[c.id];if(!m)return;var y=mate(c.id),r=D.createElement('div');r.className='gpp';r.style.cssText='display:flex;flex-wrap:wrap;gap:6px';
    r.innerHTML=['견적서','보내기',read().indexOf(c.id)<0?'나중에 보기':'담아 둠'].map(function(t,i){return'<button type="button" data-g="'+i+'" data-p="'+c.id+'" style="'+B+'" aria-label="'+esc(m[0].name)+' '+t+'">'+t+'</button>'}).join('');c.append(r);
    if(y){var a=D.createElement('a');a.href='#'+y.id;a.style.cssText='font-size:14px;line-height:1.5;color:#0b3b8c;min-height:24px';a.textContent='함께 쓰는 상품: '+y.name+' '+won(y.price);a.onclick=function(e){var t=D.getElementById(y.id);if(t){e.preventDefault();t.scrollIntoView({block:'center'});t.style.outline='3px solid #D4AF37';var b=t.querySelector('button');b&&b.focus({preventScroll:true})}};c.append(a)}
  });
  function later(){
    var L=read().filter(function(i){return M[i]}),b=D.getElementById('gppl');if(!b){b=D.createElement('section');b.id='gppl';b.style.cssText='margin:0 0 22px;padding:16px 18px;border:2px solid #0b1f3a;border-radius:12px;background:#fff';G.before(b)}
    b.hidden=!L.length;if(!L.length)return;var t=L.reduce(function(a,i){return a+M[i][0].price},0);
    b.innerHTML='<h2 style="margin:0 0 8px;font-size:18px">나중에 보려고 담아 둔 상품 '+L.length+'개</h2><ul style="margin:0 0 10px;padding-left:20px">'+L.map(function(i){return'<li><a href="#'+i+'">'+esc(M[i][0].name)+'</a> '+won(M[i][0].price)+'</li>'}).join('')+'</ul><p style="margin:0 0 10px"><b>합계 '+won(t)+'</b> (부가세 포함)</p><button type="button" id="gppq" style="'+B+'">한 장 견적서</button> <button type="button" id="gppx" style="'+B+'">모두 비우기</button>';
    D.getElementById('gppq').onclick=function(){ask(L.map(function(i){return M[i][0]}))};D.getElementById('gppx').onclick=function(){try{localStorage.removeItem(K)}catch(e){}G.querySelectorAll('[data-g="2"]').forEach(function(x){x.textContent='나중에 보기'});later()};
  }
  later();
  G.addEventListener('click',function(e){
    var b=e.target.closest('button[data-g]');if(!b)return;var x=M[b.dataset.p][0],u=location.origin+'/pay/#'+x.id;
    if(b.dataset.g==='0')return ask([x]);
    if(b.dataset.g==='1'){var t=x.name+'\n'+x.desc+'\n'+won(x.price)+' (부가세 포함)\n'+u;if(navigator.share)return navigator.share({title:x.name,text:t}).catch(function(){});return(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent='복사했습니다'},function(){prompt('복사해서 보내세요',t)})}
    var L=read(),i=L.indexOf(x.id);i<0?L.unshift(x.id):L.splice(i,1);try{localStorage.setItem(K,JSON.stringify(L.slice(0,30)))}catch(z){}b.textContent=i<0?'담아 둠':'나중에 보기';later();
  });
})();
