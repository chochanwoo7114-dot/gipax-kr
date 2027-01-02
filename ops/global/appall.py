#!/usr/bin/env python3
"""가입 없이 바로 쓰는 앱 전체 목록 → global/all-apps.json, 그림 마크 → global/app-marks.svg (2026-12-27 대표 지시: 만든 앱 모두 + 더 보기). 실제 파일이 있는 것만 싣는다. build.py 가 부른다."""
import json,os,re,html,glob
G=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));B=os.path.join(os.path.dirname(G),'baroapp-kr')
def J(p):return json.load(open(G+'/'+p,encoding='utf8'))
def page(u):
    s=open(G+u+'index.html',encoding='utf8').read(60000);c=lambda x:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',x))).strip()
    t=c(re.search(r'<title>(.*?)</title>',s,re.S)[1]);t=re.split(r' \| | — | · |: ',t)[0];d=re.search(r'<meta name="description" content="([^"]*)"',s);d=c(d[1]) if d else ''
    t=t.replace(' 해소 방법','').replace('·',', ')
    if re.match(r'/(salim|jip)/\d',u):  # 설명 자리에 이름만 있는 앱은 화면의 '무엇을 푸는 앱인가' 문장을 쓴다
        m=re.search(r'</h1>\s*<p[^>]*>(.*?)</p>',s,re.S);d=c(m[1]) if m else d
    elif u.startswith('/relief/'):m=re.search(r'\. (.+?) 분야의',d);d=(m[1].replace('·',', ') if m else '생활')+' 분야, 해소 방법 10가지와 바로 쓰는 도구'
    elif u.startswith('/teum/'):d=re.split(' — ',d,maxsplit=1)[-1]
    d=re.split(r'(?<=[.!?。])\s',d)[0].rstrip('.').replace(' · ',', ').replace('·',', ').replace(' — ',', ')
    return t,d
def dirs(p,num=0):
    a=[x for x in glob.glob(G+p+'*/index.html')];a=['/'+os.path.relpath(os.path.dirname(x),G)+'/' for x in a];k=lambda u:[int(n) for n in re.findall(r'\d+',u)] or [0];return sorted(a,key=(lambda u:(k(u),u)))
