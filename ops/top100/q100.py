"""세계 수준 품질 100: 모든 홈, 앱, 24개국 화면, 묶음 상품 화면을 한 장도 빼지 않고 같은 100가지로 잰다 (2026-12-28 대표 지시).
쓰는 법: python3 ops/top100/q100.py [--web] [--part 1/4] [--only 경로조각]    결과: ops/top100/today/result.json
 --web 을 주면 브라우저로도 연다(36가지). 안 주면 파일만 읽는다(64가지). 다른 홈 저장소는 gipax-kr 옆이나 그 옆 ext/ 에 둔다.
항목마다 해당하는 화면만 센다. 해당하지 않는 화면은 통과로 세지 않고 뺀다. 기준을 느슨하게 해서 통과시키지 않는다.
빼는 곳과 까닭: 65번은 신문 기사(/column/)의 사실 서술, 63번은 남의 코드가 맞는지 읽어 보기만 하는 버그 점검기, 73번은 직원 로그인 화면(/tower/)과 토스 심사 화면(/pay/shop/)."""
import os,re,sys,json,html,datetime,collections,mimetypes
from html.parser import HTMLParser
from urllib.parse import urlparse,unquote,quote
HERE=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(HERE));UP=os.path.dirname(R)
KST=datetime.timezone(datetime.timedelta(hours=9))
HOST={'gipax-kr':'www.gipax.kr','baroapp-kr':'baroapp.kr','intelcore-kr':'intelcore.kr','matgimai-com':'matgimai.com','bizauto-co-kr':'bizauto.co.kr','bojo24':'bojo24.co.kr','ceo100portal-com':'ceo100portal.kr','gipguard-kr':'gipguard.kr','globalinvestpartner-com':'globalinvestpartner.com','kidsmoneyai-kr':'kidsmoneyai.com','newsengineai-com':'newsengineai.com','policyfund-co-kr':'policyfund.co.kr'}
GH='chochanwoo7114-dot.github.io';GHR=['gip-reserve','stockdojo']
pick=lambda n:next((p for p in(R if n=='gipax-kr' else '',UP+'/'+n,UP+'/ext/'+n) if p and os.path.isdir(p)),None)
REPO={n:pick(n) for n in[*HOST,*GHR] if pick(n)}
SKIPDIR={'.git','node_modules','ops','_build','.github','worker','dl'}
ITEMS=json.load(open(HERE+'/items.json',encoding='utf8'))   # [번호, 갈래, 이름, 재는 법, 'f'|'w']
SELL=('02-783-3114','882-01-04477','조광진')
SECRET=r'(live|test)_g?sk_[A-Za-z0-9]{6,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_\-]{30,}|ghp_[A-Za-z0-9]{30,}|sk-[A-Za-z0-9]{24,}|-----BEGIN [A-Z ]*PRIVATE KEY'
BAN=r'수익(을|이|률을)? ?보장|원금 ?(을 )?보장|(선정|합격|승인)(을)? ?보장|100 ?% ?(보장|환급|선정|합격|승인)|무조건 (수익|선정|합격|환급|승인)|업계 ?(1위|최고|유일)|국내 ?(1위|최고|유일)|세계 ?(1위|유일)'
NEG=re.compile(r'\?|아닙|아니|않|없|금지|불가|안 됩|안됩|드리지|못|말|주의|조심|사기|의심|거르|피하|근거')
class P(HTMLParser):
    def __init__(s):super().__init__(convert_charrefs=True);s.t=[]
    def handle_starttag(s,t,a):s.t.append((t,{k:(v or '') for k,v in a}))
def url_of(r,f):
    p='/'+os.path.relpath(f,REPO[r]).replace(os.sep,'/');p=re.sub(r'index\.html$','',p)
    return ('https://'+HOST[r] if r in HOST else 'https://'+GH+'/'+r)+quote(p)
def loc(u,base=None):
    p=urlparse(u);h=p.netloc;a=unquote(p.path)
    if h==GH:
        z=a.strip('/').split('/',1);root=REPO.get(z[0]);a='/'+(z[1] if len(z)>1 else '')
        if not root:return None
    else:
        n=next((k for k,v in HOST.items() if v.removeprefix('www.')==h.removeprefix('www.')),None)
        if not n or n not in REPO:return None
        root=REPO[n]
    b=root+a
    return next((q for q in((b if b.endswith('/') else b+'/')+'index.html',b,b+'.html') if os.path.isfile(q)),'')
