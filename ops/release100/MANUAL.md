# 상품 출고 루틴

1. 새벽 2:07(KST) `.github/workflows/release100.yml` 이 `check.py --live` 를 돌려 `today/` 에 결과를 남기고, 걸린 상품은 `sign.py hold` 로 바로 판매를 멈춘다. 새로 여는 일은 하지 않는다.
2. 아침 6시 무렵 Claude 가 `today/result.json` 을 읽는다. at 이 20시간보다 오래됐으면 workflow 를 한 번 돌리고 새 사인을 하지 않는다.
3. 고칠 수 있는 것을 고친 뒤 `node ops/next/check.js`, `python3 ops/kitcheck/check.py`, gip_guard 를 통과하면 올리고 workflow 를 다시 돌린다. 값, 환불 규정, 사업자 정보는 고치지 않는다.
4. 실패와 '확인 못 함'이 모두 0 인 상품이 있을 때만 `python3 ops/release100/sign.py ok ops/release100/today` 를 쓰고 `pay/release.json`, `pay/release.js` 를 올린다. 검사 기준을 느슨하게 해서 통과시키지 않는다.
5. 실제 카드 시험은 대표가 한다. `sign.py trial 상품코드` 로 하나만 열고, 끝나면 `sign.py trial off`. 승인, 파일 받기, 취소를 모두 확인한 뒤 `paytest.json` 에 {"ok":true,"d":"날짜"} 를 적는다.
6. 상품을 더하거나 고치면 `pay/products.js`, `pay/worker/confirm.js`, `pay/dl/` 를 함께 고치고 1번 검사를 다시 돌린다.

## GIPAX 24 홈, 장바구니, 결제 매일 검증 100 (2026-12-28 대표 지시)

1. 같은 새벽 작업이 `ops/cart100/check.py --live` 로 상품 20, 승인 서버 21, 홈 28, 장바구니와 결제 26, 화면 5가지를 본다. 결과는 `ops/cart100/today/result.json`.
2. 하나라도 틀리면 `pay/cart-ok.js` 가 false 가 되어 여러 상품 결제가 잠긴다. 주문 요청은 계속 된다.
3. 아침에 Claude 가 result.json 의 pass, fail, at 을 읽는다. 100/100 이고 이상한 것이 없으면 `python3 ops/cart100/check.py --sign` 으로 OK 사인을 하고 `ops/cart100/today/sign.json`, `pay/cart-ok.js` 를 올린다. 이미 사인돼 있으면 다시 하지 않는다. 틀린 것이 있으면 고친 뒤 다시 돌린다. 기준은 고치지 않는다.
4. 아침 보고 첫 줄 뒤에 "GIPAX 24 검증 N/100, OK 사인 했음/안 했음" 을 한 줄로 더한다.

## 국내 홈 200곳 매일 검증 100 (2026-12-28 대표 지시)

1. 새벽 3:17 `.github/workflows/home200.yml` 이 `ops/home200/check.py --live` 로 홈마다 38가지(200곳을 컴퓨터와 휴대폰 폭으로 모두 엶), 상품 자료, 찾기 창, 장바구니, 결제, 승인 서버, 실제 주소까지 100가지를 본다. 결과는 `ops/home200/today/result.json`.
2. 아침에 Claude 가 pass, fail, at 을 읽는다. 100/100 이고 이상한 것이 없으면 `python3 ops/home200/check.py --sign` 으로 OK 사인을 하고 `ops/home200/today/sign.json` 을 올린다. 하루에 한 번 한다.
3. 틀린 것은 어느 홈인지 fail 에 적혀 있다. 뜻이 분명한 것(끊긴 주소, 넘침, 오류)은 고치고 workflow 를 다시 돌린다. 기준은 고치지 않는다.
4. 아침 보고에 "국내 홈 200 검증 N/100, OK 사인 했음/안 했음" 을 한 줄로 더한다.
5. 홈이나 상품, 앱 목록이 바뀌면 `python3 ops/growth/find200.py && python3 ops/growth/desk200.py` 를 돌리고 baroapp-kr 의 shared 도 올린다.
