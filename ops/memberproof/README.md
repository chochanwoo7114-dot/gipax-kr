# 회원사 확인창 만드는 법
`python3 ops/memberproof/build.py` (그림까지는 `--art`). 움직임은 app.src.js, 공통 기능은 ops/press5/kit.js, 접수는 ops/trio/send.js.
내려받는 화면은 app.src.js 의 page() 가 만들며, 확인 함수(norm, st, card, find)를 그대로 옮겨 씁니다. 함수 이름을 바꾸면 page() 도 함께 고칩니다.
