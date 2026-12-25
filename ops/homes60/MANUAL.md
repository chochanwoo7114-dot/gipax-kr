# 새 60개 홈 제작 매뉴얼 (100개 홈 완성 계획)

- 목록: ops/homes60/plan.json — status todo → live 로 바꿔 가며 진행. 기준 원본: 중소기업 지원 60개 분야 추천 문서(2026-12-20).
- 대상은 status todo 중 order 가 가장 작은 3곳, order 가 없으면 번호 순.
- 본보기: cashflow/index.html (13주 자금표). 같은 구조로 만든다.
  1. 머리 정보: title(홈 이름 — 한 줄 약속 | GIP), description 30~250자, canonical, og 4종, ld+json, mark.png·og.png(512·1200×630, PIL로 생성)
  2. 첫 화면: '무료 상품 · 가입 없이 바로' 배지 + 사장님 고민을 그대로 쓴 제목 + 무료 상품 버튼
  3. 무료 상품: 브라우저 안에서만 계산·저장되는 실제로 쓸 수 있는 도구(진단표·계산기·서식 생성기 중 하나). 서버로 개인 정보 전송 금지, localStorage 는 try/catch
  4. 쓰는 법 3단계 · 유료 상품 3개(pay/products.js 와 pay/worker/confirm.js 에 같은 가격으로 함께 추가, 링크 https://www.gipax.kr/pay/#<ID>) · 자주 묻는 질문 4개
  5. 다음 단계 연결: 같은 고민의 기존 홈 2~4곳 링크
  6. 바닥글: 판매·운영 지팍스(GIPAX), 대표 조광진(GIPAX, 882-01-04477) · 02-783-3114 · news@dailypress.co.kr · 개인정보처리방침·이용약관 링크
  7. 공용 레이어: `<script src="https://baroapp.kr/shared/gip-shared.js?v=29" defer></script>`, body 에 overflow-x:clip
- 가격 원칙(대표 확인 전 기본값): 월 이용권 9,900원 + 부가세, 자료·보고서 30,000원 + 부가세, 맞춤 실행표 49,900원 + 부가세. 다른 가격이 필요하면 만들지 말고 '대표 확인 필요'로 기록.
- 금지: 대출·투자 중개, 법률·세무·노무 대리 표현, 최초·최고·유일·1위·보장·100%·무조건·벤치마킹·무료 미끼, 지어낸 숫자·후기, 다른 회사 이름(미국 모델 이름은 내부 참고용), 내부 작업 기록.
- 등록: baroapp-kr shared/call-kb.json 의 가장 가까운 기존 홈 ps 에 무료·유료 상품 추가(call-kb ?v 올리고 gip-call ?v 올림), gipax-kr sitemap.xml 추가. 포털은 ceo100portal.kr 로 옮겼으므로 gipax-kr/portal/index.html(이전 안내 페이지)은 건드리지 않고, 저장소 chochanwoo7114-dot/ceo100portal-com 의 index.html DATA.items 에서 그 항목(같은 n)을 live:1·u·d 로 채운다.
- 포털 숫자 맞추기(필수): DATA.items 의 live 수(L)와 100−L(U)을 세어 ceo100portal-com 의 index.html 에서 ① ld+json FAQ 의 "지금 N곳이 열려 있고 M곳은"·"준비 중인 M개 분야" ② 화면 안 class="nL"·"nU" 와 id="nLive"·"nUp" 의 기본 숫자 ③ llms.txt 의 "N곳 운영, M곳 준비 중"·"N곳이 열려 있고 M곳은"·"준비 중인 M개 분야" 를 모두 L·U 로 바꾼다. 커밋 전 `grep -o '[0-9]*곳이 열려\|준비 중인 [0-9]*개' index.html llms.txt` 로 숫자가 L·U 와 같은지 확인한다.
- 검사: 1280·390 가로 넘침 0, JS 오류 0, `python3 /tmp/g/gip_guard.py site gipax-kr` 오류 0. 통과한 것만 게시.
