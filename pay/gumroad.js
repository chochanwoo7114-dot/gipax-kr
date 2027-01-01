/* 검로드(Gumroad) 해외 카드 결제 상품 (2027-01-01 대표 지시). 외국어 화면에만 보인다. 상품이 검로드에서 공개된 뒤 ON 을 1로 바꾸면 나라별 홈, 외국어 장바구니, 영문 주문 화면에 한꺼번에 나온다.
   값은 검로드와 똑같이 적는다. 결제, 세금, 파일 전달, 환불은 검로드가 맡는다 */
(function(){
var ON=1,U='https://chochanwoo.gumroad.com/l/',L=[
['dgeyrf','a','Korean-English Employment Pack','3 contracts, a pay statement and a first-day guide. Word and Excel.','16.90'],
['tyster','b','Toolbox Talk Kit, English and Korean','24 hazard cards and a daily meeting log. PDF and Word.','11.90'],
['bdcyiv','c','100 Email and Meeting Lines','English and Korean for ten work situations. PDF and Excel.','11.90']];
var D=document;if(!(ON||window.GPX_GUM_TEST)||D.getElementById('gum'))return;
if(/^ko/i.test(D.documentElement.lang||'ko'))return;
var at=D.getElementById('gb')||D.querySelector('#cx')||D.querySelector('#gip-main>#f');if(!at)return;
var s=D.createElement('style');s.textContent='#gum{max-width:1200px;margin:57px auto;padding:0 20px;box-sizing:border-box;direction:ltr;text-align:left;color:#14233b}#gip-main.w #gum{padding:0}#gum h2{font-size:26px;line-height:1.3;margin:0 0 8px;color:inherit}#gum p{margin:0;font-size:16px;line-height:1.55}#gum ul{list-style:none;margin:20px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:20px}#gum li{display:flex;flex-direction:column;border:1px solid #cfd7e2;border-radius:8px;overflow:hidden;background:#fff;margin:0;padding:0}#gum img{display:block;width:100%;height:auto;aspect-ratio:16/9}#gum li div{padding:16px;display:flex;flex-direction:column;gap:8px;flex:1}#gum b{font-size:18px;line-height:1.35}#gum strong{font-size:20px;margin-top:auto}#gum a{display:flex;align-items:center;justify-content:center;min-height:48px;padding:8px 14px;border-radius:6px;background:#14233b;color:#fff;font-weight:700;font-size:16px;text-decoration:none;text-align:center}#gum a:focus-visible{outline:3px solid #d99b1c;outline-offset:2px}';D.head.append(s);
var el=function(t,x){var e=D.createElement(t);if(x!=null)e.textContent=x;return e},b=el('section'),u=el('ul');b.id='gum';b.lang='en';b.className='notranslate';b.setAttribute('aria-labelledby','gumh');var h=el('h2','Pay by card from any country');h.id='gumh';b.append(h,el('p','Files in English and Korean. You pay and download on Gumroad, an online store for digital files.'));
L.forEach(function(x){var l=el('li'),i=el('img'),d=el('div'),a=el('a','Buy on Gumroad');i.src='/pay/gumroad/'+x[1]+'.webp';i.alt='';i.width=640;i.height=360;i.loading='lazy';a.href=U+x[0];a.target='_blank';a.rel='noopener';a.setAttribute('aria-label','Buy on Gumroad: '+x[2]+' (opens in a new tab)');d.append(el('b',x[2]),el('p',x[3]),el('strong','USD '+x[4]),a);l.append(i,d);u.append(l)});
b.append(u);at.id==='f'||at.id==='gb'?at.after(b):at.before(b);   // 장바구니는 상품 10가지 바로 아래에 둔다
})();
