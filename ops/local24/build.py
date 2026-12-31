'''24개국 456개: 새 18개국 × 공통 앱 19개(언어 글 t/*.txt), 한국 19개 모음. 쓰는 법: python3 ops/local24/build.py'''
import os,re,json,html,subprocess
from opencc import OpenCC
E=html.escape;H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/';O=R+'local/';V='2'
def rd(f):
    d={};c=''
    for l in open(f'{H}/t/{f}.txt'):
        l=l.rstrip('\n')
        if l.startswith('#'):c=l[1:]
        elif l: k,v=l.split('=',1);d[c+'.'+k]=v
    return d
TX={f:rd(f) for f in 'ko en de fr it es pt vi th zht ar'.split()}
TX['fr']={k:re.sub(r' (?=[:;!?%])','\u00a0',v).replace("'",'’') for k,v in TX['fr'].items()}
TX['it']={k:v.replace("'",'’') for k,v in TX['it'].items()}
for l in('de','es'):TX[l]={k:v.replace(' %','\u00a0%') for k,v in TX[l].items()}
TX['dech']={k:v.replace('ß','ss') for k,v in TX['de'].items()}
def rep(t,*p):
    o={}
    for k,v in t.items():
        for a,b in p:v=re.sub(a,b,v)
        o[k]=v
    return o
TX['enca']=rep(TX['en'],('petrol','gas'),('Petrol','Gas'),('Torch','Flashlight'),(r'\bFuel\b','Gas'))
TX['esmx']=rep(TX['es'],('Recuperar la fianza','Recuperar el depósito'),('¿Dejó el piso y no le devuelven la fianza\\?','¿Dejó la vivienda y no le devuelven el depósito?'),('La fianza fue','El depósito fue'),('Alquiler','Renta'),('alquiler','renta'),('Coche','Auto'),('coche','auto'),('de vídeo','de video'),('Añadir','Agregar'),('Entrada$','Enganche'),('Precio al contado','Precio de contado'),('aparcamiento','estacionamiento'),('Pulse','Toque'),('propietario','arrendador'),('Cuota mensual','Mensualidad'),('las cuotas','las mensualidades'),('La cuota','La mensualidad'),('contadores','medidores'))
TX['zhs']={k:OpenCC('tw2sp').convert(v).replace('行事历','日历').replace('瓦斯','煤气').replace('大众运输','公共交通').replace('薪资','工资').replace('摊','摊') for k,v in TX['zht'].items()}
TX['zhhk']=rep(TX['zht'],('平方公尺','平方米'),('瓦斯','煤氣'),('大眾運輸','公共交通'),('討回押金','取回按金'),('押金','按金'),('行事曆','日曆'),('加班費','超時工資'),('網路','網絡'),('影音','影片'))
NAME=dict(en='English',enca='English',de='Deutsch',dech='Deutsch',fr='Français',it='Italiano',es='Español',esmx='Español',pt='Português',vi='Tiếng Việt',th='ไทย',zht='中文',zhhk='繁體中文',zhs='简体中文',ar='العربية',ko='한국어')
APPS=[('deposit','deposit-back','↩'),('wages','unpaid-wages','!'),('overtime','overtime-check','+h'),('repair','repair-request','✕'),('refund','refund-letter','⇄'),('cancel','cancel-subscription','■'),('card','card-payoff','0'),('loan','loan-cost','Σ'),('rate','instalment-rate','%'),('split','bill-split','÷'),('room','room-split','½'),('unit','unit-price','100'),('commute','commute-cost','km'),('power','appliance-cost','W'),('move','move-planner','8'),('supply','emergency-supplies','L'),('scam','scam-first-steps','1'),('save','savings-goal','↑'),('iou','friend-loan','✎')]
LAT=("'Public Sans','Noto Sans KR',system-ui,sans-serif",'Public+Sans:wght@400;700;850&family=Noto+Sans+KR:wght@400;700;900')
def ft(n): return (f"'{n}','Noto Sans KR',sans-serif",n.replace(' ','+')+':wght@400;700;900&family=Noto+Sans+KR:wght@400;700;900')
W='wa';ML='mail'
# 나라: 이름, 언어(파일,코드,html), 로캘, 통화, 소수, 색(짙은,강조,강조글,바탕), 글꼴, 공유, 예시 값, 연락처, 경찰
def ex(rent,hr,ovn,ovx,gad,sub,gas,kwh,ps,bill,tip,ua,uc,car,cary,cardy,ret):
    r=lambda x:round(x) if x>=20 else round(x,2)
    return dict(rent=rent,dep=rent*2,ded=r(rent*.1),wage=r(hr*80),hr=hr,ovn=ovn,ovx=ovx,gad=gad,sub=sub,gas=gas,kwh=kwh,**{'pass':ps},bill=bill,tip=tip,ua=ua,uc=uc,car=car,cary=cary,cardy=cardy,ret=ret)
