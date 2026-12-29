/* 상품 그림: 지팍스 스토어의 상품 그림과 같은 모양(왼쪽 이름, 오른쪽 종이)을 상품 이름과 설명으로 그린다. 만드는 곳: gipax-kr/ops/pimg/build.py
   GIPART.src(코드, 이름, 설명) 은 그림 주소, GIPART.box(코드, 이름, 설명) 은 그림 칸, GIPART.scan() 은 이 화면의 상품 칸을 찾아 그림을 넣는다 */
(function(W){
  if(W.GIPART)return;var D=W.document;
  var P=['#2b7a4b','#1f5fa8','#8a3a46','#5b4a8c','#0b7285','#a4601a','#3b4a68','#7a3e77','#4f6b1f','#a23b2a','#17506b','#6b4a2f'];
  var hash=function(s){for(var h=7,i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))>>>0;return h},E=function(s){return String(s).replace(/[&<>"]/g,function(c){return'&#'+c.charCodeAt(0)+';'})};
  var KO=/[\uac00-\ud7a3]/,wd=function(s){for(var w=0,i=0;i<s.length;i++){var c=s.charCodeAt(i);w+=c===32?.28:c>0x2e80?.94:c>64&&c<91?.7:c>0x0e00?.62:/[.,·:()'’\-|iIl1]/.test(s[i])?.34:.57}return w};
  function cut(s,m){if(wd(s)<=m)return s;while(s&&wd(s)>m-.6)s=s.slice(0,-1);return s.replace(/[\s,(·]+$/,'')+'…'}
  function wrap(t,m){var L=[],c='';var g='';t.replace(/([·/])(?=\S)/g,'$1\u0001').split(/(\s+|\u0001)/).forEach(function(w){if(/^(\s+|\u0001)$/.test(w)){g=w==='\u0001'?'':' ';return}var n=c?c+g+w:w;if(wd(n)<=m){c=n;return}if(c)L.push(c);while(wd(w)>m){var k=w.length;while(wd(w.slice(0,k))>m)k--;L.push(w.slice(0,k));w=w.slice(k)}c=w});if(c)L.push(c);return L}
  var KD=[['phone',/전화|상담원|상담봇|챗봇|문자|알림권|call|chat/i],['video',/영상|쇼츠|더빙|드라마|video/i],['web',/홈페이지|랜딩|웹|플랫폼|쇼핑몰|web/i],['cal',/1년|월 |달력|챙김장|기록장|연습장|구독|이용권|개월|점검권|알림|calendar/i],['stack',/묶음|세트|한 벌|키트|패키지|팩|종$|set|kit/i],['chart',/보고서|리포트|진단|분석|비교|측정|지도|report/i],['grid',/엑셀|장부|대장|계산|정리표|근무표|급여표|순서표|실행표|계획표|excel/i],['check',/점검|확인|체크|준비|check/i],['board',/강의|교육|수업|특강|과정|코칭|자문|회의|모임|캠프|class/i]];
  function kind(n){for(var i=0;i<KD.length;i++)if(KD[i][1].test(n))return KD[i][0];return'text'}
  function labels(d){var o=[];String(d||'').replace(/공급가[^+]*(\+\s*부가세)?/g,'').replace(/\([^)]*\)/g,'').split(/[,·+→/.:]|\s및\s|\s와\s|\s과\s/).forEach(function(x){x=x.trim();var w=wd(x);if(o.length<5&&w>1.4&&w<7.6&&!/원$|^\d+$|부가세|드립니다|합니다|입니다|에서$|으로$|하고$|주시면|따로 사면/.test(x)&&o.indexOf(x)<0)o.push(x)});return o}
  function sheet(k,c,n,d){
    var L=labels(d),s='',i,T=function(x,y,t,z,w,f){return'<text x="'+x+'" y="'+y+'" font-size="'+z+'" font-weight="'+(w||500)+'" fill="'+(f||'#1c2434')+'">'+E(t)+'</text>'},bar=function(x,y,w,h,f){return'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+(h||8)+'" fill="'+(f||'#cfd6e0')+'"/>'},ln=function(i,x,y,w){return L[i]?T(x,y+9,cut(L[i],w/22),22):bar(x,y-3,w*(.62+.3*((hash(n+i)%10)/10)))};
    var W0=210,H0=250,top='<rect width="'+W0+'" height="42" fill="'+c+'" opacity=".16"/>'+T(16,28,wrap(n,9.6)[0],18,800,c);
    if(k==='phone')return'<rect x="38" y="-6" width="140" height="262" rx="20" fill="#fff"/><rect x="38" y="-6" width="140" height="262" rx="20" fill="none" stroke="#1c2434" stroke-width="6"/><rect x="56" y="24" width="84" height="38" rx="10" fill="'+c+'" opacity=".2"/><rect x="76" y="74" width="84" height="38" rx="10" fill="'+c+'"/><rect x="56" y="124" width="100" height="54" rx="10" fill="'+c+'" opacity=".2"/><rect x="92" y="190" width="68" height="34" rx="10" fill="'+c+'"/>'+bar(66,39,58,8,'#1c2434')+bar(86,89,60,8,'#fff')+bar(66,139,78,8,'#1c2434')+bar(66,155,54,8,'#1c2434')+bar(102,203,46,8,'#fff');
    if(k==='video')return'<rect x="-34" y="40" width="250" height="160" fill="#fff"/><rect x="-22" y="52" width="226" height="118" fill="'+c+'" opacity=".22"/><circle cx="91" cy="111" r="34" fill="'+c+'"/><path d="M81 93l30 18-30 18z" fill="#fff"/><rect x="-22" y="181" width="226" height="7" fill="#cfd6e0"/><rect x="-22" y="181" width="92" height="7" fill="'+c+'"/>';
    if(k==='web')return'<rect x="-34" y="20" width="250" height="196" fill="#fff"/><rect x="-34" y="20" width="250" height="26" fill="#dfe5ee"/><circle cx="-20" cy="33" r="5" fill="'+c+'"/><circle cx="-4" cy="33" r="5" fill="#aab4c3"/><circle cx="12" cy="33" r="5" fill="#aab4c3"/><rect x="-20" y="58" width="222" height="58" fill="'+c+'" opacity=".22"/>'+bar(-6,76,110,12,c)+bar(-6,96,70)+[0,1,2].map(function(i){return'<rect x="'+(-20+i*76)+'" y="128" width="70" height="46" fill="#eef2f7"/>'+bar(-12+i*76,184,46)}).join('');
    s='<rect width="'+W0+'" height="'+H0+'" fill="#fff"/>'+top;
    if(k==='cal'){for(i=0;i<28;i++)s+='<rect x="'+(16+i%7*26)+'" y="'+(60+(i/7|0)*42)+'" width="21" height="34" fill="'+(hash(n)%7===i%7&&i%2||i===hash(d||n)%28?c:'#e9edf3')+'"/>';return s}
    if(k==='chart'){for(i=0;i<5;i++){var h=40+hash(n+i)%84;s+='<rect x="'+(20+i*36)+'" y="'+(196-h)+'" width="24" height="'+h+'" fill="'+c+'" opacity="'+(i===hash(n)%5?1:.38)+'"/>'}return s+bar(16,196,178,4,'#1c2434')+bar(16,214,120)+bar(16,230,86)}
    if(k==='grid'){for(i=0;i<6;i++){var y=54+i*31;s+='<path d="M16 '+(y+26)+'h178" stroke="#cfd6e0" stroke-width="2"/>'+(L[i]?T(18,y+19,cut(L[i],4.9),19):bar(18,y+8,60))+bar(136,y+8,54,9,i%3===1?c:'#cfd6e0')}return s}
    if(k==='board')return s+[0,1,2].map(function(i){var y=66+i*58;return'<circle cx="34" cy="'+(y+14)+'" r="15" fill="'+c+'"/>'+'<text x="34" y="'+(y+21)+'" font-size="20" font-weight="800" text-anchor="middle" fill="#fff">'+(i+1)+'</text>'+ln(i,58,y+13,136)}).join('');
    if(k==='check'||k==='stack'){for(i=0;i<5;i++){var q=58+i*37;s+='<rect x="18" y="'+q+'" width="20" height="20" rx="3" fill="none" stroke="'+c+'" stroke-width="3.5"/>'+(i<2?'<path d="M22 '+(q+10)+'l5 5 8-10" fill="none" stroke="'+c+'" stroke-width="3.5"/>':'')+ln(i,50,q+10,146)}return s}
    for(i=0;i<5;i++)s+=ln(i,18,66+i*36,174);return s
  }
  // 이름에서 뒤에 붙은 갈래 말은 작은 글씨로 내린다
  function svg(id,name,desc,hue){
    name=String(name||'').replace(/\s+/g,' ').trim();var sub='',m=/^(.{4,}?)\s*\(([^()]{2,26})\)$/.exec(name);if(m){name=m[1];sub=m[2]}
    var h=hash(id||name),c=P[(hue!=null?hue:h)%P.length],k=kind(name),L,z=[42,37,32,28],i=0,mw=k==='web'||k==='video'?272:300;do{L=wrap(name,mw/z[i]);if(L.length<=(i<2?3:4))break}while(++i<4);if(i>3)i=3;if(L.length>4){L=L.slice(0,4);L[3]=cut(L[3]+' …',300/z[i]-.5)}
    var f=z[i],lh=f*1.24,y0=(sub?146:158)-(L.length-1)*lh/2+f*.32,t=L.map(function(x,j){return'<text x="34" y="'+(y0+j*lh).toFixed(1)+'" font-size="'+f+'" font-weight="800" fill="#fff" letter-spacing="-.6">'+E(x)+'</text>'}).join('');
    if(sub)t+='<text x="34" y="'+(y0+L.length*lh+2).toFixed(1)+'" font-size="20" fill="#fff">'+E(cut(sub,14.5))+'</text>';
    var st=k==='stack'?'<g transform="translate(14 10) rotate(5)"><rect width="210" height="250" fill="#fff" opacity=".55"/></g>':'';
    return'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 315" font-family="Pretendard,\'Noto Sans KR\',\'Noto Sans CJK KR\',\'Apple SD Gothic Neo\',\'Malgun Gothic\',sans-serif"><rect width="600" height="315" fill="'+c+'"/>'+t+'<text x="34" y="290" font-size="16" fill="#fff">GIPAX</text><g transform="translate(362 28) rotate(3 105 125)"><g transform="translate(9 9)" fill="#000" opacity=".2">'+(k==='phone'?'<rect x="38" y="-6" width="140" height="262" rx="20"/>':k==='video'?'<rect x="-34" y="40" width="250" height="160"/>':k==='web'?'<rect x="-34" y="20" width="250" height="196"/>':'<rect width="210" height="250"/>')+'</g>'+st+sheet(k,c,name,desc)+'</g></svg>'
  }
  var src=function(id,n,d,h){return'data:image/svg+xml,'+encodeURIComponent(svg(id,n,d,h))};
  function img(id,n,d,h){var e=D.createElement('img');e.alt='';e.width=600;e.height=315;e.decoding='async';e.setAttribute('data-gip-art',id);e.src=src(id,n,d,h);return e}
  // 이 화면에 있는 상품 칸: 사기 단추(결제 센터 주소나 상품 코드)가 든 칸, 첫 줄이 '상품'인 값 표
  var LK=/\/pay\/(?:index\.html)?(?:\?[^#]*)?#([A-Z][A-Z0-9]*-[A-Z0-9-]{1,36})$/,CD=/^[A-Z][A-Z0-9]*-[A-Z0-9-]{1,36}$/,HD='h2,h3,h4,b,strong,th';
  function id(e){var m=LK.exec(e.getAttribute('href')||'');if(m)return m[1];var a=['data-id','data-add','data-code','data-buy'];for(var i=0;i<4;i++){var v=e.getAttribute(a[i]);if(v&&CD.test(v))return v}return''}
  var PZ=/^(KRW|₩|US\$)?\s*[\d,.]+\s*(원|만\s*원)?(\s*(부터|\/.*|\(.*))?$|부가세 (별도|포함)/;function hd(e){return[].filter.call(e.querySelectorAll(HD),function(x){var t=txt(x);return t.length>1&&!PZ.test(t)&&!/^KRW/.test(t)})[0]||null}
  function css(){if(D.getElementById('gip-art-css'))return;var s=D.createElement('style');s.id='gip-art-css';s.textContent='img[data-gip-art]{display:block!important;width:100%!important;max-width:100%!important;height:auto!important;aspect-ratio:600/315;margin:0 0 12px!important;padding:0!important;border:0!important;border-radius:8px!important;box-shadow:none!important;object-fit:cover;flex:none!important;order:-1}img[data-gip-art].t{width:112px!important;margin:0 0 8px!important;border-radius:5px!important}img[data-gip-art].s{width:min(200px,100%)!important}img[data-gip-art].r+*{margin-right:auto}img[data-gip-art].r{width:112px!important;margin:0!important;border-radius:5px!important}@media print{img[data-gip-art]{display:none!important}}';D.head.append(s)}
  function txt(e){return e?e.textContent.replace(/\s+/g,' ').trim():''}
  function put(box,i,n,d,c){if(!n||n.length<2||box.querySelector('img[data-gip-art],picture,img[data-g]'))return;css();var m=img(i,n,d);if(c)m.className=c;box.prepend(m)}
  function scan(root){
    var R=root||D,A=[].filter.call(R.querySelectorAll('a[href*="/pay/"],[data-id],[data-add],[data-code],[data-buy]'),function(e){return id(e)&&!e.closest('#gip-desk,#gip-find,header,nav,footer,[data-no-art],.gb,.cart')});
    A.forEach(function(a){
      var tr=a.closest('tr');if(tr){var th=tr.querySelector('th,td');if(th&&!th.contains(a))put(th,id(a),txt(th).slice(0,60),txt(tr.cells[1]),'t');return}
      var e=a,b=null,own=hd(a);if(own&&/^(BUTTON|A)$/.test(a.tagName)&&/\d\s*원|KRW/.test(a.textContent)&&a.getBoundingClientRect().width>150)b=a;
      else for(var k=0;k<6&&e.parentElement&&e.parentElement!==D.body;k++){e=e.parentElement;if(A.some(function(x){return x!==a&&id(x)!==id(a)&&e.contains(x)}))break;var h=hd(e);if(h&&!a.contains(h)){b=e;if(/\d\s*원|KRW/.test(e.textContent)&&/^(LI|ARTICLE|DIV|SECTION)$/.test(e.tagName))break}}
      if(!b||/^(SECTION|MAIN|UL|OL|FORM|TBODY)$/.test(b.tagName))return;var r=b.getBoundingClientRect(),h=hd(b);if(!r.width||!h)return;var n=txt(h),d=txt([].filter.call(b.querySelectorAll('p,.note,.d,span'),function(x){return x!==h&&txt(x).length>8&&!PZ.test(txt(x))})[0]),c=getComputedStyle(b),row=c.display==='flex'&&!/column/.test(c.flexDirection)||c.display==='grid'&&c.gridTemplateColumns.split(' ').length>1;
      if(row&&b===a){put(b,id(a),n,d,'r');return}
      if(r.width>460||row){var q=h.parentElement;if(q===b&&row)return;put(q===b?b:q,id(a),n,d,'s');return}
      put(b,id(a),n,d)
    });
    [].forEach.call(R.querySelectorAll('table'),function(t){var h=t.rows[0]&&t.rows[0].cells[0];if(!h||!/^상품/.test(txt(h))||t.closest('#gip-desk,[data-no-art]'))return;[].slice.call(t.rows,1).forEach(function(r){var c=r.cells[0],v=txt(r);if(!c||!/[1-9][\d,]*\s*원/.test(v))return;put(c,'T-'+txt(c),txt(c).slice(0,60),r.cells.length>3?txt(r.cells[1]):'','t')})})
  }
  W.GIPART={svg:svg,src:src,img:img,scan:scan,css:css};
  if(W.top===W.self&&!/^\/pay\//.test(W.location.pathname)){var go=function(){[300,1800,5000].forEach(function(t){setTimeout(function(){try{scan()}catch(e){}},t)})};D.readyState==='complete'?go():W.addEventListener('load',go)}
})(window);