def pages():   # bugcatch-offline.html 은 상품에 넣어 드리는 내려받기 파일이라 홈으로 재지 않고 사이트맵에도 넣지 않는다
    for r,root in REPO.items():
        for d,ds,fs in os.walk(root):
            ds[:]=sorted(x for x in ds if x not in SKIPDIR and not x.startswith('.'))
            for f in sorted(fs):
                if not f.endswith('.html') or re.match(r'(google|naver)[0-9a-f]+\.html|404\.html|renew|bugcatch-offline\.html',f):continue
                q=d+'/'+f;s=open(q,encoding='utf8',errors='replace').read()
                if 'http-equiv="refresh"' in s or '<title' not in s[:20000]:continue
                yield r,q,s
def text(s):return re.sub(r'\s+',' ',html.unescape(re.sub(r'(?is)<(script|style|noscript|template)\b.*?</\1>|<!--.*?-->|<[^>]+>',' ',s)))
def claims(t):
    return [t[max(0,m.start()-14):m.end()+16] for m in re.finditer(BAN,t) if not NEG.search(t[m.end():m.end()+40]) and not re.search(r'사기|의심|조심|주의|광고|거짓|‘|“|"|「|\'',t[max(0,m.start()-30):m.start()])]
SM={}
def sitemap(r):
    if r not in SM:
        SM[r]=set()
        for d,_,fs in os.walk(REPO[r]):
            if '/.git' in d or '/ops' in d:continue
            for f in fs:
                if re.match(r'sitemap.*\.xml$',f):SM[r]|={unquote(x).rstrip('/').removesuffix('.html') for x in re.findall(r'<loc>\s*(.*?)\s*</loc>',open(d+'/'+f,encoding='utf8',errors='replace').read())}
    return SM[r]
EX={}
def exists(u,base):
    """안쪽 주소가 실제로 있으면 True, 없으면 False, 바깥 주소면 None"""
    from urllib.parse import urljoin
    a=urljoin(base,u.split('#')[0].split('?')[0])
    if a not in EX:
        x=loc(a);EX[a]=None if x is None else bool(x)
    return EX[a]
