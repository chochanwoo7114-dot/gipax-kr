# 상품 출고 루틴

1. 새벽 2:07(KST) `.github/workflows/release100.yml` 이 `check.py --live` 를 돌려 `today/` 에 결과를 남기고, 걸린 상품은 `sign.py hold` 로 바로 판매를 멈춘다. 새로 여는 일은 하지 않는다.
2. 아침 6시 무렵 Claude 가 `today/result.json` 을 읽는다. at 이 20시간보다 오래됐으면 workflow 를 한 번 돌리고 새 사인을 하지 않는다.
3. 고칠 수 있는 것을 고친 뒤 `node ops/next/check.js`, `python3 ops/kitcheck/check.py`, gip_guard 를 통과하면 올리고 workflow 를 다시 돌린다. 값, 환불 규정, 사업자 정보는 고치지 않는다.
4. 실패와 '확인 못 함'이 모두 0 인 상품이 있을 때만 `python3 ops/release100/sign.py ok ops/release100/today` 를 쓰고 `pay/release.json`, `pay/release.js` 를 올린다. 검사 기준을 느슨하게 해서 통과시키지 않는다.
5. 실제 카드 시험은 대표가 한다. `sign.py trial 상품코드` 로 하나만 열고, 끝나면 `sign.py trial off`. 승인, 파일 받기, 취소를 모두 확인한 뒤 `paytest.json` 에 {"ok":true,"d":"날짜"} 를 적는다.
6. 상품을 더하거나 고치면 `pay/products.js`, `pay/worker/confirm.js`, `pay/dl/` 를 함께 고치고 1번 검사를 다시 돌린다.
