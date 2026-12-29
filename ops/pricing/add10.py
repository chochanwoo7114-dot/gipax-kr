#!/usr/bin/env python3
"""홈 화면 값 표에는 있는데 상품 코드가 없던 상품에 코드를 주고(200/find.json), 표의 값을 부가세 포함으로 바꾼다. 다시 돌려도 결과가 같다.
한 번 바꾼 화면은 section 에 data-vat="in" 을 적어 다시 곱하지 않는다. 맞춤 점검표는 10,000원(부가세 포함)으로 맞춘다(값 정책 4)."""
import json,re,os
from bs4 import BeautifulSoup
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/';F=R+'200/find.json';j=json.load(open(F,encoding='utf8'));P=j['p']
t=open(R+'200/index.html',encoding='utf8').read();H=json.JSONDecoder().raw_decode(t[t.index('H=[[')+2:])[0];N=lambda s:re.sub(r'\W','',s)
HOMES=dict(contract=128,payslip=129,annual=130,minwage=131,week52=132,severance=133,entrust=134,subcontract=135,onboard=136,stylistpay=137,mailorder=138,withdraw=139,adproof=140,origin=141,grantdue=23,reorder=70,docvault=71,regulars=103,noshow=104,onepage=107,campus=193,intro=106,earn=108,campaign=105)
REN={('onboard','면접 점수표'):'면접 점수표 서식',('intro','글 다듬기'):None,('intro','소개 한 벌'):None,('campaign','채널 소개서'):None,('campus','1만 원 상품: 서식 1종 골라 맞춤 세팅'):'학교 서식 1종 맞춤 세팅',('earn','월 연재 4편'):'가게 이야기 영상 월 연재 4편',('intro','영어 한 벌 더하기'):'회사 소개 영어 한 벌',('intro','매달 관리'):'회사 소개 매달 고치기(1개월)',('intro','소개 문구 확인 서식'):'회사 소개 문구 확인 서식',('entrust','처리방침 위탁 부분 문구'):None and '',}
REN={k:v for k,v in REN.items() if v!=''}
def desc(n,home):
    if '1개월' in n or '월 연재' in n:return f'한 달 동안 챙겨 드립니다. 자동으로 다시 결제되지 않습니다. {home}과 함께 씁니다' if (ord(home[-1])-44032)%28 else f'한 달 동안 챙겨 드립니다. 자동으로 다시 결제되지 않습니다. {home}와 함께 씁니다'
    k='숫자를 넣으면 셈이 되는 엑셀 파일' if '엑셀' in n or re.search('계산표|대장|장부',n) else '그대로 붙여 쓰는 문구 모음' if re.search('문구|문자|안내 글|답장|인사말|메일|질문',n) else '우리 일에 맞춰 만들어 드리는 상품' if re.search('맞춤|세팅|다듬기|영어 한 벌',n) else '인쇄해서 쓰는 디자인 파일' if re.search('디자인|포스터|표시판',n) else '내려받아 우리 일에 맞게 고쳐 쓰는 서식 파일'
    return f'{n}. {k}입니다. {home} 화면에서 무료로 먼저 해 보세요'
code={p[0]:p for p in P};name={(p[4],N(p[1])):p for p in P};allN={N(p[1]) for p in P};add=0;pg=0
for d,h in HOMES.items():
    f=R+d+'/index.html';s=open(f,encoding='utf8').read();i=s.index('id="price"');i=s.rindex('<section',0,i);e=s.index('</section>',i);sec=s[i:e];home=H[h-1][0];pre=d.upper();done='data-vat="in"' in sec
    for tr in re.findall(r'<tr>.*?</tr>',sec,re.S):
        td=re.findall(r'<td[^>]*>(.*?)</td>',tr,re.S)
        if len(td)<2:continue
        nm=BeautifulSoup(td[0],'html.parser');nm=(nm.find('b') or nm).get_text(' ',strip=True);m=re.search(r'([\d,]{4,})원',td[1])
        if not m:continue
        w=int(m[1].replace(',',''));inc=w if done else round(w*1.1)
        if (d,nm) in REN:
            if REN[d,nm] is None:continue
            nm=REN[d,nm]
        if (h,N(nm)) in name:continue
        assert N(nm) not in allN,(d,nm)
        k=max([int(c.split('-')[1]) for c in code if re.fullmatch(pre+r'-\d+',c)]+[0])+1;c=f'{pre}-{k}'
        r=[c,nm,desc(nm,home),inc,h,f'/{d}/#price'];P.append(r);code[c]=r;name[h,N(nm)]=r;allN.add(N(nm));add+=1
    for c,p in code.items():   # 맞춤 점검표는 1만 원
        if c.startswith(pre+'-') and p[1].endswith('맞춤 점검표'):p[3]=10000
    if not done:
        def row(m):
            tr=m[0];one='맞춤 점검표' in tr
            return re.sub(r'([\d,]{4,})원',lambda q:q[0] if one else f"{round(int(q[1].replace(',',''))*1.1):,}원",tr)
        sec2=re.sub(r'<tr>.*?</tr>',row,sec,flags=re.S).replace('부가세 별도','부가세 포함').replace('<section','<section data-vat="in"',1)
        if '부가세 포함' not in sec2:sec2=sec2.replace('<th scope="col">가격</th>','<th scope="col">가격(부가세 포함)</th>')
        s=s[:i]+sec2+s[e:];open(f,'w',encoding='utf8').write(s);pg+=1
        r=[x for x in re.findall(r'.{30}부가세 별도.{20}',s)];print(d,'남은 별도',r[:3]) if r else None
for p in P:
    if p[0]=='BIZ-02':p[1]='협력사 하도급 서류관(100곳, 1년)'
open(F,'w',encoding='utf8').write(json.dumps(j,ensure_ascii=False,separators=(',',':')));print('새 코드',add,'화면',pg,'모두',len(P))