def static(r,f,s):
    """{항목 번호: True|False}, {번호: 까닭}"""
    p=P()
    try:p.feed(s)
    except Exception:pass
    T=p.t;O={};W={};u=url_of(r,f);tg=lambda n:[a for t,a in T if t==n];t=text(s)
    def c(i,ok,why=''):
        O[i]=bool(ok)
        if not ok and why:W[i]=str(why)[:120]
    meta={};
    for a in tg('meta'):
        k=(a.get('name') or a.get('property') or '').lower()
        if k and k not in meta:meta[k]=a.get('content','')
    link=lambda rel:[a.get('href','') for a in tg('link') if rel in a.get('rel','').split()]
    lang=next((a.get('lang','') for a in tg('html')),'');noidx='noindex' in meta.get('robots','')
    ti=re.search(r'(?is)<title[^>]*>(.*?)</title>',s);ti=html.unescape(ti[1]).strip() if ti else ''
    frame='data-gip-set="guard frame"' in s or '/embed/' in u or '/widget' in u;ko=lang.startswith('ko')
    hs=[(int(x[1]),x) for x,_ in T if re.fullmatch(r'h[1-6]',x)];dynh='<h1' in ''.join(re.findall(r'(?is)<script\b.*?</script>',s))
    h1=sum(1 for n,_ in hs if n==1)
    c(1,5<=len(ti)<=80,ti);O['title']=ti;d=meta.get('description','');c(3,(30 if ko or re.match('ja|zh',lang) else 50)<=len(d)<=220,len(d));O['desc']=d
    if not dynh:c(5,h1==1,h1)
    c(7,re.fullmatch(r'[a-z]{2,3}(-[A-Za-z]{2,8})*',lang) and (not ko or len(re.findall('[가-힣]',t))>=len(re.findall('[A-Za-z]',t))*.3),lang)
    c(8,'width=device-width' in meta.get('viewport',''));c(9,not re.search(r'user-scalable=(no|0)|maximum-scale=1(\.0)?\b',meta.get('viewport','')))
    can=(link('canonical') or [''])[0];norm=lambda x:unquote(x).rstrip('/').removesuffix('.html').replace('://gipax.kr','://www.gipax.kr')
    # 여러 화면을 한 대표 주소로 모은 곳은 그 주소가 실제로 있으면 맞다
    to=can if can and norm(can)!=norm(u) and exists(can,u) else '';O['sub']=bool(to) or noidx
    if not noidx:c(10,can and (norm(can)==norm(u) or to),can or '없음')
    if not frame:
        c(11,meta.get('og:title'));c(12,len(meta.get('og:description',''))>=20);oi=meta.get('og:image','');c(13,oi.startswith('https://') and exists(oi,u) is not False,oi or '없음')
        c(14,meta.get('og:url') and norm(meta['og:url'])==norm(to or u),meta.get('og:url','없음'));c(15,meta.get('twitter:card'))
    ld=re.findall(r'(?is)<script[^>]+application/ld\+json[^>]*>(.*?)</script>',s)
    if not noidx and not frame:c(16,ld)
    if ld:
        ok=True
        for x in ld:
            try:json.loads(x)
            except Exception:ok=False
        c(17,ok)
    if not noidx and not frame and not to:c(18,norm(u) in {norm(x) for x in ()} or unquote(u).rstrip('/').removesuffix('.html') in sitemap(r) or unquote(u).replace('://www.','://').rstrip('/').removesuffix('.html') in sitemap(r))
    c(19,link('icon') or link('shortcut'));c(20,not frame and meta.get('og:locale') or frame,'og:locale')
    c(21,'main' in {x for x,_ in T} or 'role="main"' in s or re.search(r"<main",s))
    if not frame:c(22,re.search(r'class="[^"]*\bskip|본문(으로)? 바로|skip to',s,re.I))
    lv=[n for n,_ in hs];c(23,all(b-a<=1 for a,b in zip(lv,lv[1:])),''.join(map(str,lv[:30])))
    A=[(a.get('href') or '').strip() for a in tg('a')];S=[a.get('src','').strip() for x,a in T if x in('img','script','source','iframe','video','audio')]
    tpl=lambda v:not v or re.match(r'(#|mailto:|tel:|sms:|data:|blob:|javascript:|about:|intent:|kakao)',v) or '{' in v or '$' in v or "'" in v
    bad=sorted({v for v in A if not tpl(v) and exists(v,u) is False});c(24,not bad,bad[:3])
    bad=sorted({v for v in S+link('stylesheet')+link('manifest')+link('icon')+link('apple-touch-icon') if not tpl(v) and exists(v,u) is False});c(25,not bad,bad[:3])
    deep=urlparse(u).path.strip('/').count('/')>=0 and urlparse(u).path!='/'
    if deep and not frame:c(26,any(not tpl(v) and exists(v,u) for v in A) or 'app.js' in s or 'gip-desk' in s)
    ext=[a for a in tg('a') if a.get('href','').startswith('http') and loc(a['href']) is None]
    if ext:c(27,not any(a.get('target')=='_blank' and 'noopener' not in a.get('rel','') and 'noreferrer' not in a.get('rel','') for a in ext))
    im=tg('img')
    if im:
        c(31,all('alt' in a for a in im),[a.get('src','')[-30:] for a in im if 'alt' not in a][:2])
        c(32,all(a.get('width') and a.get('height') or 'aspect-ratio' in a.get('style','') or 'width' in a.get('style','') for a in im) or 'aspect-ratio' in s,'크기 없는 그림')
        if len(im)>3:c(33,sum(a.get('loading')=='lazy' for a in im)>=len(im)-3,len(im))
        big=[]
        for a in im:
            q=loc(__import__('urllib.parse',fromlist=['urljoin']).urljoin(u,a.get('src','').split('?')[0])) if not tpl(a.get('src','')) else None
            if q and os.path.isfile(q) and os.path.getsize(q)>400000:big.append(os.path.basename(q)+' %dKB'%(os.path.getsize(q)//1024))
        c(34,not big,big[:3])
    ifr=tg('iframe')
    if ifr:c(35,all(a.get('title') for a in ifr))
    sc=[a for a in tg('script') if a.get('src')];hd=s[:s.lower().find('</head>')] if '</head>' in s.lower() else '';blk=re.findall(r'<script(?![^>]*(?:defer|async|type="module"|ld\+json))[^>]*\ssrc="([^"]+)"',hd);c(36,not blk,blk[:2])
    c(37,len(s.encode())<350000,'%dKB'%(len(s.encode())//1024));css=' '.join(re.findall(r'(?is)<style[^>]*>(.*?)</style>',s))
    for h in link('stylesheet'):
        q=loc(__import__('urllib.parse',fromlist=['urljoin']).urljoin(u,h.split('?')[0]))
        if q:css+=open(q,encoding='utf8',errors='replace').read()
        elif q is None and 'fonts.googleapis' in h:css+=' display=swap ' if 'display=swap' in h else ' @font-face{} '
    if '@font-face' in css or 'fonts.googleapis' in s:c(38,'swap' in css or 'font-display' in css or 'display=swap' in s)
    c(39,':focus-visible' in css or ':focus{' in css.replace(' ',''));c(40,not re.search(r'transition|animation|@keyframes|scroll-behavior',css) or 'prefers-reduced-motion' in css)
    if re.search(r'print\(\)|인쇄',s):c(41,'@media print' in css or 'media="print"' in s or 'window.open' in s)
    c(42,meta.get('theme-color'));
    if not frame:c(43,link('manifest'));c(44,link('apple-touch-icon'))
    c(94,h1>0 or '<noscript' in s);c(99,not any(a.get('tabindex','').isdigit() and int(a['tabindex'])>0 for _,a in T))
    c(45,re.search(r'charset=.?utf-8',s[:1500],re.I));c(46,meta.get('referrer') or 'referrer' in meta,'referrer 정책')
    inp=[a for x,a in T if x in('input','textarea')];num=[a for a in inp if a.get('type') in('number','tel') or a.get('inputmode')]
    if any(a.get('type')=='number' for a in inp):c(47,all(a.get('inputmode') for a in inp if a.get('type')=='number'))
    pii=[a for a in inp if a.get('type') in('tel','email')]
    if pii:c(48,all(a.get('autocomplete') for a in pii))
    c(49,not any(re.search(r'jumin|ssn|card_?no|cvc|주민등록번호|카드번호',a.get('name','')+a.get('id','')+a.get('placeholder',''),re.I) for a in inp))
    fm=[a.get('action','') for a in tg('form')];
    if pii:c(50,re.search(r'동의|이 기기에만|보내지 않|저장하지 않|개인정보|privacy|consent|stay on this device|プライバシー|隐私|個人情報',t+s,re.I))
    c(61,'http://' not in re.sub(r'http://(www\.w3\.org|localhost|127\.0\.0\.1|www\.sitemaps|schema)[^"\' ]*','',' '.join(S+fm+link('stylesheet')+link('icon'))))
    c(62,not re.search(SECRET,s));u.endswith('/bugzero/check.html') or c(63,not re.search(r'\beval\(|document\.write\(|new Function\(',s))
    jh={urlparse(x if x.startswith('http') else 'https:'+x).netloc for x in[a['src'] for a in sc] if x.startswith(('http','//'))};okh={v.removeprefix('www.') for v in HOST.values()}|{GH,'www.gipax.kr','pagead2.googlesyndication.com','cdn.jsdelivr.net','cdnjs.cloudflare.com','js.tosspayments.com','www.googletagmanager.com','unpkg.com','wcs.naver.net','www.youtube.com'}
    c(64,jh<=okh,jh-okh);b=claims(t);'/column/' in u or c(65,not b,b[:2])
    b=re.findall(r'무엇이 바뀌었나|점검 결과:|무료 미끼|시험 실행 결과|표기 기준|대표님 지시|내부용|lorem ipsum|\bFIXME\b|\{\{[^}]{1,30}\}\}',re.sub(r'(?is)<(script|style|template)\b.*?</\1>','',s));c(66,not b,b[:2])
    b=re.findall(r'(?:단|오직) ?\d+(?:명|개|자리)(?:만)? 남|마감 임박|지금 \d+명이 보|오늘만 이 가격',t);c(67,not b,b[:2])
    sell=bool(re.search(r'\d[\d,]{2,} ?원',t)) and bool(re.search(r'href="[^"]*/pay/|gpx-shop|gpx-home|장바구니',s))
    J=s+(' gip-desk200 ' if 'gip-desk200.js' in s else '');jt=''
    for a in sc:
        q=loc(__import__('urllib.parse',fromlist=['urljoin']).urljoin(u,a['src'].split('?')[0]))
        if q:jt+=RD(q)
    full=s+jt
    if not frame:
        if sell:c(68,'02-783-3114' in full);c(69,'882-01-04477' in full and '조광진' in full);c(71,re.search('환불|refund',full,re.I));(None if r=='intelcore-kr' and '/books' in u else c(72,re.search('부가세|VAT',full)))   # 책은 부가세가 없다
        c(70,re.search(r'개인정보 ?처리방침|privacy',full,re.I));'/tower/' in u or '/pay/shop/' in u or c(73,re.search(r'gip-bug\.js|guard-core|gip-shared',s))
        if '법' in t and re.search(r'제\d+조|시행령|과태료|공제율|지원금',t):c(74,re.search(r'기준|확인|20\d\d년|출처',t))
    return O,W
_rd={}
def RD(q):
    if q not in _rd:_rd[q]=open(q,encoding='utf8',errors='replace').read() if q.endswith('.js') and os.path.getsize(q)<3e6 else ''
    return _rd[q]
def PICK(rows,k):
    """갈래(홈/첫 폴더/깊이)마다 k 장만. 0 이면 모두"""
    if not k:return rows
    c=collections.Counter();o=[]
    for x in rows:
        p=urlparse(x[0]);z=p.path.strip('/').split('/');g=(p.netloc,z[0],len(z),z[1] if z[0] in('local','global') and len(z)==2 else '')
        if c[g]<k:o.append(x);c[g]+=1
    return o
def main():
    only=next((sys.argv[i+1] for i,a in enumerate(sys.argv) if a=='--only'),'');part=next((sys.argv[i+1] for i,a in enumerate(sys.argv) if a=='--part'),'1/1').split('/');web='--web' in sys.argv
    rows=[];
    for r,f,s in pages():
        u=url_of(r,f)
        if only and only not in u:continue
        O,W=static(r,f,s);rows.append([u,O,W,s if False else ''])
    tc=collections.Counter(o['title'] for _,o,_,_ in rows if not o['sub']);dc=collections.Counter(o['desc'] for _,o,_,_ in rows if not o['sub'])
    for _,o,w,_ in rows:
        if not o['sub']:
            o[2]=tc[o['title']]==1;o[4]=dc[o['desc']]==1
            if not o[2]:w[2]=o['title'][:60]
            if not o[4]:w[4]=o['desc'][:60]
        del o['title'],o['desc'],o['sub']
    if web:
        import web100;web100.run(PICK(rows,int(next((sys.argv[i+1] for i,a in enumerate(sys.argv) if a=='--pick'),0))),int(part[0]),int(part[1]),loc)
    os.makedirs(HERE+'/today',exist_ok=True);G=collections.OrderedDict();ST={}
    for n,g,nm,how,k in ITEMS:
        v=[(u,o[n],w.get(n,'')) for u,o,w,_ in rows if n in o];bad=[(u,y) for u,x,y in v if not x];ST[n]=dict(n=n,g=g,name=nm,seen=len(v),ok=len(v)-len(bad),bad=[f'{u} {y}'.strip() for u,y in bad])
        if v:print('%3d %-22s %5d/%5d %5.1f%%  %s'%(n,nm[:22],len(v)-len(bad),len(v),100*(len(v)-len(bad))/len(v),(bad[0][0].split('/',3)[-1]+' '+bad[0][1])[:90] if bad else ''))
        else:print('%3d %-22s 잰 화면 없음'%(n,nm[:22]))
    tot=sum(x['seen'] for x in ST.values());ok=sum(x['ok'] for x in ST.values());full=sum(1 for x in ST.values() if x['seen'] and x['ok']==x['seen'])
    print('화면 %d장, 잰 것 %d번 가운데 통과 %d번(%.2f%%), 모든 화면이 통과한 항목 %d/%d'%(len(rows),tot,ok,100*ok/max(tot,1),full,sum(1 for x in ST.values() if x['seen'])))
    json.dump(dict(at=datetime.datetime.now(KST).strftime('%Y-%m-%d %H:%M'),pages=len(rows),web=web,part='/'.join(part),pass_items=full,seen=tot,ok=ok,items=list(ST.values())),open(HERE+'/today/'+('only.json' if '--only' in sys.argv else 'result.json' if part[1]=='1' else f'part{part[0]}.json'),'w',encoding='utf8'),ensure_ascii=False,indent=0)
    json.dump({u:{str(k):w.get(k,'') for k,v in o.items() if not v} for u,o,w,_ in rows},open('/tmp/q100_rows%s.json'%part[0],'w'),ensure_ascii=False)
if __name__=='__main__':sys.path.insert(0,HERE);main()
