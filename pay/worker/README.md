# 결제 승인·회원·무료 쿠폰 서버 켜는 순서 (Cloudflare 무료 요금제)

1. Cloudflare 계정에 로그인하고 `npx wrangler d1 create gipax-member`, `npx wrangler kv namespace create COUPONS` 로 나온 번호를 `wrangler.toml` 에 적습니다.
2. `npx wrangler d1 execute gipax-member --remote --file schema.sql`
   할인 쿠폰(낸 값 빼주기·첫 구매·단체)이 쓰는 표 cp_use, org_code 도 이 파일로 함께 만들어집니다. 규칙은 `pay/coupon-rule.js` 한 곳, 시험은 `node ops/release100/coupon_test.mjs`, 단체 코드는 `python3 ops/coupon/org.py` 로 만듭니다.
3. 비밀 값은 `npx wrangler secret put 이름` 으로만 넣습니다: TOSS_SECRET_KEY, DL_MASTER, COUPON_SECRET, MEMBER_SECRET, KAKAO_ID, KAKAO_KEY (네이버·구글은 있는 것만).
   카카오 등 로그인 앱의 돌아올 주소는 `https://서버주소/auth/cb/kakao` 입니다.
4. 무료 서식 본문 `forms.json` 은 공개하지 않는 보관 파일에서 가져와 이 폴더에 둡니다.
5. `npx wrangler deploy` 뒤 토스 웹훅(결제 상태 변경) 주소를 `https://서버주소/hook` 으로 등록합니다.
6. 서버 주소를 `pay/products.js` 의 confirmUrl 과 `pay/gpx-member.js` 의 API 에 적고, 자료실·양식 백화점·무료 쿠폰 화면을 열림(on)으로 다시 만듭니다.
7. 생활 안내·국민 불편 홈 상품은 `pay/products.js` 의 clientKey·confirmUrl 을 넣고 시험 결제가 끝난 뒤 `pay/gpx-home.js` 의 ON 을 true 로 바꿉니다. 그러면 약 1,400개 홈에 사기 단추가 나옵니다. 바꾼 뒤 `node ops/next/check.js` 를 돌립니다.
