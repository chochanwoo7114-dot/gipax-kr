/* 삶의 신호 — 업계 베스트 20 벤치마킹 & 적용 기능 (2026-12-10) */
(function () {
  'use strict';
  var root = document.getElementById('bench20');
  if (!root) return;

  /* ---------- 저장소(실패해도 동작) ---------- */
  var mem = {};
  function sget(k, d) { try { var v = localStorage.getItem(k); return v == null ? d : JSON.parse(v); } catch (_) { return k in mem ? mem[k] : d; } }
  function sset(k, v) { mem[k] = v; try { localStorage.setItem(k, JSON.stringify(v)); } catch (_) {} }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function today() { var d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }

  /* ---------- 20개 업체 데이터 (공개 자료 기준, 2026-12-10 조사) ---------- */
  var B = [
    { n: '점신', o: '테크랩스', r: 'KR', t: '종합 운세 + 전화 상담',
      sales: '테크랩스 2024 매출 978억 원 중 점신 영업이익 31억 원(전년 +41%)', visit: '누적 다운로드 1,800만(2025.5)',
      design: '오늘의 운세 보고서를 첫 화면에, 상담사 목록을 아래에 두는 생활 앱 구성',
      prod: '무료 일일 운세 · 점신PRO 55,000원 · 행운패스(광고 제거)', svc: '신점·사주·타로 상담사 약 400명 실시간 전화, 첫 상담 3분 무료', sys: '시간대별·지정일 운세, 인맥보고서, 은행 앱에 운세 공급(럭키버스)', know: '매일 열게 만드는 생활형 운세(코디·행운번호)와 B2B 제휴로 유입 확대',
      apply: '시간대별 일진·행운 코디/번호, 관계 신호 보고서, 첫 상담 3분 무료' },
    { n: '포스텔러', o: '운칠기삼', r: 'KR', t: '콘텐츠형 운세 플랫폼',
      sales: '유료 콘텐츠(전체의 약 5%)가 매출 대부분 · 2020 기업가치 약 230억 원 추정', visit: '누적 사용자 900만 · 주 평균 6회 이용 · 2019 가입자 40% 잔류',
      design: '파스텔 일러스트와 카드형 목록, 운세툰', prod: '콘텐츠 6,000건+, 46개 주제, 100~200쪽 신년운세', svc: '첫 가입 시 유료 운세 1개 무료', sys: '860만 명 데이터 기반 개인 추천, 마이페이트북(본 운세 보관)', know: '사용자의 약 35%가 SNS로 공유 → 공유가 곧 광고',
      apply: '첫 리포트 1개 무료 쿠폰, 마이 신호북(보관함), 오늘의 신호 공유 카드' },
    { n: '헬로우봇', o: '띵스플로우→DLT파트너스', r: 'KR', t: '캐릭터 챗봇 운세',
      sales: '2024년 1분기 헬로우봇 매출 약 47.7억 원', visit: '신년운세 누적 판매 40만 회, 평점 4.7',
      design: '귀여운 캐릭터 챗봇이 모인 메신저 화면', prod: '무료 사주·타로 200개+, 멤버십 26,000원, 작명·반려동물 AI 프로필', svc: '캐릭터와 대화하듯 받는 풀이', sys: '대화형 시나리오 엔진 + 캐릭터 IP(굿즈)', know: '운세를 "친구와의 대화"로 바꿔 감정 소비를 매출로 연결',
      apply: '도사 30인·12인 캐릭터를 대화형 리포트로, 신호 패스 멤버십' },
    { n: '홍카페', o: '피플벤처스', r: 'KR', t: '1:1 상담 중개',
      sales: '매출 200억 원 돌파(이노포레스트 분석)', visit: '비공개',
      design: '상담사 프로필·상담 가능 상태 중심', prod: '음성·채팅 1:1 상담, 홍스토어', svc: '상담사 선택형, 멘탈케어로 확장', sys: '상담 중개 + 오프라인 접점(O2O)', know: '사람 상담의 신뢰 + 반복 상담 매출',
      apply: '말로 상담(AI) → 필요 시 사람 상담 연결 사다리' },
    { n: '도사', o: 'AI 사주 플랫폼', r: 'KR', t: 'AI 사주 상담',
      sales: '비공개', visit: '비공개',
      design: '채팅·음성 상담 화면 중심', prod: '정밀 사주, 10년 대운', svc: '24시간 AI 도사 채팅·음성 상담', sys: '진태양시·절기·자시 보정으로 ±1분 정밀 계산, 매일 일진 알림', know: '정밀 계산을 전면에 내세워 신뢰 확보',
      apply: '절기·진태양시 정밀 계산 강조 배지, 매일 일진 알림 신청' },
    { n: '운빨사주', o: '구 환상의 커플', r: 'KR', t: 'AI 운세 + 음악',
      sales: '비공개', visit: '15년 운영',
      design: '음악 플레이어를 결합한 결과 화면', prod: 'AI 개운송(사주로 작곡한 음악)', svc: '사주 흐름을 음악으로 위로', sys: '사주 데이터 → 음악 생성', know: '"듣는 운세"로 체류 시간·공유 확대',
      apply: '나의 오행 개운 멜로디(무료, 바로 재생)' },
    { n: '사주핑', o: 'AI 사주 친구', r: 'KR', t: '기억하는 AI 상담',
      sales: '비공개', visit: '평점 4.7(25건)',
      design: '친구형 대화 화면', prod: '연애·결혼·재회·재물 상담', svc: 'AI가 나를 기억하고 이어서 조언', sys: '개인 기록 기억(메모리)', know: '재방문 이유 = "나를 아는 상대"',
      apply: '마이 신호북에 본 풀이·고민 기록 → 다음 상담에 이어 쓰기' },
    { n: 'SAJU', o: '정통사주 앱', r: 'KR', t: '정통 사주 앱',
      sales: '비공개', visit: '비공개',
      design: '보기 편한 정통형 목록', prod: '정통 사주·월간/연간 운세·타로·킬링타임 메뉴', svc: '합리적 가격', sys: '체계화된 풀이 데이터', know: '복잡한 사주를 보기 쉽게 정리',
      apply: '상품 사다리(1천→1만→3.99만→9.9만)를 한 화면에' },
    { n: '만세력 천을귀인', o: '만세력 앱', r: 'KR', t: '전문가용 만세력',
      sales: '비공개', visit: '비공개',
      design: '표 중심 원국 화면', prod: '만세력 조회', svc: '공부하는 사람용 도구', sys: '원국·대운 표', know: '전문가·수강생 충성 고객',
      apply: '아카데미 수강생용 원국 표 무료 공개' },
    { n: '마이타로', o: '타로 앱', r: 'KR', t: '테마 타로',
      sales: '비공개', visit: '비공개',
      design: '카드 뽑기 연출', prod: '연애·재회 타로, 연간 운세', svc: '고민별 스프레드', sys: '주제별 카드 해석', know: '"재회" 같은 절박한 고민을 상품명으로',
      apply: '고민별 상품명(재회·이직·합격·매매)으로 상품 정리' },
    { n: 'Co–Star', o: 'Co–Star Astrology Society', r: 'GL', t: '미니멀 점성술',
      sales: '2021년 1,500만 달러 투자 유치', visit: '등록 3,000만 명, 주 사용층 18~25세 여성',
      design: '흑백 미니멀, 짧고 날카로운 문장', prod: '무료 일일 운세 + 앱 내 구매', svc: '친구와 차트 비교(소셜)', sys: 'NASA 천체 데이터, AI 질문 서비스 The Void(2023)', know: '"차갑고 세련된" 톤으로 운세의 촌스러움 제거',
      apply: '오늘의 신호 한 줄(짧고 강한 문장), 신호에게 묻기' },
    { n: 'The Pattern', o: 'Pattern Home', r: 'GL', t: '관계·성격 분석',
      sales: '분기 29.99달러 구독, 연결 팩 3개 9.99유로', visit: '비공개',
      design: '미니멀, 관계(Bonds) 중심', prod: '구독 + 관계 분석 팩', svc: '친구·공인과 궁합, 데이팅, 오디오·강좌', sys: '자체 인프라 심층 해석(외부 AI 미사용 표방)', know: '"나를 이해받는 느낌" + 관계 확장',
      apply: '관계 신호 보고서(두 사람 오행 궁합)' },
    { n: 'Sanctuary', o: 'Sanctuary', r: 'GL', t: '문자형 점성술',
      sales: '월 19.99달러 / 연 199.99달러 구독(출시 당시)', visit: '비공개',
      design: '문자 대화 화면', prod: '구독, 채팅 상담 5분 4.99달러', svc: '메신저 봇에서 출발한 채팅 상담', sys: '무료 일일 운세 → 구독 전환', know: '월·연 구독으로 매출 안정',
      apply: '신호 패스 월·연 구독 설계' },
    { n: 'Nebula', o: 'Nebula', r: 'GL', t: '점성술 + 상담 마켓',
      sales: '연매출 700만 달러+', visit: '누적 1,200만 다운로드, 월 400만 명',
      design: '어두운 우주 톤', prod: '출생차트 기반 리딩, 채팅 상담 분당 0.99달러~', svc: '상담사 900명+ 24시간, 첫 3분 무료', sys: '가입 시 출생차트 입력 → 모든 리딩에 자동 적용', know: '무료 몇 분으로 맞는 상담사를 찾게 함',
      apply: '한 번 입력하면 모든 상품에 자동 적용(입력 기억)' },
    { n: 'AstroTalk', o: 'AstroTalk', r: 'GL', t: '실시간 점성가 마켓',
      sales: '2024 매출 1,000크로어 루피(약 1.38억 달러) 돌파 보도', visit: '사용자 4,000만 명, 점성가 15,000명+',
      design: '실시간 상담 가능 점성가 그리드', prod: '쿤달리·타로·분당 상담', svc: '실시간 채팅·통화', sys: '지갑 충전형 결제', know: '대량 상담사 공급 + 소액 충전',
      apply: '신호 포인트(적립·충전형)' },
    { n: 'CHANI', o: 'CHANI', r: 'GL', t: '점성가 개인 브랜드',
      sales: '비공개', visit: '비공개',
      design: '따뜻한 색, 확언 중심', prod: '구독, 출생차트 분석', svc: '확언·명상 등 라이프스타일', sys: 'AI 출생차트 해석(사랑·일·건강)', know: '유명 점성가 한 사람의 신뢰를 브랜드로',
      apply: '도사별 "오늘의 한마디" 확언 카드' },
    { n: 'Hint', o: 'Hint', r: 'GL', t: '구독형 올인원',
      sales: '구독형(가격 비공개)', visit: '비공개',
      design: '기능 모음 대시보드', prod: '출생차트·타로·궁합·영상 강좌 포함 구독', svc: '전문가 상담', sys: 'AI + NASA 실시간 행성 데이터', know: '여러 도구를 한 구독에 묶어 해지 방어',
      apply: '신호 패스에 무료 도구 묶음 포함' },
    { n: 'Kasamba', o: 'Kasamba', r: 'GL', t: '상담 마켓(1999~)',
      sales: '비공개', visit: '방문 약 75.7만(리뷰 매체 집계)',
      design: '상담 분야·평점 목록', prod: '첫 패키지 10분 10달러·20분 15달러·30분 19.8달러', svc: '첫 3분 무료 + 첫 결제 50% 할인', sys: '분야별 전문가 필터', know: '첫 결제 장벽을 패키지로 낮춤',
      apply: '첫 상담 패키지(3분 무료 + 첫 결제 할인)' },
    { n: 'Keen', o: 'Keen', r: 'GL', t: '상담 앱',
      sales: '비공개', visit: '상담사 2,000명+',
      design: '평점 정렬 상담사 목록', prod: '첫 5분 1달러, 이후 분당 1.99~15달러+', svc: '평점순 정렬, 리워드 프로그램', sys: '단골 상담사가 무료 분을 선물(14일)', know: '리워드로 재방문 유도',
      apply: '매일 출석 스탬프 → 7일 연속 쿠폰' },
    { n: 'Purple Garden', o: 'Purple Garden', r: 'GL', t: '영상 상담 앱',
      sales: '분당 0.99~24.99달러', visit: '비공개',
      design: '보라 톤 모바일, 영상 상담', prod: '채팅·음성·영상 상담', svc: '첫 충전 매칭 크레딧(10~30달러), 영어·스페인어', sys: '모바일 영상 리딩', know: '"충전하면 2배" 매칭 혜택',
      apply: '첫 충전 매칭 포인트(결제 오픈 후)' }
  ];

  /* ---------- 적용 지도 20 ---------- */
  var MAP = [
    ['웰컴 혜택(첫 리포트 1개 무료 + 3,000 포인트)', '포스텔러·Kasamba·Purple Garden', 'live'],
    ['마이 신호북(본 풀이 보관)', '포스텔러·사주핑', 'live'],
    ['매일 출석 스탬프 → 7일 연속 쿠폰', 'Keen·점신', 'live'],
    ['관계 신호 보고서(두 사람 오행 궁합)', '점신·The Pattern·Co–Star', 'live'],
    ['오늘의 행운 색·숫자·코디', '점신', 'live'],
    ['오늘의 신호 공유 카드(이미지 저장)', '포스텔러·The Pattern', 'live'],
    ['오행 개운 멜로디', '운빨사주', 'live'],
    ['짧고 강한 오늘의 한 줄', 'Co–Star·CHANI', 'live'],
    ['한 번 입력하면 모든 상품에 자동 적용', 'Nebula', 'live'],
    ['신호 패스 멤버십(월·연)', '헬로우봇·Sanctuary·Hint', 'pay'],
    ['첫 상담 3분 무료 + 첫 결제 할인 패키지', '점신·Kasamba·Keen', 'pay'],
    ['신호 포인트 충전·매칭', 'AstroTalk·Purple Garden', 'pay'],
    ['고민별 상품명(재회·이직·합격·매매)', '마이타로·헬로우봇', 'live'],
    ['상품 사다리 한 화면 비교', 'SAJU·점신PRO', 'live'],
    ['정밀 계산 배지(절기·진태양시)', '도사', 'live'],
    ['매일 일진 알림 신청', '도사·점신', 'pay'],
    ['AI 상담 → 사람 상담 연결', '홍카페·Nebula', 'pay'],
    ['은행·기업 앱에 운세 위젯 공급(B2B)', '점신 럭키버스', 'pay'],
    ['캐릭터 IP 굿즈', '헬로우봇', 'plan'],
    ['수강생용 원국 표 무료 공개', '천을귀인 만세력', 'plan']
  ];

  /* ---------- 오행 계산 ---------- */
  var GAN = '甲乙丙丁戊己庚辛壬癸', EL = ['목', '목', '화', '화', '토', '토', '금', '금', '수', '수'];
  var ELC = { 목: '#2e8b57', 화: '#c0392b', 토: '#b8860b', 금: '#8a8f98', 수: '#1f4e8c' };
  function dayGan(ymd) {
    var a = ymd.split('-').map(Number);
    try { if (window.Solar) return window.Solar.fromYmd(a[0], a[1], a[2]).getLunar().getDayGan(); } catch (_) {}
    var base = Date.UTC(1900, 0, 31), d = Math.round((Date.UTC(a[0], a[1] - 1, a[2]) - base) / 864e5); // 1900-01-31 = 甲辰일
    return GAN[((d % 10) + 10) % 10];
  }
  function elOf(ymd) { return EL[GAN.indexOf(dayGan(ymd))]; }
  var GEN = { 목: '화', 화: '토', 토: '금', 금: '수', 수: '목' }, KE = { 목: '토', 토: '수', 수: '화', 화: '금', 금: '목' };
  function saved() { var s = sget('chilsung_input', null); return s && s.d ? s : null; }
  function hash(str) { var h = 2166136261; for (var i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; }

  /* ---------- 화면 ---------- */
  var css = document.createElement('style');
  css.textContent =
    '#bench20 .bx-tabs{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 14px}' +
    '#bench20 .bx-tab{min-height:40px;padding:6px 16px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer;font-weight:700}' +
    '#bench20 .bx-tab[aria-pressed=true]{background:var(--red);color:#fff;border-color:var(--red)}' +
    '#bench20 .bx-grid{display:grid;align-items:start;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:12px}' +
    '#bench20 details{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px 16px}' +
    '#bench20 summary{cursor:pointer;list-style:none}#bench20 summary::-webkit-details-marker{display:none}' +
    '#bench20 .bx-no{display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--deep);color:var(--gold);font-weight:800;font-size:13px;margin-right:8px}' +
    '#bench20 .bx-t{font-size:13px;color:var(--mute);margin:4px 0 0}' +
    '#bench20 .bx-kpi{font-size:13px;margin:8px 0 0;padding:8px 10px;border-radius:10px;background:light-dark(#f7efe4,#2b1a20)}' +
    '#bench20 dl{margin:10px 0 0;font-size:14px}#bench20 dt{font-weight:800;color:var(--red);margin-top:8px}:root[data-theme=dark] #bench20 dt{color:var(--gold)}#bench20 dd{margin:2px 0 0}' +
    '#bench20 .bx-apply{margin-top:10px;padding:10px;border-radius:10px;border:1.5px dashed var(--gold);font-size:14px}' +
    '#bench20 .bx-map{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,320px),1fr));gap:8px;margin:0;padding:0;list-style:none}' +
    '#bench20 .bx-map li{display:flex;gap:10px;align-items:flex-start;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 12px;font-size:14px}' +
    '#bench20 .bx-st{flex:none;font-size:12px;font-weight:800;padding:3px 8px;border-radius:999px;white-space:nowrap}' +
    '#bench20 .st-live{background:#0f6b63;color:#fff}#bench20 .st-pay{background:#b8860b;color:#fff}#bench20 .st-plan{background:#6d5a55;color:#fff}' +
    '#bench20 .bx-tools{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,330px),1fr));gap:14px}' +
    '#bench20 .bx-tool{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:16px}' +
    '#bench20 .bx-tool h3{margin:0 0 4px;font-size:18px}#bench20 .bx-tool p.s{margin:0 0 10px;font-size:13px;color:var(--mute)}' +
    '#bench20 input[type=date]{min-height:42px;padding:6px 10px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font:inherit;max-width:100%}' +
    '#bench20 .bx-btn{min-height:42px;padding:8px 16px;border-radius:999px;border:0;background:var(--gold);color:#2b1205;font-weight:800;cursor:pointer;margin:6px 6px 0 0}' +
    '#bench20 .bx-btn.r{background:var(--red);color:#fff}' +
    '#bench20 .bx-out{margin-top:10px;font-size:14px;line-height:1.6}' +
    '#bench20 .bx-stamps{display:grid;grid-template-columns:repeat(7,1fr);gap:6px;margin-top:8px}' +
    '#bench20 .bx-stamps span{aspect-ratio:1;display:grid;place-items:center;border-radius:50%;border:1.5px dashed var(--line);font-size:13px}' +
    '#bench20 .bx-stamps span.on{background:var(--red);color:#fff;border-style:solid;border-color:var(--red)}' +
    '#bench20 .bx-ladder{width:100%;border-collapse:collapse;font-size:14px}#bench20 .bx-ladder th,#bench20 .bx-ladder td{border-bottom:1px solid var(--line);padding:8px 6px;text-align:left;vertical-align:top}' +
    '#bench20 .bx-note{font-size:12px;color:var(--mute);margin-top:14px}' +
    '#bench20 h3.bx-h{margin:30px 0 10px;font-size:22px}';
  document.head.appendChild(css);

  var stLabel = { live: '오늘 적용', pay: '결제 오픈 후', plan: '준비 중' };
  var h = '';
  h += '<h2>업계 베스트 20 벤치마킹 — 그들의 비결을 삶의 신호에 담았습니다</h2>';
  h += '<p class="lead">국내 운세 앱 10곳과 해외 점성술·상담 플랫폼 10곳의 매출·방문자·디자인·상품·서비스·시스템·노하우를 공개 자료로 조사했습니다. 카드를 누르면 자세한 분석과 삶의 신호에 옮긴 내용이 열립니다.</p>';
  h += '<div class="bx-tabs" role="group" aria-label="지역 선택"><button class="bx-tab" data-f="all" aria-pressed="true">전체 20</button><button class="bx-tab" data-f="KR" aria-pressed="false">국내 10</button><button class="bx-tab" data-f="GL" aria-pressed="false">해외 10</button></div>';
  h += '<div class="bx-grid" id="bxGrid"></div>';
  h += '<h3 class="bx-h">벤치마킹 → 삶의 신호 적용 지도 20</h3><ul class="bx-map">';
  MAP.forEach(function (m) { h += '<li><span class="bx-st st-' + m[2] + '">' + stLabel[m[2]] + '</span><span><b>' + esc(m[0]) + '</b><br><small style="color:var(--mute)">출처: ' + esc(m[1]) + '</small></span></li>'; });
  h += '</ul>';
  h += '<h3 class="bx-h">지금 바로 써 보세요 — 벤치마킹으로 새로 넣은 무료 기능</h3><div class="bx-tools">';
  h += '<div class="bx-tool" id="bxWelcome"><h3>🎁 첫 방문 웰컴 혜택</h3><p class="s">포스텔러·Kasamba 방식 — 첫 리포트 1개 무료 + 신호 포인트 3,000</p><div class="bx-out"></div></div>';
  h += '<div class="bx-tool" id="bxStamp"><h3>📅 매일 출석 스탬프</h3><p class="s">Keen·점신 방식 — 7일 연속 출석하면 1만 원 상품 무료 쿠폰</p><button class="bx-btn r" type="button">오늘 출석하기</button><div class="bx-stamps"></div><div class="bx-out"></div></div>';
  h += '<div class="bx-tool" id="bxLuck"><h3>🍀 오늘의 신호 한 줄 + 행운 색·숫자</h3><p class="s">Co–Star·점신 방식 — 생일 하나로 오늘의 짧은 신호</p><input type="date" min="1920-01-01" max="2026-12-31" aria-label="생년월일"><br><button class="bx-btn" type="button">오늘의 신호 보기</button><button class="bx-btn r" type="button" data-share>공유 카드 저장</button><div class="bx-out"></div></div>';
  h += '<div class="bx-tool" id="bxBond"><h3>💞 관계 신호 보고서</h3><p class="s">점신 인맥보고서·The Pattern 방식 — 두 사람 일간 오행으로 본 궁합</p><label style="font-size:13px">나 <input type="date" min="1920-01-01" max="2026-12-31" data-a></label> <label style="font-size:13px">상대 <input type="date" min="1920-01-01" max="2026-12-31" data-b></label><br><button class="bx-btn" type="button">궁합 신호 보기</button><div class="bx-out"></div></div>';
  h += '<div class="bx-tool" id="bxSong"><h3>🎵 나의 오행 개운 멜로디</h3><p class="s">운빨사주 개운송 방식 — 내 일간 오행에 맞춘 30초 오음계 멜로디</p><input type="date" min="1920-01-01" max="2026-12-31" aria-label="생년월일"><br><button class="bx-btn" type="button">멜로디 듣기</button><button class="bx-btn r" type="button" data-stop>멈춤</button><div class="bx-out"></div></div>';
  h += '<div class="bx-tool" id="bxBook"><h3>📖 마이 신호북</h3><p class="s">포스텔러 마이페이트북·사주핑 방식 — 이 기기에서 본 신호를 모아 둡니다</p><div class="bx-out"></div><button class="bx-btn r" type="button" data-clear>신호북 비우기</button></div>';
  h += '</div>';
  h += '<h3 class="bx-h">상품 사다리 한눈에 — 점신PRO·헬로우봇·Sanctuary 가격 구조를 참고</h3>';
  h += '<div style="overflow-x:auto"><table class="bx-ladder"><thead><tr><th>단계</th><th>삶의 신호 상품</th><th>가격</th><th>참고한 업체</th></tr></thead><tbody>' +
    '<tr><td>무료</td><td>오늘의 일진·띠별 운세·12시진 별점·개운 멜로디·관계 신호</td><td>0원</td><td>점신·포스텔러·Co–Star</td></tr>' +
    '<tr><td>소액</td><td>고민 한 가지 풀이(재회·이직·합격·매매)</td><td>1,000 / 5,000원</td><td>AI 사주 앱 990원 상품</td></tr>' +
    '<tr><td>월간</td><td>매월 띠별 종합 운세</td><td>10,000원</td><td>헬로우봇 멤버십·Sanctuary 구독</td></tr>' +
    '<tr><td>대표</td><td>AI 종합 사주 리포트</td><td><s>79,600원</s> 39,900원</td><td>점신PRO 55,000원</td></tr>' +
    '<tr><td>프리미엄</td><td>종합사주 100쪽 리포트</td><td>99,000원</td><td>포스텔러 100~200쪽 신년운세</td></tr>' +
    '<tr><td>상담</td><td>도사 말 상담 — 첫 3분 무료</td><td>결제 오픈 후 공지</td><td>점신·Kasamba·Keen·Nebula</td></tr>' +
    '</tbody></table></div>';
  h += '<p class="bx-note">조사 기준일 2026-12-10. 수치는 각 회사 발표·앱스토어·언론·리뷰 매체 공개 자료이며, 비공개 항목은 "비공개"로 적었습니다. 삶의 신호의 풀이는 AI 생성 참고용이며 의료·투자·법률 판단을 대신하지 않습니다. 가짜 후기·가짜 마감·가짜 방문자 수는 쓰지 않습니다.</p>';
  root.innerHTML = '<div class="wrap">' + h + '</div>';

  /* 업체 카드 */
  var grid = root.querySelector('#bxGrid');
  function draw(f) {
    grid.innerHTML = B.map(function (b, i) {
      if (f !== 'all' && b.r !== f) return '';
      return '<details><summary><span class="bx-no">' + (i + 1) + '</span><b style="font-size:17px">' + esc(b.n) + '</b> <small style="color:var(--mute)">' + (b.r === 'KR' ? '국내' : '해외') + ' · ' + esc(b.o) + '</small>' +
        '<p class="bx-t">' + esc(b.t) + '</p><div class="bx-kpi">💰 ' + esc(b.sales) + '<br>👥 ' + esc(b.visit) + '</div></summary>' +
        '<dl><dt>디자인</dt><dd>' + esc(b.design) + '</dd><dt>특화 상품</dt><dd>' + esc(b.prod) + '</dd><dt>서비스</dt><dd>' + esc(b.svc) + '</dd><dt>시스템</dt><dd>' + esc(b.sys) + '</dd><dt>노하우</dt><dd>' + esc(b.know) + '</dd></dl>' +
        '<div class="bx-apply">✅ <b>삶의 신호 적용:</b> ' + esc(b.apply) + '</div></details>';
    }).join('');
  }
  draw('all');
  root.querySelectorAll('.bx-tab').forEach(function (t) {
    t.addEventListener('click', function () {
      root.querySelectorAll('.bx-tab').forEach(function (x) { x.setAttribute('aria-pressed', String(x === t)); });
      draw(t.dataset.f);
    });
  });

  /* 신호북 */
  function addBook(kind, text) {
    var b = sget('salmui_book', []);
    b.unshift({ d: today(), k: kind, t: text }); sset('salmui_book', b.slice(0, 30)); drawBook();
  }
  function drawBook() {
    var b = sget('salmui_book', []), o = root.querySelector('#bxBook .bx-out');
    o.innerHTML = b.length ? '<ol style="margin:0;padding-left:20px">' + b.slice(0, 8).map(function (x) { return '<li><small>' + x.d + ' · ' + esc(x.k) + '</small><br>' + esc(x.t) + '</li>'; }).join('') + '</ol>' + (b.length > 8 ? '<small>외 ' + (b.length - 8) + '건</small>' : '') : '아직 모은 신호가 없습니다. 위 무료 기능을 쓰면 자동으로 쌓입니다.';
  }
  root.querySelector('#bxBook [data-clear]').addEventListener('click', function () { sset('salmui_book', []); drawBook(); });
  drawBook();

  /* 웰컴 혜택 */
  function drawWelcome() {
    var w = sget('salmui_welcome', null), o = root.querySelector('#bxWelcome .bx-out');
    if (w) { o.innerHTML = '✅ 받은 날 ' + w.d + '<br>쿠폰 코드 <b style="letter-spacing:.08em">' + w.c + '</b><br>신호 포인트 <b>' + (sget('salmui_point', 0)).toLocaleString() + '</b>점<br><small>결제 화면에서 코드를 넣으면 첫 리포트 1개(39,900원 이하)가 무료입니다.</small>'; return; }
    o.innerHTML = '<button class="bx-btn r" type="button">웰컴 혜택 받기</button>';
    o.querySelector('button').addEventListener('click', function () {
      var c = 'SIGNAL-' + (hash(String(Date.now()) + Math.random()) % 900000 + 100000);
      sset('salmui_welcome', { d: today(), c: c }); sset('salmui_point', sget('salmui_point', 0) + 3000);
      addBook('웰컴 혜택', '첫 리포트 무료 쿠폰 ' + c + ' + 3,000 포인트'); drawWelcome();
    });
  }
  drawWelcome();

  /* 출석 */
  function drawStamp() {
    var s = sget('salmui_stamp', { last: '', n: 0 }), box = root.querySelector('#bxStamp .bx-stamps'), cnt = s.n % 7;
    if (s.n && cnt === 0) cnt = 7;
    var y = new Date(); y.setDate(y.getDate() - 1);
    var ystr = y.getFullYear() + '-' + String(y.getMonth() + 1).padStart(2, '0') + '-' + String(y.getDate()).padStart(2, '0');
    if (s.last && s.last !== today() && s.last !== ystr) cnt = 0;
    box.innerHTML = [1, 2, 3, 4, 5, 6, 7].map(function (i) { return '<span class="' + (i <= cnt ? 'on' : '') + '">' + (i === 7 ? '🎁' : i) + '</span>'; }).join('');
  }
  root.querySelector('#bxStamp button').addEventListener('click', function () {
    var s = sget('salmui_stamp', { last: '', n: 0 }), o = root.querySelector('#bxStamp .bx-out'), t = today();
    if (s.last === t) { o.textContent = '오늘은 이미 출석했습니다. 내일 또 만나요!'; return; }
    var y = new Date(); y.setDate(y.getDate() - 1);
    var ystr = y.getFullYear() + '-' + String(y.getMonth() + 1).padStart(2, '0') + '-' + String(y.getDate()).padStart(2, '0');
    s.n = (s.last === ystr) ? s.n + 1 : 1; s.last = t; sset('salmui_stamp', s);
    sset('salmui_point', sget('salmui_point', 0) + 100);
    if (s.n % 7 === 0) {
      var c = 'STREAK7-' + (hash(t + s.n) % 90000 + 10000);
      o.innerHTML = '🎉 7일 연속 출석! 매월 띠별 종합 운세(1만 원) 무료 쿠폰 <b>' + c + '</b>';
      addBook('출석 7일', '1만 원 상품 무료 쿠폰 ' + c);
    } else o.textContent = '출석 ' + s.n + '일째 · 신호 포인트 +100';
    drawStamp(); drawWelcome();
  });
  drawStamp();

  /* 오늘의 신호 */
  var LINES = {
    목: ['새싹처럼 먼저 고개를 드는 날. 시작하는 쪽이 이깁니다.', '뻗어 나가는 기운 — 미뤄 둔 연락을 오늘 하세요.'],
    화: ['불이 붙는 날. 말 한마디가 사람을 움직입니다.', '빛나되 태우지 마세요. 열정은 30분만 더.'],
    토: ['땅을 다지는 날. 약속을 지키는 사람이 신뢰를 얻습니다.', '서두르지 말고 정리하세요. 쌓은 것이 곧 돈입니다.'],
    금: ['칼을 가는 날. 버릴 것을 버려야 남는 것이 빛납니다.', '결단의 신호 — 오래 고민한 일에 선을 그으세요.'],
    수: ['물이 흐르는 날. 듣는 사람이 정보를 얻습니다.', '유연하게 돌아가면 길이 열립니다. 배움에 투자하세요.']
  };
  var COLORS = { 목: ['초록', '#2e8b57'], 화: ['다홍', '#c0392b'], 토: ['황토', '#b8860b'], 금: ['은백', '#8a8f98'], 수: ['남색', '#1f4e8c'] };
  var CODI = { 목: '면·리넨 소재 셔츠', 화: '포인트 있는 붉은 소품', 토: '베이지 니트', 금: '흰 셔츠와 금속 액세서리', 수: '네이비 재킷' };
  function todaySignal(bd) {
    var me = elOf(bd), td = elOf(today()), rel;
    if (GEN[td] === me) rel = '오늘의 기운이 나를 살려 줍니다(생)';
    else if (GEN[me] === td) rel = '내가 힘을 써서 성과를 내는 날(설)';
    else if (KE[td] === me) rel = '압박이 오지만 버티면 성장하는 날(극)';
    else if (KE[me] === td) rel = '내가 주도권을 쥐는 날(재)';
    else rel = '나와 같은 기운 — 동료·친구 운이 좋은 날(비)';
    var hs = hash(bd + today()), line = LINES[me][hs % 2], col = COLORS[GEN[me]] || COLORS[me];
    var nums = []; while (nums.length < 3) { var n = (hash(nums.length * 7919 + '|' + today() + '|' + bd + '|' + hs) % 45) + 1; if (nums.indexOf(n) < 0) nums.push(n); }
    nums.sort(function (a, b) { return a - b; });
    return { me: me, td: td, rel: rel, line: line, color: col, nums: nums, codi: CODI[GEN[me]] || CODI[me] };
  }
  var luck = root.querySelector('#bxLuck'), lastSig = null;
  var sv = saved();
  root.querySelectorAll('#bench20 input[type=date]').forEach(function (inp) { if (sv) inp.value = sv.d; });
  luck.querySelector('.bx-btn:not([data-share])').addEventListener('click', function () {
    var bd = luck.querySelector('input').value, o = luck.querySelector('.bx-out');
    if (!bd) { o.textContent = '생년월일을 넣어 주세요.'; return; }
    var s = todaySignal(bd); lastSig = s;
    o.innerHTML = '<b style="font-size:17px">“' + esc(s.line) + '”</b><br>내 일간 <b style="color:' + ELC[s.me] + '">' + s.me + '</b> · 오늘 일진 <b style="color:' + ELC[s.td] + '">' + s.td + '</b> → ' + s.rel +
      '<br>행운 색 <span style="display:inline-block;width:12px;height:12px;border-radius:3px;background:' + s.color[1] + ';vertical-align:middle"></span> ' + s.color[0] + ' · 행운 숫자 ' + s.nums.join(', ') + ' · 코디 ' + s.codi;
    addBook('오늘의 신호', s.line);
  });
  luck.querySelector('[data-share]').addEventListener('click', function () {
    var o = luck.querySelector('.bx-out');
    if (!lastSig) { o.textContent = '먼저 "오늘의 신호 보기"를 눌러 주세요.'; return; }
    var cv = document.createElement('canvas'); cv.width = 1080; cv.height = 1080; var c = cv.getContext('2d');
    var g = c.createLinearGradient(0, 0, 1080, 1080); g.addColorStop(0, '#3d0b12'); g.addColorStop(1, '#8e1b24'); c.fillStyle = g; c.fillRect(0, 0, 1080, 1080);
    c.fillStyle = '#e9b949'; c.font = 'bold 54px sans-serif'; c.textAlign = 'center'; c.fillText('삶의 신호 · 오늘의 신호', 540, 170);
    c.fillStyle = '#fff'; c.font = 'bold 52px sans-serif';
    var words = lastSig.line, lines = [], cur = '';
    for (var i = 0; i < words.length; i++) { cur += words[i]; if (c.measureText(cur).width > 880) { lines.push(cur); cur = ''; } }
    if (cur) lines.push(cur);
    lines.forEach(function (l, k) { c.fillText(l, 540, 430 + k * 76); });
    c.font = '36px sans-serif'; c.fillStyle = '#f6e7d6';
    c.fillText('행운 색 ' + lastSig.color[0] + ' · 행운 숫자 ' + lastSig.nums.join(', '), 540, 760);
    c.fillText(today(), 540, 820);
    c.fillStyle = '#e9b949'; c.font = 'bold 38px sans-serif'; c.fillText('당신의 운명을 삶의 신호에서 확인하세요', 540, 960);
    var url = cv.toDataURL('image/png'), old = luck.querySelector('.bx-card'); if (old) old.remove();
    var wrap = document.createElement('div'); wrap.className = 'bx-card'; wrap.style.marginTop = '10px';
    var im = new Image(); im.src = url; im.alt = '오늘의 신호 공유 카드'; im.style.cssText = 'width:100%;border-radius:12px;display:block';
    wrap.appendChild(im); wrap.insertAdjacentHTML('beforeend', '<small>✅ 공유 카드가 만들어졌습니다. 이미지를 길게 누르거나(휴대폰) 오른쪽 클릭해(PC) 저장한 뒤 인스타·카톡에 올려 보세요.</small>');
    luck.appendChild(wrap);
  });

  /* 관계 신호 */
  var bond = root.querySelector('#bxBond');
  if (sv) bond.querySelector('[data-b]').value = '';
  bond.querySelector('button').addEventListener('click', function () {
    var a = bond.querySelector('[data-a]').value, b = bond.querySelector('[data-b]').value, o = bond.querySelector('.bx-out');
    if (!a || !b) { o.textContent = '두 사람의 생년월일을 모두 넣어 주세요.'; return; }
    var ea = elOf(a), eb = elOf(b), score, msg;
    if (GEN[ea] === eb || GEN[eb] === ea) { score = 88; msg = '서로를 키워 주는 상생의 관계. 한 사람이 밀어 주면 다른 사람이 꽃을 피웁니다.'; }
    else if (ea === eb) { score = 76; msg = '같은 기운의 동지. 말이 잘 통하지만 고집이 부딪힐 때는 한 걸음 물러서세요.'; }
    else { score = 64; msg = '서로 다듬어 주는 상극의 관계. 긴장감이 매력이 되려면 역할을 나누는 것이 열쇠입니다.'; }
    score += hash(a + b) % 9;
    o.innerHTML = '나 <b style="color:' + ELC[ea] + '">' + ea + '</b> × 상대 <b style="color:' + ELC[eb] + '">' + eb + '</b><br>관계 신호 점수 <b style="font-size:22px;color:var(--red)">' + score + '</b>점<br>' + msg +
      '<br><small>월·년·시주까지 본 정밀 궁합은 AI 종합 리포트에서 확인하세요.</small>';
    addBook('관계 신호', ea + '×' + eb + ' ' + score + '점');
  });

  /* 개운 멜로디 */
  var song = root.querySelector('#bxSong'), ac = null, timers = [];
  var SCALE = { 목: [0, 2, 4, 7, 9], 화: [2, 4, 7, 9, 12], 토: [0, 4, 7, 9, 12], 금: [-3, 0, 2, 4, 7], 수: [-5, -3, 0, 2, 4] };
  var ROOT = { 목: 329.63, 화: 392.0, 토: 261.63, 금: 293.66, 수: 220.0 };
  function stop() { timers.forEach(clearTimeout); timers = []; if (ac) { try { ac.close(); } catch (_) {} ac = null; } }
  song.querySelector('[data-stop]').addEventListener('click', function () { stop(); song.querySelector('.bx-out').textContent = '멈췄습니다.'; });
  song.querySelector('.bx-btn:not([data-stop])').addEventListener('click', function () {
    var bd = song.querySelector('input').value, o = song.querySelector('.bx-out');
    if (!bd) { o.textContent = '생년월일을 넣어 주세요.'; return; }
    stop();
    var AC = window.AudioContext || window.webkitAudioContext; if (!AC) { o.textContent = '이 브라우저는 소리 재생을 지원하지 않습니다.'; return; }
    ac = new AC(); var me = elOf(bd), sc = SCALE[me], rt = ROOT[me], seed = hash(bd), t0 = ac.currentTime + 0.1, beat = 0.5;
    var master = ac.createGain(); master.gain.value = 0.18; master.connect(ac.destination);
    for (var i = 0; i < 56; i++) {
      seed = Math.imul(seed ^ (seed >>> 15), 2246822507) >>> 0;
      var step = sc[seed % 5] + (i % 16 >= 8 ? 0 : -12) * ((seed >> 8) % 2), f = rt * Math.pow(2, step / 12), t = t0 + i * beat;
      var os = ac.createOscillator(), gn = ac.createGain(); os.type = i % 4 === 0 ? 'triangle' : 'sine'; os.frequency.value = f;
      gn.gain.setValueAtTime(0.0001, t); gn.gain.exponentialRampToValueAtTime(0.9, t + 0.03); gn.gain.exponentialRampToValueAtTime(0.0001, t + beat * 1.6);
      os.connect(gn); gn.connect(master); os.start(t); os.stop(t + beat * 1.7);
    }
    timers.push(setTimeout(stop, 30000));
    o.innerHTML = '🎶 <b style="color:' + ELC[me] + '">' + me + '</b> 기운의 오음계로 만든 나만의 멜로디가 30초간 흐릅니다. 깊게 숨 쉬며 들어 보세요.';
    addBook('개운 멜로디', me + ' 기운 멜로디 감상');
  });
})();
