#!/usr/bin/env python3
"""브랜드 이름을 지팍스 오르빗(GIPAX ORBIT)으로 맞춘다. 2026-12-31 대표 지시.
쓰는 법: python3 ops/orbit/apply.py [--check] [--undo] [폴더 ...]
바꾸는 곳: 화면 제목, 메뉴, 위쪽 띠, 만든 곳 표시, 나라별 홈 이름, 만드는 프로그램 안의 같은 글.
그대로 두는 곳: 사업자 정보와 계약, 약관의 상호 '지팍스(GIPAX)'(등록된 상호), 결제 화면 pay/(토스 심사 이름과 같아야 함), 자기 로고가 있는 GIPAX PRO, AI, DUB, MUSIC, 500 HOME.
되돌리기: --undo 로 글을 되돌리고, 로고 파일과 ops/total 은 git checkout 243d92c0 -- 로 꺼낸다."""
import re,os,sys
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
X=('.html','.js','.mjs','.json','.webmanifest','.txt','.py','.tpl','.xml','.css')
SKIP=('pay/','ops/toss','ops/formmall','ops/orbit','brand/orbit','ops/paycheck','ops/pricing','.git/','node_modules','CLAUDE.md','total/say/','ops/total/say.json')
NX=r'(?! ?오르빗| ?ORBIT)'
CN='Singapore|United States|Schweiz|Suisse|Svizzera|Canada|India(?!n)|Deutschland|France|Italia|Việt Nam|España|Indonesia|Brasil|South Africa|Australia|United Kingdom|Dubai|México|日本|台灣|香港|中国|ประเทศไทย|UAE|New Zealand|Malaysia|Philippines|Japan|Österreich|Nederland|Portugal'
JO=[('로','으로'),('가','이'),('는','은'),('를','을'),('와','과')]
IMG='<img src="https://www.gipax.kr/brand/orbit/mark-small-white.svg" alt="" width="26" height="26" style="display:inline-block;width:26px;height:26px;margin:-5px 5px -5px 1px;vertical-align:middle">'
BD='<img src="https://www.gipax.kr/brand/orbit/badge.svg" alt="" width="26" height="26" style="display:inline-block;width:26px;height:26px;margin:-5px 7px -5px 0;vertical-align:middle">'
RU=[(r'GIPAX[ -]TOTAL','GIPAX ORBIT'),
(r'GIPAX 지팍스'+NX,'GIPAX ORBIT 지팍스 오르빗'),(r'GIP 지팍스(?=")','GIP 지팍스 오르빗'),
(r'앱 인 지팍스'+NX,'앱 인 지팍스 오르빗'),
(r'((?:\||—|·) )지팍스(?=\s*(?:</title>|"|\'|`|\\"|$))',r'\1지팍스 오르빗'),
(r'((?:\||—) )GIPAX(?=\s*(?:</title>|"|\'))',r'\1GIPAX ORBIT'),
(r'>지팍스(?=</a>)','>지팍스 오르빗'),(r'("name": ?")지팍스(?=", ?"item")',r'\1지팍스 오르빗'),
(r'지팍스\(GIPAX\)가 만든','지팍스 오르빗(GIPAX ORBIT)이 만든'),
(r'지팍스로 이동','지팍스 오르빗으로 이동'),(r'지팍스가 만든','지팍스 오르빗이 만든'),(r'지팍스가 만들었습니다','지팍스 오르빗이 만들었습니다'),(r'지팍스가 만드는','지팍스 오르빗이 만드는'),
(r'지팍스에서(?= (?:핀게임|보조|일손덜기|빚|경제투데이|맡김|바로앱|정책자금|큐렌즈|주식도장|헬로법|중소기업|나홀로사장|통합|용돈학교|데일리머니|뉴스엔진|인텔코어|마이이북))','지팍스 오르빗에서'),
(r'지팍스(?=의 다른 홈| (?:\d+|\{[^}]*\}|&\d+)홈| 전체 홈| 첫 화면| 상품 안내| 종합 지주| 대표 홈| 온톨로지| 마크| 불편 해소| 창구<| 홈<| AI 음원| 스토리)','지팍스 오르빗'),
(r'숫자로 보는 지팍스'+NX,'숫자로 보는 지팍스 오르빗'),
(r'(<a href="/in/">)(?=앱 인 지팍스 오르빗</a>)',r'\1'+BD),(r'(<p>)(?=지팍스 오르빗(?:\(GIPAX ORBIT\))?이 만든)',r'\1'+BD),
(r'(src="|href=")((?:https://www\.gipax\.kr)?/(?:gipax-(?:h|mark|ci)(?:-w)?\.svg|gipax-ci-(?:192|512)\.png|icon-(?:192|512)\.png|total/ci/logo[a-z-]*\.svg))(?=")',r'\1\2?v=2'),
(r'GIPAX에 모두 모았다','GIPAX ORBIT에 모두 모았다'),
(r'(<b style="color:#ffd23f">서식 \+ 양식 \+ 비법 \+ 민원 해결책</b>, )(?=GIPAX ORBIT에)',r'\1'+IMG),
(r'GIPAX(?= \d+개국| \{\w+\}개국| \+</| \d+</a>| GOODS| Super App)','GIPAX ORBIT'),
(r'GIPAX(?= (?:24|200)(?:[ <"\']|$)| \d+개 홈| 홈 500곳)','GIPAX ORBIT'),(r'APP IN GIPAX'+NX,'APP IN GIPAX ORBIT'),(r'GIPAX<br>TOTAL','GIPAX<br>ORBIT'),
(r'GIPAX(?= (?:'+CN+r'))','GIPAX ORBIT'),
(r'((?:More from|Mehr von|Thêm từ|Más de|Découvrir|更多|Altro da|المزيد من|ดูเพิ่มจาก|Mais da|Selengkapnya dari|Lainnya dari) )GIPAX'+NX,r'\1GIPAX ORBIT'),
(r'([>"])GIPAX(?=(?:の|에서|</a>|</b>|</strong>))',r'\1GIPAX ORBIT')]
RU=[(re.compile(a,re.M),b) for a,b in RU]
UN=[(re.compile(a),b) for a,b in [(re.escape(IMG),''),(re.escape(BD),''),('지팍스 오르빗\\(GIPAX ORBIT\\)이 만든','지팍스(GIPAX)가 만든'),*[(f'지팍스 오르빗{b}(?![가-힣])','지팍스'+a) for a,b in JO],('지팍스 오르빗이 (만[든드들])',r'지팍스가 \1'),('지팍스 오르빗','지팍스'),('GIPAX ORBIT','GIPAX')]]
def go(roots,undo=0,chk=0):
    import collections;n=0;C=collections.Counter()
    for r in roots:
        for d,ds,fs in os.walk(r):
            ds[:]=[x for x in ds if x not in('.git','node_modules','__pycache__')]
            for f in fs:
                p=d+'/'+f;q=os.path.relpath(p,r)
                if not f.endswith(X) or q.startswith(SKIP) or q in SKIP or '.min.' in f:continue
                try:s=open(p,encoding='utf8',newline='').read()
                except Exception:continue
                if '지팍스' not in s and 'GIPAX' not in s:continue
                z=s
                for i,(a,b) in enumerate(UN if undo else RU):
                    z,k=a.subn(b,z);C[a.pattern[:40]]+=k
                if z!=s:
                    n+=1
                    if not chk:open(p,'w',encoding='utf8',newline='').write(z)
    return n,C
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x[:2]!='--'];n,C=go(a or [R],'--undo' in sys.argv,'--check' in sys.argv)
    print('오르빗 이름','남은' if '--check' in sys.argv else '바꾼','파일',n)
    if '-v' in sys.argv or '--check' in sys.argv:print(C.most_common())
