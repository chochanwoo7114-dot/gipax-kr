#!/usr/bin/env python3
"""모든 홈의 판매자와 운영자 표시를 국회일보사(대표 조찬우)로 맞춘다. 2027-01-01 대표 지시.
  python3 ops/seller/apply.py [저장소 폴더 ...] [--check]
여러 번 돌려도 결과가 같다. 브랜드 이름(지팍스 오르빗 등)은 바꾸지 않는다.
국회일보사의 통신판매업 신고번호를 받으면 MAILNO 에 적고 다시 돌린다. 남의 신고번호는 쓰지 않는다."""
import re,os,sys
MAILNO=''   # 예: '제2027-서울강남-00000호'
NAME,CEO,BIZ='국회일보사','조찬우','868-15-02223'
ADDR='강남대로92길 31, 6층 6107호';MAIL='chochanwoo7114@gmail.com'
OLDC='조'+'광진';OLDB='882-01-'+'04477';OLDN='2026-서울강남-'+'07366'
T=r'(?:\s|<[^<>]*>|\*\*)*'                    # 태그와 빈칸
ROLE=r'(?:판매·운영|판매·계약|판매와 운영|상품 판매|판매자|판매처|판매|운영자|운영사|운영|상호|공급자)'
R=[(re.compile(a),b) for a,b in [
 # 통신판매업 신고번호: 지팍스 것이므로 뺀다
 (r'\s*(?:[·,.]|<br ?/?>|\\n)?\s*(?:<b>)?통신판매업(?:</b>)? ?신고(?:번호|)?(?:</b>)?:? ?제?'+OLDN+'호?',''),
 (r'[,.]? ?[Mm]ail-order (?:business report no\.|registration) 2026-(?:서울강남|Seoul Gangnam)-07366',''),
 (r"(mailOrderNo ?: ?)(['\"])제?"+OLDN+r"호?\2",r'\1\2\2'),
 # 이름
 (r'GIPAX \(지팍스\), CEO '+OLDC,'Assembly Daily News (국회일보사), CEO Cho Chan Woo'),
 (r'지팍스\(GIPAX\)\((?='+T+r'대표)',NAME+'('),
 (r'지팍스\((?:GIPAX, )?(?='+T+r'대표자?'+T+OLDC+')',NAME+'('),
 (r'지팍스\(GIPAX, ?'+OLDB,NAME+'('+BIZ),
 (r'지팍스(?:\(GIPAX\))?(?=(?:\s|<[^<>]*>|[,·:]|\*\*)*대표자?(?:\s|<[^<>]*>|:)*'+OLDC+')',NAME),
 (r'(상호'+T+r')지팍스\(GIPAX\)',r'\1'+NAME),
 (r'((?<![가-힣])'+ROLE+r'(?::|'+T+r')*)지팍스(?:\(GIPAX\))?(?! ?(?:오르빗|결제 센터|홈|앱|창구))',r'\1'+NAME),
 (r'지팍스(?:\(GIPAX\))?(?=(?:\s|<[^<>]*>|[,·:])*사업자등록번호'+T+OLDB+')',NAME),
 (r'represented by Cho Kwang Jin','represented by Cho Chan Woo'),
 (OLDC+r'\(지팍스 대표\)',CEO+'(국회일보사 대표)'),
 (OLDC+r'(?! 대표 계정)',CEO),
 (OLDB,BIZ),
 # 주소와 메일
 (r'봉은사로 317,? ?(?:아모제논현빌딩 )?2층 2426호(?: ?\((?:논현동, )?아모제논현빌딩\))?',ADDR),
 (r'2F 2426, 317 Bongeunsa-ro','6F 6107, 31 Gangnam-daero 92-gil'),
 (r'kjcho6024@(?:hanmail\.net|gmail\.com)',MAIL),
 # 둘로 나눠 적던 글
 (r'((?:개인정보 처리를|운영과) ?[^.<]{0,40}국회일보사\(대표 조찬우\)(?:</b>)?가 맡습니다\.) 접수 메일 확인과 회신은 국회일보사에 맡깁니다\.',r'\1'),
 (r'\s*(?:·|<br ?/?>)\s*(?:홍보|콘텐츠) 협력 국회일보사(?![가-힣(])',''),
 (r'책 출판 국회일보사\(출판사 신고 (제2026-000457호)\)',r'출판사 신고 \1'),
 (r'(?:홍보|콘텐츠) 협력 국회일보사\(데일리머니·경제투데이\)(?: · )?',''),
 (r'(일괄 처리합니다)\(2026-12-15 일원화\)',r'\1'),
 (r' · 통신판매업 신고 (?:진행|준비) 중(?:\([^()<>]*\))?(?= ·|<)',''),
 (r', 지팍스 통신판매업 신고\(강남구청\)',''),
 (r'2026년 12월 26일부터 시행합니다\. 이날부터 (?=홈페이지 운영과 개인정보 처리를 국회일보사)','2027년 1월 1일부터 시행합니다. 이날부터 '),
 (r' · 판매·결제 대행 지팍스',''),
 (r'Operated by GIPAX','Operated by Assembly Daily News'),(r'Sold and run by GIPAX,','Sold and run by Assembly Daily News,'),
 (r' ?지팍스는 소프트웨어사업자 신고를 마쳤습니다\.',''),(r', 소프트웨어사업자 신고(?=<br>|\.)',''),(r'확정하고, 소프트웨어사업자 신고 확인서를 함께 드립니다','확정합니다'),
 # 약관의 회사, 운영 주체를 말하는 문장
 (r'지팍스\(GIPAX\)\(이하',NAME+'(이하'),(r'지팍스\(GIPAX, 이하',NAME+'(이하'),
 (r'지팍스(?:\(GIPAX\))?[가이](?= (?:서울에서 |직접 |함께 )?운영(?:하는|합니다|하며|하고)| 모든 홈을 만들고 운영| 만들고 운영)',NAME+'가'),
 (r'지팍스\(GIPAX\) 운영\(민간\)',NAME+' 운영(민간)'),(r'GIP\(지팍스 운영\)','GIP('+NAME+' 운영)'),
 (r'(운영&lt;/b&gt;)지팍스\(GIPAX\)',r'\1'+NAME),
 (r'((?:파는 곳|공급하는 곳|공급 업체)(?::|</?\w+[^<>]*>|\s)*)지팍스(?:\(GIPAX\))?(?=,)',r'\1'+NAME),
 (r'운영 국회일보사 · 판매 대행 지팍스\(GIPAX\)','판매·운영 국회일보사'),
 (r'지팍스(?:\(GIPAX\))? 출판사 등록\(제2026-000457호\)',NAME+' 출판사 등록(제2026-000457호)'),
 (r'지팍스와 자문 계약',NAME+'와 자문 계약'),(r'지팍스는 개인사업자라',NAME+'는 개인사업자라'),
 (r'지팍스는 데일리머니와 경제투데이를 함께 운영하는 GIP의 계열 회사입니다','이 홈을 운영하는 국회일보사는 데일리머니와 경제투데이도 함께 운영합니다'),
 # 외국어 화면의 운영자
 (r'((?:[Rr]un|[Oo]perated) by |Betrieben von |Operado (?:por|pela) |運営 |运营 )GIPAX(?! ORBIT)(?:\(지팍스\)| \(지팍스\))?',r'\1Assembly Daily News'),
 (r'GIPAX(?=が運営|运营)','Assembly Daily News'),
 (r'(data-t="(?:frame\.)?run">[^<]*?)GIPAX(?! ORBIT)',r'\1Assembly Daily News'),
 (r'("frame\.run": ?"[^"]*?)GIPAX(?! ORBIT)',r'\1Assembly Daily News'),
 (r'판매 국회일보사( 868-15-02223)?, 운영 국회일보사(?: 868-15-02223)?',r'판매와 운영 국회일보사\1'),
 (r'(국회일보사, 대표 조찬우)\. 운영 국회일보사, 대표 조찬우(?![가-힣,])',r'\1'),
 (r'国会日报社与Assembly Daily News','国会日报社（Assembly Daily News）'),
 (r'운영은 국회일보사, 판매는 지팍스입니다','운영과 판매 모두 국회일보사가 맡습니다'),
 (r'(판매·결제·환불은 |판매와 결제, 환불은 |환불은 )지팍스(?:\(GIPAX\))?(?=가|는| 한)',r'\1'+NAME),
]]
SKIPD={'.git','node_modules','pending'};EXT=('.html','.js','.mjs','.py','.json','.jsonld','.txt','.md','.ts','.gs','.xml','.css','.svg','.csv','.tsv','.yml')
KEEP=('ops/seller/apply.py','ops/gate/gate.py','ops/gate/test.py','ops/mailorder_no.py','ops/kdp-studio/README.md','CLAUDE.md')
Q=re.compile(r'지팍스|GIPAX|'+OLDC+'|'+OLDB+'|07366|봉은사로|kjcho|Kwang')
def fix(s):
    for a,b in R:s=a.sub(b,s)
    if MAILNO:s=re.sub('사업자등록번호 '+BIZ+'(?!.{0,12}통신판매업)','사업자등록번호 '+BIZ+', 통신판매업 신고번호 '+MAILNO,s)
    return s