C={
'vn':('베트남',[('vi','vi','vi')],{'vi':'vi-VN'},'VND',0,('#12403a','#ffc94a','#12302c','#f1f7f4'),ft('Be Vietnam Pro'),ML,ex(5000000,50000,48,1.5,500000,100000,21000,2500,200000,450000,0,32000,54000,500000000,9,30,7),['https://vcc.gov.vn/','https://congdoanvietnam.vn/','https://bocongan.gov.vn/'],'113'),
'th':('태국',[('th','th','th')],{'th':'th-TH'},'THB',2,('#3b1f55','#ffb547','#2c1540','#f7f3fa'),ft('Noto Sans Thai'),'line',ex(9000,60,48,1.5,900,199,35,4.5,1200,850,10,45,75,700000,5,16,7),['https://www.ocpb.go.th/','https://eservice.labour.go.th/','tel:1441'],'191'),
'sg':('싱가포르',[('en','en','en'),('zhs','zh','zh-SG')],{'en':'en-SG','zh':'zh-SG'},'SGD',2,('#3a1d2b','#7fe0c3','#1c3b32','#f8f4f6'),ft('Noto Sans SC'),W,ex(1200,14,44,1.5,60,15,2.8,.3,128,86,10,5.2,8.6,100000,3,26,7),['https://www.case.org.sg/','https://www.mom.gov.sg/','https://www.scamshield.gov.sg/'],'999'),
'tw':('대만',[('zht','zh','zh-TW')],{'zh':'zh-TW'},'TWD',0,('#24324a','#ff9f8a','#3a1710','#f3f6fa'),ft('Noto Sans TC'),'line',ex(15000,210,40,1.34,1200,270,30,3.5,1200,980,10,65,105,800000,4,15,7),['https://cpc.ey.gov.tw/','https://www.mol.gov.tw/','https://165.npa.gov.tw/'],'110'),
'hk':('홍콩',[('zhhk','zh','zh-HK'),('en','en','en')],{'zh':'zh-HK','en':'en-HK'},'HKD',2,('#0f3d4c','#ffd166','#2b2400','#eff7f9'),ft('Noto Sans TC'),W,ex(9000,60,44,1,400,78,23,1.4,600,520,10,28,46,250000,4,30,7),['https://www.consumer.org.hk/','https://www.labour.gov.hk/','https://www.adcc.gov.hk/'],'999'),
'au':('호주',[('en','en','en-AU')],{'en':'en-AU'},'AUD',2,('#4a2411','#f7c873','#3a1b0b','#fbf6f0'),LAT,ML,ex(1800,32,38,1.5,80,17,1.9,.33,180,96,0,5.5,8.9,35000,8,20,30),['https://www.accc.gov.au/','https://www.fairwork.gov.au/','https://www.scamwatch.gov.au/'],'000'),
'gb':('영국',[('en','en','en-GB')],{'en':'en-GB'},'GBP',2,('#1f2a5a','#ffb3c1','#3b0f1c','#f4f5fb'),LAT,ML,ex(900,13,37.5,1.5,45,11,1.4,.27,120,68,12.5,3.2,5.1,18000,8,24,14),['https://www.citizensadvice.org.uk/consumer/','https://www.acas.org.uk/','https://www.reportfraud.police.uk/'],'999'),
'de':('독일',[('de','de','de')],{'de':'de-DE'},'EUR',2,('#22313a','#f2c14e','#2b2205','#f3f6f7'),LAT,ML,ex(800,15,40,1.25,50,13,1.8,.36,63,64,10,3.5,5.6,25000,6,14,14),['https://www.verbraucherzentrale.de/','https://www.bmas.de/','https://www.sperr-notruf.de/'],'110'),
'fr':('프랑스',[('fr','fr','fr')],{'fr':'fr-FR'},'EUR',2,('#26255f','#ff8f6b','#3a1204','#f5f5fc'),LAT,ML,ex(750,13,35,1.25,50,13,1.8,.22,75,58,0,3.4,5.4,20000,6,18,14),['https://signal.conso.gouv.fr/','https://code.travail.gouv.fr/','https://17cyber.gouv.fr/'],'17'),
'it':('이탈리아',[('it','it','it')],{'it':'it-IT'},'EUR',2,('#1f4a35','#f6b8a2','#3f170b','#f3f8f5'),LAT,W,ex(700,10,40,1.15,50,13,1.8,.28,40,62,0,3.3,5.3,20000,7,18,14),['https://www.agcm.it/','https://www.ispettorato.gov.it/','https://www.commissariatodips.it/'],'112'),
'es':('스페인',[('es','es','es')],{'es':'es-ES'},'EUR',2,('#5a1f2e','#ffcf5c','#3b1019','#fcf5f5'),LAT,W,ex(750,10,40,1.25,50,13,1.5,.2,40,52,0,3.1,5,20000,8,20,14),['https://www.consumo.gob.es/','https://www.mites.gob.es/itss/','https://www.incibe.es/linea-de-ayuda-en-ciberseguridad'],'112'),
'ch':('스위스',[('dech','de','de-CH'),('fr','fr','fr-CH'),('it','it','it-CH')],{'de':'de-CH','fr':'fr-CH','it':'it-CH'},'CHF',2,('#31424f','#ff9a8b','#3b0f09','#f4f7f8'),LAT,ML,ex(1500,28,42,1.25,70,20,1.8,.29,80,92,0,5.4,8.8,30000,5,12,14),['https://www.konsumentenschutz.ch/','https://www.seco.admin.ch/','https://www.ncsc.admin.ch/'],'117'),
'ca':('캐나다',[('enca','en','en-CA'),('fr','fr','fr-CA')],{'en':'en-CA','fr':'fr-CA'},'CAD',2,('#4d1d1d','#b9e0f2','#14323f','#fbf5f4'),LAT,ML,ex(1500,20,40,1.5,80,19,1.5,.15,120,88,15,5.2,8.5,35000,7,20,30),['https://ised-isde.canada.ca/site/office-consumer-affairs/en','https://www.canada.ca/en/services/jobs/workplace.html','https://antifraudcentre-centreantifraude.ca/'],'911'),
'br':('브라질',[('pt','pt','pt-BR')],{'pt':'pt-BR'},'BRL',2,('#114a3f','#ffd23f','#2e2600','#eff8f4'),LAT,W,ex(1500,12,44,1.5,200,40,6.2,.95,220,180,10,14,23,80000,25,300,7),['https://www.consumidor.gov.br/','https://www.gov.br/trabalho-e-emprego/pt-br','https://www.bcb.gov.br/'],'190'),
'mx':('멕시코',[('esmx','es','es-MX')],{'es':'es-MX'},'MXN',2,('#4c1a4a','#ff9ecb','#3d0a28','#fbf4fa'),LAT,W,ex(8000,45,48,2,700,199,24,2,500,650,10,48,79,350000,14,60,5),['https://www.gob.mx/profeco','https://www.gob.mx/profedet','https://www.gob.mx/condusef'],'911'),
'ae':('아랍에미리트',[('ar','ar','ar'),('en','en','en')],{'ar':'ar-AE-u-nu-latn','en':'en-AE'},'AED',2,('#2c2a4a','#e7c27d','#33240a','#f6f5fa'),ft('Noto Sans Arabic'),W,ex(4000,30,48,1.25,200,40,2.7,.38,300,240,0,14,23,80000,4,36,14),['https://u.ae/','https://www.mohre.gov.ae/','https://www.moi.gov.ae/'],'999'),
'sa':('사우디아라비아',[('ar','ar','ar'),('en','en','en')],{'ar':'ar-SA-u-ca-gregory-nu-latn','en':'en-SA-u-ca-gregory-nu-latn'},'SAR',2,('#1e3f2c','#d9e8a0','#22300a','#f3f8f4'),ft('Noto Sans Arabic'),W,ex(2500,25,48,1.5,200,40,2.3,.18,200,220,0,14,23,80000,5,30,7),['https://mc.gov.sa/','https://www.hrsd.gov.sa/','https://my.gov.sa/'],None),
'za':('남아프리카공화국',[('en','en','en-ZA')],{'en':'en-ZA'},'ZAR',2,('#173f5c','#ffc857','#2f2300','#f1f6fa'),LAT,W,ex(6000,40,45,1.5,700,159,22,3.5,800,560,10,45,74,250000,12,21,7),['https://thencc.org.za/','https://www.ccma.org.za/','https://www.sabric.co.za/'],'10111')}
KR=[('전세 안심 점검','계약 전에 보증금이 안전한지 스스로 봅니다','/jeonse/','전'),('전세와 상가 계약 점검관','재계약을 말할 때와 5% 상한을 확인합니다','/leasecheck/','5%'),('입주 점검 도우미','새 집의 흠을 목록으로 남깁니다','/precheck/','✓'),('근로계약서 바로쓰기','꼭 적을 항목이 담긴 초안을 만듭니다','/contract/','계'),('임금명세서 3분','공제액까지 담은 명세서를 만듭니다','/payslip/','3'),('연차 계산소','남은 연차와 다음 연차 날짜를 봅니다','/annual/','15'),('최저임금 안심 확인','내 월급이 2027년 기준을 넘는지 봅니다','/minwage/','₩'),('주 52시간 지킴표','이번 주에 남은 시간을 셉니다','/week52/','52'),('퇴직금 미리보기','퇴직금과 받을 날짜를 계산합니다','/severance/','퇴'),('반품·환불 기한 계산','환불받을 수 있는 마지막 날을 셉니다','/withdraw/','7'),('보험금 다시 묻기','거절 이유를 묻는 글을 만듭니다','/claimask/','?'),('보조24','받을 수 있는 지원금을 찾습니다','https://bojo24.co.kr/','24'),('빚 길잡이','공공 채무조정 제도를 알아봅니다','https://bojo24.co.kr/debt/','0'),('사회보장 다풀어','실업급여부터 육아휴직까지 찾습니다','/welfare/','44'),('금리 갈아타기 도움','대출을 옮길 때와 수수료를 견줍니다','/refi/','%'),('부모님 안심','떨어져 사는 부모님 안부를 챙깁니다','/ansim/','안'),('진료 전 한 장','의사에게 보여 줄 증상을 정리합니다','/clinicnote/','+'),('집안일·식비 100','빨래, 장보기, 보관을 돕는 도구입니다','/salim/','100'),('집·이웃 100','요금, 난방, 층간 소음을 푸는 도구입니다','/jip/','집')]
FT='<script src="https://baroapp.kr/shared/gip-stat.js?v=1" defer></script><script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="guard" defer></script>'
def head(t,d,u,hl,dr,og,k,p,pk,ti,ff,gf,x=''):
    return f'''<!DOCTYPE html><html lang="{hl}"{' dir="rtl"' if dr else ''}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)}</title><meta name="description" content="{E(d)}"><link rel="canonical" href="{u}"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}"><meta property="og:url" content="{u}"><meta property="og:image" content="{og}"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="{k}">{x}<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={gf}&display=swap"><link rel="stylesheet" href="/local/style.css?v=3"><link rel="stylesheet" href="/local/e24/s.css?v={V}"><style>:root{{--k:{k};--p:{p};--pk:{pk};--t:{ti};--ff:{ff}}}</style>'''
