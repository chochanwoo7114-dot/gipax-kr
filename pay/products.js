/* 지팍스 결제 센터 — 판매 상품표 (가격은 각 홈페이지 게시 가격과 동일하게 유지)
   결제 승인 서버(worker/confirm.js)도 같은 표로 금액을 다시 검증합니다. 가격을 바꿀 때는 두 곳을 함께 고칩니다. */
window.GIPAX_PAY = {
  seller: {
    name: '지팍스(GIPAX)',
    ceo: '조광진',
    bizNo: '882-01-04477',
    address: '', // 사업자등록증 기재 사업장 주소 — 입력 예정
    tel: '02-783-3114',
    email: 'kjcho6024@hanmail.net',
    mailOrderNo: '' // 통신판매업 신고번호 — 신고 후 입력
  },
  // 토스페이먼츠 결제창 클라이언트 키(test_ck_… / live_ck_…) — 공개 키. 비어 있으면 결제 버튼 대신 '결제 준비 중'이 보입니다.
  clientKey: '',
  // 결제 승인 서버 주소 — worker/confirm.js 배포 후 입력
  confirmUrl: '',
  groups: [
    { id: 'law', brand: '헬로법 Hello Law · 서식 백화점', home: 'https://www.gipax.kr/hellawyer/store/',
      note: '표준 법률 서식 상품입니다. 개별 사건에 대한 법률 판단·자문은 하지 않습니다.',
      deliver: '결제 후 입력하신 이메일로 내려받기 링크를 보내 드립니다(HWP·DOCX·PDF).',
      items: [
        { id: 'LAW-LIFE', name: '생활·증명 서식 1종', price: 990, desc: '차용증·위임장 등 생활 서식 낱개' },
        { id: 'LAW-CERT', name: '내용증명 서식 1종', price: 1900, desc: '내용증명 발신용 서식 낱개' },
        { id: 'LAW-SET', name: '상황별 세트', price: 15900, desc: '상황별로 함께 쓰는 서식 묶음' },
        { id: 'LAW-SPECIAL', name: '특별 세트', price: 29900, desc: '특별 서식 묶음' },
        { id: 'LAW-DISPUTE', name: '분쟁 대응 세트', price: 49000, desc: '증거 정리 → 내용증명 → 합의 단계 서식' },
        { id: 'LAW-VIP', name: 'VIP 법인 세트', price: 79000, desc: '법인 운영 서식 묶음' },
        { id: 'LAW-GLOBAL', name: '해외 거래 세트', price: 99000, desc: '한글·영문 대역 해외 거래 계약서' },
        { id: 'LAW-PASS-7D', name: '7일 이용권', price: 19900, desc: '1F~11F 서식·세트 7일 동안 내려받기' },
        { id: 'LAW-PASS-1Y', name: '1년 전관 이용권', price: 129000, desc: '1F~13F 전부 · 법령 개정판 자동 교체' },
        { id: 'LAW-PASS-1YG', name: '1년 전관 + 글로벌', price: 199000, desc: '1F~14F 전부(해외 거래 한·영 계약서 포함)' }
      ]},
    { id: 'tax', brand: '세무도움 TAXAUTO · 신고 시즌 이용권', home: 'https://www.gipax.kr/tax/shop/',
      note: '세무 신고를 직접 하는 1인 사업자를 위한 자료·점검표 상품입니다. 세무 상담·신고 대리는 포함되지 않습니다.',
      deliver: '결제 후 입력하신 이메일로 누락 점검표(PDF)와 홈택스 직접 신고 도우미 안내를 보내 드립니다. 결제 금액은 부가세 포함입니다.',
      items: [
        { id: 'TAX-SEASON-VAT', name: '부가세 신고 시즌 이용권', price: 10890, desc: '부가세 신고 전 누락 점검표 + 입력표 도우미 + 마감 알림(9,900원 + 부가세)' },
        { id: 'TAX-SEASON-INC', name: '종소세 신고 시즌 이용권', price: 21890, desc: '종합소득세 신고 전 누락 점검표 + 입력표 도우미 + 마감 알림(19,900원 + 부가세)' }
      ] },
    { id: 'mtg', brand: '맡김AI · 충전권', home: 'https://matgimai.com/',
      note: 'AI 업무 비서의 오늘 한도를 다시 채우는 1회 충전권입니다.',
      deliver: '결제하신 이메일의 맡김AI 계정에 충전해 드립니다.',
      items: [
        { id: 'MTG-FULL-1', name: '충전권 전체(100%) 1장', price: 2900, desc: '하루 한도를 100% 다시 채움' },
        { id: 'MTG-FULL-5', name: '충전권 전체(100%) 5장', price: 12900, desc: '5회분 묶음' },
        { id: 'MTG-FULL-10', name: '충전권 전체(100%) 10장', price: 23900, desc: '10회분 묶음' }
      ]}
  ]
};
