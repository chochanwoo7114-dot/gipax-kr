# 홈 다섯 곳 만드는 법
상장사 IR 준비실(/irroom), 주주총회 서류 한 벌(/agm), 정보공개서 준비실(/fdd), 임금 구분지급 장부(/wagesplit), 관공서 납품 장부(/napum)를 `python3 ops/press5/build.py`로 만듭니다. 그림까지 다시 만들 때는 `--art`를 붙입니다.
글과 색은 build.py, 계산은 각 js(wagesplit은 wage.js, napum은 sui.js), 공통 기능은 kit.js, 접수는 ops/trio/send.js에 있습니다.
기준이 바뀌면 고칠 곳: wage.js의 TH(금액 기준), sui.js의 lim(횟수와 금액), agm.js의 way(통지 날짜), fdd.js의 120/180일.
고친 뒤에는 build.py의 DAY를 확인한 날로 바꿉니다.