# 회사와 가게가 쓰는 도구로 된 홈
CO='matgimai/do calldesk/chatbot boss cashflow invoice refi bizcredit tax docvault spend contract payslip minwage annual severance week52 baddon subcontract entrust onepage jodal export regulars reorder logistics stock together fx usedmachine unitcost margin energy max100 shift safety duty100 foreign rulekeep cert100 grantdue adproof mailorder withdraw noshow onboard halfday hire landlord proof pdfxl say pastquote visit desk ease perks claimask clinicnote wagesplit stylistpay origin memberproof vendorqa napum agm fdd monthly oneday intro subpack safepack supplier memberhr memberforms campus library forms hellawyer jeonse leasecheck precheck vacancy rbf ewa bugcatch insa nori townguide newcomer elderguide parentcare staffguide shopaid memberaid'.split()
def groups():
    s=open(G+'/ops/in_build.py',encoding='utf8').read();A=eval(s[s.index('A=[')+2:s.index('\nGR=')],{})
    R=[('생활',[(f'/in/{a[0]}/',a[1],a[2]) for a in A])]
    b=json.load(open(B+'/data/apps.json',encoding='utf8'))['apps'];F={'finance':'돈 공부','ai':'AI와 글','biz':'장사와 일','media':'사진과 영상'}
    for k,n in F.items():R.append((n,[('https://baroapp.kr'+x['path'],x['name'],x['tagline']) for x in b if x['cat']==k and os.path.isfile(B+x['path']+'index.html')]))
    P=lambda us:[(u,*page(u)) for u in us]
    R.append(('회사와 가게',P([f'/{x}/' for x in CO if os.path.isfile(f'{G}/{x}/index.html')])))
    R[-1][1].extend(P([u for u in dirs('/bigday/') if u not in('/bigday/who/','/bigday/world/')]))
    q=J('ops/sme/apps.json');R.append(('회사 실무',[(f"/sme/{x['id']}/",x['n'],x['h']) for x in q['common']]));R.append(('공장',[(f"/sme/{x['id']}/",x['n'],x['h']) for v in q['ind'].values() for x in v]))
    R.append(('회사 AI',P([u for u in dirs('/aikit/') if u.split('/')[2] not in('lib','make','buy')])))
    R.append(('우리 동네',P(dirs('/city/r/'))));R.append(('관공서 업무',P(dirs('/city/g/'))))
    R.append(('대학생',[(f"/univ/{x['id']}/",x['n'],x['h']) for x in J('ops/univ/apps.json') if x['k']!='a']));R.append(('대학 행정',[(f"/univ/{x['id']}/",x['n'],x['h']) for x in J('ops/univ/apps.json') if x['k']=='a']))
    R.append(('도서관',[(f"/libapp/{x['id']}/",x['n'],x['h']) for x in J('ops/libapp/apps.json')]))
    R.append(('집안일',P(dirs('/salim/'))));R.append(('집과 이웃',P(dirs('/jip/'))))
    R.append(('외국어',P(sorted('/'+os.path.relpath(os.path.dirname(x),G)+'/' for x in glob.glob(G+'/local/*/*/index.html') if not x.endswith('/apps/index.html')))))
    R.append(('기관 거래',P(dirs('/agency/*-*'.replace('*-*','')) if 0 else sorted('/'+os.path.relpath(os.path.dirname(x),G)+'/' for x in glob.glob(G+'/agency/*-*/index.html')))))
    R.append(('불편 해소',P(sorted(dirs('/relief/h-'),key=lambda u:int(re.findall(r'\d+',u)[0])))));R.append(('생활 안내',P([u for u in dirs('/teum/') if re.search(r'/\d+/$',u)])))
    T10=J('ops/trade10/apps.json');BL={'rcon','coatday','tilejoint','elecwork','pipeway'}  # 현장과 공장 도구 100
    R.append(('건설 현장',[(f'/{x[1]}/{x[2]}/',x[3],x[4]) for x in T10 if x[1] in BL]));R.append(('제조 공장',[(f'/{x[1]}/{x[2]}/',x[3],x[4]) for x in T10 if x[1] not in BL]))
    R.append(('금융과 돈 걱정',[(f'/{x[1]}/{x[2]}/',x[3],x[4]) for x in J('ops/fin10/apps.json')]))
    R.append(('게임',[tuple(x) for x in J('ops/hanpan/apps.json')]))
    R.append(('새로 만든 앱',[(f"/in/t/{x['id']}/",x['n'],x['h']) for x in J('ops/need/apps.json')]))
    V1=J('ops/app1000/apps.json')
    for q,(n,_,_) in enumerate(IN):R.append((n,[(f'/app1000/{x[0]}/',x[1],x[2]) for x in V1 if x[3]=='abcdefghij'[q]]))
    seen=set();O=[]
    for n,a in R:
        a=[x for x in a if x[0] not in seen and not seen.add(x[0]) and (x[0].startswith('http') or os.path.isfile(G+x[0]+'index.html'))];O.append((n,a))
    return O
