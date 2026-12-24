'''검산값: 화면 코드와 따로, 규칙을 보고 다시 계산한 값. 처음 예시 숫자로 열었을 때 화면에 이 숫자가 있어야 한다.'''
import datetime as D,math
T=D.date.today()
def pmt(p,y,n): r=y/1200; return p*r*(1+r)**n/((1+r)**n-1)
def sim(b,y,m):
    t=0;n=0
    while b>.01: i=b*y/1200;t+=i;b=b+i-m;n+=1
    return n,t
def rate(p,m,n):
    a,b=0,1
    for _ in range(90):
        r=(a+b)/2;v=sum(m/(1+r)**k for k in range(1,n+1));a,b=(r,b) if v>p else (a,r)
    return a*1200
def nf(x,d=0,s='us'):
    q=D and format(__import__('decimal').Decimal(repr(round(x,6))).quantize(__import__('decimal').Decimal(1).scaleb(-d),rounding='ROUND_HALF_UP'),f',.{d}f')
    if s=='id': return q.replace(',','_').replace('.',',').replace('_','.')
    if s=='in':
        w,_,f=q.replace(',','').partition('.');h,t=w[:-3],w[-3:];o=''
        while len(h)>2:o=','+h[-2:]+o;h=h[:-2]
        return (h+o+',' if h else '')+t+('.'+f if f else '')
    return q
g=lambda c:lambda x,d=0:nf(x,d,{'in':'in','id':'id'}.get(c,'us'))
u,n_,i_=g('us'),g('in'),g('id')
def G():
    m=pmt(24000,7.5,72);a,b=sim(5200,23,160),sim(5200,23,240);e=sim(24000,7.5,m+50)
    us={'deposit-countdown':[u(2000)],'tip-split':[u((84.5*1.18+7.2)/3,2),u(106.91,2)],'overtime-check':[u(63,2),u(909,2)],'itemized-bill':[u(2400)],'debt-letter':['24'],'credit-dispute':['30'],'lease-exit':[u(300*5),u(3200)],
    'car-loan':[u(m),u(m*72-24000),str(e[0]),u(m*72-24000-e[1])],'card-payoff':[str(b[0]),str(a[0]),u(a[1]),u(b[1])],'cancel-sub':[u(14.99*12,2),u(14.99*60,2),'9'],'flight-refund':[u(420)],'card-dispute':['40'],'move-planner':['56',u(1485)],
    'roommate-split':[u(400+1200*160/380+70),u(400+1200*120/380+70),u(400+1200*100/380+70)],'unit-price':['0.416'],'commute-cost':[u((616/28*3.3+60)*12),u((616/3.5*.17+60)*12),u(1140)],'final-pay':[u(544,2)],'repair-request':[],'id-theft':['6']}
    h=6000/21.75/8;k=pmt(1e6,3.3,360);gk=(D.date(2027,6,7)-T).days
    cn={'lizhi':[u(9000*6*2)],'jiaban':[u(h*46),u(h*30),u(h*16)],'cuigong':[u(12000)],'qitian':['4'],'peifu':[u(620),u(500)],'yajin':[u(2800)],'hezu':[u(6500*21.6/33.6+150),u(6500*12/33.6+150)],'fangdai':[u(k),u(k*360-1e6),u(1e6/360+2750),u(2750*361/2)],
    'fenqi':['13',u(1072),u(864)],'huijia':[u(6240),u(2240)],'gaokao':[str(gk)],'nianjia':['5','3',u(9000/21.75),u(9000/21.75*6)],'wuye':['7'],'kuaidi':[u(500)],'yufuka':[u(1800),'75'],'geshui':[u(3120),u(2880),u(54000)],'diandong':[u(4950),u(6750),u(1800)],'jietiao':[u(20000+20000*.06*180/365),'12'],'fanzha':[u(5000)]}
    ra,rb=sim(4e5,15,1e4),sim(4e5,15,2e4)
    jp={'taikyo-check':[u(88000)],'zangyo':[u(27375),u(65625),u(1750)],'yukyu':['12','8'],'kogaku':[u(3e5-(85800+7140)),u(92940),u(530000)],'cooling-off':['5'],'warikan':[u(3400),u(4400),u(2400)],'ribo':[str(ra[0]),str(rb[0]),u(ra[1]),u(rb[1])],'hikkoshi':['35',u(80000)],'chingin':[u(253000),u(3000)],
    'kaiko':[u(780000/91*23),'23'],'shoki':[u(407500),u(41250)],'koshin':[u(20000),u(2250000),u(2230000)],'iryohi':[u(20210),u(10210),u(10000)],'denki':[u(26784),u(8928)],'fukugyo':[u(270000)],'bousai':['26','63','63']}
    mm=pmt(3e6,8.2,240);pp=sim(28e5,8.2,mm)
    in_={'gratuity':[n_(32000*15/26*7)],'overtime-double':[n_(20000/208*44-1500),n_(20000/208*44)],'final-settlement':[n_(37000)],'emi-prepay':[n_(mm),n_(mm*240-3e6)],'train-refund':[n_(2175),n_(362.5)],'power-bill':[n_(2160),n_(3336)],'rent-deposit':[n_(95000)],'rent-receipt':[n_(180000)],
    'salary-tax':[n_(74100),n_(69100),n_(1275000)],'gst-split':[n_(180,2),n_(1000,2),n_(90,2)],'gold-bill':[n_(12000*.916*10*1.12*1.03),n_(109920)],'scooter-switch':[n_(9900/45*103-9900/35*8)],'wedding-budget':[n_(880000),n_(270000)],'exam-plan':[str((D.date(2027,5,2)-T).days)],'five-day-fraud-kit':[n_(20000)]}
    U=5e6/173;tk=95000/1444.7
    id_={'cek-biaya-pindar':[i_(220000),i_(400000),i_(180000)],'pesangon':[i_(55880000),i_(38500000),i_(16500000),i_(880000)],'lembur':[i_(8*5.5*U-9e5),i_(U)],'thr':[i_(5e6*8/12)],'kontrak-kompensasi':[i_(7200000)],'gaji-telat':[i_(6450000),'29'],'tiket-kereta':[i_(524000),i_(88000)],'biaya-qris':[i_(2000),i_(192000)],'patungan':[i_(121500),i_(485100)],
    'bunga-cicilan':[i_(rate(2950000,580000,6)),i_(3530000)],'token-listrik':['8',i_(tk,1)],'mudik':[i_(450000),i_(1950000),i_(2400000)],'deposit-kos':[i_(1400000)],'arisan':[i_(1200000)],'target-tabungan':[i_(26e6/17)],'surat-utang':[i_(1e6)],'motor-listrik':[i_(1560/45*10000-52*1445)]}
    return {'us':us,'cn':cn,'jp':jp,'in':in_,'id':id_}
