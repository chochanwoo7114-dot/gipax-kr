import math
R=[]
def add(slug,ko,en,defs,body): R.append((slug,ko,en,defs,body))
def lg(i,a,b,x1=0,y1=0,x2=1,y2=1): return f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
SH="M100 12C124 28 150 34 178 36V96C178 142 146 172 100 190C54 172 22 142 22 96V36C50 34 76 28 100 12Z"
def sh(fill,s=1,cx=100,cy=100,x=''): return f'<path d="{SH}" fill="{fill}" transform="translate({cx} {cy}) scale({s}) translate(-100 -101)" {x}/>'
def ln(d,c,w,x=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
def ci(x,y,r,f,e=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {e}/>'
def rc(x,y,w,h,f,r=0,e=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {e}/>'
def pa(d,f,e=''): return f'<path d="{d}" fill="{f}" {e}/>'
def badge(cx,cy,s,c1,c2,chk='#fff'):  # 작은 방패 + 흰 테두리
    return sh('#fff',s*1.2,cx,cy)+sh(c1,s,cx,cy)+sh(c2,s*.76,cx,cy)+ln(f'M{cx-15*s*2.1} {cy} L{cx-4*s*2.1} {cy+11*s*2.1} L{cx+17*s*2.1} {cy-13*s*2.1}',chk,s*19)
W='#fff'
# 01
half='<clipPath id="r"><rect x="100" y="0" width="100" height="200"/></clipPath>'
add('cert100','인증·허가 받기 100','CERT 100',lg('a','#1f5a9e','#0F2342')+lg('b','#E3BE62','#D4A017')+half,
 sh('url(#a)')+sh(W,.87)+sh('url(#a)',.77)+'<g clip-path="url(#r)">'+sh('url(#b)',.77)+'</g>'+ln('M66 100 L90 124 L136 72',W,16,'style="stroke-linecap:butt;stroke-linejoin:miter"'))
# 02
pan=lambda x:ln(f'M{x} 62 L{x-19} 104 M{x} 62 L{x+19} 104',W,3.5)+pa(f'M{x-23} 104H{x+23}C{x+21} 121 {x-21} 121 {x-23} 104Z',W)
add('duty100','과태료 막기 100','DUTY 100',lg('a','#4a5a70','#2B3440')+lg('b','#F9B544','#EE8F0B')+half,
 sh('url(#a)')+sh(W,.87)+sh('url(#a)',.77)+'<g clip-path="url(#r)">'+sh('url(#b)',.77)+'</g>'+ln('M100 50V138 M66 62H134',W,6)+ci(100,52,7,W)+pan(66)+pan(134)+pa('M74 146C76 134 124 134 126 146Z',W))
# 03
add('leapup100','투자·상장 준비 100','LEAP UP 100',lg('a','#4338a8','#1E3A8A',0,1,1,0)+lg('g','#0d9f70','#1fc98f',0,1,0,0)+lg('i','#5b52b8','#1E3A8A',0,0,0,1),
 rc(30,130,24,42,'url(#i)')+rc(64,98,24,74,'url(#g)')+rc(98,116,24,56,'url(#i)')+rc(132,72,24,100,'url(#g)')+
 ln('M20 128 L74 74 L106 104 L160 46',W,30,'style="stroke-linecap:butt;stroke-linejoin:miter"')+ln('M20 128 L74 74 L106 104 L162 44',"url(#a)",17,'style="stroke-linecap:butt;stroke-linejoin:miter"')+pa('M184 18 L175 72 L132 30Z','#1E3A8A')+rc(14,174,172,9,'#1E3A8A',2))
# 04
teeth=''.join(f'<rect x="84" y="12" width="32" height="34" rx="4" transform="rotate({a} 100 100)"/>' for a in range(0,360,45))
circ=''
for d,(x,y) in [('M112 88 L126 66 V44',(126,32)),('M116 94 L140 74 H158',(170,74)),('M118 101 H166',(178,101)),('M116 108 L140 128 H158',(170,128)),('M112 114 L126 136 V156',(126,168)),('M119 84 L134 58 L150 46',(159,39))]:
    circ+=ln(d,'#06B6D4',6)+f'<circle cx="{x}" cy="{y}" r="9" fill="#fff" stroke="#06B6D4" stroke-width="6"/>'
add('factory100','공장 AI 도입 100','FACTORY AI 100',lg('a','#5f8b9a','#335C67')+'<clipPath id="l"><rect width="104" height="200"/></clipPath>',
 f'<g clip-path="url(#l)"><g fill="url(#a)" >{teeth.replace("<rect",chr(60)+"rect")}</g>'+ci(100,100,72,'#416e7b')+ci(100,100,46,W)+f'<circle cx="100" cy="100" r="33" fill="none" stroke="#335C67" stroke-width="9"/></g>'+ci(100,100,22,W)+circ+ci(102,100,17,'#06B6D4')+ci(102,100,7,W))
# 05
lv=''
for k in range(7):
    a=math.radians(118+k*19); 
    for s in (1,-1):
        for off,rot in ((0,0),):
            x=100+s*(-1)*abs(76*math.cos(a)) if 0 else 100-s*76*math.sin(math.radians(28+k*20)); y=100+76*math.cos(math.radians(28+k*20))
            t=(28+k*20)
            for q,rad in ((-34,69),(34,85)):
                xx=100-s*rad*math.sin(math.radians(t+6)); yy=100+rad*math.cos(math.radians(t+6))
                ang=s*(t-90+ (q if s else q))
                lv+=f'<ellipse cx="{xx:.1f}" cy="{yy:.1f}" rx="5.2" ry="12.5" transform="rotate({ang:.1f} {xx:.1f} {yy:.1f})" fill="url(#a)"/>'
arc=ln('M78 172.7 A76 76 0 0 1 50 43','#1D4ED8',4)+ln('M122 172.7 A76 76 0 0 0 150 43','#1D4ED8',4)
add('pass100','지원사업 합격 100','PASS 100',lg('a','#3b72e8','#1D4ED8')+lg('f','#FBBF24','#F0A010',0,0,0,1),
 arc+lv+f'<circle cx="100" cy="98" r="44" fill="none" stroke="#E7B94A" stroke-width="6"/>'+ln('M50 98H64M136 98H150','#E7B94A',6)+
 pa('M72 78H128L112 188H88Z',W)+pa('M78 100H122L110 180C108 190 92 190 90 180Z','url(#a)')+rc(70,82,60,15,'#1D4ED8',4)+ln('M94 112L97 166',W,4)+
 pa('M101 6C104 26 128 34 126 56C125 70 114 77 100 77C85 77 74 68 75 53C76 41 86 38 86 26C94 29 97 35 97 41C103 32 103 18 101 6Z','url(#f)',f'stroke="#fff" stroke-width="5" paint-order="stroke"')+pa('M101 44C104 53 112 56 111 65C110 72 105 75 100 75C94 75 89 71 90 64C91 58 99 54 101 44Z','#FFF3CF'))
# 06
aw=''
cols=['#0D9488','#FB7185','#0D9488','#FB7185','#0D9488']
for i in range(5):
    x0=38+i*24.8;x1=x0+24.8;b0=20+i*32;b1=b0+32
    aw+=pa(f'M{x0:.1f} 24H{x1:.1f}L{b1} 68V76A16 14 0 0 1 {b0} 76V68Z',cols[i] if i%2 else 'url(#a)')
mag=lambda x,y,r,c,w,hl=1.0:f'<g>'+ln(f'M{x+r*.75:.1f} {y+r*.75:.1f}L{x+r*1.75*hl:.1f} {y+r*1.75*hl:.1f}',W,w*2.6)+ci(x,y,r+w*1.1,W)+ln(f'M{x+r*.75:.1f} {y+r*.75:.1f}L{x+r*1.75*hl:.1f} {y+r*1.75*hl:.1f}',c,w*1.5)+f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{c}" stroke-width="{w}"/></g>'
add('shop100','우리 가게 지원금 찾기 100','SHOP 100',lg('a','#12a79a','#0b7d73',0,0,0,1),
 ln('M32 88V176M168 88V176M20 177H180','#0D9488',8)+rc(50,108,38,69,'url(#a)',3)+ci(79,143,4,W)+aw+mag(128,126,25,'#FB7185',9)+pa('M128 109C130 121 133 124 145 126C133 128 130 131 128 143C126 131 123 128 111 126C123 124 126 121 128 109Z','#FBBF6B'))
# 07
star=lambda cx,cy,r,f:pa('M'+'L'.join(f'{cx+(r if i%2==0 else r*.42)*math.sin(i*math.pi/5):.1f} {cy-(r if i%2==0 else r*.42)*math.cos(i*math.pi/5):.1f}' for i in range(10))+'Z',f)
def scal(cx,cy,r,n,f,e=''): return ''.join(ci(round(cx+r*math.cos(2*math.pi*i/n),1),round(cy+r*math.sin(2*math.pi*i/n),1),round(r*math.pi/n*1.12,1),f,e) for i in range(n))+ci(cx,cy,r,f,e)
tk='M12 66H168V88A14 14 0 0 0 168 116V150H12V122A14 14 0 0 0 12 94Z'
add('voucher100','정부 바우처 서비스 100','VOUCHER 100',lg('a','#7be0b4','#34D399'),
 pa('M40 60L160 12Q166 10 169 16L176 34A13 13 0 0 0 186 58L196 84Q198 90 192 93L160 108L120 70Z','url(#a)')+pa(tk,W,'stroke="#fff" stroke-width="20"')+pa(tk,W,'stroke="#1E293B" stroke-width="9" stroke-linejoin="round"')+
 ln('M50 76V142','#1E293B',5,'stroke-dasharray="7 10"')+ln('M70 88H118M70 107H132M70 126H104','#34D399',7)+
 pa('M124 140L112 184L130 178L140 192L148 152ZM166 140L178 184L160 178L150 192L142 152Z','#2bbf88','stroke="#fff" stroke-width="5" paint-order="stroke"')+scal(145,132,27,12,W,'stroke="#fff" stroke-width="10"')+scal(145,132,27,12,'#34D399')+ci(145,132,24,'#1fae7b')+star(145,132,18,W))
# 08
add('monthly3','첫 월 이용권 3종','GIP Monthly 3',lg('a','#67d3fb','#22a8e6')+lg('b','#2f86c9','#1c5b99')+lg('c','#12305a','#0B1F3A'),
 f'<rect x="66" y="22" width="122" height="88" rx="12" fill="url(#a)" transform="rotate(-9 127 66)" />'+
 f'<rect x="38" y="54" width="132" height="90" rx="12" fill="url(#b)" stroke="#fff" stroke-width="7"/>'+
 f'<rect x="8" y="82" width="142" height="100" rx="15" fill="#fff"/><rect x="16" y="90" width="126" height="86" rx="10" fill="#fff" stroke="url(#c)" stroke-width="9"/>'+rc(14,107,130,20,'#0B1F3A')+ln('M32 146H66M32 160H54','#6d8db5',6)+ci(106,151,12,'#0B1F3A')+ci(122,151,12,'#38BDF8','fill-opacity=".85"'))
# 09
inf='M112 146C100 128 78 134 78 150C78 166 100 172 112 154C124 136 146 142 146 158'
add('all-access','통합 구독','ALL-ACCESS',lg('a','#3a4150','#111827')+lg('g','#F0D584','#CDA63C'),
 '<g transform="translate(9 -4) rotate(45 74 82)">'+pa('M64 100H84V190H64ZM84 148H102V160H84ZM84 170H106V184H84Z','url(#a)')+'</g>'+
 ci(80,79,30,'url(#a)')+ci(86,70,9,W)+
 f'<circle cx="112" cy="52" r="38" fill="none" stroke="#fff" stroke-width="19"/><circle cx="112" cy="52" r="38" fill="none" stroke="url(#a)" stroke-width="10"/>'+
 ln('M132 82L142 116',W,17)+ln('M132 82L142 116','url(#g)' if 0 else '#D9B54E',9)+
 ln('M142 146C126 118 92 124 92 146C92 168 126 174 142 146C158 118 192 124 192 146C192 168 158 174 142 146Z',W,25)+ln('M142 146C126 118 92 124 92 146C92 168 126 174 142 146C158 118 192 124 192 146C192 168 158 174 142 146Z','url(#g)',15))
# 10
add('myebook','마이이북스토어','MY EBOOK STORE',lg('a','#4b2d80','#2D1B4E')+lg('g','#F8B33A','#E08F05',0,0,0,1),
 pa('M10 50H190V172H112Q100 184 88 172H10Z','url(#a)','stroke="url(#a)" stroke-width="8" stroke-linejoin="round"')+pa('M20 40H180V162H20Z','#F3C66B')+
 pa('M100 48C80 28 54 24 30 28V152C54 148 80 152 100 168Z','#FDFBF7','stroke="#2D1B4E" stroke-width="6" stroke-linejoin="round"')+pa('M100 48C120 28 146 24 170 28V152C146 148 120 152 100 168Z','#FDFBF7','stroke="#2D1B4E" stroke-width="6" stroke-linejoin="round"')+
 ln('M46 56C60 55 74 60 84 66M46 76C60 75 74 80 84 86M46 96C60 95 74 100 84 106M46 116C60 115 74 120 84 126','#D9A441',6)+pa('M124 22H150V98L137 84L124 98Z','url(#g)'))
# 11
rays=''.join(ln(f'M{124+22*math.cos(t):.1f} {116+22*math.sin(t):.1f}L{124+36*math.cos(t):.1f} {116+36*math.sin(t):.1f}','#FF6B6B',7) for t in [math.radians(a) for a in (135,180,225,270,315)])
add('webstudio','AI 웹스튜디오','AI WEB STUDIO',lg('a','#5B21B6','#FF6B6B'),
 rc(16,24,162,140,W,16,'stroke="url(#a)" stroke-width="10"')+pa('M12 38A16 16 0 0 1 28 20H166A16 16 0 0 1 182 38V58H12Z','url(#a)')+ci(32,39,6,W)+ci(50,39,6,W)+ci(68,39,6,W)+
 rc(34,74,48,40,'#C084FC',4)+ln('M36 130H76M36 146H62M98 80H158','#a98ae0',7)+rays+pa('M116 108L186 138L158 148L180 172L166 185L144 160L134 188Z','#FF5A5F','stroke="#fff" stroke-width="7" stroke-linejoin="round" paint-order="stroke"'))
# 12
add('debtguide','빚 길잡이','DEBT GUIDE',lg('l','#6EE7B7','#e9fbf4',1,0,0,0)+lg('r2','#6EE7B7','#e9fbf4',0,0,1,0)+lg('t','#1a7b74','#0D3B36')+'<clipPath id="tw"><path d="M80 78H120L132 172H68Z"/></clipPath>',
 pa('M82 42L6 22V70L82 56Z','url(#l)')+pa('M118 42L194 22V70L118 56Z','url(#r2)')+ln('M36 168V122C36 100 48 88 66 82M164 168V122C164 100 152 88 134 82','#6EE7B7',14,'style="stroke-linecap:butt"')+
 pa('M78 76H122L136 174H64Z',W)+'<g clip-path="url(#tw)">'+rc(60,70,80,110,'url(#t)')+''.join(pa(f'M56 {y}L144 {y-34}V{y-20}L56 {y+14}Z',W) for y in (120,152))+'</g>'+pa('M92 172V156A8 8 0 0 1 108 156V172Z','#6EE7B7')+
 rc(70,68,60,10,'#115E59',3)+rc(82,38,36,30,'#115E59',2)+rc(90,43,20,20,'#FDE68A',2)+pa('M76 38L100 16L124 38Z','#0D3B36')+ln('M100 18V9','#0D3B36',5)+pa('M12 184C46 164 154 164 188 184V188H12Z','#115E59'))
# 13
add('momentum','GIP 모멘텀','GIP MOMENTUM',lg('a','#2563EB','#172554',1,0,0,1)+lg('g','#6b6f7c','#E2B541',0,1,1,0),
 pa('M14 184V156H46V130H78V104H110V78H142V52H176V184Z','url(#a)')+ln('M16 116L68 66L92 86L150 32','url(#g)',11,'style="stroke-linecap:butt;stroke-linejoin:miter"')+pa('M176 8L168 52L132 16Z','#E2B541')+
 ci(146,146,43,W)+ci(146,146,36,W,'stroke="#D4AF37" stroke-width="8"')+pa('M166 126L153 153L139 139Z','#D4AF37')+pa('M126 166L139 139L153 153Z','#172554')+ci(146,146,4,W))
# 14
pins=''
for k in range(3):
    o=70+k*14
    pins+=ln(f'M{o} 42V34M{o} 98V106M56 {o-14}H48M112 {o-14}H120' if k==1 else f'M{o} 42V36M{o} 98V104M56 {o-14}H50M112 {o-14}H118',W,4)
nod=''
for d,x,y in [('M70 42V34L60 26',57,24),('M98 42V34L108 26',111,24),('M84 42V22',84,20),('M56 56H46L36 46',34,44),('M56 70H34',32,70),('M56 84H46L36 94',34,96),('M112 56H122L132 46',134,44),('M112 70H134',136,70),('M112 84H122L132 94',134,96),('M70 98V106L60 114',57,116),('M98 98V106L108 114',111,116),('M84 98V118',84,120)]:
    nod+=ln(d,W,4)+ci(x,y,5,W)
add('agents','업종별 AI 에이전트 스튜디오','AI AGENTS',lg('a','#2f6fd6','#1E40AF')+lg('c','#4fdcf0','#22a5c8'),
 pa('M100 58H176A14 14 0 0 1 190 72V148A14 14 0 0 1 176 162H172V186L146 162H100A14 14 0 0 1 86 148V72Z','url(#c)')+
 pa('M26 6H142A18 18 0 0 1 160 24V116A18 18 0 0 1 142 134H78L42 170V134H26A18 18 0 0 1 8 116V24A18 18 0 0 1 26 6Z','url(#a)','stroke="#fff" stroke-width="9" paint-order="stroke"')+nod+
 rc(56,42,56,56,'#1E40AF',8,'stroke="#fff" stroke-width="5"')+ln('M67 86L78 55L89 86M71 76H85M101 55V86',W,5.5))
# 15
add('d2cengine','K-브랜드 해외 직판 엔진','D2C ENGINE',lg('o','#F58A3C','#EA580C')+lg('k','#4b5563','#1F2937'),
 ln('M150 30C196 26 200 56 168 76','#EA580C',10)+f'<circle cx="92" cy="88" r="72" fill="#fff" stroke="url(#k)" stroke-width="10"/><g fill="none" stroke="#374151" stroke-width="7"><ellipse cx="92" cy="88" rx="33" ry="72"/><path d="M92 16V160M20 88H164M32 50H152M32 126H152"/></g>'+
 ln('M20 130C2 148 28 166 76 156',W,26)+ln('M22 128C2 148 30 166 78 155','url(#o)',13)+pa('M70 132L108 144L80 176Z','#EA580C','stroke="#fff" stroke-width="6" paint-order="stroke"')+
 pa('M146 96L192 114V168L146 190L102 168V114Z',W,'stroke="#fff" stroke-width="12" stroke-linejoin="round"')+pa('M146 98L190 114L146 132L104 114Z','#F9A066')+pa('M104 118L144 136V188L104 168Z','#EA580C')+pa('M190 118L149 136V188L190 168Z','#C2410C')+pa('M124 106L168 124V140L160 143V127L116 109Z','#FFE3CF'))
# 16
add('publicshorts','공공 쇼츠 광고 대행','PUBLIC SHORTS',lg('a','#2d5a92','#1E3A5F')+lg('y','#FDE047','#F2B90F',0,0,0,1),
 pa('M96 40L168 14Q178 12 178 24V98L150 92Z','url(#y)')+pa('M20 34Q20 14 38 22L160 86Q172 94 160 104L38 176Q20 184 20 164Z','url(#a)','stroke="#fff" stroke-width="9" paint-order="stroke"')+pa('M62 68L108 97L62 128Z','#FACC15','stroke="#fff" stroke-width="7" stroke-linejoin="round"')+
 pa('M142 92L198 122V134H190V172H198V192H86V172H94V134H86V122Z',W)+pa('M142 98L190 124V129H94V124Z','url(#y)')+''.join(rc(x,135,11,37,'#F2B90F',1) for x in (102,121,140,159,176) if x<175)+rc(178-1,135,0,37,'#F2B90F')+rc(92,175,100,11,'#F2B90F',2))
# 17
add('proshorts','전문직 숏폼 대행','GIP PRO SHORTS',lg('a','#0c7a5c','#064E3B')+'<clipPath id="m"><rect x="52" y="8" width="72" height="118" rx="36"/></clipPath>',
 rc(52,8,72,118,'url(#a)',36)+'<g clip-path="url(#m)">'+''.join(ln(f'M50 {y}H74M102 {y}H126','#C5A059',8) for y in (46,64,82))+'</g>'+ln('M34 88V92A54 54 0 0 0 142 92V88','#064E3B',11)+rc(82,146,12,28,'#064E3B')+rc(50,172,76,14,'#064E3B',7)+badge(144,136,.56,'#C5A059','url(#a)','#EBD9AE'))
# 18
P=[(100,14),(178,58),(178,138),(22,138),(22,58)]
E=[(0,1),(1,2),(3,4),(4,0),(0,2),(0,3),(4,2),(1,3),(4,1)]
add('avatar','AI 가상 모델 스튜디오','AI AVATAR','<linearGradient id="a" gradientUnits="userSpaceOnUse" x1="10" y1="20" x2="190" y2="180"><stop offset="0" stop-color="#6D28D9"/><stop offset="1" stop-color="#EC4899"/></linearGradient>',
 ''.join(ln(f'M{P[a][0]} {P[a][1]}L{P[b][0]} {P[b][1]}','url(#a)',5) for a,b in E)+''.join(ci(x,y,12,'url(#a)') for x,y in P)+
 pa('M100 52C126 52 134 72 132 92C131 106 124 114 120 120V132C142 138 162 146 164 188H36C38 146 58 138 80 132V120C76 114 69 106 68 92C66 72 74 52 100 52Z','url(#a)','stroke="#fff" stroke-width="12" paint-order="stroke"'))
# 19
fing=''
for x,y in ((74,128),(88,138),(102,146),(115,150)):
    fing+=ln(f'M{x} {y}L{x-9} {y+11}',W,20)+ln(f'M{x} {y}L{x-9} {y+11}','#4aa13a',12.5)
add('partners','GIP 파트너 크리에이터','PARTNERS',lg('a','#15803D','#0b5a2c')+lg('b','#A3E635','#5bb52a',1,0,0,1)+lg('r','#0f6b35','#8fd433'),
 f'<circle cx="100" cy="104" r="80" fill="none" stroke="url(#r)" stroke-width="9"/>'+
 pa('M24 76L48 70L66 126L30 136Z','url(#a)')+pa('M176 76L152 70L134 126L170 136Z','url(#b)')+
 pa('M56 82L84 80L112 92L150 122C158 130 148 142 139 135L137 134C140 144 128 152 120 145C119 154 108 156 102 150L68 122Z','url(#a)')+
 fing+
 pa('M145 80L118 74C108 72 102 76 96 82L80 98C74 106 84 116 94 110L108 101L150 128L138 118Z','url(#b)','stroke="#fff" stroke-width="7" stroke-linejoin="round" paint-order="stroke"')+pa('M112 84L145 80L136 122L108 100Z','url(#b)')+
 ln('M98 60L124 38L136 50L166 22',W,20)+ln('M98 60L124 38L136 50L168 20','#5bb52a',9,'style="stroke-linecap:butt;stroke-linejoin:miter"')+pa('M188 4L180 42L150 14Z','#5bb52a','stroke="#fff" stroke-width="6" paint-order="stroke"')+
 ''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="#fff" stroke="{c}" stroke-width="7"/>' for x,y,c in ((72,29,'#15803D'),(100,184,'#3f9a34'))))
# 20
add('storylab','GIP 스토리랩','STORY LAB',lg('a','#3a3a46','#18181B')+lg('r','#c22a35','#7f1d1d',0,0,0,1),
 '<g transform="translate(-6 2) rotate(38 100 100)">'+pa('M82 4Q100 -12 118 4V96H82Z','url(#a)')+ln('M82 12H72V58','#B91C1C',6)+rc(80,96,40,16,'url(#r)',3)+pa('M83 116H117C124 138 116 160 100 190C84 160 76 138 83 116Z','url(#a)')+ln('M100 186V150',W,4)+ci(100,144,6,W)+'</g>'+
 ln('M20 184H112','#991B1B',6)+pa('M106 92H194V190H106Z',W)+pa('M112 98H126V108H143V98H161V108H178V98H192V126L184 134L190 186H164V166A12 12 0 0 0 140 166V186H114L120 134L112 126Z','url(#r)'))
# 21
add('cardeal-ai','AI 신차 흥정','CAR DEAL AI',lg('a','#2b6cb0','#1E293B',0,0,0,1)+lg('b','#38bdf8','#0b7dbb'),
 rc(143,34,12,146,'#1f5f95',3)+rc(116,176,66,12,'#1E293B',4)+ln('M106 52C124 34 174 34 192 52','#0EA5E9',8)+ci(149,34,11,'#0EA5E9')+ln('M180 48L164 108M180 48L196 108','#0EA5E9',4.5)+pa('M158 108H200C198 132 160 132 158 108Z','url(#b)')+ln('M110 50L98 82','#0EA5E9',4.5)+'<g transform="translate(-2 21) scale(.9)">'+
 pa('M30 116L40 82Q44 70 58 70H94Q108 70 112 82L122 116Q142 122 142 140V186H4V140Q4 122 30 116Z',W,'stroke="#fff" stroke-width="12"')+
 pa('M32 114L43 84Q46 76 56 76H92Q102 76 105 84L116 114Q136 120 136 138V166H12V138Q12 120 32 114Z','url(#a)')+pa('M44 112L52 90Q53 87 58 87H90Q95 87 96 90L104 112Z','#e8f4fd')+rc(16,160,26,24,'#1E293B',6)+rc(106,160,26,24,'#1E293B',6)+ln('M10 104H22M126 104H138','#27527f',10)+
 pa('M22 128L46 136Q42 146 28 144Q22 140 22 128ZM126 128L102 136Q106 146 120 144Q126 140 126 128Z',W)+ln('M54 152H94','#7cc7f2',7)+'</g>')
# 22
add('cardeal-pro','신차 흥정 대행(전문가)','CAR DEAL PRO',lg('a','#1f3a63','#0F172A')+lg('g','#DDBE80','#B08A40'),
 f'<circle cx="94" cy="94" r="74" fill="none" stroke="url(#a)" stroke-width="22"/>'+''.join(f'<path d="{d}" fill="none" stroke="url(#g)" stroke-width="22"/>' for d in ('M29.9 57A74 74 0 0 1 57 29.9','M131 29.9A74 74 0 0 1 158.1 57'))+
 pa('M26 86C60 66 128 66 162 86L160 106C136 104 124 112 116 128L108 164H80L72 128C64 112 52 104 28 106Z','url(#a)')+ci(94,96,20,'url(#g)')+ci(94,96,11,'#f3e3bd')+badge(146,140,.56,'#B08A40','url(#g)','#fff'))
# 23
add('quotecheck','견적서 해부기','QUOTE CHECK',lg('r','#ef4444','#b91c1c'),
 pa('M36 12H122L160 50V188H36Q24 188 24 176V24Q24 12 36 12Z',W,'stroke="#334155" stroke-width="10" stroke-linejoin="round"')+pa('M118 10L164 54H118Z','url(#r)')+ln('M46 48H96M46 72H84M46 96H74M46 120H74M46 144H84','#94A3B8',8)+
 ln('M156 148L184 176',W,34)+ci(126,116,50,W)+ln('M160 152L182 174','#DC2626',19)+f'<circle cx="126" cy="116" r="39" fill="#fff" stroke="#334155" stroke-width="10"/>'+ln('M126 64V96M126 136V168M74 116H106M146 116H178','#DC2626',7))
# 24
cal=''
for j,y in enumerate((78,106,134)):
    for i,x in enumerate((38,68,98,128)):
        if j==0 and i==0 or j==2 and i==3: continue
        cal+=rc(x,y,19,19,'#D97706' if (j,i) in((0,3),(1,2)) else '#3f3f46',3)
add('dealcal','수입차 할인 달력','IMPORT DEAL CAL',lg('g','#F59E0B','#D97706',0,0,0,1),
 rc(16,28,152,148,W,16,'stroke="#27272A" stroke-width="10"')+pa('M12 44A20 20 0 0 1 32 24H152A20 20 0 0 1 172 44V64H12Z','#27272A')+rc(44,10,15,34,'#F59E0B',7,'stroke="#fff" stroke-width="4"')+rc(125,10,15,34,'#F59E0B',7,'stroke="#fff" stroke-width="4"')+cal+badge(152,148,.5,'#27272A','url(#g)','#fff'))
# 25
add('stockfinder','신차 재고·빠른 출고 찾기','CAR STOCK FINDER',lg('a','#1d5f78','#12263f')+lg('t','#2dd4bf','#0f8f84'),
 ci(90,90,82,'url(#a)')+''.join(f'<circle cx="90" cy="90" r="{r}" fill="none" stroke="#5eead4" stroke-opacity=".6" stroke-width="3.5"/>' for r in (26,48,68))+ln('M90 10V170M10 90H170','#5eead4',2.5,'stroke-opacity=".5"')+pa('M90 90L136 24A80 80 0 0 1 154 42Z','#5eead4','fill-opacity=".45"')+ln('M90 90L146 34','#99F6E4',6)+ci(90,90,10,'#5eead4')+ci(48,48,7,'#5eead4')+
 pa('M50 156C62 144 74 142 84 138C98 120 116 112 136 112C154 112 164 126 176 134C190 136 196 142 196 156V170H50Z',W,'stroke="#fff" stroke-width="16" stroke-linejoin="round"')+rc(8,134,60,50,W,8)+
 pa('M54 158C64 146 76 144 86 140C100 124 116 116 136 116C152 116 162 128 174 137C188 139 194 144 194 156V166H54Z','url(#t)')+pa('M100 139C110 129 120 125 131 125V139ZM138 125C148 126 154 132 160 139H138Z','#eafffb')+
 ''.join(ci(x,166,15,W)+ci(x,166,11,'#12263f')+ci(x,166,4.5,'#99F6E4') for x in (86,162))+ln('M16 144H48M10 157H42M22 170H50','#14B8A6',5.5))
# 26
sl=''
for y,k,c in ((36,70,'#71717a'),(92,132,'#6d63d8'),(148,78,'#4F46E5')):
    sl+=ln(f'M18 {y}H182','#a1a1aa',12)+ln(f'M18 {y}H{k}','#27272A',12)+ci(k,y,23,W)+ci(k,y,18,c,'stroke="#27272A" stroke-width="7"')
add('trimpicker','옵션·트림 고르기','TRIM PICKER',lg('a','#7a72e8','#4F46E5'),sl+scal(146,146,33,12,W,'stroke="#fff" stroke-width="14"')+scal(146,146,33,12,'#4F46E5')+f'<circle cx="146" cy="146" r="25" fill="none" stroke="#fff" stroke-width="5"/>'+ln('M134 147L143 156L159 137',W,7))

import re
def uniq(slug,s): return re.sub(r'url\(#(\w+)\)',lambda m:f'url(#{slug}-{m[1]})',re.sub(r' id="(\w+)"',lambda m:f' id="{slug}-{m[1]}"',s))
def svg(slug,ko,en,defs,body,tile=False,size=None):
    inner=uniq(slug,f'<defs>{defs}</defs>{body}')
    if tile: inner=f'<rect width="240" height="240" rx="52" fill="#fff"/><g transform="translate(26 26) scale(.94)">{inner}</g>'
    vb='0 0 240 240' if tile else '0 0 200 200'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{ko} 마크"><title>{ko} · {en}</title>{inner}</svg>'
