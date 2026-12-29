#!/usr/bin/env python3
"""단체 쿠폰 코드 만들기와 달마다 이용 건수 보기. 코드는 공개 저장소에 적지 않습니다(화면에 나온 명령만 서버에 넣습니다).
만들기: python3 ops/coupon/org.py new 영문약칭 "단체 이름" 2027-06-30
멈추기: python3 ops/coupon/org.py stop 코드
보고:   python3 ops/coupon/org.py report 코드 2027-01     (이름과 연락처 없이 상품별 건수와 금액만)
나온 명령은 pay/worker 폴더에서 실행합니다(Cloudflare 로그인 뒤)."""
import sys, re, secrets, datetime
A = sys.argv[1:]; W = 'npx wrangler d1 execute gipax-member --remote --command '
CODE = re.compile(r'[A-Z0-9]{2,12}-[A-Z0-9]{8}'); q = lambda s: "'" + s.replace("'", "''") + "'"; sh = lambda s: '"' + s.replace('\\', '\\\\').replace('"', '\\"').replace('$', '\\$').replace('`', '\\`') + '"'
if len(A) == 4 and A[0] == 'new':
    p = A[1].upper(); assert re.fullmatch(r'[A-Z0-9]{2,12}', p), '약칭은 영문과 숫자 2~12자'; datetime.date.fromisoformat(A[3])
    c = p + '-' + ''.join(secrets.choice('ABCDEFGHJKMNPQRSTUVWXYZ23456789') for _ in range(8))
    print('단체에 줄 코드:', c); print(W + sh(f"INSERT INTO org_code(code,name,rate,until) VALUES({q(c)},{q(A[2])},10,{q(A[3])})"))
elif len(A) == 2 and A[0] == 'stop' and CODE.fullmatch(A[1]): print(W + sh(f"UPDATE org_code SET live=0 WHERE code={q(A[1])}"))
elif len(A) == 3 and A[0] == 'report' and CODE.fullmatch(A[1]):
    y, m = map(int, A[2].split('-')); K = datetime.timezone(datetime.timedelta(hours=9)); a = datetime.datetime(y, m, 1, tzinfo=K); b = datetime.datetime(y + m // 12, m % 12 + 1, 1, tzinfo=K)
    print(W + sh(f"SELECT product,count(*) n,sum(amount) won,sum(cut) cut FROM cp_use WHERE kind='org' AND name={q(A[1])} AND at>={int(a.timestamp()*1000)} AND at<{int(b.timestamp()*1000)} GROUP BY product ORDER BY n DESC"))
else: print(__doc__)