def doc(p,w):
    """워드, 엑셀 속 글. 바뀌면 True"""
    import zipfile,io
    try:z=zipfile.ZipFile(p)
    except zipfile.BadZipFile:return False
    ch=False;o=io.BytesIO()
    with zipfile.ZipFile(o,'w',zipfile.ZIP_DEFLATED) as n:
        for i in z.infolist():
            b=z.read(i)
            if i.filename.endswith(('.xml','.txt','.html','.csv','.md')):
                t=b.decode('utf8','surrogateescape');u=re.sub(r'&#(\d{5});',lambda m:chr(int(m[1])),t)
                if Q.search(u):
                    v=fix(u)
                    if v!=u:b=v.encode('utf8','surrogateescape');ch=True
            n.writestr(i,b)
    if ch and w:open(p,'wb').write(o.getvalue())
    return ch
def run(root,w):
    n=t=0;left=[]
    for d,ds,fs in os.walk(root):
        ds[:]=[x for x in ds if x not in SKIPD]
        for f in fs:
            p=os.path.join(d,f)
            if f.endswith(('.docx','.xlsx','.pptx','.hwpx','.zip')):
                t+=1;n+=doc(p,w);continue
            if not f.endswith(EXT) or p.endswith(KEEP):continue
            s=open(p,encoding='utf8',errors='surrogateescape',newline='').read()
            if not Q.search(s):continue
            t+=1;z=fix(s)
            if z!=s:
                n+=1
                if w:open(p,'w',encoding='utf8',errors='surrogateescape',newline='').write(z)
            if re.search(OLDC+'|'+OLDB+'|07366|봉은사로|kjcho|Kwang Jin',z):left.append(p)
    return t,n,left
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x[:2]!='--'] or [os.path.abspath(os.path.dirname(__file__)+'/../..')]
    w='--check' not in sys.argv;bad=0
    for r in a:
        t,n,l=run(r,w);bad+=len(l)+(0 if w else n)
        print(os.path.basename(r.rstrip('/')),'본 파일',t,'고친' if w else '고칠',n,'옛 표기 남음',len(l),l[:25])
    sys.exit(1 if bad and not w else 0)
