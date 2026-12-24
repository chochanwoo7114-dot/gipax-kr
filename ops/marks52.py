import sys,math;sys.path.insert(0,'/home/claude/work/marks26')
import marks as M
from marks import lg,sh,ln,ci,rc,pa,svg
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
PB=TTFont('/home/claude/work/superci/f/package/files/poppins-latin-700-normal.woff2')
KR=None
R=[];W='#fff'
def add(*a): R.append(a)
def gl(t,size,x,y,fill,e='',tr=0):
    gs=PB.getGlyphSet();cm=PB.getBestCmap();k=size/PB['head'].unitsPerEm;d=''
    for c in t:
        g=cm[ord(c)];p=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}');gs[g].draw(TransformPen(p,(k,0,0,-k,x,y)));d+=p.getCommands();x+=gs[g].width*k+tr
    return pa(d,fill,e)
bl=lambda d,c,w,e='':ln(d,c,w,f'style="stroke-linecap:butt;stroke-linejoin:miter" {e}')
WO=f'stroke="{W}" stroke-width="12" paint-order="stroke" stroke-linejoin="round"'
pt=lambda cx,cy,r,a:(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a)))
def arc(cx,cy,r,a,b,c,w):
    x,y=pt(cx,cy,r,a);X,Y=pt(cx,cy,r,b);return bl(f'M{x:.1f} {y:.1f}A{r} {r} 0 {int(b-a>180)} 1 {X:.1f} {Y:.1f}',c,w)
def head(cx,cy,r,a,c,s=22):
    x,y=pt(cx,cy,r+s,a);u,v=pt(cx,cy,r-s,a);p,q=pt(cx,cy,r,a);t=math.radians(a+90);return pa(f'M{x:.1f} {y:.1f}L{u:.1f} {v:.1f}L{p+s*1.5*math.cos(t):.1f} {q+s*1.5*math.sin(t):.1f}Z',c)