# 갈래마다 색과 기본 그림, 이름에 든 낱말로 그림을 고른다
GC={'생활':'#1546d8','돈 공부':'#0a6b4f','AI와 글':'#5b2fa8','장사와 일':'#a0430a','사진과 영상':'#a31f52','회사와 가게':'#1c4f8f','회사 실무':'#22577a','공장':'#4a4e57','회사 AI':'#4b2fa8','우리 동네':'#0b7a4b','관공서 업무':'#2f3f8f','대학생':'#b3123a','대학 행정':'#7a1f3c','도서관':'#7a4a12','집안일':'#b04a00','집과 이웃':'#2f5d50','외국어':'#0a5f8a','기관 거래':'#53406e','불편 해소':'#8a2b1c','생활 안내':'#1c6470','새로 만든 앱':'#14213d','건설 현장':'#1b2733','제조 공장':'#3d6478','게임':'#8a2447','금융과 돈 걱정':'#1a5a6b'}
GI=dict(zip(GC,'smartphone piggy-bank sparkles briefcase-business image store clipboard-list factory bot map-pin landmark graduation-cap building-2 book-open house users languages handshake hand-heart notebook-pen sparkles wrench factory sparkles piggy-bank'.split()))
# 혁신 앱 1,000 (ops/app1000): 분야마다 100개
IN=[('혁신 생활 불편', '#a12a5e', 'megaphone'), ('혁신 시간과 경비', '#8a5200', 'clock'), ('혁신 행정 간소화', '#3f6b10', 'file-pen-line'), ('혁신 행정 일원화', '#0a6a5e', 'handshake'), ('혁신 명령판', '#115a9c', 'megaphone'), ('혁신 위기 대응', '#c1270f', 'flame'), ('혁신 복지 혜택', '#2b4fb3', 'hand-heart'), ('혁신 공기업', '#4a5560', 'building-2'), ('혁신 협회와 조합', '#7a4a2b', 'users'), ('혁신 대학 업무', '#1f3f66', 'graduation-cap')]
for _n,_c,_i in IN:GC[_n]=_c;GI[_n]=_i
KW=[('AI|인공지능|챗GPT|프롬프트','sparkles'),('계산|비용|요금|값|얼마|cost|Cost','calculator'),('달력|날짜|기한|며칠|언제|알림|일정|계획|시간표|D-','calendar-days'),('점검|체크|확인|준비','list-checks'),('찾기|찾는|고르기|읽기|비교','search'),('메일|답장|편지','mail'),('문자|대화|통화|전화|상담|묻','phone'),('영수|장부|세금|부가세|소득세|receipt|Bill','receipt-text'),('대출|이자|금리|저축|적금|예금|연금|복리|통장|카드','piggy-bank'),('월급|급여|임금|알바비|수당|퇴직','banknote'),('글|서류|신청서|계약서|안내문|편지|보고|공문|기록|일지|노트|Letter|letter','file-pen-line'),
('병원|진료|건강|약국|약값|복약|아플|치료','stethoscope'),('아기|아이|육아|임신|어린이','baby'),('강아지|고양이|반려','dog'),('밥|식비|장보기|식재료|음식|요리|김장|냉장고','utensils'),('옷|빨래|세탁','shirt'),('쓰레기|분리|버리','trash-2'),('주차|운전|자동차|차량|교통|사고','car'),('배송|택배|물류|창고|재고|포장','package'),('여행|비행|항공|해외','plane'),('버스|지하철|통근|출퇴근','bus'),('영상|쇼츠|콘티|유튜브','video'),('사진|이미지|썸네일','image'),('음악|노래|소리','music'),('비밀번호|보안|해킹|개인정보','lock-keyhole'),('안전|위험|재해|보호구','shield-check'),('불이|화재|소방','flame'),('전기|에너지|전력','zap'),('물이|물 |수도|누수|침수|비 오','droplets'),('눈길|눈 |한파|빙판|겨울|동파','snowflake'),('더위|온도|폭염','thermometer'),('집|전세|월세|방|이사|보증금|임대','house'),('용접|금형|절삭|기계|프레스|공구|설비|드릴|나사','wrench'),('농사|농지|농촌|농업|밭|논|작물','leaf'),('소송|법률|법원|재판|이의|고소','gavel'),('돈|자금|예산|원가|이익|매출|납품단가','coins'),('책|독서|공부|시험|과제|학점','book-open'),('면접|자기소개|이력서|채용|직원|신입','user-round'),('홍보|광고|마케팅|보도자료','megaphone'),('쿠폰|할인|단골','tag'),('무게|중량|톤','weight'),('섞|농도|희석|약품|화학','flask-conical'),('통계|그래프|평균|비율|수율','chart-column'),('회의|모임|동아리|총회|이웃','users'),('선물|경조|생일|축하','gift'),('장례|이별|상속|임종','flower-2'),('어르신|돌봄|요양|부모','hand-heart'),('장애','accessibility'),('외국인|비자|체류|번역|외국어','globe'),('시간|타이머|속도','clock')]
LU=os.path.join(os.path.dirname(os.path.abspath(__file__)),'marks')  # lucide-static (ISC)
def icon(g,n,d):
    for k,i in KW:
        if re.search(k,n):return i
    for k,i in KW[4:]:
        if g not in('불편 해소','생활 안내') and re.search(k,d):return i
    return GI[g]
def build():
    g=groups();I=sorted({GI[n] for n,_ in g}|{i for _,i in KW});O=[[n,GC[n],[[x[1],x[2],x[0],I.index(icon(*((n,)+x[1:])))] for x in a]] for n,a in g]
    try:PV={x[2]:x[4] for z in J('global/all-apps.json')['g'] for x in z[2] if len(x)>4}
    except Exception:PV={}
    for z in O:z[2]=[x+([PV[x[2]]] if x[2] in PV else []) for x in z[2]]  # 값은 ops/appprice/build.py 가 정한다. 새 앱을 넣은 뒤 그 프로그램을 돌린다
    json.dump(dict(i=I,g=O),open(G+'/global/all-apps.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    sy=''
    for i in I:
        t=re.sub(r'<!--.*?-->','',open(f'{LU}/{i}.svg',encoding='utf8').read(),flags=re.S);sy+=f'<symbol id="{i}" viewBox="0 0 24 24">'+re.sub(r'\s+',' ',t[t.index('>')+1:t.rindex('</svg>')]).strip()+'</symbol>'
    open(G+'/global/app-marks.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg"><!-- lucide-static, ISC -->'+sy+'</svg>')
    return [(n,len(a)) for n,a in g]
if __name__=='__main__':
    r=build();print(sum(x[1] for x in r),r)
