#!/usr/bin/env python3
"""돈 걱정 도구의 답을 다른 방법(날마다 세기, 달마다 돌리기)으로 다시 셈해 맞춰 본다. python3 ops/fin10/verify.py"""
import json,os,re,subprocess
from datetime import date,timedelta as D
d=os.path.dirname(os.path.abspath(__file__));js="""require('./e.js');require('./k.js');const fs=require('fs');const o={};for(const f of Object.keys(JSON.parse(fs.readFileSync('goods.json')))){TL.length=0;eval(fs.readFileSync(f+'.js','utf8'));for(const t of TL){const r=TU.run(t,TU.def(t,'2026-12-30'));o[f+'.'+t.id]=[r.h,Object.fromEntries(r.r||[]),r.t||[]]}}console.log(JSON.stringify(o))"""
o=json.loads(subprocess.run(['node','-e',js],capture_output=True,text=True,cwd=d,check=True).stdout);num=lambda s:float(re.search(r'-?[\d,]+(\.\d+)?',str(s))[0].replace(',',''));C=[]
def ck(n,g,e,t=.006):
    g=num(g);C.append(abs(g-e)<=max(abs(e)*t,.6));C[-1] or print('다름',n,g,e)
def dt(n,g,e):
    m=re.search(r'(\d+)년 (\d+)월 (\d+)일',str(g));C.append(bool(m) and date(*map(int,m.groups()))==e);C[-1] or print('다름',n,g,e)
T=date(2026,12,30);HO={date(2027,1,1),date(2027,2,8),date(2027,2,9)}
def bd(n,x=T):
    while n:
        x+=D(1)
        if x.weekday()<5 and x not in HO:n-=1
    return x
a=o['bohumwhy.days'];dt('3영업일',a[1]['줘야 하는 날'],bd(3));late=75-(bd(3)-T).days
ck('지연이자',re.search(r'어림 ([\d,]+)',a[0])[1],sum(3e6*(5+(0 if i<30 else 4 if i<60 else 6 if i<90 else 8))/100/365 for i in range(late)));dt('30영업일',a[1]['조사가 필요할 때 끝내야 하는 날'],bd(30))
dt('3년',o['bohumwhy.threeyr'][0],date(2027,1,15));ck('겹친 실손',re.search(r'청구해도 ([\d,]+)',o['bohumwhy.overlap'][0])[1],min(50,40+40)*1e4)
dt('구제신청',o['phish60.due'][0],bd(3));dt('공고 끝',o['phish60.due'][2][4][1],date(2027,3,19));ck('나눠 받기',o['phish60.share'][0],900*480/2580*1e4)
left=1250;x=T;m=2
while True:
    if m and x.weekday()<5 and x not in HO:left-=300;m-=1
    left-=100
    if left<=0:break
    x+=D(1)
dt('나눠 보내기',o['tongjang.split'][0],x);dt('착오송금',o['tongjang.wrong'][1]['신청 끝나는 날'],date(2027,12,30))
dt('4영업일',o['creditup.late'][0],bd(4));dt('90일',o['creditup.late'][2][3][0].split(',')[1],T+D(90));ck('빚 순서',o['creditup.order'][1]['1년에 줄어드는 이자'],(120*.185+180*.142)*1e4);ck('수수료 이율',o['creditup.fee'][1]['그 돈까지 넣은 1년 값'],19.5+80/920*100)
ck('연체이자',o['debtstop.extra'][1]['밀린 부분에만 붙이면'],9e5*.17*45/365);ck('압류',o['debtstop.seize'][0].split('많게는')[1],2e5);ck('독촉',re.search(r'에 (\d+)번',o['debtstop.calls'][0])[1],9);dt('채무조정 끝',o['debtstop.after'][0],date(2032,12,30));dt('10영업일',o['debtstop.askcut'][1]['답을 들을 날'],bd(10))
dt('상속세',o['hidmoney.dead'][2][3][0],date(2027,6,30));dt('안심상속',o['hidmoney.dead'][2][4][0],date(2027,12,31));dt('경정청구',o['hidmoney.taxback'][0],date(2029,5,31))
ck('항변권',o['cardfight.stop'][0],96/12*8*1e4);dt('철회',o['cardfight.cancel7'][0],T+D(7));b=1.2e6;i=0
for k in range(6):i+=b*.14/12;b-=2e5
ck('할부이자',o['cardfight.install'][1]['할부 이자'],i)
p=r=1.
for k in range(10):r*=1.05*.95;p*=1.1*.9
ck('배수',re.search(r'상품은 (-?[\d.]+)',o['investlog.ratio'][0])[1],(p-1)*100,.01);ck('비용',o['investlog.cost'][0].split('1년에')[1],sum(4e6*.00015+(4e6*.002 if k%2 else 0)+4e6*.0005/2 for k in range(144))+3e7*.0015);ck('해외세금',o['investlog.foreign'][0],(820-150-250)*.22*1e4)
y=1.35**(12/18)-1;z=(y*100-1.5)*.846;ck('수익률',o['investlog.real'][1]['물가까지 빼면'],((1+z/100)/1.025-1)*100,.01)
s,e,q,n=5200,148*12+180,112*12,0
while s>0:s+=q-e;e*=1.02;q*=1.02;n+=1
ck('부모님 살림',o['eldermoney.living'][1]['남은 햇수'],n);dt('청약철회',o['eldermoney.sale'][0],T+D(15));w=dict(a=(520,6),b=(380,40),c=(300,10));tot=90+56*1.1
ck('형제',o['eldermoney.sib'][2][1][3],(tot*520/1200-6.6)*1e4)
bal=sum(85000*(1+.03/12*(60-k)*.846) for k in range(60));ck('적금',o['autopay.save'][0].split('뒤 ')[1],bal);ck('잔액',o['autopay.cal'][0].split('때도')[1],2.8e6-1706000);ck('위약금',o['autopay.penalty'][0].split('옮기면')[1],33000*9-(120000+19000*9-50000))
print('따로 셈한 답',len(C),'맞음',sum(C));raise SystemExit(sum(C)!=len(C))
