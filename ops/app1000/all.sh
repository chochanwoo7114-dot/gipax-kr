#!/bin/sh
# 혁신 앱을 고친 뒤 한 번에: 시험 → 화면 → 목록 → 값 → 모음 → 표시. 끝나면 web.py 를 돌린다
set -e; cd "$(dirname "$0")/../.."
node ops/app1000/test.js; python3 ops/app1000/build.py; python3 ops/global/appall.py >/dev/null
for s in appprice/build.py total/build.py h500/build.py h500/link.py "top100/apply.py --only app1000" "top100/apply.py --only /total/" trend6/link.py "ci6/apply.py --sprite" orbit/apply.py seller/apply.py geo/org.py geo/read.py onto/build.py diet/build.py; do python3 ops/$s | tail -1 | cut -c1-200; done
python3 ops/app1000/link.py