def svg(g,k,p,pk):
    fs={1:270,2:200,3:150}.get(len(g),100)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" fill="{p}"/><path d="M0 392h512v120H0z" fill="{k}"/><text x="256" y="{205+fs*.36:.0f}" text-anchor="middle" font-family="Noto Sans CJK SC,Noto Sans,DejaVu Sans,sans-serif" font-weight="900" font-size="{fs}" fill="{pk}">{E(g)}</text></svg>'
def foot(X):
    return f'''<footer class="np"><div class="w">{X('free','p')}{X('run','p')}{X('rv','p')}<p>{X('gip','a',' class="gp" href="%GW%"')}</p><p><a href="/local/">{X('more')}</a> &nbsp; <a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a> &nbsp; <a href="tel:+8227833114" dir="ltr">+82-2-783-3114</a> &nbsp; <a href="https://www.gipax.kr/#privacy">{X('pv')}</a> &nbsp; <a href="https://www.gipax.kr/#terms">{X('tm')}</a></p></div></footer>'''
def main():
    os.makedirs(O+'e24',exist_ok=True)
    for l,t in TX.items(): open(f'{O}e24/{l}.js','w').write(f'(window.X24=window.X24||{{}})["{l}"]='+json.dumps(t,ensure_ascii=False)+';')
    for a,b in(('e24.js','e.js'),('app24.js','app.js'),('s.css','s.css')): open(O+'e24/'+b,'w').write(open(f'{H}/{a}').read())
    ALL=[]
    for c,(kn,langs,locs,cur,dec,(k,p,pk,ti),(ff,gf),sh,exv,ct,pol) in C.items():
        f0,d,hl=langs[0];X0=TX[f0];rtl=d=='ar';B=O+c+'/';og=f'https://www.gipax.kr/local/{c}/og.png'
        T=lambda z,tag='span',a='',X0=X0:f'<{tag} data-t="{z}"{a}>{E(X0["frame."+z])}</{tag}>'
        cts=[]
        for n,x in enumerate(ct,1):
            cts.append([n,x[4:] if x.startswith('tel:') else re.sub(r'^https://(www\.)?','',x).split('/')[0],x])
        if pol: cts.append([4,pol,'tel:'+pol])
        unit='mi' if c=='gb' else 'km'
        Z=dict(c=c,langs=[[x[1],NAME[x[0]]] for x in langs]+[['ko','한국어']],hl={x[1]:x[2] for x in langs}|{'ko':'ko'},locs=locs|{'ko':'ko-KR'},loc=locs[d],cur=cur,dec=dec,share=sh,unit=unit,tiny=1 if dec else 100,noint=c in('ae','sa'),ex=exv,ct=cts)
        SH={'wa':'WhatsApp','line':'LINE'}.get(sh)
        js='var X24_=window.X24;window.X24={ko:X24_.ko,'+','.join(f'{x[1]}:X24_.{x[0]}' for x in langs)+'};window.S={};Object.keys(X24.ko).forEach(function(k){if(k.indexOf("frame.")==0){var o=S[k.slice(6)]={};Object.keys(X24).forEach(function(l){o[l]=X24[l][k]})}});window.Z='+json.dumps(Z,ensure_ascii=False)+';'
        js+='Z.x=function(O){return{name:O(APP+".name"),h1:O(APP+".h1"),p:O(APP+".p")'+(f',share:"{SH}"' if SH else '')+'}};'
        os.makedirs(B,exist_ok=True);open(B+'z.js','w').write(js)
        LS=''.join(f'<script src="/local/e24/{x}.js?v={V}"></script>' for x in['ko']+[y[0] for y in langs])
        ft=foot(T).replace('%GW%',f'/global/{c}/');li=''
        for n,(a,slug,g) in enumerate(APPS):
            if a=='commute' and unit=='mi': g='mi'
            P=B+slug+'/';os.makedirs(P,exist_ok=True);u=f'https://www.gipax.kr/local/{c}/{slug}/';ALL.append(u)
            nm,h1,pp=(X0[f'{a}.{z}'] for z in('name','h1','p'));open(P+'icon.svg','w').write(svg(g,k,p,pk))
            json.dump(dict(name=nm,short_name=nm[:24],start_url=f'/local/{c}/{slug}/',scope=f'/local/{c}/{slug}/',display='standalone',background_color='#ffffff',theme_color=k,lang=hl,dir='rtl' if rtl else 'ltr',icons=[dict(src=f'icon-{z}.png',sizes=f'{z}x{z}',type='image/png',purpose=q) for z in(192,512) for q in('any','maskable')]),open(P+'app.webmanifest','w'),ensure_ascii=False)
            ld=json.dumps({"@context":"https://schema.org","@type":"WebApplication","name":nm,"url":u,"description":pp,"inLanguage":[x[2] for x in langs]+['ko'],"applicationCategory":"UtilitiesApplication","operatingSystem":"Web","offers":{"@type":"Offer","price":"0","priceCurrency":cur}},ensure_ascii=False)
            rel=''.join(f'<a href="/local/{c}/{APPS[(n+j)%19][1]}/" data-r="{APPS[(n+j)%19][0]}">{E(X0[APPS[(n+j)%19][0]+".name"])}</a>' for j in(1,2,3,6))
            Y=lambda z,tag:f'<{tag} data-t="{z}">{E(X0[a+"."+z])}</{tag}>'
            open(P+'index.html','w').write(head(f'{nm} | {h1}',pp,u,hl,rtl,og,k,p,pk,ti,ff,gf,f'<link rel="manifest" href="app.webmanifest"><link rel="icon" href="icon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="icon-192.png">')+f'''<script type="application/ld+json">{ld}</script></head><body>
<header class="np"><div class="w"><a class="br" href="/local/{c}/apps/"><img src="icon.svg" alt="" width="38" height="38">{Y('name','span')}</a><div class="lg" role="group" aria-label="Language"></div></div></header>
<main><div class="hero"><div class="w">{Y('h1','h1')}{Y('p','p')}</div></div>
<div class="w m"><form id="fm" autocomplete="off"></form><div><div id="res" aria-live="polite"><p id="oh"></p><p id="os"></p><dl id="or"></dl></div><div class="tw"><div id="tlw">{T('tl','h2')}<ul id="tl"></ul></div><div class="b"><button type="button" class="ln" id="ic">{T('ic')}</button><button type="button" class="ln" id="rs">{T('rs')}</button><button type="button" class="ln" id="in" hidden>{T('inst')}</button></div>{T('eg','small')}</div></div></div>
<section class="s tint"><div class="w two"><div>{T('doct','h2')}<pre id="doc" tabindex="0"></pre><div class="b np"><button type="button" class="bt" id="cp">{T('cp')}</button><button type="button" class="ln" id="sh">{T('share')}</button><button type="button" class="ln" id="sv">{T('sv')}</button><button type="button" class="ln" id="pr">{T('pr')}</button></div><p id="msg" role="status"></p></div>
<div class="np"><div id="callb">{T('call','h2')}<pre id="call" tabindex="0"></pre><div class="b"><button type="button" class="ln" id="cc">{T('cp')}</button></div></div>{T('ctt','h2')}<ul class="c" id="ct"></ul></div></div></section>
<section class="s np"><div class="w two"><div>{T('rec','h2')}{T('recp','p')}<form id="rf"><div><label for="r1">{T('r1')}</label><input id="r1" maxlength="120"></div><div><label for="r2">{T('r2')}</label><input id="r2" maxlength="80"></div><button class="bt" type="submit">{T('ad')}</button></form><ul id="rl"></ul>{T('none','p',' id="rn"')}</div><div>{T('note','h2')}<ul id="no"></ul></div></div></section>
<section class="s tint np"><div class="w"><h2><a href="/local/{c}/apps/" data-t="apps">{E(X0['frame.apps'])}</a></h2><p class="rel">{rel}</p></div></section></main>
{ft}{LS}<script>var APP='{a}',SLUG='{slug}'</script><script src="/local/{c}/z.js?v={V}"></script><script src="/local/e24/e.js?v={V}"></script><script src="/local/e24/app.js?v={V}"></script>{FT}</body></html>''')
            li+=f'<li><a href="/local/{c}/{slug}/"><i aria-hidden="true" dir="ltr" style="font-size:{[0,30,24,18][len(g)]}px">{E(g)}</i><span><b data-t="{a}.name">{E(nm)}</b><span data-t="{a}.h1">{E(h1)}</span></span></a></li>'
        os.makedirs(B+'apps',exist_ok=True);u=f'https://www.gipax.kr/local/{c}/apps/';ALL.append(u);t=X0['frame.apps']
        X=lambda z,tag='span',a='':f'<{tag} data-t="frame.{z}"{a}>{E(X0["frame."+z])}</{tag}>'
        open(B+'icon.svg','w').write(svg('19',k,p,pk))
        lb=''.join(f'<button type="button" data-l="{x[1]}" lang="{x[2]}">{NAME[x[0]]}</button>' for x in langs)+'<button type="button" data-l="ko" lang="ko">한국어</button>'
        open(B+'apps/index.html','w').write(head(f'{t} | GIPAX ORBIT',X0['frame.hubp'],u,hl,rtl,og,k,p,pk,ti,ff,gf,f'<link rel="icon" href="/local/{c}/icon.svg">')+f'''</head><body class="ap"><header><div class="w"><a class="br" href="/local/{c}/apps/"><img src="/local/{c}/icon.svg" alt="" width="38" height="38">{X('apps')}</a><div class="lg" role="group" aria-label="Language">{lb}</div></div></header>
<main><div class="hero"><div class="w">{X('hub','h1')}{X('hubp','p')}</div></div><div class="w"><ul class="al">{li}</ul></div></main>{foot(X).replace('%GW%',f'/global/{c}/')}{LS}<script src="/local/{c}/z.js?v={V}"></script><script src="/local/e24/h.js?v={V}"></script>{FT}</body></html>''')
        open(B+'index.html','w').write(f'<!DOCTYPE html><html lang="{hl}"><head><meta charset="utf-8"><title>{E(t)}</title><link rel="canonical" href="{u}"><meta http-equiv="refresh" content="0;url=/local/{c}/apps/"></head><body><a href="/local/{c}/apps/">{E(t)}</a></body></html>')
    open(O+'e24/h.js','w').write(open(H+'/h.js').read())
    # 한국 19
    k,p,pk,ti='#1d3557','#f4a6b0','#3a0d16','#f3f6fa';B=O+'kr/';os.makedirs(B+'apps',exist_ok=True);u='https://www.gipax.kr/local/kr/apps/';ALL.append(u);assert len(KR)==19
    for _,_,h,_ in KR: assert h[0]!='/' or os.path.exists(R+h[1:]+'index.html'),h
    KO=TX['ko'];X=lambda z,tag='span',a='':f'<{tag}{a}>{E(KO["frame."+z])}</{tag}>'
    li=''.join(f'<li><a href="{h}"><i aria-hidden="true" style="font-size:{[0,30,24,18][len(g)]}px">{g}</i><span><b>{n}</b><span>{q}</span></span></a></li>' for n,q,h,g in KR)
    open(B+'icon.svg','w').write(svg('19',k,p,pk))
    open(B+'apps/index.html','w').write(head('한국 무료 앱 19개 | 지팍스 오르빗','집, 일, 돈, 건강 문제를 푸는 무료 앱 19개입니다. 설치와 가입 없이 바로 씁니다.',u,'ko',0,'https://www.gipax.kr/local/kr/og.png',k,p,pk,ti,"'Noto Sans KR',sans-serif",'Noto+Sans+KR:wght@400;700;900','<link rel="icon" href="/local/kr/icon.svg">')+f'''</head><body class="ap"><header><div class="w"><a class="br" href="/local/kr/apps/"><img src="/local/kr/icon.svg" alt="" width="38" height="38"><span>한국 무료 앱 19</span></a></div></header><main><div class="hero"><div class="w"><h1>집, 일, 돈 문제를 스스로 풀어 보세요</h1><p>필요한 일을 고르면 금액과 날짜, 쓸 글이 나옵니다.</p></div></div><div class="w"><ul class="al">{li}</ul></div></main><footer><div class="w">{X('free','p')}{X('run','p')}<p><a class="gp" href="/homes/">GIP-슈퍼 앱: 필요한 일 찾기</a></p><p><a href="/local/">24개국 앱 모두 보기</a> &nbsp; <a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a> &nbsp; <a href="tel:027833114">02-783-3114</a> &nbsp; <a href="/#privacy">개인정보처리방침</a> &nbsp; <a href="/#terms">이용약관</a></p></div></footer>{FT}</body></html>''')
    open(B+'index.html','w').write(f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>한국 무료 앱 19개</title><link rel="canonical" href="{u}"><meta http-equiv="refresh" content="0;url=/local/kr/apps/"></head><body><a href="/local/kr/apps/">한국 무료 앱 19개</a></body></html>')
    sm=R+'sitemap.xml';t=open(sm).read();new=[u for u in ALL if f'<loc>{u}</loc>' not in t]
    open(sm,'w').write(t.replace('</urlset>',''.join(f'<url><loc>{u}</loc></url>' for u in new)+'</urlset>'));print(len(ALL),'새 주소',len(new))
CN=[('kr','한국'),('jp','일본'),('cn','중국'),('tw','대만'),('hk','홍콩'),('vn','베트남'),('th','태국'),('id','인도네시아'),('sg','싱가포르'),('in','인도'),('ae','아랍에미리트'),('sa','사우디아라비아'),('us','미국'),('ca','캐나다'),('mx','멕시코'),('br','브라질'),('gb','영국'),('de','독일'),('fr','프랑스'),('it','이탈리아'),('es','스페인'),('ch','스위스'),('au','호주'),('za','남아프리카공화국')]
LN=dict(us='영어, 스페인어',cn='중국어',jp='일본어, 영어',id='인도네시아어',kr='한국어');LN['in']='영어, 힌디어'
KL=dict(en='영어',de='독일어',fr='프랑스어',it='이탈리아어',es='스페인어',pt='포르투갈어',vi='베트남어',th='태국어',zh='중국어',ar='아랍어')
def hub():
    f=O+'index.html';s=open(f).read();D='24개국에서 겪는 돈과 생활 문제를 푸는 무료 앱 456개입니다. 한국어로 읽고 그 나라 말로 된 편지를 만듭니다.'
    s=re.sub(r'<title>.*?</title>','<title>나라별 불편 해소 앱 456 | GIP-슈퍼 앱</title>',s);s=re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*',lambda m:m[1]+D,s);s=re.sub(r'(og:title" content=")[^"]*',r'\1나라별 불편 해소 앱 456',s)
    s=re.sub(r'<p class="i">.*?</p>',f'<p class="i">{D} 가입하지 않고, 되찾은 돈에서 수수료를 받지 않습니다.</p>',s,flags=re.S)
    li=''.join(f'<a href="/local/{c}/apps/{"" if c=="kr" else "?l=ko"}"><img src="/local/{c}/icon.svg" alt="" width="52" height="52" loading="lazy"><span><b>{n}</b><span>앱 19개, {LN.get(c) or ", ".join(KL[x[1]] for x in C[c][1])}</span></span></a>' for c,n in CN);assert len(CN)==24
    s=re.sub(r'<!--n24-->.*?<!--/n24-->','',s,flags=re.S)
    s=s.replace('<ul><li',f'<!--n24--><style>.n24{{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:0 28px;margin:0 0 56px}}.n24 a{{display:flex;gap:14px;align-items:center;padding:12px 0;border-top:1px solid #d9c5c7;text-decoration:none;min-height:76px}}.n24 img{{border-radius:8px;flex:none}}.n24 b,.n24 span span{{display:block}}.n24 b{{font-size:20px;line-height:1.3}}.n24 span span{{font-size:16px}}.n24 a:hover b{{text-decoration:underline}}</style><div class="n24">{li}</div><h2 style="margin:0 0 16px">나라마다 하나씩, 더 깊게 만든 앱</h2><!--/n24--><ul><li',1)
    open(f,'w').write(s)
if __name__=='__main__': main();hub()
