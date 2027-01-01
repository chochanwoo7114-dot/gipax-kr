/* 계좌이체 주문(/pay/bank/#상품코드,상품코드)과 받기(/pay/get/#주문번호.열쇠). 값은 서버(ops/bank/Order.gs)가 자기 표로 다시 셈한다. 2027-01-01 */
(function(){
var API='https://script.google.com/macros/s/AKfycbxnUP6X57M3JTer8jl56So7u6NucBsU-rota2gJB8LC4-Cr-9x_79cWO_TGRRC6S2Kstg/exec',FREE=10000,LIMIT=5000000,D=document,X=window.GPXHOME,S=window.GPXSHOP||{},$=function(i){return D.getElementById(i)},won=function(n){return Number(n).toLocaleString('ko-KR')+'원'};
var RT='이 상품의 저작권은 국회일보사 소유입니다. 무단 복제 시 처벌을 받을 수 있습니다.';
$('rt').textContent=RT;$('biz').textContent='판매자 국회일보사, 대표 조찬우, 사업자등록번호 868-15-02223. 서울 강남구 강남대로92길 31, 6층 6107호. 고객센터 02-783-3114, chochanwoo7114@gmail.com';
function el(t,c,x){var e=D.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function post(o){return fetch(API,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify(o)}).then(function(r){return r.json()})}
function row(n,p){var l=el('li'),q=el('span','p');l.append(el('b','',n));if(p<FREE){q.append(el('s','',won(p)),el('span','fr','런칭 기념 무료'))}else q.textContent=won(p);l.append(q,el('span','rt',RT));return l}
function acc(t,a){t.tBodies[0].replaceChildren.apply(t.tBodies[0],a.map(function(x){var r=el('tr'),h=el('th','',x[0]);h.scope='row';r.append(h,el('td','',x[1]));return r}))}
function A(j,due){var a=[['보낼 금액',won(j.total)],['받는 계좌',j.account.bank+' '+j.account.no],['예금주',j.account.owner],['입금자명',j.dep]];if(due)a.push(['입금 기한',due+'까지']);a.push(['주문번호',j.no]);return a}
if($('o')){
  var all=[];try{all=decodeURIComponent(location.hash.slice(1)).split(',')}catch(e){}
  var I=all.filter(function(x,i){return /^[A-Z0-9-]{3,40}$/.test(x)&&all.indexOf(x)===i}).slice(0,20).map(function(id){var y=Object.prototype.hasOwnProperty.call(S,id)?S[id]:null,z=X.item(id);return /^(BAL|MTG)-/.test(id)?null:z?{id:id,n:z.name,p:z.price}:y?{id:id,n:y[0],p:y[2]}:null}).filter(Boolean),T=I.reduce(function(a,x){return a+(x.p<FREE?0:x.p)},0),done=0;
  addEventListener('hashchange',function(){if(!done)location.reload()});
  if(!I.length){$('o').hidden=true;D.querySelector('.sum').hidden=true;$('L').append(el('li','','고른 상품이 없습니다.'));var k=el('a','btn','상품 고르기');k.href='/200/';$('L').after(k);k.style.marginTop='20px'}
  I.forEach(function(x){$('L').append(row(x.n,x.p))});$('T').textContent=won(T);
  if(!T&&I.length){D.querySelector('h1').textContent='런칭 기념 무료로 받기';D.querySelector('.lead').textContent='1만 원 미만 상품은 지금 무료입니다. 이메일을 적으시면 내려받는 길을 바로 보내 드립니다.';$('b').textContent='무료로 받기';$('c').hidden=true}
  if(T>=LIMIT){$('o').hidden=true;$('o').before(el('p','st','500만 원 이상은 계약서를 쓰고 선금, 중도금, 잔금으로 나눠 받습니다. 02-783-3114로 전화해 주세요.'))}
  var ask=I.filter(function(x){return!X.item(x.id)&&(window.GPXBANKIDS||'').indexOf(' '+x.id+' ')<0});
  if(ask.length){$('o').hidden=true;var q0=el('p','st','주문을 확인한 뒤 만드는 상품입니다. 주문 요청을 보내 주시면 견적서와 계좌를 메일로 보내 드립니다. '),q1=el('a','lk','주문 요청 보내기');q1.href='/global/cart/?add='+I.map(function(x){return x.id}).join(',');q0.append(q1);$('o').before(q0)}
  else if(I.some(function(x){return(window.GPXBANKFILES||'').indexOf(' '+x.id+' ')>=0}))post({_act:'ready'}).then(function(j){if(j.success&&j.ready&&!j.file){$('b').disabled=true;$('o').before(el('p','st','내려받는 상품은 마지막 점검 중이라 곧 엽니다. 급하시면 02-783-3114로 전화해 주세요.'))}},function(){});
  if(T>=1000)post({_act:'ready'}).then(function(j){if(window.GPXPAYEN)GPXPAYEN(j,T);if(j.success&&j.card){$('pw').textContent='주문하시면 계좌와 입금자명을 이메일로 보내 드립니다. 다음 화면에서 카드로 결제하실 수도 있습니다.'}},function(){});
  $('o').onsubmit=function(v){v.preventDefault();var m=$('m'),n=$('n').value.trim(),e=$('e').value.trim();m.textContent='';
    if(!n){m.textContent='이름을 적어 주세요.';$('n').focus();return}if(!/^[^\s@<>,;:"]+@[^\s@<>,;:"]+\.[^\s@<>,;:"]+$/.test(e)){m.textContent='이메일 주소를 확인해 주세요.';$('e').focus();return}if(!$('a').checked){m.textContent='동의 칸에 표시해 주세요.';$('a').focus();return}
    var b=$('b'),t=b.textContent;b.disabled=true;b.textContent='보내는 중입니다';
    post({_act:'order',name:n,email:e,receipt:$('r').value.trim(),agree:true,items:I.map(function(x){return x.id}),_honey:$('h').value}).then(function(j){if(!j.success||!j.no)throw new Error(j.message||'주문을 받지 못했습니다. 02-783-3114로 전화해 주세요.');done=1;
      var u='/pay/get/#'+j.no+'.'+j.key;try{localStorage.setItem('gpx-bank',JSON.stringify([{no:j.no,key:j.key,at:Date.now()}].concat(JSON.parse(localStorage.getItem('gpx-bank')||'[]')).slice(0,20)))}catch(x){}
      if(!j.total){location.href=u;return}
      $('f').hidden=true;$('d').hidden=false;$('dh').textContent='주문을 받았습니다. 입금해 주세요';$('dl').textContent='입금자명을 아래에 적힌 그대로 넣어 주시면 확인이 가장 빠릅니다.';acc($('A'),A(j,j.due));$('dm').textContent=j.mail?'같은 내용을 '+e+' 로 보냈습니다. 보이지 않으면 스팸함도 봐 주세요.':'지금은 메일을 보내지 못했습니다. 이 화면을 저장해 두시고 아래 단추로 받으세요.';$('g').href=u;if(j.card){$('g').textContent='카드로 결제하기';$('dl').textContent='아래 계좌로 입금하시거나, 카드로 바로 결제하실 수 있습니다.'}else if(j.paypal)$('g').textContent='주문 상태 보기, PayPal (USD)'
      $('cp').onclick=function(){navigator.clipboard.writeText(j.account.bank+' '+j.account.no).then(function(){$('cs').textContent='복사했습니다.'},function(){$('cs').textContent='계좌번호를 길게 눌러 복사해 주세요.'})};$('d').focus();scrollTo(0,0);
    }).catch(function(x){m.textContent=/fetch|JSON|network|load/i.test(x.message)?'연결이 끊겼습니다. 이메일로 주문 안내가 왔는지 먼저 확인하신 뒤 다시 눌러 주세요.':x.message;b.disabled=false;b.textContent=t});
  };
}else{
  var q=/^#(B\d{6}-[0-9A-F]{8})\.([0-9a-f]{32})$/.exec(location.hash),tm,n0=0;
  var say=function(a,b){$('h').textContent=a;$('p').textContent=b||''};
  var paying=0,ready=0;
  /* 카드: 페이앱 결제창. 금액과 주문번호는 서버가 통보를 받을 때 다시 맞춰 본다 */
  var card=function(j){var b=$('cb'),m=$('m');m.textContent='';b.disabled=true;var open=function(){b.disabled=false;try{PayApp.setDefault('userid',j.card);PayApp.setDefault('shopname','국회일보사');
      var n=j.items[0][1]+(j.items.length>1?' 외 '+(j.items.length-1)+'개':''),P={goodname:n.slice(0,60),price:String(j.total),var1:j.no,smsuse:'n',checkretry:'y',skip_cstpage:'y',feedbackurl:'https://rate-live-production.up.railway.app/payapp'};
      for(var k in P)PayApp.setParam(k,P[k]);(PayApp.payrequest||PayApp.call).call(PayApp);paying=1;n0=0;clearTimeout(tm);tm=setTimeout(go,5000);m.textContent='결제창에서 결제를 마치면 이 화면이 저절로 바뀝니다.'}catch(e){m.textContent='결제창을 열지 못했습니다. 계좌로 입금하시거나 02-783-3114로 전화해 주세요.'}};
    if(ready)return open();var s=D.createElement('script');s.src='https://lite.payapp.kr/public/api/v2/payapp-lite.js';s.onload=function(){ready=1;open()};s.onerror=function(){b.disabled=false;s.remove();m.textContent='결제창을 열지 못했습니다. 계좌로 입금하시거나 다시 눌러 주세요.'};D.head.append(s)};
  /* 해외 결제: 페이팔. 한국 계정은 해외 구매자에게만 받을 수 있다. 달러 값은 서버가 정하고 통보에서 다시 맞춰 본다 */
  var ppOn=0,pp=function(j){if(ppOn)return;ppOn=1;$('ppb').hidden=false;$('ppt').textContent='Overseas customers: pay USD '+j.paypal.usd+' with PayPal. 해외에 계신 분은 페이팔로 결제하실 수 있습니다. 한국 페이팔 계정으로는 결제되지 않습니다.';
    var s=D.createElement('script');s.src='https://www.paypal.com/sdk/js?client-id='+encodeURIComponent(j.paypal.id)+'&currency=USD&intent=capture&components=buttons&disable-funding=paylater,credit';s.onerror=function(){ppOn=0;s.remove();$('ppb').hidden=true};
    s.onload=function(){paypal.Buttons({createOrder:function(d,a){return a.order.create({intent:'CAPTURE',purchase_units:[{custom_id:j.no,description:('Order '+j.no),amount:{currency_code:'USD',value:j.paypal.usd}}],application_context:{shipping_preference:'NO_SHIPPING',brand_name:'Assembly Daily News'}})},onApprove:function(d,a){return a.order.capture().then(function(){$('m').textContent='Payment received. This page will update shortly. 결제를 확인하는 중입니다.';paying=1;n0=0;clearTimeout(tm);tm=setTimeout(go,4000)})},onError:function(){$('m').textContent='PayPal payment did not complete. Please try again. 결제가 끝나지 않았습니다. 다시 눌러 주세요.'}}).render('#ppx')};D.head.append(s)};
  var go=function(){clearTimeout(tm);if(!q){say('주문 주소가 맞지 않습니다','이메일에 있는 단추를 다시 눌러 주세요.');return}
    post({_act:'status',no:q[1],key:q[2]}).then(function(j){if(!j.success){say('주문을 찾지 못했습니다','이메일에 있는 단추를 다시 눌러 주세요. 안 되면 02-783-3114로 전화해 주세요.');return}
      $('L').replaceChildren.apply($('L'),j.items.map(function(i){var a=/^APP-/.test(i[0])&&X.item(i[0]);return row(a?a.name:i[1],i[2])}));$('A').hidden=!j.account;$('cd').hidden=!j.card;if(j.paypal)pp(j);else $('ppb').hidden=true;$('re').hidden=j.open;$('m').textContent='';
      if(!j.open){if(j.account){say('입금을 기다리고 있습니다','입금을 확인하면 이 화면이 저절로 바뀝니다. 창을 닫으셔도 이메일로 보내 드립니다.');acc($('A'),A(j));if(j.card){$('p').textContent='위 계좌로 입금하시거나 카드로 바로 결제하세요. 확인되면 이 화면이 저절로 바뀝니다.';$('cb').onclick=function(){card(j)}}if(n0++<(paying?180:60))tm=setTimeout(go,paying?5000:30000)}else say('주문이 '+(j.status==='취소'?'취소되었습니다':'닫혔습니다'),'다시 사시려면 상품 화면에서 주문해 주세요.');return}
      say(j.total?(j.by==='card'?'결제를 확인했습니다':'입금을 확인했습니다'):'런칭 기념 무료 상품입니다',j.dls.length?'단추를 누르면 파일을 내려받습니다. 압축(ZIP)을 푼 뒤 쓰세요.':j.passes.length?'이 기기에서 바로 쓰실 수 있습니다.':'맞춰 드리는 상품입니다. 담당자가 2영업일 안에 필요한 자료를 이메일로 여쭙니다.');
      j.dls.forEach(function(d){var l=el('li'),b=el('button','btn l','내려받기');l.append(el('b','',d.name),b);b.type='button';b.onclick=function(){b.disabled=true;b.textContent='받는 중';GPXDL.get({code:d.code,key:d.key,file:'/pay/dl/'+d.code+'.gpk'}).then(function(){b.textContent='다시 내려받기';b.disabled=false},function(){b.textContent='다시 내려받기';b.disabled=false;$('m').textContent='내려받지 못했습니다. 다시 눌러 보시고, 안 되면 02-783-3114로 전화해 주세요.'})};$('L').append(l);GPXDL.keep({code:d.code,key:d.key,file:'/pay/dl/'+d.code+'.gpk',name:d.name,orderId:j.no+' '+d.code,at:new Date().toISOString().slice(0,10)})});
      j.passes.forEach(function(p){X.keep({o:'GPX-'+p.id+'-'+(j.no.slice(1).replace('-','')+'bank').toLowerCase(),k:'bank',id:p.id,until:p.until,at:4e12});var w=window.GPXWHERE&&GPXWHERE(p.id);if(w){var l=el('li'),a=el('a','btn l','열기');a.href=w;l.append(el('b','','이용 기간 '+p.until+'까지'),a);$('L').append(l)}});
    },function(){say('연결이 끊겼습니다','인터넷 연결을 확인하고 다시 눌러 주세요.');$('re').hidden=false})};
  $('re').onclick=go;addEventListener('hashchange',function(){location.reload()});go();
}})();
