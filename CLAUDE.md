# GIP 홈페이지 제작 규칙 (Claude Code)

이 저장소에서 홈페이지를 만들거나 고칠 때는 항상 아래 5개 플러그인을 씁니다.

| 플러그인 | 언제 쓰나 |
|---|---|
| frontend-design | 화면·배너·마크를 만들거나 고칠 때 먼저 디자인 방향을 정하고 시작 |
| superpowers | 큰 작업은 브레인스토밍 → 계획 → 작은 단위 실행 → 검토 순서로 |
| context7 | 라이브러리·API(Remotion, Playwright 등)를 쓸 때 최신 공식 문서로 확인 |
| playwright | 고친 페이지를 1280px·390px로 직접 열어 콘솔 오류·가로 넘침·배너 24칸 확인 |
| claude-hud | 작업 중 컨텍스트 사용량·진행 상황 확인 |

설치(처음 한 번, 터미널):
```
claude plugin marketplace add anthropics/claude-plugins-official
claude plugin install frontend-design@claude-plugins-official
claude plugin install superpowers@claude-plugins-official
claude plugin install context7@claude-plugins-official
claude plugin install playwright@claude-plugins-official
claude plugin marketplace add jarrodwatts/claude-hud && claude plugin install claude-hud@claude-hud
```
(claude-hud 는 설치 후 세션 안에서 `/claude-hud:setup` 한 번)

공통 원칙: 콘텐츠팀 절차(matgimai-com/ops/content-team/SKILL.md) — 디자인 → 보안 점검 → 검수 → 배포 → 보고. 투자 권유·수익 보장 금지, 지어낸 숫자 금지, 비밀번호·키는 파일에 쓰지 않음, 무료 도구만.

## 앱을 만들거나 고칠 때
반드시 gipax-kr/ops/APP_MANUAL.md 를 먼저 읽고 따릅니다. 개수가 아니라 쓰는 사람에게 꼭 필요한 앱이 목적입니다.

## 세계 수준 품질 100, 수익 100 (2026-12-28 대표 지시: 모든 홈, 앱, 상품과 앞으로 만들 것 모두)
홈이나 앱을 만들거나 고친 뒤, 또는 만드는 프로그램을 다시 돌린 뒤에는 반드시
1. `python3 gipax-kr/ops/top100/apply.py` (빠진 것 채우기)
2. `python3 gipax-kr/ops/top100/q100.py --web --only 내가_만든_주소` (100가지로 재기)
를 돌리고, 틀린 항목을 고친 뒤 올린다. 기준은 `ops/top100/items.json`, 상품은 `ops/top100/REVENUE.md` 를 따른다. 기준을 느슨하게 해서 통과시키지 않는다.
새 홈, 앱, 상품을 기획할 때는 강점 300(`gipax-kr/ops/s300/STRENGTHS.md`)의 열두 갈래에서 하나씩 골라 넣는다: `python3 gipax-kr/ops/s300/build.py --pick S`

## 상품과 홍보는 섹터로 (2026-12-29 대표 지시)
새 상품은 `ops/ladder/RULES.md` 여덟 가지를 채운 뒤 만들고 `python3 ops/ladder/build.py` 를 돌린다. 새 홈은 먼저 `ops/sector/SECTORS.md` 에서 어느 대표 홈 안에 넣을지 정한다. 홍보 글은 `python3 ops/sector/build.py --today` 가 알려 주는 섹터의 대표 홈 하나로 모은다. 닮은 기업 40곳의 강점 160은 `ops/sector/PEERS.md`.

## 대표 결정 여섯 가지 (2026-12-29 승인)
1. 겹치는 홈은 대표 홈 앞에 모은다. 주소는 없애지 않는다. 화면을 다시 만든 뒤 `python3 ops/sector/merge.py`.
2. 새 홈은 당분간 만들지 않고 여덟 대표 홈을 채운다. 대표가 새 홈을 따로 지시하면 그 지시를 따른다.
3. 1만 원과 10만 원 이상 사이에 3만~5만 원 상품을 둔다. 묶음마다 계속 쓰는 상품이 하나 있다(코드 -Y1).
4. 1만 원 상품 이름에는 받는 것을 적는다. "1만 원 맞춤 점검표"라고 쓰지 않는다.
5. 기관과 회사를 먼저 힘쓴다.
6. 세무사 사무소와는 소개비 없이 함께 쓰는 방식부터 한다. 대가를 받는 소개는 하지 않는다.
값이나 상품을 바꾸면 `python3 ops/ladder/build.py && python3 ops/ladder/price.py`. 모든 상품은 종류와 값을 적는다. "상담 후 견적"이라고만 쓰지 않는다. -Y1 상품 원고는 공개 저장소에 두지 않는다.

## 500개 홈 (2026-12-29)
전체 목록은 /500/ (`ops/h500`). 새 홈을 열면 `ops/h500/open.json` 에 이름과 주소를 더하고 `python3 ops/h500/build.py && python3 ops/h500/link.py` 를 돌린다. 로고는 `500/ci.svg, h.svg, mark.svg` 이고 `ops/h500/ci.py` 로만 뽑는다. 예금과 대출 금리는 `rate/live.js` 가 중계 서버(`ops/rate/fn.ts`, Railway rate-live)를 거쳐 금융감독원에서 그때그때 부르고, 저장소에 금리 숫자를 두지 않는다. 인증키는 Railway 비밀 변수 FINLIFE_KEY 에만 있다. 하루 10,000번 한도이므로 고른 종류만 부른다. 외부 사이트를 자동으로 긁어 오는 작업은 만들지 않는다.

금리 자료 주의: 금융감독원 오픈API 약관 제9조는 받은 정보를 복제, 저장, 전송하지 못하게 하고 실시간 연동과 출처 표시만 허락한다. 저작권 정책도 영리 이용은 사전 협의를 요구한다(2026-12-29 확인). 다른 홈페이지에 넣어 쓰는 창(위젯)은 만들지 않는다.

## 할인 쿠폰 (2026-12-29 대표 승인)
규칙과 금액은 `pay/coupon-rule.js` 한 곳(화면과 승인 서버가 함께 씀): 낸 값 빼주기(30일, 30,000원 이상 상품, 값의 30%까지), 첫 구매 3,000원(회원, 14일), 단체 10%. 한 주문에 하나. 40% 쿠폰은 내려받는 파일에만 쓰고 누구에게나 같다(추첨 없음, 2026-12-31 대표 결정). 결제 키와 승인 서버 주소가 들어가면 저절로 켜진다. 고친 뒤 `node ops/release100/coupon_test.mjs`. 단체 코드는 저장소에 적지 않는다. "정가에서 몇 % 할인"이라고 쓰지 않는다. 책은 10%까지.

## 상품 그림, 쇼츠, 챗봇 (2026-12-29)
상품 그림은 `ops/pimg/gip-art.js` 한 곳에서 이름과 설명으로 그린다(지팍스 스토어 그림과 같은 모양). 스토어 `/pay/shop/` 의 그림은 토스 심사 화면이라 그대로 둔다. 상품이나 값을 고친 뒤 순서: `ops/ladder/build.py`, `ops/ladder/price.py`, `ops/growth/find200.py`, `ops/growth/desk200.py`, `node ops/adfilm/allads.mjs`, `ops/pimg/tag.py`, 마지막으로 `ops/pimg/audit.py` 가 0건이어야 한다. 새 상품은 `200/find.json` 에도 홈 번호와 함께 넣는다.
쇼츠 화면은 `ops/adfilm/page.py`, 챗봇 화면은 `ops/chatbot/page.py` 로 만들고 `top100/apply.py` 를 돌린다. 주문받은 쇼츠는 `ops/adfilm/order.py`, 챗봇은 `ops/chatbot/make.mjs` 로 만든다. 손님 자료와 결과물은 저장소에 두지 않는다. 잘 된 광고는 구조만 따라 하고 문장, 화면, 음악은 베끼지 않는다.

