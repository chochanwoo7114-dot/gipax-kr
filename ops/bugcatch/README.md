# 버그 퇴치 프로그램 운영 매뉴얼
- `bugcatch/core.js` 점검 엔진(33가지) — 고객 무료 점검기·즐겨찾기 버튼·전체 홈 점검이 함께 씀
- `ops/bugcatch/scan.py` 전체 점검기 — 매일 06:23 자동(.github/workflows/bugcatch.yml), 결과는 `report.md`, 급한 문제는 이슈로 알림
  - 내 컴퓨터에서: `python3 ops/bugcatch/scan.py --local <저장소들을 모아 둔 폴더>` / 한 곳만: `--only 세무도움`
- 모든 홈 적용: `baroapp-kr/shared/gip-bug.js` (gip-shared.js 가 불러옴). 새 홈도 gip-shared.js 만 넣으면 자동 적용
- 슈퍼앱 공통 상품: `app/homes.json` 의 `common` — 운영 홈과 준비 중 홈 카드에 모두 표시
- 뺀 곳: /lifesignal(결제 심사 중), /pay, /bugcatch, /app
- 새 규칙은 core.js 의 C(코드)·L(열린 화면) 배열에 한 줄 추가. 일부러 보여 주는 오류 예시는 `data-bugskip` 으로 감싸기

## 내려받기 파일·버그 파멸 앱
- `pay/gpx-dl.js` 손님이 내려받는 순간 파일마다 손상 검사(CRC) → 이상 있으면 저장하지 않음 → 「버그퇴치프로그램」 폴더를 함께 넣음. 기존·새 상품 모두 자동
- `pay/dl/manifest.json` 의 지문과 매일 대조. 상품 파일을 바꾸면 manifest 도 함께 고칠 것
- core.js 를 고치면 `python3 ops/bugcatch/build_offline.py` 실행(동봉 점검기·앱 점검 화면 갱신) 후 `bugzero/sw.js` 의 V 를 올림
- 버그 파멸: `/bugzero/`(설치형 앱), PC 프로그램 무료(bugzero/BugZero_free.zip, 만드는 곳 ops/bugzero/build.py) · BZ-OFFICE 33,000원. 상품 열쇠는 저장소에 넣지 않음(승인 서버 Secret DL_MASTER)
- 무료 묶음은 ops/bugzero/free.json 지문과 매일 대조
- 판매 전 확인: 윈도 10·11 실제 PC 에서 12개 번호 시험
