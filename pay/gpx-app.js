/* 앱 화면의 값 줄과 이용권 확인. 넣는 곳 ops/appprice/build.py, 값의 원본 pay/gpx-home.js.
   결제가 열리기 전(GPXHOME.on 이 꺼짐)에는 값만 보이고 그대로 쓴다. 열린 뒤에는 이용권이 없으면 칸을 누를 때 안내가 나온다. 설명 글은 언제나 읽을 수 있다 */
(function(){
var s=document.currentScript,n=+s.dataset.n,p=+s.dataset.p,D=document,L=(D.documentElement.lang||'ko').toLowerCase(),k=L.indexOf('zh')===0?(/tw|hk|hant/.test(L)?'zt':'zh'):L.slice(0,2);
/* [값 줄: 1년, 준비 중, 사기, 이용권 코드, 까지, 안내] */
var M={ko:['1년 동안 쓰는 값, 부가세 포함','지금은 결제를 준비하고 있어 그냥 쓰실 수 있습니다.','사기','이용권 코드가 있어요','까지 쓸 수 있습니다','이 앱은 이용권으로 씁니다.'],
en:['for one year, tax included','Payment is not open yet, so you can use it at no charge for now.','Buy','I have a pass code','is the last day of your pass','This app needs a pass.'],
ja:['1年間の利用料、税込み','決済は準備中です。今はそのままお使いいただけます。','購入する','利用コードを持っています','まで使えます','このアプリは利用券が必要です。'],
zh:['使用一年，含税','支付功能尚未开放，目前可直接使用。','购买','我有使用码','前可使用','此应用需要使用券。'],
zt:['使用一年，含稅','付款功能尚未開放，目前可直接使用。','購買','我有使用碼','前可使用','此應用程式需要使用券。'],
vi:['dùng trong một năm, đã gồm thuế','Chưa mở thanh toán nên hiện bạn dùng được ngay.','Mua','Tôi có mã sử dụng','là ngày cuối dùng được','Ứng dụng này cần vé sử dụng.'],
th:['ใช้ได้หนึ่งปี รวมภาษี','ยังไม่เปิดรับชำระเงิน ตอนนี้ใช้ได้เลย','ซื้อ','ฉันมีรหัสใช้งาน','คือวันสุดท้ายที่ใช้ได้','แอปนี้ต้องใช้บัตรผ่าน'],
id:['untuk satu tahun, termasuk pajak','Pembayaran belum dibuka, jadi sekarang bisa langsung dipakai.','Beli','Saya punya kode','adalah hari terakhir','Aplikasi ini memerlukan tiket.'],
ms:['untuk setahun, termasuk cukai','Bayaran belum dibuka, jadi anda boleh terus guna sekarang.','Beli','Saya ada kod','ialah hari terakhir','Aplikasi ini memerlukan pas.'],
es:['por un año, impuestos incluidos','El pago aún no está abierto, así que por ahora puedes usarla.','Comprar','Tengo un código','es el último día de tu pase','Esta aplicación necesita un pase.'],
fr:['pour un an, taxes comprises',"Le paiement n’est pas encore ouvert : vous pouvez l’utiliser dès maintenant.",'Acheter','J’ai un code','est le dernier jour de votre accès','Cette application demande un accès.'],
de:['für ein Jahr, inklusive Steuer','Die Bezahlung ist noch nicht offen. Sie können die App vorerst einfach nutzen.','Kaufen','Ich habe einen Code','ist der letzte Tag Ihres Zugangs','Diese App braucht einen Zugang.'],
it:['per un anno, tasse incluse','Il pagamento non è ancora aperto: per ora puoi usarla.','Acquista','Ho un codice','è l’ultimo giorno del tuo accesso','Questa app richiede un accesso.'],
pt:['por um ano, impostos incluídos','O pagamento ainda não abriu, então por enquanto pode usar.','Comprar','Tenho um código','é o último dia do seu acesso','Este aplicativo precisa de um passe.'],
nl:['voor een jaar, inclusief btw','Betalen kan nog niet, dus u kunt de app nu gewoon gebruiken.','Kopen','Ik heb een code','is de laatste dag van uw toegang','Voor deze app is een pas nodig.'],
ar:['لمدة سنة، شامل الضريبة','الدفع غير متاح بعد، لذلك يمكنك استخدامه الآن.','شراء','لدي رمز استخدام','هو آخر يوم لاستخدامك','يحتاج هذا التطبيق إلى تصريح.'],
hi:['एक साल के लिए, कर सहित','भुगतान अभी शुरू नहीं हुआ है, इसलिए अभी आप इसे सीधे इस्तेमाल कर सकते हैं।','खरीदें','मेरे पास कोड है','तक इस्तेमाल कर सकते हैं','इस ऐप के लिए पास चाहिए।'],
tr:['bir yıl için, vergi dahil','Ödeme henüz açılmadı, şimdilik doğrudan kullanabilirsiniz.','Satın al','Kodum var','geçişinizin son günü','Bu uygulama için geçiş gerekir.'],
pl:['na rok, z podatkiem','Płatności nie są jeszcze dostępne, więc na razie można korzystać.','Kup','Mam kod','to ostatni dzień dostępu','Ta aplikacja wymaga dostępu.'],
ru:['на год, с налогом','Оплата ещё не открыта, пока можно просто пользоваться.','Купить','У меня есть код','— последний день доступа','Для этого приложения нужен доступ.'],
sv:['för ett år, inklusive skatt','Betalningen är inte öppen än, så just nu kan du använda appen direkt.','Köp','Jag har en kod','är sista dagen','Appen kräver ett pass.'],
tl:['para sa isang taon, kasama ang buwis','Hindi pa bukas ang bayad kaya magagamit mo muna ito ngayon.','Bilhin','May code ako','ang huling araw ng pass mo','Kailangan ng pass ang app na ito.']};
var F={ko:'런칭 기념 무료',en:'Free for our launch',ja:'公開記念で無料',zh:'上线纪念，免费使用',zt:'上線紀念，免費使用',vi:'Miễn phí nhân dịp ra mắt',th:'ฟรีฉลองเปิดตัว',id:'Gratis dalam rangka peluncuran',ms:'Percuma sempena pelancaran',es:'Gratis por el lanzamiento',fr:'Gratuit pour le lancement',de:'Kostenlos zum Start',it:'Gratis per il lancio',pt:'Grátis pelo lançamento',nl:'Gratis bij de lancering',ar:'مجاني بمناسبة الإطلاق',hi:'लॉन्च के मौके पर मुफ़्त',tr:'Açılışa özel ücretsiz',pl:'Za darmo na start',ru:'Бесплатно в честь запуска',sv:'Gratis vid lanseringen',tl:'Libre para sa paglulunsad'};F.fil=F.tl;
M.fil=M.tl;var m=M[k]||M.en,free=p<10000,w=k==='ko'?p.toLocaleString('ko-KR')+'원':'KRW '+p.toLocaleString('en-US'),id='APP-'+('000'+n).slice(-4),here=location.pathname,X;
var h=D.querySelector('main h1')||D.querySelector('h1');if(!h)return;
var b=D.createElement('p');b.id='gpx-app';b.className='notranslate';b.setAttribute('translate','no');b.style.cssText='margin:12px 0 14px;padding:9px 14px;background:#fff;color:#14233b;border:1px solid #14233b;font-size:16px;line-height:1.5;font-weight:400;letter-spacing:0;text-align:start;width:fit-content;max-width:100%;box-sizing:border-box';
var e=h.nextElementSibling;while(e&&e.tagName==='P'&&e.nextElementSibling&&e.nextElementSibling.tagName==='P')e=e.nextElementSibling;(e&&e.tagName==='P'?e:h).after(b);
function el(t,x,u){var a=D.createElement(t);a.textContent=x;if(u){a.href=u;a.style.cssText='color:#0b4fa8;font-weight:700;text-decoration:underline;display:inline-block;padding:4px 0'}return a}
function buy(){return(X&&X.bank?'/pay/bank/#':'/pay/#')+id}
function draw(f){b.textContent='';var c=el('b',w);c.style.fontSize='19px';if(free){c.style.textDecoration='line-through';c.style.fontWeight='400';var v=el('strong',F[k]||F.en);v.style.cssText='display:block;color:#b3261e;font-size:18px';b.append(c,' ',v);return}b.append(c,' '+m[0]+'. ');
if(!X||!X.on)b.append(m[1]);else if(f)b.append(f+(k==='ko'||k==='ja'||k[0]==='z'?'':' ')+m[4]+'.');else b.append(el('a',m[2],buy()),' ',el('a',m[3],'/pay/pass/?b='+encodeURIComponent(here)))}
draw();
/* 이 앱 이용권이 없어도 더 큰 이용권(생활 안내 묶음, 불편 해소 한 묶음, 중소기업 묶음, 학생 묶음)이 있으면 열린다 */
function open(){var t=X.today(),f='',q=/^\/(teum|relief|sme|univ)\/(?:h-)?(\d+|[a-z0-9-]+)\//.exec(here);X.list().forEach(function(x){if(!x.until||x.until<t)return;var i=X.pid(x),y=X.item(i);if(!y)return;
var ok=i===id||q&&(q[1]==='teum'&&!y.r&&/^[STKH]$/.test(y.k)&&X.covers(i,0,+q[2])||q[1]==='relief'&&y.k==='R'&&y.h===+q[2]&&y.p===12||q[1]==='sme'&&i==='SME-ALL'||q[1]==='univ'&&i==='UNIV-ALL'&&/^uf-/.test(q[2]));if(ok&&x.until>f)f=x.until});return f}
function lock(){var F='input,select,textarea,button,canvas,label,[contenteditable]',go=function(v){var t=v.target;if(!t.closest||!t.closest('main')||t.closest('#gpx-app,#goods')||!t.closest(F))return;v.preventDefault();v.stopImmediatePropagation();if(v.type==='focusin')t.blur();else if(v.type==='click'){ask()}};
['pointerdown','mousedown','click','keydown','input','change','focusin','submit'].forEach(function(y){addEventListener(y,go,true)})}
var g;function ask(){if(!g){g=D.createElement('dialog');g.setAttribute('aria-label',m[5]);g.style.cssText='border:2px solid #14233b;padding:22px 24px;max-width:min(92vw,420px);color:#14233b;background:#fff;font-size:17px;line-height:1.6';var a=el('a',m[2]+' '+w,buy()),r=D.createElement('p'),z=el('button','×');a.style.cssText='display:inline-flex;align-items:center;min-height:48px;padding:0 22px;background:#14233b;color:#fff;font-weight:700;text-decoration:none';r.append(el('a',m[3],'/pay/pass/?b='+encodeURIComponent(here)));z.type='button';z.setAttribute('aria-label','close');z.style.cssText='float:right;min-width:44px;min-height:44px;font-size:26px;border:0;background:none;color:inherit;cursor:pointer';z.onclick=function(){g.close()};g.append(z,el('p',m[5]+' '+w+' '+m[0]+'.'),a,r);D.body.append(g)}if(!g.open)g.showModal()}
function ready(){if(free)return;X=self.GPXHOME;if(!X||!X.on)return;var f=open();draw(f);if(!f)lock()}
if(self.GPXHOME)ready();else{var j=D.createElement('script');j.src='/pay/gpx-home.js?v=0101a';j.onload=ready;D.head.append(j)}
})();