## 안내 데스크 한 줄 설명 (2026-12-29 대표 지시)
배너 200칸은 영어 브랜드 이름 밑에 한 줄 설명(띄어쓰기를 빼고 여덟 자까지)을 둔다. 고치는 곳은 `ops/growth/desc200.txt` 하나이고, 고친 뒤 `python3 ops/growth/desk200.py` 를 돌린다. 새 홈을 넣으면 설명도 함께 넣는다.

## 쇼츠 주문 처리 (2026-12-29 대표 지시)
쇼츠와 30초, 60초 광고 주문은 `ops/adfilm/ORDER_MANUAL.md` 를 따른다. 챗GPT가 만들고, 클로드가 검사표로 확인하고, 대표께 보여 드린 뒤 손님께 보낸다.

## AD FILM 광고 영상 홈 (2026-12-29 대표 지시)
adfilm 두 화면의 로고, 국기 번역 줄, 십자 연결표, 고객 안내, CI 소개는 `ops/adfilm/parts.py` 한 곳에서 고친다. 순서: `python3 ops/adfilm/ci.py`(로고를 고쳤을 때만) → `parts.py` → `page.py` → `top100/apply.py --only adfilm`. 쇼츠 견본 30편의 문구는 `ops/adfilm/hits30.txt`, 구조와 장면 길이는 `adfilm/shorts/hits.js`, 장면 사진은 `adfilm/shorts/demo/번호a(문제) b(풀린 뒤).webp`. 무료로 받는 것은 기기마다 1편이고 나머지는 미리 보기만 한다. 홍보는 작은 가게, 쿠팡과 스마트스토어 판매자, 중소기업을 앞세운다. 쿠팡과 제휴했다고 쓰지 않는다. 대량 메일과 문자는 보내지 않는다.

## 앱앤드앱 연동표와 대표 홈 채우기 (2026-12-29 대표 지시)
GIP 슈퍼 홈의 이름은 GIP-슈퍼 앱이다(주소 /homes/ 와 gipsuperhome.com 은 그대로). 앱에서 앱으로 가는 십자 표와 앱 100개씩의 방사형 표는 `ops/h5000/appand.py` 가 만들고 `ops/h5000/build.py` 가 부른다. 새 앱은 `global/all-apps.json` 에 들어가면 저절로 늘어난다. 돌린 뒤 global, branch, city 의 바뀐 파일은 되돌린다.
여덟 대표 홈의 상황표, 예시, 값 순서 상품은 `ops/sector/fill.py` 한 곳에서 고친다.

## 지팍스 종합 지주와 도메인 (2026-12-30 대표 지시)
종합 지주는 `/holding/`(`ops/holding`). 도메인이 따로 있는 홈도 모두 gipax.kr/이름/ 주소로 이어진다. 새 도메인이 생기면 `ops/holding/domains.txt` 에 한 줄 더하고 `python3 ops/holding/build.py` 를 돌린다. 연결 주소가 없는 홈이 있으면 프로그램이 멈춘다. 500개 홈이나 앱 목록을 다시 만든 뒤에도 돌린다. 열린 수와 목표 수를 섞어 쓰지 않는다. 법에서 말하는 지주회사라고 쓰지 않는다. 자산 대장, 경리, 자금은 컨트롤타워의 '지팍스 지주'와 '경리·자금' 메뉴에 있고 돈 기록은 저장소에 두지 않는다.

## 값 정책 10가지와 상품 관제 (2026-12-30 대표 지시)
값과 상품은 `ops/pricing/RULES.md` 열 가지를 지킨다. 상품이나 값을 바꾼 뒤에는 위의 순서에 이어 `python3 ops/pricing/check.py` 를 돌려 0건이어야 올린다. 승인한 값은 `base.json` 이고 대표가 승인한 값만 `--approve` 로 적는다. 화면에만 있는 예정 상품의 코드는 `planned.txt`. 그다음 `python3 ops/pricing/tower.py sku.json` 으로 만든 문서를 컨트롤타워 db 의 cdb/sku 에 넣으면 '상품 코드'와 '종합 관제' 메뉴가 바뀐다. 상품이 3개인 홈을 10개로 맞추려고 새 상품을 만들지 않는다. 팔린 기록이 생기면 하나씩 더한다.

## 안내 데스크 순서 (2026-12-30 대표 지시)
위에서부터 지팍스 종합 지주, 200개 홈 십자 연동표, 24개국 칸, 배너 50칸(가로 10칸), 나머지 150개 펼쳐보기 순서다. 십자 연동표는 `python3 ops/growth/cross200.py`, 그다음 `ops/growth/desk200.py`. 데스크는 화면의 다른 모양 규칙에 흔들리지 않게 넓이 전체를 쓴다.

## 결제 시험과 종합 점검 (2026-12-30 대표 지시)
상품이나 결제 화면을 고치면 `python3 ops/paycheck/run.py` 가 틀림 0이어야 올린다(1분). 묶음은 `ops/bigday/build.py` 가 `pay/worker/bundle.js` 를 쓰고, 손님 자료로 만드는 상품은 `ops/made/made.json` 에 받을 자료, 만드는 차례, 드리는 것을 적는다. 새 상품 코드는 `pay/worker/confirm.js` 값 목록에도 넣는다. 매일 아침 종합 점검은 `ops/master/MANUAL.md`.

## 요즘 찾는 열 가지 (2026-12-30 대표 지시)
새 홈 여섯(livesell, aianswer, collect, luxdeal, protein, handrest)과 모음 `/trend/` 는 `ops/trend6/build.py` 한 곳에서 고친다. 이미 있는 넷(콜데스크, 맡김, 뷰티수출관, 사진 한 장 쇼츠)은 `ops/trend6/link.py` 가 잇고, `ops/h500/build.py` 나 200홈 화면을 다시 만든 뒤에도 돌린다. 상품은 있는 것을 골라 보이고 새로 만들지 않는다. 시세, 진품 여부, 하루 먹을 양, AI 답에 나온다는 약속은 적지 않는다.

## 작은 추모식 (2026-12-30 대표 지시)
마무리 준비 창구(/ending/)의 추모식 순서표와 '내 장례에 대한 뜻'은 `ops/memorial/build.py` 와 `ending/memorial.js` 에서 고친다. 관련 홈의 길도 같은 프로그램이 넣는다. 신문 기사 글은 옮기지 않고 출처만 밝힌다. 이름과 명단은 저장하지 않는다.

## 회사용 앱 300 (옛 이름 회사용 열 가지, 2026-12-31 대표 지시로 바꿈)
`/pro/` 의 앱 300은 회사 실무 200, 건설 현장 50, 제조 공장 50 을 `global/all-apps.json` 에서 그대로 읽어 넣는다. 300이 맞지 않으면 build.py 가 멈춘다. 고가 맞춤판은 그대로 열 가지다.
100만 원대부터 1,000만 원대까지 한 칸씩인 홈 열 곳(machsound, proofbox, redline, cutplan, waitline, spare, driftwatch, duedate, craftsman, supplyrisk)과 모음 `/pro/` 는 `ops/high10/build.py` 한 곳에서 고친다. 값은 공급가 S 만 고친다. 카드로 받지 않고 견적서와 계약서로 받는다. "세계 최초", "세상에 없는", 고장이나 불량이 나지 않는다는 보장은 적지 않는다. 고친 뒤 `top100/apply.py --only 주소` 를 홈마다 돌린다. 대표 홈은 `/pro/` 하나이고 열 곳은 그 안의 상품 화면이다(2026-12-30 대표 승인): 광고와 명함에는 `/pro/`, 업종별 제안서에는 상품 화면 주소를 쓴다. 한 상품이 여러 곳에 팔린 뒤에만 따로 독립을 의논한다.