def cyc(c1,c2,r=64,w=20): return arc(100,100,r,190,322,c1,w)+head(100,100,r,320,c1)+arc(100,100,r,10,142,c2,w)+head(100,100,r,140,c2)
def heart(x,y,s,f,e=''): return pa('M0 30C-34 4 -30 -26 -12 -26C-4 -26 0 -20 0 -16C0 -20 4 -26 12 -26C30 -26 34 4 0 30Z',f,f'transform="translate({x} {y}) scale({s})" {e}')
def doc(f,fold='#fff'): return pa('M42 22H112L152 62V162A14 14 0 0 1 138 176H42A14 14 0 0 1 28 162V36A14 14 0 0 1 42 22Z',f)+pa('M114 20L154 60H122A8 8 0 0 1 114 52Z',fold)+pa('M122 30L145 53H126A4 4 0 0 1 122 49Z',f)
lines=lambda y0=88,n=3,x=52,X=118,c=W,w=8:''.join(ln(f'M{x} {y0+i*22}H{X-(i==n-1)*24}',c,w) for i in range(n))
bad=lambda x,y,r,f,inn:ci(x,y,r+8,W)+ci(x,y,r,f)+inn
chk=lambda x,y,s,c=W,w=9:ln(f'M{x-14*s} {y}L{x-4*s} {y+10*s}L{x+15*s} {y-11*s}',c,w)
def won(x,y,s,c,w): return ln(f'M{x-24*s} {y-24*s}L{x-12*s} {y+24*s}L{x} {y-16*s}L{x+12*s} {y+24*s}L{x+24*s} {y-24*s}M{x-30*s} {y-4*s}H{x+30*s}',c,w)
def man(x,y,s,f,e=''): return f'<g {e}>'+ci(x,y,24*s,f)+pa(f'M{x-44*s} {y+88*s}V{y+72*s}A44 44 0 0 1 {x+44*s} {y+72*s}V{y+88*s}Q{x+44*s} {y+94*s} {x+36*s} {y+94*s}H{x-36*s}Q{x-44*s} {y+94*s} {x-44*s} {y+88*s}Z'.replace('A44 44',f'A{44*s} {40*s}'),f)+'</g>'
def cap(x,y,s,c,t='#F59E0B'): return f'<g transform="translate({x} {y}) scale({s})">'+pa('M0 -26L56 -4L0 18L-56 -4Z',c)+pa('M-32 14V32C-20 46 20 46 32 32V14L0 27Z',c)+ln('M46 0V32',t,6)+ci(46,36,6,t)+'</g>'
def house(f,door=''): return bl('M20 100L100 32L180 100',f,18,'').replace('miter"','round"')+pa('M100 58L158 106V164A8 8 0 0 1 150 172H50A8 8 0 0 1 42 164V106Z',f)+rc(140,34,18,34,f)+door
n=lg('n','#24508f','#17305f',0,0,0,1);b=lg('b','#3f80ea','#2459c4',0,0,0,1);t=lg('t','#25a99a','#0c8a80');s=lg('s','#58a7e4','#3b83d0');o=lg('o','#f7a93b','#ec8a1c');v=lg('v','#8f5be8','#5b3bd1',0,1,1,0);c=lg('c','#f57f86','#e9525f');k=lg('k','#fbb3a4','#f58f84');g=lg('g','#2fae74','#168454')
U=lambda x:f'url(#{x})'
A_=lambda f:bl('M24 166L78 42L132 166',f,27).replace('miter"','bevel"')
add('grantdue','지원금 정산 달력','GRANTDUE',n+b,bl('M95 37A64 64 0 0 0 95 163',U('n'),30)+pa('M105 22H182L160 52H105Z',U('b'))+pa('M116 86H182V104C182 148 150 178 105 178V148C130 148 146 136 150 116H128L116 128Z',U('b')))
add('energy','에너지 비용 줄이기','ENERGY SAVER',n+t,pa('M22 38H116V66H54V86H100V113H54V134H110V162H22Z',U('n'))+pa('M156 18L98 108H132L114 184L188 84H150L172 18Z','#22A57F',WO))
add('fx','환율 위험 관리','FX GUARD',n+b,pa('M18 38H106V65H48V88H94V115H48V162H18Z',U('n'))+bl('M100 80L176 162M176 80L100 162',W,44)+bl('M100 80L176 162M176 80L100 162',U('b'),27))
add('invoice','대금 흐름 관리','INVOICE FLOW',n+b+s,pa('M56 76C54 44 72 28 102 28H188C182 54 164 68 136 68H102C80 68 66 70 56 76Z',U('b'))+pa('M42 126C42 94 58 80 88 80H164C156 106 140 120 112 120H88C68 120 54 122 42 126Z',U('b'))+pa('M30 176C28 146 42 132 74 132H78V140C78 162 60 174 30 176Z',U('n'))+pa('M56 76C54 44 72 28 102 28C92 40 92 54 96 68C80 68 66 70 56 76ZM42 126C42 94 58 80 88 80C78 92 78 108 84 120C68 120 54 122 42 126Z',U('n'))+pa('M90 132H124C122 148 112 156 90 158Z',U('s')))
add('logistics','물류비 줄이기','LOGISTICS SAVER',t,rc(58,46,76,92,U('t'),9)+pa('M140 68H164A8 8 0 0 1 171 72L190 104V130A8 8 0 0 1 182 138H140Z',U('t'))+pa('M151 80H162L176 104H151Z',W)+ln('M12 62H46M4 84H46M18 106H46',U('t'),9)+''.join(ci(x,142,21,W)+ci(x,142,15,U('t'))+ci(x,142,6,W) for x in(80,162)))
add('spend','법인카드·경비 통제','SPEND CONTROL',g,cyc(U('g'),U('g'),72,17)+won(100,100,1,U('g'),10))
add('subcut','고정비·보험료 점검','FIXED COST CHECK',n+t,pa('M24 32H148L134 60H54V86H112L100 112H54V148L24 176Z',U('n'))+ln('M96 138L122 164L178 98',W,42)+bl('M92 134L122 164L182 94',U('t'),23))
add('unitcost','원가·납품단가 연동','UNIT COST',n+t,bl('M30 38V108A34 34 0 0 0 98 108V38',U('n'),27)+arc(142,100,41,35,325,W,42)+arc(142,100,41,35,325,U('t'),27)+rc(84,84,30,30,W,4)+rc(89,89,20,20,U('t'),3))
add('usedmachine','중고 설비·유휴 장비','USED MACHINE',n+o,bl('M24 40V108A32 32 0 0 0 88 108V40',U('n'),26)+bl('M108 164V60L143 116L178 60V164',W,38)+bl('M108 162V56L143 114L178 56V162',U('o'),25))
add('seniorpro','경력 이음','SENIOR PRO',o,bl('M92 50H48A24 24 0 0 0 48 100H66A24 24 0 0 1 66 150H18',U('o'),23)+bl('M116 162V50H152A29 29 0 0 1 152 108H132',U('o'),23))
add('govai','공공 AI 이음','PUBLIC AI LINK',v,A_(U('v'))+bl('M40 138C82 130 118 112 142 88',W,24)+ln('M52 132C88 124 118 110 142 90',U('v'),11)+rc(149,82,27,84,U('v'),2)+ci(162,54,16,U('v')))
add('reorder','발주 타이밍','REORDER',n+t,bl('M58 40H128A34 34 0 0 1 128 108H100L164 172',U('n'),27)+pa('M52 26H76L96 54H70Z',U('n'))+bl('M112 160H74A28 28 0 0 1 46 132V86',U('t'),24)+pa('M12 94L46 42L80 94Z',U('t')))
add('docvault','서류 보관 기한','DOCVAULT',b+s,doc(U('b'))+lines(82)+sh(W,.52,146,142)+sh(U('s'),.42,146,142)+chk(146,141,1))
add('hire','채용 공고 도움','HIRE POST',n+s,rc(26,36,30,130,U('n'))+rc(112,36,30,130,U('n'))+rc(50,86,70,28,U('n'))+ln('M74 134L166 48',W,34)+bl('M74 134L160 54',U('s'),17)+pa('M186 24L178 82L130 34Z',U('s'),WO))
add('regulars','단골 다시 부르기','REGULARS',n+t+c,cyc(U('n'),U('t'),70,19)+heart(100,102,1.05,U('c')))
add('noshow','노쇼 막는 예약문자','NOSHOW',n+s,bl('M42 168V52L118 138',U('n'),28)+pa('M136 74L160 24H180V152A20 20 0 0 1 144 164L104 118L124 98L148 126V74Z',U('s'),f'stroke="{W}" stroke-width="7" paint-order="stroke"'))
add('onepage','한 장 회사 소개서','ONEPAGE',n+s,arc(96,94,60,95,385,U('n'),28)+rc(108,146,74,28,U('s'),2))
add('rulekeep','기준지킴','RULE KEEPER',n+t,bl('M34 40H120A33 33 0 0 1 120 106H102L160 172',U('t'),22)+bl('M46 172V76H116',U('n'),22)+bl('M76 116L116 172',U('n'),22))
add('library','GIP 자료실','LIBRARY',n+t+s,''.join(rc(x,28,38,146,U(f),3)+rc(x,46,38,6,W)+rc(x,150,38,6,W) for x,f in((22,'n'),(66,'s')))+'<g transform="rotate(-14 140 100)">'+rc(124,28,38,146,U('t'),3)+rc(124,46,38,6,W)+rc(124,150,38,6,W)+'</g>')
pen=lambda f:f'<g transform="translate(142 134) rotate(45)">'+rc(-19,-62,38,118,W,8)+pa('M-11 -52A8 8 0 0 1 11 -52V30H-11Z',f)+rc(-11,-38,22,5,W)+pa('M-11 34H11L0 54Z',f)+'</g>'
add('contract','근로계약서 바로쓰기','CONTRACT',b+s,doc(U('b'))+lines(82)+pen(U('s')))
add('payslip','임금명세서 3분','PAYSLIP',b+s,pa('M62 24L71 32L80 24L89 32L98 24L107 32L116 24L125 32L134 24L143 32L152 24L161 32L170 24V152A24 24 0 0 1 146 176H60V140H62Z',U('b'))+pa('M14 140H122V152A24 24 0 0 0 146 176H38A24 24 0 0 1 14 152Z',U('s'),f'stroke="{W}" stroke-width="7"')+ln('M80 60H112M80 80H112M80 100H112M80 120H146',W,7)+won(138,80,.52,W,6))
add('annual','연차 계산소','ANNUAL',n+s,A_(U('n')).replace('24 166','14 166').replace('78 42','68 42').replace('132 166','122 166')+bl('M36 146C84 142 120 126 138 100',W,28)+ln('M38 142C80 138 116 124 136 100',U('s'),12)+rc(118,24,68,66,W,12)+rc(124,30,56,54,U('s'),9)+rc(132,48,40,28,W,3)+chk(152,62,.62,'#3b83d0',6))
add('minwage','최저임금 안심 확인','MINWAGE',n+g,gl('M',168,14,166,U('n'))+pa('M138 98L166 62L194 98H180V166H152V98Z',U('g'),f'stroke="{W}" stroke-width="8" paint-order="stroke"'))
add('week52','주 52시간 지킴표','WEEK52',n+s,gl('5',150,8,150,U('n'))+gl('2',150,98,150,U('s'))+''.join(rc(14+i*25,164,20,9,U('n') if i<5 else '#F59E0B',3) for i in range(7)))
add('severance','퇴직금 미리보기','SEVERANCE',n+s,gl('S',186,26,164,U('n'))+bad(146,142,33,U('s'),won(146,142,.62,W,6)))
add('entrust','개인정보 위탁 점검','ENTRUST',n+s,bl('M120 156H58A32 32 0 0 1 58 92H116',U('n'),25)+bl('M78 108H142A32 32 0 0 0 142 44H80',W,41)+bl('M84 108H142A32 32 0 0 0 142 44H80',U('s'),25)+bl('M58 92H100',U('n'),25))
add('subcontract','하도급 계약 안심표','SUBCONTRACT',n+s,gl('C',158,86,156,U('s'))+gl('S',158,8,156,U('n'),WO))
add('onboard','신입 30일 정착표','ONBOARD',n+o,arc(108,90,60,-195,85,U('n'),28)+rc(14,150,24,26,U('o'),2)+rc(44,132,24,44,U('o'),2)+rc(74,112,24,64,U('o'),2))
add('stylistpay','디자이너 급여 계산','STYLISTPAY',v+n,ln('M58 24L112 124M126 24L72 124',U('v'),15)+f'<circle cx="54" cy="148" r="22" fill="none" stroke="url(#v)" stroke-width="13"/><circle cx="118" cy="148" r="16" fill="none" stroke="url(#v)" stroke-width="0"/>'+f'<circle cx="128" cy="148" r="22" fill="none" stroke="url(#v)" stroke-width="13"/>'+ci(92,86,5,W)+ci(152,70,36,W)+ci(152,70,29,U('n'))+pa('M152 70V41A29 29 0 0 1 181 70Z','#F59E0B',f'stroke="{W}" stroke-width="4"'))
add('mailorder','통신판매업 신고 길잡이','MAILORDER',n+s,rc(14,40,150,112,U('n'),12)+ln('M22 50L89 104L156 50M22 144L66 96M156 144L112 96',W,7)+bad(152,140,31,U('s'),chk(152,140,1)))
add('withdraw','반품·환불 기한 계산','WITHDRAW',n+c,gl('W',138,4,172,U('n'))+bl('M54 48H138A25 25 0 0 1 138 98',W,0)+bl('M58 42H146A25 25 0 0 1 146 92H132',U('c'),16)+pa('M66 16V68L28 42Z',U('c')))
add('adproof','광고 문구 점검소','ADPROOF',n+s,ln('M138 138L176 176',U('n'),28)+ci(90,90,74,W)+f'<circle cx="90" cy="90" r="58" fill="none" stroke="url(#n)" stroke-width="25"/>'+gl('A',84,58,119,U('s')))
add('origin','원산지 표시판 만들기','ORIGIN',g+o,pa('M100 14C62 14 36 42 36 76C36 116 78 146 100 172C122 146 164 116 164 76C164 42 138 14 100 14Z',U('g'))+ci(100,76,40,W)+pa('M78 98C72 66 94 50 126 52C128 84 110 102 78 98Z',U('o'))+ln('M74 106L108 70',W,5)+rc(44,176,112,11,U('g'),5))
add('safehome','집 고쳐 살기','SAFE HOME',b,house(U('b'),heart(100,122,1.05,W)))
lk=lambda f,x,y,q=1:f'<g transform="translate({x} {y}) rotate(-45) scale({q})">'+''.join(f'<rect x="{a}" y="-13" width="42" height="26" rx="13" fill="{W}" stroke="{W}" stroke-width="20"/>' for a in(-40,-2))+''.join(f'<rect x="{a}" y="-13" width="42" height="26" rx="13" fill="none" stroke="{f}" stroke-width="8"/>' for a in(-40,-2))+'</g>'
add('binjip','빈집 이음','EMPTY HOUSE LINK',g,house(U('g'),pa('M82 172V122A6 6 0 0 1 88 116H108A6 6 0 0 1 114 122V172Z',W))+lk('#168454',152,150))
add('ansim','부모님 안심','PARENT CARE',c+k,ci(62,40,23,U('c'))+ci(140,48,21,U('k'))+pa('M100 184C30 140 14 112 26 88C38 66 78 68 100 100C122 68 164 72 174 94C184 116 168 142 100 184Z',U('k'))+pa('M100 184C30 140 14 112 26 88C38 66 78 68 100 100Z',U('c'))+heart(100,128,1.02,W))
add('ending','마무리 준비 창구','LIFE NOTE',c+k,pa('M14 58H30V152C60 146 84 152 100 162C116 152 140 146 170 152V58H186V172C150 164 122 166 100 180C78 166 50 164 14 172Z','#9f2f4d')+pa('M34 40C60 34 84 40 96 52V150C82 142 58 138 34 142Z',U('k'))+pa('M166 40C140 34 116 40 104 52V150C118 142 142 138 166 142Z',U('k'))+pa('M122 112C116 88 130 72 152 72C154 94 142 110 122 112Z','#9f2f4d')+ln('M118 120L140 86',W,4))
add('senior','시니어 이음','SENIOR LINK',o+b,ci(56,38,23,U('o'))+ci(144,38,23,U('b'))+f'<g fill="none" stroke-width="22"><circle cx="66" cy="124" r="43" stroke="url(#o)"/><circle cx="134" cy="124" r="43" stroke="{W}" stroke-width="34"/><circle cx="134" cy="124" r="43" stroke="url(#b)"/></g>'+f'<clipPath id="h"><rect x="70" y="124" width="60" height="60"/></clipPath><g fill="none" clip-path="url(#h)"><circle cx="66" cy="124" r="43" stroke="{W}" stroke-width="34"/><circle cx="66" cy="124" r="43" stroke="url(#o)" stroke-width="22"/></g>')
add('friends','시니어 친구 찾기','SENIOR FRIENDS',o+k,man(142,84,.82,'#ef8f3a')+man(70,78,1,U('o'),WO.replace('12','14'))+pa('M116 16H176A10 10 0 0 1 186 26V48A10 10 0 0 1 176 58H140L126 70V58H116A10 10 0 0 1 106 48V26A10 10 0 0 1 116 16Z',U('k'))+heart(146,37,.42,W))
add('baeum','시니어 배움터','SENIOR CLASS',o+b,man(142,92,.8,'#ef8f3a')+man(72,86,1,U('o'),WO.replace('12','14'))+cap(72,48,.86,'#3f56c9'))
add('carer','돌봄 가족 지원','CARER CALL',c+k,pa('M36 44C46 34 58 34 64 46L76 72C80 82 76 88 68 96C76 120 92 136 114 144C122 136 130 132 140 138L162 152C172 160 172 170 162 178C140 196 104 184 70 150C36 116 18 68 36 44Z',U('c'))+pa('M108 18H176A12 12 0 0 1 188 30V80A12 12 0 0 1 176 92H132L112 110V92H108A12 12 0 0 1 96 80V30A12 12 0 0 1 108 18Z',U('k'))+heart(142,55,.8,W))
add('workcare','일하며 돌봄','WORK & CARE',t+o,rc(30,40,48,86,U('t'),4)+''.join(rc(x,y,10,10,W) for x in(40,58) for y in(52,72,92))+pa('M146 46L190 84V126H102V84Z',U('o'))+heart(146,98,.62,W)+rc(14,134,172,13,U('t'),6)+pa('M100 150L126 184H74Z',U('t')))
add('carecenter','돌봄센터 도우미','CARE CENTER AI',lg('v','#6366F1','#9a55e6'),A_(U('v')).replace('24 166','14 166').replace('78 42','68 42').replace('132 166','122 166')+rc(42,116,52,20,U('v'))+rc(139,92,27,74,U('v'),2)+ci(152,50,31,U('v'))+ln('M152 33V67M135 50H169',W,9))
hand=lambda f:pa('M14 70C22 66 30 70 32 80L38 106L70 134C82 144 86 152 86 164V186H52V166L24 138C18 132 16 126 15 118Z',f)+ln('M44 112L66 130',W,5)
add('relief','국민 불편 다풀어','RELIEF',c+k,hand(U('k'))+f'<g transform="translate(200 0) scale(-1 1)">{hand(U("k"))}</g>'+heart(100,64,1.55,U('c')))
add('campus','캠퍼스 서식방','CAMPUS FORMS',s+n,doc(U('s'))+lines(92)+cap(136,146,.95,W,W).replace('stroke-width="6"','stroke-width="18"').replace('<path','<path stroke="#fff" stroke-width="16" stroke-linejoin="round"',2)+cap(136,146,.95,'#17305f'))
def shield(a_,b_,inner): return lg('z',a_,b_,0,0,1,1),sh(U('z'))+sh(W,.89)+sh(U('z'),.81)+inner
def S(slug,ko,en,a_,b_,inner): d,i=shield(a_,b_,inner);add(slug,ko,en,d,i)
S('npl','부실채권 바로 알기','NPL WATCH','#24508f','#12264d',pa('M42 98C62 66 138 66 158 98C138 130 62 130 42 98Z',W)+ci(100,98,23,U('z'))+ci(100,98,10,W))
S('auction','경공매 최저가 내비','AUCTION NAVI','#7a4bd6','#3f33a3','<g transform="rotate(42 100 94)">'+rc(74,62,52,32,W,3)+rc(66,56,8,44,W,3)+rc(126,56,8,44,W,3)+rc(94,96,12,58,W,5)+'</g>'+rc(52,140,44,10,W,4))
S('landplan','땅 개발 소식 확인소','LAND PLAN WATCH','#23a07b','#0b6b52',ln('M70 108L52 142H148L130 108',W,8)+ln('M78 142L88 118M122 142L112 118',W,5)+pa('M100 46C82 46 72 60 72 74C72 94 90 108 100 124C110 108 128 94 128 74C128 60 118 46 100 46Z',W,f'stroke="#128061" stroke-width="7" paint-order="stroke"')+ci(100,74,11,U('z')))
S('precheck','입주 점검 도우미','PRECHECK','#1c9ab4','#0369A1',pa('M58 140V72L86 54V140Z',W)+rc(92,72,30,68,W)+''.join(rc(x,y,8,9,'#0f83aa') for x,y in((68,78),(68,96),(68,114),(98,84),(98,102)))+bad(132,122,20,'#10B981',chk(132,122,.72,W,7)).replace(f'r="28" fill="{W}"',f'r="27" fill="#0b78a5"'))
S('vacancy','상가 공실 해소','VACANCY FIX','#7a4bd6','#4a2596',pa('M52 62H148L156 86H44Z',W)+rc(54,94,92,48,W,2)+f'<g transform="translate(100 118)">'+ci(-16,0,12,'#EA580C')+ci(-16,0,5,W)+rc(-6,-4,36,8,'#EA580C',2)+rc(18,0,6,12,'#EA580C')+rc(8,0,6,10,'#EA580C')+'</g>')
S('landlord','임대인 장부','LANDLORD BOOK','#2b7fc4','#1E3A78',rc(54,56,46,88,W,3)+''.join(rc(x,y,9,9,'#2766a8') for x in(63,81) for y in(66,84,102))+rc(72,122,12,22,'#2766a8')+pa('M104 84H140A8 8 0 0 1 148 92V136A8 8 0 0 1 140 144H104Z',W)+ln('M114 100H137M114 114H137M114 128H128','#c07a1c',6))
S('jeonse','전세 안심 점검','JEONSE CHECK','#1fa08d','#076552',ln('M46 98L100 52L154 98',W,12)+pa('M62 98L100 66L138 98V142H62Z',W)+rc(82,108,36,27,'#0a7763',4)+ln('M89 108V101A11 11 0 0 1 111 101V108','#0a7763',6)+ci(100,120,4,W))
assert len(R)==52,len(R)
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    h=''.join(f'<div style="text-align:center;font:700 13px Noto Sans CJK KR">{svg(*r).replace("<svg",chr(60)+"svg width=170 height=170",1)}<br>{i} {r[1]}</div>' for i,r in enumerate(R,1))
    with sync_playwright() as p:
        b_=p.chromium.launch();g_=b_.new_page(viewport=dict(width=1880,height=900));g_.set_content(f'<body style="margin:14px;display:grid;grid-template-columns:repeat(9,1fr);gap:16px;background:#fff">{h}');g_.screenshot(path='v1.png',full_page=True)
