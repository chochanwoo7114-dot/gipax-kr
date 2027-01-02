#!/usr/bin/env python3
"""자동 작업이 부르는 남의 프로그램을 이름표(v4)가 아니라 정해진 판(40자리 번호)으로 묶는다. 이름표는 남이 바꿔치기할 수 있다.
python3 ops/shield/pin.py [저장소 폴더…]. 판을 올릴 때는 아래 표를 공식 저장소의 번호로 고친다(석 달마다)."""
import re,sys,glob,os
P={'actions/checkout':('11d5960a326750d5838078e36cf38b85af677262','v4'),'actions/download-artifact':('d3f86a106a0bac45b974a628896c90dbdf5c8093','v4'),'actions/setup-java':('cf277c60eb25467037889841efdb72551f06f6c3','v4'),'actions/setup-node':('49933ea5288caeca8642d1e84afbd3f7d6820020','v4'),'actions/upload-artifact':('ea165f8d65b6e75b540449e92b4886f43607fa02','v4'),'gradle/actions/setup-gradle':('ed408507eac070d1f99cc633dbcf757c94c7933a','v4'),'actions/setup-python':('a26af69be951a213d495a4c3e4e4022e16d87065','v5')}
for d in sys.argv[1:] or ['.']:
    for f in glob.glob(d+'/.github/workflows/*.yml'):
        s=open(f,encoding='utf8').read();t=re.sub(r'uses: *([\w./-]+)@(v[\w.]+)(?![^\n]*#)',lambda m:f'uses: {m[1]}@{P[m[1]][0]} # {P[m[1]][1]}' if m[1] in P else m[0],s)
        if t!=s:open(f,'w',encoding='utf8').write(t)
        for m in re.finditer(r'uses: *([\w./-]+@(?![0-9a-f]{40})\S+)',t):print('묶지 못함',f,m[1])
print('묶기 끝')