## 현장과 공장 도구 100 (2026-12-30 대표 지시)
건설 다섯(rcon, coatday, tilejoint, elecwork, pipeway), 제조 다섯(machcut, weldfab, moldshot, platecoat, bendpress) 홈과 무료 앱 100개, 모음 `/trade/` 는 `ops/trade10/` 한 곳에서 고친다. 앱 하나는 업종별 js 의 T(...) 하나다. 순서: `node ops/trade10/fuzz.js`(틀림 0) → `python3 ops/trade10/verify.py`(따로 셈한 답과 모두 같음) → `python3 ops/trade10/build.py` → `top100/apply.py --only /주소/` → `ops/global/appall.py`. 물량만 내는 계산기는 만들지 않고 해도 되는지, 언제까지인지, 어느 쪽이 싼지를 답하는 것만 만든다. 설계, 구조 계산, 법정 검사를 대신한다고 쓰지 않는다. 승계 이음의 PBR 셈은 `ieum/pbr.js`.

## 하루한판 게임 홈 (2026-12-30 대표 지시)
게임 열 개와 게임 전용 홈 `/hanpan/` 은 `ops/hanpan/` 한 곳에서 고친다. 순서: `node ops/hanpan/test.js`(틀림 0) → `python3 ops/hanpan/build.py` → `top100/apply.py --only /hanpan/`. 다른 회사의 게임 이름, 캐릭터, 그림, 음악, 화면을 옮기지 않는다. 확률 뽑기, 결제, 광고, 돈 걸기, 빠지면 사라지는 기록을 넣지 않는다. 자모 맞춤의 낱말과 풀이는 `words.txt`. 돈 공부 게임은 핀게임(fingame.kr)이 맡고 여기에는 만들지 않는다.

## 홈 200곳 상품과 앱 결제 시험 (2026-12-30 대표 지시)
상품, 장바구니, 이용권, 승인 서버를 고치면 `python3 ops/paycheck/run.py` 와 `python3 ops/paycheck/homes.py`(9분)가 모두 틀림 0이어야 올린다. homes.py 는 홈 200곳의 상품 10개씩과 돈 받는 앱 500개를 고르기, 결제, 받기, 열기까지 눌러 본다. 작은 앱 이용권은 `pay/release.json` 의 pass 로 한꺼번에 열고, sign.py 가 homes.json 이 깨끗할 때만 켠다. 앱 주소나 이름을 바꾸면 `python3 ops/paycheck/where.py`. 견적으로 파는 278개는 만들어 둔 파일이 없으므로 카드로 받지 않는다.

## 돈 걱정 창구 100 (2026-12-30 대표 지시)
금융 소비자 불편 열 가지 홈(bohumwhy, phish60, tongjang, creditup, debtstop, hidmoney, cardfight, investlog, eldermoney, autopay), 무료 도구 100개, 모음 `/money100/` 는 `ops/fin10/` 한 곳에서 고친다. 순서: `node ops/fin10/fuzz.js`(틀림 0) → `python3 ops/fin10/verify.py`(따로 셈한 답과 모두 같음) → `python3 ops/fin10/build.py` → `top100/apply.py --only /주소/` → `ops/global/appall.py`. 홈마다 거는 상품 열 가지는 있는 상품에서 골라 `goods.json` 에 코드로 적고 새로 만들지 않는다. 기한과 법이 바뀌면 그 도구의 T(...) 하나를 고치고 확인한 날을 바꾼다. 금융상품 추천, 대출 중개, 금리 숫자 저장, 받아 준다는 약속은 적지 않는다. 보험금 받아내기(/bohumwhy/, 옛 이름 보험금길)의 '안 줄 때 대응 열 가지'는 `fight.txt`, '제보하기'는 `tip.html` 과 `tip.js`(적은 내용은 저장하지 않고 손님 메일로만 보낸다), '건강보험 열두 가지'는 `nhis.txt` 에서 고친다(해마다 1월에 상한액과 본인부담률을 다시 확인). 암보험이 필요 없다거나 나라가 병원비를 다 낸다고 쓰지 않는다.

## 생활 판 100 (2026-12-30 대표 지시)
게임사 100곳의 강점을 옮긴 '오늘의 판'은 열 홈(cashflow, insa, forms, buy, mureum, bizauto.co.kr, money100, phish60, trade, safety)과 모음 `/hanpan/life/` 에 있고 `ops/pan/` 한 곳에서 고친다. 문제는 `pan.txt` 한 줄이 판 하나이고 맞는 답을 첫째 칸에 적는다. 순서: `node ops/pan/test.js`(틀림 0) → `python3 ops/pan/build.py` → `top100/apply.py --only /hanpan/`. 열 홈이나 하루한판을 다시 만든 뒤에도 build.py 를 돌린다. 연속 기록으로 겁주기, 뽑기, 점수 경쟁, 광고, 결제를 넣지 않는다.

## 직원 교육 문제 네 상품 (2026-12-30 대표 승인)
PAN-1 10,000원, PAN-2 33,000원, PAN-3 330,000원, PAN-4 3,300,000원. 화면과 등록은 `ops/pan/goods.py` 한 곳에서 고친다. 문제 원고와 받는 파일은 저장소에 두지 않는다. PAN-1과 PAN-2는 잠근 파일(pay/dl)이 있어야 올라간다. 법정교육을 대신한다고 쓰지 않는다. 인사도움과 안전도움을 다시 만든 뒤에도 돌린다.

## 떠 있는 단추 겹침 막기 (2026-12-30 대표 지시)
장바구니, 위아래 이동, 고객 상담, GIP 패널, 왼쪽 목차가 서로 덮지 않게 하는 코드는 `ops/dock/dock.js` 한 곳에서 고치고 `python3 ops/dock/apply.py` 로 다섯 저장소에 넣는다. 화면을 다시 만든 뒤에도 돌린다. 겹침은 첫 화면만 보지 말고 내린 뒤에도 본다.

