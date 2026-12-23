/* 작은 홈(생활 안내·국민 불편·공공기관) 아래에 주제가 맞는 상품 하나를 이어 줍니다.
   맞는 상품이 없거나 위급·건강·사별·생계 지원 주제면 아무것도 보이지 않습니다. 가격은 products.js 와 같아야 하며 ops/next/check.js 가 확인합니다. */
(function(){
  var P={
    'END-NOTE':['마무리 노트 서식 묶음',33000,'/ending/','연락처, 재산 목록, 남길 말을 큰 글씨 서식에 적습니다.'],
    'END-ESTATE':['상속 부동산 정리 키트',22000,'/ending/','물려받은 집과 땅의 서류 목록과 가족 합의 점검표입니다.'],
    'JS-KIT':['전세 계약 전 점검 키트',11000,'/jeonse/','등기부 보는 법과 집주인에게 요청할 자료 문안입니다.'],
    'JS-AFTER':['계약 후 꼭 할 일 키트',11000,'/jeonse/','전입신고부터 보증금 반환 요청 문안까지 순서대로 담았습니다.'],
    'PCK-KIT':['하자 접수 서식·사진 정리 키트',11000,'/precheck/','방별 하자 접수표와 보수 확인 체크표입니다.'],
    'HOME-PLAN':['집 개조 실행표·견적 비교표',54890,'/safehome/','공사 범위와 업체 견적을 나란히 비교합니다.'],
    'PLAN-LAND':['땅 사기 전 점검 키트',33000,'/landplan/','용도지역, 맹지, 지분을 확인하는 순서입니다.'],
    'LP-KIT':['땅 연금 신청 준비 키트',33000,'/landpension/','농지연금·산지연금·주택연금 비교표와 서류 점검표입니다.'],
    'BJ-START':['빈집 처리 첫걸음 키트',11000,'/binjip/','빈집 서류 목록과 월 관리 일지입니다.'],
    'CARE-GUIDE':['돌봄 가족 쉼 제도 안내서',33000,'/carer/','장기요양등급과 가족돌봄휴가 신청 순서를 정리했습니다.'],
    'WC-RULE':['가족돌봄 사내 규정·서식 묶음',33000,'/workcare/','가족돌봄휴가·휴직 신청서와 승인서입니다.'],
    'RJ-KIT':['AI 시대 이력서 다시 쓰기 키트',33000,'/rejob/','이력서·자기소개서 서식과 면접 예상 질문표입니다.'],
    'RJ-SIDE':['혼자 버는 첫 수익 만들기 키트',33000,'/rejob/','첫 고객 제안서와 프리랜서 계약서 점검표입니다.'],
    'DIG-GUIDE':['큰 글씨 스마트폰 따라하기 책자',33000,'/baeum/','사기 거르기 설정까지 그림과 큰 글씨로 정리했습니다.'],
    'INSA-KIT':['근로계약서·임금명세서 서식 묶음',11000,'/insa/','정규·계약·단시간 근로계약서와 임금명세서입니다.'],
    'SAFE-EDU':['안전보건교육 일지·교안 묶음',16390,'/safety/','교육 일지와 업종별 교안, 서명부입니다.'],
    'SAFE-RISK':['업종별 위험성평가 서식 묶음',21890,'/safety/','업종별 위험요인 예시와 체크리스트입니다.'],
    'SUB-BOOK-S1':['경리 자동 분류 솔로 1개월',31900,'/sub/','영수증·카드를 나누고 신고 자료를 정리합니다.'],
    'SUB-TRIO-M1':['3종 묶음 1개월',107800,'/sub/','전화 접수원, 의무 달력, 경리 정리를 함께 씁니다.'],
    'JODAL-START':['첫 입찰 시작 키트',27390,'/jodal/','입찰참가자격 등록부터 서류 순서까지 따라 합니다.'],
    'JODAL-DOCS':['입찰 서류 체크·양식 묶음',16390,'/jodal/','제출 서류 체크표와 실적증명 요청 양식입니다.']
  };
  var T={ // 생활 안내: 주제 이름
    '유언과 생전 정리':'END-NOTE','상속 서류':'END-ESTATE','세입자와 집주인':'JS-KIT','원룸·고시원·함께 살기':'JS-KIT','주민등록과 전입':'JS-AFTER',
    '물 새는 집':'PCK-KIT','집 고치는 공사':'HOME-PLAN','단독주택과 옥상':'HOME-PLAN','담장과 땅 경계':'PLAN-LAND','집과 땅 등기':'PLAN-LAND','귀농 준비':'PLAN-LAND',
    '농지와 빌린 땅':'LP-KIT','산과 나무':'LP-KIT','시골집 관리':'BJ-START','느린 아이와 돌봄':'CARE-GUIDE','후견과 치매':'CARE-GUIDE',
    '프리랜서 계약':'RJ-SIDE','예술인과 강사':'RJ-SIDE','무인 기계와 키오스크':'DIG-GUIDE','디지털 유산':'END-NOTE'
  },R={ // 국민 불편: 분야 id
    lease:'JS-AFTER',land:'PLAN-LAND',job:'RJ-KIT',leave:'WC-RULE',biz:'SUB-TRIO-M1',tax:'SUB-BOOK-S1',farm:'LP-KIT'
  },A={ // 공공기관: 기관 id (없으면 입찰 서식)
    kosha:'SAFE-RISK',comwel:'INSA-KIT',nhis:'INSA-KIT',semas:'SUB-TRIO-M1',kosmes:'SUB-TRIO-M1',kibo:'SUB-TRIO-M1',kodit:'SUB-TRIO-M1'
  };
  function pick(){
    var p=location.pathname.split('/'),d;
    if(document.querySelector('[data-safe],.ex'))return;
    if(p[1]==='teum'){
      try{d=JSON.parse(document.getElementById('d').textContent)}catch(e){return}
      return d.safe||d.med||d.fr?'':T[d.th];
    }
    if(p[1]==='relief'){
      var h=location.hash.slice(1),k=document.documentElement.dataset.k,q=String(!h||/^p\d+$/.test(h)?k:h),x=window.__R&&window.__R.H&&window.__R.H.find(function(y){return y.k===(q.match(/^h-\d+/)||[''])[0]});
      var t=(window.RELIEF&&window.RELIEF.t.find(function(y){return 't-'+y.id===q}))||(x&&x.T);
      return t&&t.g!=='c'&&t.g!=='w'?R[t.id]:'';
    }
    if(p[1]==='agency'){var o=(p[2]||'').replace(/-\d+$/,'');return o&&o!=='list'&&o!=='i'?(A[o]||'JODAL-DOCS'):''}
  }
  function draw(){
    var f=document.querySelector('footer'),b=document.getElementById('gpxnext'),id=pick(),x=P[id];
    if(!f||!x){if(b)b.remove();return}
    if(!b){b=document.createElement('section');b.id='gpxnext';b.setAttribute('aria-label','이어서 쓸 상품');f.parentNode.insertBefore(b,f)}
    b.style.cssText='max-width:960px;margin:24px auto;padding:18px 20px;border:1px solid currentColor;border-radius:12px;box-sizing:border-box;width:calc(100% - 32px)';
    b.innerHTML='<p style="margin:0 0 4px;font-size:14px">이어서 쓸 상품 · 지팍스</p><h2 style="margin:0 0 6px;font-size:20px;line-height:1.4"></h2><p style="margin:0 0 12px"></p><p style="margin:0;display:flex;flex-wrap:wrap;gap:10px"></p>';
    var c=b.children;c[1].textContent=x[0]+' '+x[1].toLocaleString('ko-KR')+'원';c[2].textContent=x[3]+' 부가세 포함 가격입니다.';
    [['무료 도구 먼저 쓰기',x[2]],['상품 자세히 보기','/pay/#'+id]].forEach(function(l){
      var a=document.createElement('a');a.href=l[1];a.textContent=l[0];
      a.style.cssText='display:inline-flex;align-items:center;min-height:44px;padding:8px 16px;border:1px solid currentColor;border-radius:8px;font-weight:700;text-decoration:none;color:inherit';
      a.addEventListener('click',function(){try{if(window.gtag)window.gtag('event','select_promotion',{promotion_id:id,creative_slot:l[1].indexOf('/pay/')===0?'pay':'free',location_id:location.pathname})}catch(e){}});
      c[3].appendChild(a);
    });
  }
  window.__gpxNext={P:P,T:T,R:R,A:A,pick:pick};
  setTimeout(draw,350);addEventListener('hashchange',function(){setTimeout(draw,80)});
})();
