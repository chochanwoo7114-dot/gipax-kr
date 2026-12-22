# 버그 지킴이 운영 매뉴얼
- `bugcatch/core.js` 점검 엔진(33가지) — 고객 무료 점검기·즐겨찾기 버튼·전체 홈 점검이 함께 씀
- `ops/bugcatch/scan.py` 전체 점검기 — 매일 06:23 자동(.github/workflows/bugcatch.yml), 결과는 `report.md`, 급한 문제는 이슈로 알림
  - 내 컴퓨터에서: `python3 ops/bugcatch/scan.py --local <저장소들을 모아 둔 폴더>` / 한 곳만: `--only 세무도움`
- 모든 홈 적용: `baroapp-kr/shared/gip-bug.js` (gip-shared.js 가 불러옴). 새 홈도 gip-shared.js 만 넣으면 자동 적용
- 슈퍼앱 공통 상품: `app/homes.json` 의 `common` — 운영 홈과 준비 중 홈 카드에 모두 표시
- 뺀 곳: /lifesignal(결제 심사 중), /pay, /bugcatch, /app
- 새 규칙은 core.js 의 C(코드)·L(열린 화면) 배열에 한 줄 추가. 일부러 보여 주는 오류 예시는 `data-bugskip` 으로 감싸기