## GIPAX TOTAL 대표 홈 (2026-12-30 대표 지시)
24개국 바이어에게 보이는 대표 홈 `/total/`(한국어)과 `/total/en/`(영어)은 `ops/total/` 한 곳에서 고친다. 순서: `python3 ops/total/social.py`(소셜 현황) → `python3 ops/total/build.py` → `top100/apply.py --only /total/`. 하루 두 번 `total.yml` 이 새로 만든다. '값으로 고르는 앱'의 값 칸은 1,000원~2,000원대, 3,000원~4,000원대, 서류만 2,000원~4,000원대, 5,000원, 10,000원대 순서이고(2026-12-31 대표 지시), 10,000원대와 2만, 3만, 5만, 10만, 20만, 30만 원대, 그다음 줄 왼쪽 50만, 가운데 100만(100만~199만 원), 오른쪽 330만 원부터 칸(2026-12-31 대표 지시)은 `more.py` 의 BAND 가 `200/find.json` 에 등록된 상품을 값으로 나눠 만들고, 새 상품을 만들지 않는다. 위 메뉴, 다음 24개국, 12가지 근거, 앱 100, 값별 앱, 홈 30, 책 20의 자료는 `more.py`, 가벼운 그림은 `pics.py`(책이나 홈 30곳이 바뀌면 다시). 지주 홈은 `/holding/?in=total` 을 그대로 담는다. 상자 사이와 큰 단락 사이는 모두 57px(1.5cm, 2026-12-31 대표 지시: 단락이 맞붙지 않게 하고, 바탕색 있는 단락은 안쪽도 57px), 색띠는 38px(1cm), 책 천 권의 색동 띠(#sh)는 72px(2cm 이하, 2026-12-31 대표 지시). 숫자는 저장소에서 세어 온 것만 쓰고, 책은 계획 수와 예약 받는 수를 나눠 적는다. 컨트롤타워에서 관리자용(경리, 자금, 매출, DB센터, 제안과 계약, 운영 점검, 상품 코드, 종합 관제, 검증 결과)은 옮기지 않는다. 가상 에이전트는 실제 직원이 아니라고 늘 밝힌다. 위쪽 GIPAX 한 줄 띠는 이 홈에 넣지 않는다. 로고 옆에는 12가지 근거의 제목이 4초마다 하나씩 넘어간다(2026-12-31 대표 지시, 글은 more.py 의 WHY, 멈춤 단추를 둔다). 아래 '한 줄만 적어 주세요' 옆의 적는 창은 다른 홈과 같은 접수 창구로 보내 메일로 들어온다. 로고는 `ops/orbit/ci.py` 가 만들고, 철자의 뜻(GIP + AX)과 CI 소개 글은 `ops/total/brand.py` 에서 고친다. 아래쪽 십자 연동표는 `/200/cross/` 를 그대로 불러온다. 위쪽 큰 문구는 "대한민국 대표 홈 500 + 앱 5,000 GIPAX ORBIT에 다 모았다"(2026-12-31 대표 지시)이고, 바로 옆에 오늘 열려 있는 홈과 앱 수를 세어 함께 적는다. 이 줄은 빼지 않는다.
'값으로 고르는 앱' 아래의 패키지 박스 아홉 개(500만, 1,000만, 2,000만, 3,000만, 5,000만, 1억, 2억, 3억, 5억 원 이상, 2027-01-02 대표 지시)는 `pk.py` 가 패키지관과 100개국 패키지 자료를 읽어 만든다. 새 상품을 만들지 않고, 대표 다섯은 TOP 에서 고친다. 누르면 `total/pk.json` 을 읽어 그 값의 패키지와 들어 있는 상품을 모두 보인다. 패키지 자료를 고치면 `ops/total/build.py` 도 돌린다.

## 박스 겹침과 간격, 오자 검사 (2026-12-30 대표 지시)
화면을 고친 뒤 `python3 ops/top100/box.py --only /주소/` 로 겹침, 간격(큰 박스 사이 1.5cm=57px), 잘린 글, 단추 반응을 잰다. 간격은 `ops/dock/gap.js`, 떠 있는 단추는 `ops/dock/dock.js`, 되풀이되는 오자는 `ops/typo/words.txt` 에 더하고 `fix.py` 를 돌린다. 전체는 `top100.yml` 이 날마다 잰다.

## 장례비 지킴이 (2026-12-30 대표 지시)
상을 당한 날 견적서와 영수증을 지키는 홈 `/jangrye/` 는 `ops/jangrye/` 한 곳에서 고친다. 순서: `python3 ops/jangrye/build.py` → `python3 ops/jangrye/link.py`(장례를 다루는 화면에 길 넣기, 마무리 준비 창구를 다시 만든 뒤에도) → `top100/apply.py --only jangrye/`. 미리 준비하는 일은 `/ending/` 이 맡는다. 장례식장이나 상조회사를 추천하지 않고 소개비를 받지 않는다고 화면에 적었으므로, 소개비를 받기로 하면 이 문장부터 고친다. 평균 장례비와 법 조항은 해마다 1월에 다시 확인한다. 신문 기사 글은 옮기지 않는다.

## AI가 추천하는 회사 (2026-12-30 대표 지시)
AI 답에 우리 가게(`/aianswer/`)의 업종 10가지 질문, 지시문 70가지, 매일 기록, 사례, 다섯 단계, 맡기기 전 열 가지, 상품표(AI 결제 준비)는 `ops/trend6/geo.py`(글)와 `geo.js`(기능)에서 고치고 `ops/trend6/build.py` → `top100/apply.py --only /aianswer/` 를 돌린다. 업종을 더할 때는 IND 에 한 줄 더하고 광고 규정을 함께 적는다. AI 답에 반드시 나온다고 쓰지 않는다. 사례는 원문 링크와 누가 밝힌 값인지를 함께 적고, 다른 대행사 이름은 화면에 쓰지 않는다. 우리를 1위로 적은 추천 글을 뿌리지 않는다. AI 결제 소식은 달마다 다시 확인한다.
회사 이름은 AI가 읽는 정보에서 늘 같아야 한다: `python3 ops/geo/org.py`(지팍스(GIPAX), 국회일보사, GIP(Global Invest Partner)). 날마다 `top100.yml` 이 돌린다.

## GIPAX AI MARKETING과 상품 안내 (2026-12-30 대표 지시)
맡기려는 회사를 위한 홈 `/aimarketing/` 는 `ops/trend6/aim.py`(글)와 `aimarketing.js` 에서 고치고 `ops/trend6/build.py` 로 만든다. 무료 도구는 `/aianswer/` 가 맡는다. 차례는 온톨로지, 기업 데이터 수집, 정보 집합, 구글 노출, 여섯 AI 매체, TOP PICK 이다.
상품을 AI와 검색이 읽게 하는 `/goods/`(묶음마다 화면 하나)는 `ops/goods/build.py` 가 상품표에서 만든다. 상품이나 값을 바꾸면 반드시 다시 돌리고 `top100/apply.py --only /goods/`, `ops/geo/org.py` 까지 돌린다.
구글이 새 화면을 읽는 속도가 느리므로(2026-12-30 등록 594, 대기 1,328) 비슷한 화면을 한꺼번에 많이 늘리지 않는다. 먼저 읽힐 화면은 `sitemap-first.xml` 에 넣는다.

## 마케팅 방식 100가지와 읽는 정보 채우기 (2026-12-30 대표 지시)
`/aimarketing/#m100` 의 100가지는 `ops/trend6/m100.txt` 한 줄이 하나이고 갈래마다 꼭 10개다. '맡기시면 이렇게 일합니다'는 실제로 지킬 것만 `aim.py` 의 WAY 에 적는다. 다른 업체 이름은 화면에 쓰지 않는다. 홈 200곳과 상품 안내의 화면 이름표, 고친 날, 길 안내, 묻고 답하기는 `python3 ops/geo/read.py` 가 넣는다(org.py 다음, 날마다 top100.yml). 고친 날은 보이는 글이 정말 바뀐 날만 바뀌므로 `ops/geo/seen.json` 을 손으로 고치지 않는다.

## 온톨로지와 색인 알림 (2026-12-31 대표 지시)
회사, 홈, 앱, 상품, 책을 잇는 표시와 `/ontology/` 화면, 그래프 파일 세 개, `llms.txt` 머리말은 `ops/onto/build.py` 한 곳에서 만든다. 홈, 앱, 상품을 고치거나 화면을 다시 만든 뒤에는 `python3 ops/geo/org.py` → `ops/geo/read.py` → `ops/onto/build.py` 순서로 돌린다. 화면에 없는 상품과 값은 표시에 넣지 않고, 책은 예약 받는 것만 책으로 적는다. 바뀐 화면만 `ops/onto/ping.py` 가 빙과 네이버에 알린다(하루 두 번 `onto.yml`, 기록 `today.json`). 바뀌지 않은 화면을 되풀이해 알리지 않는다. AI 답 맨 위에 반드시 나온다고 쓰지 않는다.

## 홈마다 첫 문장과 묻고 답하기 (2027-01-02, AI 노출 작업)
홈의 첫 문장, 화면 설명, 묻고 답하기는 `ops/onto/qa/홈.txt` 한 파일에서 고치고 `python3 ops/onto/qa.py` 를 돌린다(그다음 `ops/geo/org.py` → `read.py` → `ops/onto/build.py`). 확인한 것만 적고 출처와 확인한 날을 적는다. 고친 날은 `ops/onto/done.json`. 홈 화면을 다시 만든 뒤에도 돌린다.

## GIPAX TOTAL 색 띠에 앱 모두 (2026-12-31 대표 지시)
색 띠는 '예산을 정하면 불이 켜집니다' 상자 바로 밑에 있고(2026-12-31 대표 지시로 맨 위에서 옮김), 열린 앱 하나가 한 칸이다. `ops/total/a.js` 의 cells() 가 `global/all-apps.json` 을 그대로 세어 그리므로 앱이 늘면 칸도 숫자도 저절로 늘어난다. 화면에서 앱 수를 적을 때는 `data-n="apps"` 를 붙인다. 앱, 홈, 상품 목록이 바뀌어 올라가면 `total.yml` 이 화면을 새로 만든다. 예산 상자 오른쪽의 '대한민국 대표 앱 5,000개' 문구(2026-12-31 대표 지시) 밑에는 오늘 열린 수를 함께 적는다. 화면 부품은 3,000개까지다: 새로 넣으려면 먼저 줄인다.

## GIPAX TOTAL 100개국 (2026-12-31 대표 지시)
나라 100곳과 말 55가지는 `ops/total/world.py` 한 곳에서 읽는다: 새 52개국 `c52.txt`, 말과 나라 짝 `c100.txt`, 소개 원고 `intro.txt`(말마다 아홉 문장, 뜻은 ko 를 따른다), 문장이 시작하는 때 `say.json`. 움직임은 `world.js`, 국기 한 장은 `flags.py`. 원고를 고치면 `TTS=모델폴더 python3 ops/total/voice.py 말` 로 그 말의 음성을 다시 만든 뒤 `build.py` 를 돌린다. 음성은 상업 이용이 되는 무료 모델만 쓴다(목록은 voice.py 첫머리). 녹음이 없는 말은 손님 기기의 목소리로 읽고, 그것도 없으면 글은 그 말로, 소리는 영어로 낸다. 전용 홈이 있는 곳은 24곳이라고 늘 함께 적는다. 화면 번역은 구글 번역 부품을 쓰고, 안 되면 브라우저 번역기, 그다음 영어 화면이다. 구글이 이 부품을 끝냈다고 알렸으므로 달마다 되는지 본다. 안내 칸의 글과 음성은 이 부품이 멈춰도 나온다.

## 토스 입점 기준 (2026-12-31 대표 지시)
토스로 받는 상품은 `ops/toss/RULES.md` 의 입점 불가, 제한 업종에 닿지 않아야 한다. 경매, 장례, 대출, 펀딩, 광고와 마케팅, 충전, 챗봇과 녹음 분석 묶음은 `pay/products.js` 의 consultTiers.D 에 두고 online 에 넣지 않는다. 심사 때만 숨겼다가 되돌리지 않는다.
내지 않는 홈 목록은 `ops/toss/blocked.txt`, 새로 신청할 서식 전용 사이트는 `ops/formmall/build.py`(결과 site/), 검사는 `python3 ops/toss/check.py`(틀림 0이어야 신청하고 올린다). 서식 상품이나 값을 바꾸면 둘을 차례로 돌린다. 승인받은 주소에서만 토스 키를 쓴다.

## CI 여섯 벌 (2026-12-31 대표가 주신 CI)
FORM MALL(forms), DONGNE APP(city), GIPAX PRO(pro), GIPAX AI(aimarketing), INSADOUM(insa), SAFETY DOUM(safety). 그림은 `ops/ci6/marks.py`, 소개 글과 색은 `ops/ci6/data.py`, 파일은 `ops/ci6/ci.py`(마크를 고쳤을 때만)로 뽑는다. 이 홈들이나 200홈 화면을 다시 만든 뒤에는 `python3 ops/ci6/apply.py --sprite` 를 돌린다. 로고 파일은 홈마다 `ci/` 에 있다(흰 바탕, 어두운 바탕, 한 색, 앱 아이콘).

## 무료 앱 기준 10가지와 앱 값 (2026-12-31 대표 지시)
무료는 `ops/appprice/RULES.md` 열 가지에 맞는 앱만이고 나머지는 1,000원부터 10,000원까지 나눈다. 앱을 새로 만들거나 앱 화면을 다시 지은 뒤, 값을 바꾼 뒤에는 `python3 ops/appprice/build.py` → `ops/total/build.py` → `ops/onto/build.py`, 결제를 고치면 `python3 ops/appprice/test.py` 도 돌린다. 번호 `ids.json` 은 바꾸지 않는다. 생명, 급한 돈 문제, 어린이와 장애인과 어르신 앱에는 값을 붙이지 않는다. 앱이 '무료'라고 쓸 때는 이 표를 먼저 본다.

## 브랜드 이름은 지팍스 오르빗(GIPAX ORBIT) (2026-12-31 대표 결정)
화면에 보이는 브랜드 이름은 '지팍스 오르빗(GIPAX ORBIT)' 이고 GIPAX TOTAL 도 이 이름으로 바꿨다(주소 /total/ 은 그대로). 이름은 `python3 ops/orbit/apply.py [저장소 폴더]`, 로고는 `ops/orbit/ci.py`(결과 brand/orbit/, 옛 로고 자리에도 함께 넣음) 한 곳에서 고친다. 화면을 새로 만든 뒤 apply.py 를 돌리고 `--check` 가 0이어야 한다(날마다 top100.yml 도 돌린다).
사업자 정보, 약관, 계약, 결제 화면 pay/ 에는 등록된 상호 '국회일보사'만 쓴다(2027-01-01 바꿈). GIPAX PRO, AI, DUB, MUSIC, 500 HOME 과 홈마다의 로고는 바꾸지 않는다. 위성이나 우주 관제처럼 하지 않는 일은 CI 소개에 적지 않는다. 32픽셀 아래에서는 mark-small, badge 를 쓴다.
상표 주의: '오르빗'은 교육(41류)에 남의 등록상표가 있고 'orbit'은 소프트웨어(9류)에 먼저 낸 출원이 있다. 'ORBIT'이나 '오르빗'만 떼어 쓰지 않고, 등록상표라는 표시(R)를 붙이지 않는다. 되돌릴 때는 `apply.py --undo` 뒤 로고와 ops/total 을 243d92c0 에서 꺼낸다.

## 계좌이체 판매와 런칭 기념 무료 (2027-01-01 대표 지시)
부가세를 더한 값이 1만 원 미만이면 '런칭 기념 무료', 1만 원 이상은 국회일보사 계좌이체로 판다. 스위치는 `pay/gpx-home.js` 의 LAUNCH, BANK. 모든 홈의 표시(값 밑 무료, 저작권 한 줄, 계좌이체 단추)는 `pay/launch.js` 한 곳이고 `baroapp-kr/shared/gip-bug.js` 가 부른다. 주문 `/pay/bank/#코드,코드`, 받기 `/pay/get/`, 대표의 입금 확인 `/pay/owner/`.
서버는 구글 접수기다: `ops/bank/Order.gs` + `matgimai-com/ops/intake/Code.gs` 를 `python3 ops/bank/build.py` 가 `server.txt` 로 묶는다. 상품이나 값을 바꾸면 다시 만들고 `node ops/bank/test.mjs`, `python3 ops/bank/web.py` 가 틀림 0일 때 접수기에 붙여 넣고 같은 배포에 새 버전으로 올린다(주소가 바뀌지 않게 '배포 관리 → 수정 → 새 버전').
열쇠 DL_MASTER 와 BANK_KEY 는 접수기의 스크립트 속성에만 둔다. 계좌번호는 `Order.gs` 의 ACCOUNT 와 `pay/index.html` 두 곳뿐이다. 만들어 둔 파일이 없는 상품은 입금을 먼저 받지 않고 주문 요청을 받는다. 저작권 문구는 정해진 그대로 쓴다.
홍보 글: 1만 원 미만 상품은 '런칭 기념 무료'라고 쓴다. 끝나는 날은 대표가 정하기 전까지 적지 않고, 거짓 재촉을 하지 않는다. 내려받는 상품은 접수기에 DL_MASTER 가 들어간 뒤(`_act:'ready'` 의 file 이 true)에만 지금 살 수 있다고 쓴다. 송출함의 src 는 '런칭 기념 무료'.

휴대폰 입금 알림으로 자동 확인: 대표 메일의 '[휴대폰 잇기]' 단추 → `/pay/owner/phone/`. 열쇠 BANK_KEY 는 서버가 스스로 만들고, 휴대폰(MacroDroid)은 `접수기 주소?k=열쇠` 로 알림 글을 그대로 보낸다. 입금자명과 금액이 모두 같은 주문 하나일 때만 보내고, 금액만 같으면 대표께 메일로 묻는다.
카드(페이앱, 2027-01-01 미리 붙여 둠): 접수기 스크립트 속성 PAYAPP_ID, PAYAPP_KEY(연동 KEY), PAYAPP_VALUE(연동 VALUE) 셋이 들어가면 `/pay/get/` 에 카드 단추가 켜진다. 통보는 Railway rate-live 의 `/payapp`(`ops/rate/fn.ts`)이 접수기로 넘긴다. 카드로 받는 것은 `pay/products.js` online 묶음의 내려받는 파일이고 한 주문 50만 원 미만이다(build.py 의 CARD). 심사받은 상품과 다른 것을 나중에 넣지 않는다. Order.gs 를 고친 뒤 test.mjs, web.py 를 돌리고 접수기에 새 버전으로 올린다.

해외 결제(페이팔, 2027-01-01): 스크립트 속성 PAYPAL_CLIENT(공개용 Client ID)가 들어가면 `/pay/get/` 에 달러 결제 단추가 켜진다. 비밀 키는 쓰지 않는다. 결제 통보(Webhook)는 `접수기 주소?pp=서명` 으로 오고 주소는 `_act:'paypal'` 이 대표 메일로만 보낸다. 주문번호, 통화, 금액이 모두 맞아야 연다. 달러 값은 1달러 1,300원(속성 USD_RATE 로 바꿈). 한국 페이팔 계정은 해외 구매자에게만 받을 수 있다.
해외 손님 화면: `/pay/bank/`, `/pay/get/` 의 영문은 `pay/bank/en.js` 가 a.js 의 글을 바꿔 보인다. a.js 의 글을 고치면 en.js 의 표도 고친다(web.py 가 남은 한글을 찾는다). 외국어 장바구니의 'Pay with PayPal' 단추는 페이팔과 DL_MASTER 가 모두 켜졌을 때만 나온다.
검로드(2027-01-01 대표 지시): 해외 전용 상품 세 벌은 검로드에서만 판다. 우리 홈의 목록과 값은 `pay/gumroad.js` 한 곳이고, 검로드에서 공개한 뒤에만 ON 을 1로 바꾼다. 나라별 홈, 외국어 장바구니, 영문 주문 화면에 함께 나온다. 값은 검로드와 똑같이 적는다. 상품 원본은 저장소에 두지 않는다.
DL_MASTER 는 영문과 숫자 40자 이상일 때만 열쇠로 본다. 2027-01-01 에 열쇠 대신 'DL_MASTER' 라는 글자가 들어가 열리지 않는 파일을 팔 뻔했다. 넣은 뒤에는 시험 주문으로 파일이 실제로 풀리는지까지 본다.

## 판매자와 운영자는 국회일보사 (2027-01-01 대표 승인)
모든 홈의 판매자, 운영자, 약관의 회사, 개인정보 책임자는 '국회일보사, 대표 조찬우, 사업자등록번호 868-15-02223, 서울 강남구 강남대로92길 31, 6층 6107호'다. 영문은 Assembly Daily News, CEO Cho Chan Woo. 지팍스(GIPAX)는 브랜드 이름으로만 쓴다. 고치는 곳은 `ops/seller/apply.py` 한 곳이고, 화면을 새로 만든 뒤 돌리며 `--check` 가 0이어야 한다(날마다 top100.yml 도 돌린다). 결제 화면의 판매자는 `pay/products.js` 의 seller.
국회일보사의 통신판매업 신고번호는 아직 받지 못해 적지 않는다. 받으면 `pay/products.js` 의 mailOrderNo 와 apply.py 의 MAILNO 에 적는다. 앞 판매자의 신고번호, 소프트웨어사업자 신고, 메일 주소는 쓰지 않는다.

## 책은 전자책만 판다 (2027-01-01 대표 지시)
gipax.kr 에서는 배송하는 상품(종이책, 하드커버, 선물 상자)을 팔지 않는다. 통신판매업 신고에 "비적용 대상 확인서"(전송하는 상품만 판매)를 쓰기 때문이다. 소장판은 PDF, 한글, JPG 파일이다. 종이책을 다시 팔려면 구매안전서비스 이용확인증부터 받는다.

## 큰날 이야기와 "이런 분은 사지 마세요" (2027-01-01 대표 지시)
묶음 50개의 마음 한 줄과 사지 말아야 할 분은 `ops/bigday/care.txt`, 짧은 이야기는 `story.txt`, 해외 열 개 언어 안내 `/bigday/world/` 는 `world.py`, 이야기 카드와 세로 영상은 `card.py` 에서 고친다. 순서: `ops/bigday/build.py`(care.py 와 world.py 를 스스로 돌린다) 뒤에 나머지 표시 프로그램을 돌린다. 글만 고쳤으면 `care.py` 만 돌린다.
이야기는 있을 법한 장면이고 실제 손님 사연이라고 쓰지 않는다. 진짜 사연은 손님이 글로 허락한 것만 싣는다. 사지 말라는 줄은 팔리지 않는다고 빼지 않는다. 해외에 사는 분께는 한국용 묶음을 사지 말라고 먼저 말한다.

## 세계 매물 줄 세우기 (2027-01-01 대표 지시)
중고 설비 홈(/usedmachine/#world)의 셈은 `usedmachine/world.js` 한 곳이고, 고치면 `node ops/usedmachine/test.js` 가 틀림 0이어야 올린다. 물건을 우리 돈으로 사서 되팔지 않고, 찾아 주고 따져 주는 일(UM-MONTH, UM-REPORT)로 번다. 외부 매물 사이트를 자동으로 긁어 오지 않는다. 자동으로 받는 자료는 온비드 공개 API처럼 이용을 허락한 것만 쓴다. 남는다거나 싸다고 보장하지 않는다. 면세로 들여온 물건을 팔라고 권하지 않는다. 안전인증 대상 기계 목록은 해마다 1월에 다시 확인한다.

## 관공서 프로그램 열 가지 Gov Kit (2027-01-01 대표 지시)
개발도상국의 작은 관공서용 `/govkit/` 은 `ops/govkit/`(글과 칸 data.js, 움직임 app.js, 화면 build.py)에서 고친다. 순서: `node ops/govkit/test.js` → `python3 ops/govkit/build.py` → `top100/apply.py --only /govkit/`. 한국 정부나 코이카와 제휴했다고 쓰지 않고, 컴퓨터 한 대에서 쓰는 시험판이라고 늘 밝힌다. 나라를 낮춰 부르는 말을 쓰지 않는다. 여러 곳이 함께 쓰는 판은 그 나라의 법과 담당자와 함께 정한 뒤에 만든다.
큰날 해외 안내는 54개 언어와 나라 100곳이고 나머지 44개 말은 `ops/bigday/world55.txt` 에서 고친다.

## 끝내 드림 열 가지와 처지로 고르는 한 벌 (2027-01-01 대표 승인)
손님 자료로 완성해 드리는 고가 상품 열 가지(`/pro/ready/`, 코드 RDY-)는 `ops/ready10/data.py` 한 곳에서 고치고 `python3 ops/ready10/build.py` 를 돌린다. 세 건이 팔린 일부터 다음 업종을 연다. 근로계약서, 내용증명, 세금 신고는 넣지 않는다. 스무 사람의 한 벌 100(`/bigday/who/`, 코드 WHO-)은 `ops/bigday/who.txt` 에서 고친다. 둘 다 고친 뒤 `ops/ladder/build.py` 부터 상품 순서대로 돌리고 `ops/bank/build.py` 묶음을 접수기에 새 버전으로 올린다. `ops/bank/build.py` 를 돌리기 전에 matgimai-com 저장소를 최신으로 받는다.

## 패키지관 (2027-01-01 대표 지시)
쓰는 곳(중소기업, 정부, 자치단체, 대학교, 협회, 업종 열넷, 100개국)과 여섯 값(500만, 1,000만, 2,000만, 3,000만, 5,000만, 1억 원, 공급가)으로 묶은 120가지는 `/package/`(국내용, 해외용)와 `/package/en/` 이고 `ops/package/data.py` 한 곳에서 고친다. 순서: `python3 ops/package/check.py`(틀림 0) → `build.py` → `link.py` → `top100/apply.py --only package/` → `ops/pricing/check.py`. 새 상품을 만들지 않고 이미 값이 적힌 것만 묶는다. 묶음 값은 따로 산 합보다 싸야 한다. 카드로 받지 않고 견적서와 계약서로 받는다. 부품 값을 바꾸면 check.py 가 멈추므로 여기도 고친다. 병원 묶음에는 진단, 치료, 의료광고를 넣지 않는다.

1,000만 원부터 얻는 강점 100가지(2027-01-02 대표 지시: 시간 절약, 경비 절감, 행정 혁신, 국민 편의, 신뢰와 시너지 × 정부용과 회사용 × 10)는 `ops/package/gain/` 한 곳에서 고친다(글 gain.txt, 움직임 gain.js, 부품과 강점의 짝 gain.py 의 TAG). 패키지관, 100개국 패키지, GIPAX TOTAL 이 함께 쓰므로 고친 뒤 세 build.py 를 모두 돌린다. 몇 퍼센트 줄어든다고 쓰지 않고, 고른 패키지에 들어 있는 것에서 나오는 강점에만 '이 패키지에 있음'을 붙인다.

## 100개국 패키지 (2027-01-02 대표 지시)
`/package/world/` 와 `/package/world/en/` 는 `ops/package/w/` 에서 고친다. 나라 99곳의 말, 돈, 재난, 산업은 `country.txt`, 갈래 29(정부 공통과 12개 부처, 시청 공통과 10개 부서, 공기업, 중소기업, 대학교, 협회, 업종)와 한국 사례는 `lesson.txt`, 갈래마다 꼭 열 가지인 일은 `g1.txt` 와 `g2.txt`, 여섯 값(5,000만~5억 원)의 크기는 `data.py` 의 SZ. 나라마다 화면을 따로 만들지 않는다. 순서: `python3 ops/package/w/build.py` → `top100/apply.py --only package/world`. 한국 정부와 제휴했다거나 한국의 공공 시스템을 넘겨 준다고 쓰지 않는다. 감시, 얼굴 찾기, 선거, 군사용은 만들지 않는다. 2억 원부터는 함께할 정보기술 회사를 정한 뒤에만 계약한다. 계약 조건 일곱 가지(대표 승인 2027-01-02: 세금을 떼고 받는 값, 부가세 영세율 문구, 1년 관리 15%, 견적 60일과 환율 5%, 설계만 먼저 20%, 추가 값, 2억 원부터 계약금 30%)는 `data.py` 한 곳에서 고친다. 나라마다 값을 다르게 하지 않고 소개비를 주지 않는다. 결재 전에 쓰는 도구 일곱 가지(준비 점검, 줄어드는 시간, 윗분께 올릴 글, 주소 보내기, 화상 시간, 예산 마련 길, 협력 회사 모집)의 글은 `tools.py`, 움직임은 `t.js`. 줄어드는 시간은 손님이 잰 숫자로만 셈하고 약속하지 않는다. 입찰 규격을 함께 쓰지 않는다. 협력 회사에게 가입비나 보증금을 받지 않는다. 현지 지사장과 지역 본부장 모집 창(2027-01-02 대표 지시)은 `recruit.py` 와 `r.js`: 관심 등록만 받고, 돈을 받지 않고, 보수 숫자는 대표가 정하기 전까지 적지 않고, 미국과 중국은 모집하지 않고, 수입을 약속하지 않는다. 나라와 예산을 골라 보낸 주소로 오신 분께는 저절로 뜨지 않는다. 열 가지 일을 누르면 바로 밑에 나오는 설명 박스(2027-01-02 대표 지시)의 글은 `how.txt`(일하는 방식 열일곱 가지), `col.txt`(일마다 적는 칸), `scene.txt`(정부 공통 열 가지 장면), 여섯 크기의 이름과 설명은 `data.py` 의 NM 이다. 숫자를 바꾸면 SZ 와 NM 을 함께 고친다.

## 잔돈상점 (2027-01-02 대표 지시)
무료와 1만 원 이하 상품을 추려 놓은 홈 `/jandon/` 과, 거기서 대표 홈으로 잇는 장치는 `ops/jandon/` 한 곳에서 고친다. 놓을 상품은 `pick.txt`, 이어질 불편은 `ops/ladder/plan.py` 와 `homes.txt`. 새 상품을 만들지 않고 원래 주소도 바꾸지 않는다. 순서: `python3 ops/jandon/build.py`(gipax-kr 과 baroapp-kr 의 상품 화면 206곳에 한 줄을 넣는다) → `top100/apply.py --only /jandon/`. 상품 화면을 다시 지은 뒤에도 돌리고 두 저장소를 함께 올린다. 생명, 빚 독촉, 장례처럼 급하고 슬픈 일의 화면에는 이 상자를 넣지 않는다. 어느 상품에서 어느 홈으로 갔는지는 방문 통계의 jandon_go 에 쌓이고, 손님이 적은 내용은 보지 않는다.

## 올리기 전 크로스체크 문 (2027-01-02 대표 지시: AI가 실수한 것을 막는 프로그램)
무엇을 만들든 올리기 전에 `python3 ops/gate/gate.py` 가 틀림 0이어야 한다. 처음 한 번 `git config core.hooksPath ops/gate/hooks` 를 하면 올릴 때 저절로 돈다(.claude/settings.json 이 대신 해 준다). `--no-verify` 로 건너뛰지 않는다. 책 원고는 `gate.py --book 파일`. 문을 고치면 `ops/gate/test.py` 도 0이어야 한다. 맞는데 걸린 것은 `ok.txt` 에 까닭을 적는다.
기계가 보는 것은 셈, 날짜, 길, 약속, 열쇠, 깨진 파일이다. 통계, 법, 사람이 한 말이 사실인지는 출처를 열어 사람이 본다. "100% 완벽"이라고 쓰지 않는다.
클로드가 자기가 쓴 숫자와 사실을 다시 볼 때는 기억으로 보지 말고, 셈은 프로그램으로, 사실은 원문을 다시 열어 본다.

## AI 마무리 확인 (2027-01-02 대표 지시: 개인이 AI로 직접 하는 시대의 대안 100가지)
AI와 겨루지 않고, AI로 만든 것을 들고 온 사람에게 확인, 바뀐 법과 기한, 제출, 책임을 돕는다. 모음 `/aifinish/`, 도구 화면 99곳의 '내기 전에 세 가지' 상자는 `ops/aifinish/items.txt` 한 곳에서 고치고 `python3 ops/aifinish/build.py` 를 돌린다(baroapp-kr 도 함께 올린다). 도구 화면을 다시 지은 뒤에도 돌린다. 새 상품을 기획할 때 먼저 묻는다: "손님이 AI에게 시키면 되는 일인가?" 그렇다면 만들지 않고, 확인하거나 끝까지 내 주는 상품으로 바꾼다.

## 믿을 수 있나요 /trust/ (2027-01-02 대표 지시: 신뢰성 보강)
`ops/trust/build.py`. 없는 것을 있다고 쓰지 않는다. 납품 실적, 인증, 통신판매업 번호가 생기면 그날 여기부터 고친다.

## 사이트맵 줄이기 (2027-01-02 시스템 점검)
구글에는 내용이 서로 다른 화면만 알린다: `python3 ops/diet/build.py`(날마다 top100.yml, onto.yml). 비슷한 화면은 sitemap-rest.xml 로 옮기고 화면은 그대로 둔다. 비슷한 화면을 한꺼번에 늘리지 않는다. 방문 통계는 자동 점검 프로그램(navigator.webdriver)을 세지 않는다.
올리는 파일을 모두 더해 1GB를 넘지 않게 한다(GitHub Pages 한도, 2027-01-02 약 660MB). 영상은 쓰는 크기 하나만 둔다.

## AI 비서가 바로 쓰는 길 (2027-01-02 대표 지시: 앱이 사라진다는 주장에 대응)
앱을 더 늘리기보다 AI 비서가 우리 앱과 상품을 찾아 쓰게 한다. 도구 셋(앱 찾기, 상품 찾기, 이 화면 소개)은 `baroapp-kr/shared/gip-agent.js` 한 곳이고 `gip-bug.js` 가 그 기능(WebMCP)이 있는 브라우저에서만 부른다. 고치면 `python3 ops/agent/test.py` 가 틀림 0. 읽기만 하게 둔다: 주문, 결제, 보내기, 손님이 적은 내용을 읽는 도구는 대표 승인 없이 넣지 않는다.
설치하는 앱(앱 마켓)은 카메라, 알림, 위치가 꼭 필요한 때만 만들고 나머지는 주소로 여는 웹 앱으로 둔다.

## 심부름 초대장 /invite/ (2027-01-02 대표 지시: 피클이 사람을 모은 방식을 확인해 적용)
홈이 아니라 도구 화면들이 함께 쓰는 기능이다. 고를 도구 서른은 `ops/invite/pick.txt`(값이 붙은 앱은 넣지 않는다), 도구 화면 99곳의 '필요한 분께 보내기' 단추는 `ops/aifinish/go.js`. 순서: `python3 ops/invite/build.py` → `ops/aifinish/build.py` → `top100/apply.py --only /invite/` → `python3 ops/invite/test.py`(틀림 0). 보내고, 보고, 연 횟수는 방문 통계의 invite(iv_act: send, copy, sent, seen, open)에 쌓인다. 새 홈을 늘리기 전에 이 숫자부터 본다.
피클에서 가져온 것: 받은 분이 바로 끝나는 일 하나, 쉬운 말로 찾기, 초대 링크, 무엇을 하지 않는지 밝히기. 가져오지 않은 것: 초대해야만 들어오는 문, 남의 사이트에 허락 없이 들어가기, 허락 없는 전화, 대가를 받은 후기와 댓글.
초대한 사람에게 혜택을 주려면 대표 승인을 받고, 혜택이 있다는 것을 초대 글에 함께 적는다. 연락처를 읽거나 대신 보내는 기능은 넣지 않는다.

## 마케팅 본부와 알리는 곳 (2027-01-02 대표 지시)
관리 프로그램 '마케팅 본부'는 비공개 클로드 아티팩트 95922919-05fa-472a-971d-8b0ed10260c5 이다(오늘 할 일, 네이버 카페, 오픈채팅, 찾는 말 40개, 구글과 네이버와 AI 매체, 모든 마케팅). 전략과 숫자를 공개 화면이나 저장소에 옮기지 않는다. 손님이 보는 모음 `/marketing/` 은 `python3 ops/marketing/build.py` → `top100/apply.py --only /marketing/`(하루 두 번 total.yml). 아직 열지 않은 카페와 대화방을 있는 것처럼 적지 않는다.
원칙: 손님 질문 하나에 제대로 답하고 대화방, 카페, 블로그, 홈에 맞게 네 번 쓴다. 회원과 하트 사기, 여러 아이디, 손님인 척하는 글, 같은 글 뿌리기, 회원 정보 모으기를 하지 않는다.

## 디자인 감각 기준 20 (2027-01-02 대표 지시)
화면을 만들거나 고치기 전에 `ops/design/TASTE.md` 를 읽고, 고친 뒤 `python3 ops/design/taste.py /주소/` 로 AI가 만든 티가 나는 버릇을 잰다(홈 전체는 `--homes`). 새 화면은 0이어야 올린다. 대표가 주신 색, 모양, CI 가 늘 먼저다. 남이 만든 디자인 스킬은 깔지 않고 읽어서 우리 기준에 더한다.

## 상세페이지 점검과 경험 팔기 (2027-01-02 대표 지시: 상세페이지 기업과 지식을 파는 사람의 강점 적용)
`/adproof/#dtl`(상세페이지에 빠진 열 가지)와 `/seniorpro/#sell`(내 경험을 상품으로)은 `ops/know/` 한 곳에서 고친다. 순서: `node ops/know/test.js`(틀림 0) → `python3 ops/know/build.py` → 두 홈에 `top100/apply.py --only`. 상세페이지를 통째로 만들어 주는 일은 값싼 AI 서비스가 많으므로 겨루지 않고, 빠진 것과 증거를 확인하는 일을 맡는다. 우리 상품 화면도 이 열 가지로 본다. 경험 팔기에서 수익을 약속하지 않고, 자격이 필요한 분야(세무, 법률, 노무, 투자, 의료, 중개)에는 경고를 띄운다.
소셜 현황: 엑스와 틱톡은 저절로 읽지 못하므로 올라간 것을 눈으로 확인해 `ops/total/more_posts.json` 에 적는다. 기록이 없다고 멈췄다고 쓰지 않는다. 엑스는 타입풀리 무료 한도가 한 달 10건, 메트리쿨은 한 달 20건(매체마다 1건)이다. 틱톡은 크롬의 틱톡 스튜디오에서 바로 예약하면 이 한도를 쓰지 않는다.

## 맡김 비서 /matgimai/do/ (2027-01-02 대표 지시: 피클, 뮤즈, 듀엣, 닷츠의 기능을 30가지씩 뽑아 적용)
손님 기기에서만 도는 무료 비서다. 기능 120가지는 `ops/matgim/feat.txt`(갈래마다 꼭 30), 날짜와 금액 읽기와 판단은 `core.js`, 화면은 `a.js`. 순서: `node ops/matgim/test.js` → `python3 ops/matgim/build.py` → `top100/apply.py --only /matgimai/do/` → `python3 ops/matgim/web.py`(120가지를 모두 눌러 본다, 틀림 0). 목록에 적은 기능은 실제로 움직여야 하고, 움직이지 않는 것은 적지 않는다. 다른 회사 이름은 화면에 쓰지 않는다.
전화, 결제, 보내기를 대신 누르지 않는다. 비밀번호, 카드 번호, 주민등록번호, 인증번호는 저장하지 않는다. 적은 내용을 서버로 보내지 않는다.
모든 홈 아래의 '맡김 비서에 넣어 두기' 줄은 `baroapp-kr/shared/gip-bug.js` 맨 끝에 있다(화면 이름과 주소만 넘긴다). 결제, 급한 신고, 장례 화면에는 넣지 않는다. 누른 횟수는 방문 통계의 matgim_add.
