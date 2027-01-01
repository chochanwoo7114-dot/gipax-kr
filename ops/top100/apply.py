"""품질 100 가운데 규칙으로 고칠 수 있는 것을 모든 화면에 넣는다. 여러 번 돌려도 같은 결과다.
쓰는 법: python3 ops/top100/apply.py [--only 경로조각]
새 홈이나 앱을 만들거나 만드는 프로그램을 다시 돌린 뒤에는 꼭 한 번 돌린다. 매일 새벽 .github/workflows/top100.yml 도 돌린다.
화면에 이미 있는 것은 건드리지 않고 빠진 것만 채운다. 설명 글은 그 화면에 실제로 있는 글로만 만든다."""
import os,re,sys,json,html,collections,struct
from urllib.parse import urljoin,urlparse,unquote
import q100
from q100 import REPO,HOST,GH,pages,url_of,loc,text,P
E=lambda x:html.escape(x,quote=True)
CC={}
exec(open(os.path.dirname(q100.HERE)+'/localqa/countries.py',encoding='utf8').read(),CC)
EN=dict(us='United States',gb='United Kingdom',jp='Japan',cn='China',hk='Hong Kong',sg='Singapore',**{'in':'India'},ca='Canada',au='Australia',nz='New Zealand',za='South Africa',ae='UAE',de='Germany',fr='France',es='Spain',it='Italy',nl='Netherlands',br='Brazil',mx='Mexico',id='Indonesia',vn='Vietnam',th='Thailand',my='Malaysia',ph='Philippines',tw='Taiwan',sa='Saudi Arabia',pl='Poland',tr='Türkiye',kz='Kazakhstan',uz='Uzbekistan',se='Sweden',ch='Switzerland',ie='Ireland',eg='Egypt',pk='Pakistan',bd='Bangladesh',ng='Nigeria',ke='Kenya',ar='Argentina',cl='Chile',co='Colombia',ru='Russia')
LOC=dict(ko='ko_KR',en='en_US',ja='ja_JP',zh='zh_CN',ar='ar_AE',de='de_DE',fr='fr_FR',es='es_ES',pt='pt_BR',vi='vi_VN',id='id_ID',th='th_TH',it='it_IT',nl='nl_NL',hi='hi_IN',ms='ms_MY',tr='tr_TR',pl='pl_PL',ru='ru_RU',kk='kk_KZ',uz='uz_UZ')
SKIPT=dict(ko='본문 바로가기',ja='本文へ移動',zh='跳到正文',ar='انتقل إلى المحتوى',de='Zum Inhalt springen',fr='Aller au contenu',es='Ir al contenido',pt='Ir para o conteúdo',vi='Đến nội dung chính',id='Langsung ke isi',th='ไปที่เนื้อหา',it='Vai al contenuto',nl='Naar de inhoud',hi='मुख्य सामग्री पर जाएँ',ms='Terus ke kandungan',tr='İçeriğe geç',pl='Przejdź do treści',ru='Перейти к содержанию',kk='Мазмұнға өту',uz='Asosiy matnga oʻtish')
# 특이도 0(:where)이라 화면마다 정한 모양이 있으면 그쪽이 이긴다
CSS=('<style id="gip-q">:where(a,button,input,select,textarea,summary,[tabindex]):focus-visible{outline:3px solid #f59e0b;outline-offset:2px}'
'.gip-skip{position:absolute;left:8px;top:-90px;z-index:9999;padding:12px 18px;background:#fff;color:#0b1f3a;font:700 16px/1.4 system-ui,sans-serif;border-radius:0 0 8px 8px}.gip-skip:focus{top:0}'
':where(img[data-gd]){width:auto;height:auto}:where(input[type=number],input[type=tel],input[type=text],input[type=email],input[type=search],input[type=date],input:not([type]),select,textarea){font-size:16px}'
'@media screen{:where(main){min-height:70vh}#gip-find:not([data-at]){display:block;height:632px}main:has(#fm:empty) :is(#fm~*,#res,#tw,section,.bs),main:has(#tool:empty)~*{visibility:hidden}}@media screen and (max-width:760px){#gip-find:not([data-at]){height:563px}}'
'@keyframes gip-in{from,to{visibility:hidden}}@media screen{:where(main .mp>*+*,main .m>*+*,main #fm~*,main .tool>*+*,main .tool~*,main #m~*,main#m>section,main~footer){animation:gip-in .45s}}'
'body :is(.gip-disc,p.q,p.lw,p.g,p.d,.sd-note,.sv-nt,.mb-nt,.cy-nt,.bx-n,p.small,.a-ft,p.cc){font-size:14px}.gip-vh{position:absolute!important;width:1px;height:1px;margin:0;overflow:hidden;clip-path:inset(50%)}@media(max-width:600px){main :is(.gcart-p,.ge-tab,.lk,.btn,.sl-p,.sl-x,.ob-c){min-height:40px}}'
'@media(max-width:600px){input:not([type=checkbox],[type=radio],[type=range],[type=color]),select,textarea{font-size:16px!important}:where(main) :is(select,.gcart-p,.ge-tab,.chip,.del,.star){min-height:40px}}'
'@media(prefers-reduced-motion:reduce){*,::before,::after{animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important;scroll-behavior:auto!important}}'
'html body :is(p.a-ft,p.gip-disc,p.bx-n,p.mb-nt,p.cy-nt,p.sv-nt,p.dr-note,p.vnote,p.lw,p.cc,p.dv,p.q,main p.ft,.pt p.d,.pt p.s){font-size:14px!important}html body :is(p.c-eye,p.s12-k,p.oh,p.big){line-height:1.4!important}@media(max-width:600px){html body :is(button.gcart-p,button.ge-tab,button.nx2,.chips button,.tabs button,.seg button,.flt button,.stars button,.yn button,.qk button,button.on[aria-pressed]){min-height:40px!important}}'
'@media print{.gip-skip,#gip-top1,#gip-find,#gip-desk,#gip-bug{display:none!important}}@media(display-mode:standalone){#gip-top1{display:none!important}}</style>')
TOP1=('<a id="gip-top1" href="https://www.gipax.kr/" style="display:block;box-sizing:border-box;width:100%;padding:10px 16px;background:#0b1f3a;color:#fff;font:500 15px/1.5 \'Noto Sans KR\',system-ui,sans-serif;text-align:center;text-decoration:none;word-break:keep-all;position:relative;z-index:1;margin:0 !important">'
'중소기업 지원부터 일상생활에 필요한 <b style="color:#ffd23f">서식 + 양식 + 비법 + 민원 해결책</b>, <img src="https://www.gipax.kr/brand/orbit/mark-small-white.svg" alt="" width="26" height="26" style="display:inline-block;width:26px;height:26px;margin:-5px 5px -5px 1px;vertical-align:middle">GIPAX ORBIT에 모두 모았다</a>')
def dim(q):
    """그림 파일의 가로, 세로"""
    try:
        b=open(q,'rb').read(65536)
        if b[:8]==b'\x89PNG\r\n\x1a\n':return struct.unpack('>II',b[16:24])
        if b[:4]==b'RIFF' and b[8:12]==b'WEBP':
            if b[12:16]==b'VP8X':return 1+int.from_bytes(b[24:27],'little'),1+int.from_bytes(b[27:30],'little')
            if b[12:16]==b'VP8 ':return struct.unpack('<HH',b[26:30])
            if b[12:16]==b'VP8L':v=int.from_bytes(b[21:25],'little');return 1+(v&0x3fff),1+(v>>14&0x3fff)
        if b[:2]==b'\xff\xd8':
            b=open(q,'rb').read();i=2
            while i<len(b)-9:
                if b[i]!=255:i+=1;continue
                m=b[i+1]
                if 0xC0<=m<=0xCF and m not in(0xC4,0xC8,0xCC):h,w=struct.unpack('>HH',b[i+5:i+9]);return w,h
                i+=2+int.from_bytes(b[i+2:i+4],'big')
        if q.endswith('.svg'):
            m=re.search(rb'viewBox="[\d.\-]+[ ,]+[\d.\-]+[ ,]+([\d.]+)[ ,]+([\d.]+)"',b)
            if m:return round(float(m[1])),round(float(m[2]))
    except Exception:pass
NM=['aw-foot', 'ax-from', 'eyebrow', 'fine', 'gax-note', 'gb-fine', 'gb-tip', 'ge-kick', 'ge-slog', 'gip-disclaimer', 'gip-edu-note', 'gl-f', 'gpr-n', 'k-eye', 'kw-note', 'legal', 'mg-f', 'note', 'notice', 'rq-nt', 's-src', 's10-nt', 'sd-note', 'src', 'sy-f', 'u-from', 'u-legal', 'updated', 'w-n', 'wk-n', 'nt', 'sm']
def bigger(css):
    """본문 문단(p, 안내 글)의 14픽셀보다 작은 글자를 14로. 이름표, 단추, 그림 속 글자는 그대로 둔다"""
    def rule(k):
        sel,b=k[1],k[2]
        L=[re.split(r'[ >+~]+',x.strip())[-1] for x in sel.split(',')]
        if not L or not all(re.match(r'p(?![\w-])',x) or re.match(r'(?:[a-z]*)?\.('+'|'.join(NM)+r')(?![\w-])',x) for x in L):return k[0]
        b=re.sub(r'(font-size:\s*)(\d+(?:\.\d+)?)px',lambda m:m[1]+('14px' if 10<=float(m[2])<14 else m[2]+'px'),b);b=re.sub(r'(font:[^;}]*?)(\d+(?:\.\d+)?)px',lambda m:m[1]+('14px' if 10<=float(m[2])<14 else m[2]+'px'),b,count=1)
        return sel+'{'+b+'}'
    return re.sub(r'([^{}@;\'"]+)\{([^{}]*)\}',rule,css)
def heads(s):
    """제목 단계가 건너뛰면(h1 다음 h3) 읽어 주는 프로그램만 듣는 제목을 사이에 넣는다. 보이는 모양은 그대로다"""
    s=re.sub(r'<h[2-5] class="gip-vh">[^<]*</h[2-5]>','',s);o='';i=0;last=0;P2=re.split(r'(?is)(<(?:script|style|template|textarea)\b.*?</(?:script|style|template|textarea)>|<!--.*?-->)',s);L=[];t1=''
    for k,x in enumerate(P2):
        if k%2:o+=x;continue
        def f(m):
            nonlocal last,t1
            n=int(m[1])
            if n==1 and not t1:
                e=x.find('</h1>',m.end());t1=clean(x[m.end():e])[:40] if e>0 else ''
            a=''
            if last and n-last>1:a=''.join(f'<h{j} class="gip-vh">{E(t1 or "자세히")} {"안내" if j==2 else "자세히"}</h{j}>' for j in range(last+1,n))
            last=n;return a+m[0]
        o+=re.sub(r'(?i)<h([1-6])\b[^>]*>(?=[\s\S])',f,x)
    return o
def labels(s):
    """이름 없는 글 칸에 이름을 붙인다"""
    L=set(re.findall(r'<label[^>]*\bfor="?([\w-]+)',s))
    def f(m):
        a=m[0];i=re.search(r'\bid="?([\w-]+)',a)
        if 'aria-label' in a or 'title=' in a or (i and i[1] in L) or s.rfind('<label',0,m.start())>s.rfind('</label>',0,m.start()):return a
        h=re.search(r'placeholder="([^"]{2,40})"',a);n=h[1] if h else ('결과 글' if 'readonly' in a or (i and re.match('res|doc|out',i[1])) else '내용')
        return a.replace('<textarea','<textarea aria-label="'+E(html.unescape(n))+'"',1)
    P2=re.split(r'(?is)(<script\b.*?</script>)',s)
    return ''.join(x if k%2 else re.sub(r'<textarea\b[^>]*>',f,x) for k,x in enumerate(P2)) if len(P2)<400 else s
def clean(x):return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x))).strip()
def paras(s):
    b=re.sub(r'(?is)<(script|style|noscript|template|nav|header|footer|form)\b.*?</\1>','',s[s.find('<body'):]);b=re.sub(r'(?is)<a [^>]*id="gip-top1".*?</a>','',b)
    return [y for y in(clean(m[2]) for m in re.finditer(r'(?is)<(p|li|h2|h3|dd)\b[^>]*>(.*?)</\1>',b)) if len(y)>7 and not re.search(r'02-783|882-01|저작권|사업자|©|undefined|\{|넣어 주세요|눌러|고르세요|고르면 나|불러오는|[Ll]oading|:\s*$|^\S+$',y)]
def cut(x,n):
    if len(x)<=n:return x
    y=x[:n];k=max(y.rfind(c) for c in'.。!?다');z=y[:k+1] if k>n*.55 and not y[k]=='다' else y[:max(y.rfind(' '),n-20)];return z.strip(' ,·|-')
FIND={k:v for k,v in(json.load(open(q100.HERE+'/find_at.json',encoding='utf8')) if os.path.isfile(q100.HERE+'/find_at.json') else {}).items() if v and v['at']=='hero'};HOLD=[0]
def END(s,i):
    """i 에서 열린 태그가 닫히는 자리"""
    t=re.match(r'<([a-z0-9]+)',s[i:],re.I)[1];d=0
    for m in re.finditer(r'(?is)<script\b.*?</script>|<(/?)'+t+r'\b[^>]*>',s[i:]):
        if m[1] is None:continue
        d+=-1 if m[1] else 1
        if d==0:return i+m.end()
    return -1
def main():
    only=next((sys.argv[i+1] for i,a in enumerate(sys.argv) if a=='--only'),'');L=[];tc=collections.Counter();dc=collections.Counter()
    T=lambda s:clean((re.search(r'(?is)<title[^>]*>(.*?)</title>',s) or ['',''])[1])
    D=lambda s:next((html.unescape(m[1] if m[1] is not None else m[2]) for m in re.finditer(r'<meta(?=[^>]*\bname="?description"?)[^>]*?\bcontent=(?:"([^"]*)"|\'([^\']*)\')',s)),'')
    for r,f,s in pages():L.append((r,f,s));tc[T(s)]+=1;dc[D(s)]+=1
    names={url_of(r,f):T(s) for r,f,s in L};n=0;seenD=set(k for k,v in dc.items() if v==1);sm=collections.defaultdict(list)
    for r,f,s0 in L:
        u=url_of(r,f)
        if only and only not in u:continue
        s=s0
        if r=='stockdojo' or not re.search('</head>',s,re.I) or not re.search('<body',s,re.I):continue
        root=REPO[r];base=('https://'+HOST[r] if r in HOST else 'https://'+GH+'/'+r);pth=urlparse(u).path;frame='data-gip-set="guard frame"' in s or '/embed/' in u or '/widget' in u
        lang=(re.search(r'<html[^>]*\blang="([\w-]+)"',s) or ['','ko'])[1];lg=lang[:2];csp=(re.search(r'Content-Security-Policy"[^>]*content="([^"]*)"',s) or ['',''])[1];inl=not csp or 'style-src' not in csp or "'unsafe-inline'" in (re.search(r'style-src([^;]*)',csp) or ['',''])[1]
        noidx=bool(re.search(r'<meta[^>]*robots[^>]*noindex',s));head=lambda:s[:s.lower().find('</head>')]
        add=[];H=head();has=lambda k:re.search(r'(?:name|property)="?'+re.escape(k)+r'"?[\s>/]',H)
        # 제목: 나라만 다르고 같은 제목에는 나라 이름을 붙인다
        ti=T(s);m=re.match(r'/local/([a-z]{2})/',pth)
        if tc[ti]>1 and m and m[1] in EN:
            nt=ti+' | '+EN[m[1]]
            if len(nt)<=80 or True:
                nt=nt if len(nt)<=80 else ti.split(' | ')[0]+' | '+EN[m[1]];s=re.sub(r'(?is)(<title[^>]*>).*?(</title>)',lambda k:k[1]+E(nt)+k[2],s,count=1);ti=nt
        if len(ti)>80 and lg=='ko':
            a=re.split(r' [|｜·—-] ',ti);nt=a[0]
            for x in a[1:]:
                if len(nt)+3+len(x)<=78:nt+=' | '+x
            if len(nt)>80:nt=cut(a[0],76)
            s=re.sub(r'(?is)(<title[^>]*>).*?(</title>)',lambda k:k[1]+E(nt)+k[2],s,count=1);ti=nt
        # 설명: 짧거나 겹치면 이 화면에 있는 글로 채운다
        d=D(s);lo=30 if lg in('ko','ja','zh') else 50;can=(re.search(r'<link[^>]*rel="?canonical"?[^>]*href="([^"]*)"',H) or ['',''])[1]
        if not (lo<=len(d)<=220) or dc[d]>1:
            nd=d if len(d)<=220 else cut(d,200)
            if dc[d]>1 and d:
                h=clean((re.search(r'(?is)<h1[^>]*>(.*?)</h1>',s) or ['',''])[1]) or ti.split(' | ')[0];par=ti.split(' · ')[-1] if ' · ' in ti else '';nd=(h+(' ('+par+')' if par and par not in h else '')+(' ('+EN[m[1]]+')' if m and m[1] in EN else ''))+'. '+nd
            for x in paras(s):
                if len(nd)>=lo+16:break
                if x[:18] not in nd and len(nd)+len(x)<200:nd=(nd.rstrip(' .')+'. ' if nd else '')+x
            if len(nd)<lo and ti.split(' | ')[0] not in nd:nd=(ti.replace(' | ',', ')+'. '+nd).strip()
            nd=cut(re.sub(r'\.\s*\.','.',nd),210)
            if nd in seenD:nd=cut(ti.replace(' | ',', '),80)+'. '+cut(nd,120)
            if len(nd)>=min(lo,len(d)+1):
                seenD.add(nd)
                if d or re.search(r'<meta[^>]*name="description"',H):s=re.sub(r'<meta(?=[^>]*\bname="?description"?)[^>]*>',lambda k:'<meta name="description" content="'+E(nd)+'">',s,count=1)
                else:add.append('<meta name="description" content="'+E(nd)+'">')
                H=head();s=re.sub(r'(<meta[^>]*property="og:description"[^>]*content=)"[^"]*"',lambda k:k[1]+'"'+E(nd)+'"',s,count=1);d=nd
        if tc[T(s0)]>1 and ti!=T(s0):s=re.sub(r'(<meta[^>]*property="og:title"[^>]*content=)"[^"]*"',lambda k:k[1]+'"'+E(ti)+'"',s,count=1)
        if not can and not noidx:add.append(f'<link rel="canonical" href="{E(u)}">');can=u
        icon=next((x for x in('icon-192.png','apple-touch-icon.png','matgim-ci-192.png','favicon.png','favicon.ico') if os.path.isfile(root+'/'+x)),None);tl=next((x for x in('apple-touch-icon.png','icon-192.png','icon-512.png') if os.path.isfile(root+'/'+x)),None)
        icon=base+'/'+icon if icon else 'https://www.gipax.kr/icon-192.png';tl=base+'/'+tl if tl else 'https://www.gipax.kr/icon-192.png'
        if not frame:
            og=next((x for x in('og.png','icon-512.png') if os.path.isfile(root+'/'+x)),None);og=base+'/'+og if og else 'https://www.gipax.kr/og.png'
            pg=next((q for q in(os.path.dirname(f)+'/og.png',os.path.dirname(os.path.dirname(f))+'/og.png') if os.path.isfile(q) and q.startswith(root)),None)
            if pg:og=base+'/'+os.path.relpath(pg,root)
            if not has('og:title'):add.append(f'<meta property="og:title" content="{E(ti)}">')
            if not has('og:description'):add.append(f'<meta property="og:description" content="{E(d)}">')
            elif len(d)>=20:s=re.sub(r'(<meta[^>]*property="og:description"[^>]*content=)"([^"]{0,19})"',lambda k:k[1]+'"'+E(d)+'"',s,count=1)
            oi=(re.search(r'<meta[^>]*property="og:image"[^>]*content="([^"]*)"',H) or ['',''])[1]
            if not has('og:image'):add.append(f'<meta property="og:image" content="{E(og)}">');oi=og
            elif not oi.startswith('https://') or q100.exists(oi,u) is False:s=re.sub(r'(<meta[^>]*property="og:image"[^>]*content=)"[^"]*"',lambda k:k[1]+'"'+E(og)+'"',s,count=1);oi=og
            tu=can or u
            if not has('og:url'):add.append(f'<meta property="og:url" content="{E(tu)}">')
            else:s=re.sub(r'(<meta[^>]*property="og:url"[^>]*content=)"([^"]*)"',lambda k:k[0] if q100.exists(k[2],u) and unquote(k[2]).rstrip('/').removesuffix('.html')==unquote(tu).rstrip('/').removesuffix('.html') else k[1]+'"'+E(tu)+'"',s,count=1)
            if not has('twitter:card'):
                q=loc(oi);w=dim(q) if q else None;add.append('<meta name="twitter:card" content="%s">'%('summary_large_image' if w and w[0]>=600 and w[0]>w[1]*1.4 else 'summary'))
            if not has('og:locale'):add.append(f'<meta property="og:locale" content="{LOC.get(lg,"en_US")}">')
            if not re.search(r'rel="?manifest',H) and os.path.isfile(root+'/manifest.webmanifest') and (not csp or 'manifest-src' not in csp) and r in HOST:add.append('<link rel="manifest" href="/manifest.webmanifest">')
            if 'apple-touch-icon' not in H:add.append(f'<link rel="apple-touch-icon" href="{tl}">')
            if 'application/ld+json' not in s and not noidx:
                site=dict(zip(('@type','name','url'),('WebSite',names.get(base+'/',HOST.get(r,'GIPAX')).split(' | ')[0][:60],base+'/')))
                g=[{'@type':'WebPage','name':ti,'description':d,'url':tu,'inLanguage':lang,'isPartOf':site,'publisher':{'@type':'Organization','name':'국회일보사' if r in('intelcore-kr','globalinvestpartner-com') else '지팍스','telephone':'+82-2-783-3114'}}]
                seg=[x for x in pth.split('/') if x];cr=[(site['name'],base+'/')]
                for i in range(1,len(seg)):
                    q=base+'/'+'/'.join(seg[:i])+'/'
                    if q in names:cr.append((names[q].split(' | ')[0],q))
                if seg:cr.append((ti.split(' | ')[0],u));g.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':a,'item':b} for i,(a,b) in enumerate(cr)]})
                add.append('<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@graph':g},ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+'</script>')
        if not re.search(r'rel="?(shortcut )?icon',H):add.append(f'<link rel="icon" href="{icon}">')
        else:
            for v in re.findall(r'<link[^>]*rel="(?:shortcut )?icon"[^>]*href="([^"]+)"',H)+re.findall(r'<link[^>]*href="([^"]+)"[^>]*rel="(?:shortcut )?icon"',H):
                if not v.startswith('data:') and q100.exists(v,u) is False:s=s.replace(f'href="{v}"',f'href="{icon}"')
        if not has('theme-color'):add.append('<meta name="theme-color" content="#0b1f3a">')
        if not has('referrer'):add.append('<meta name="referrer" content="strict-origin-when-cross-origin">')
        # 버그 지킴이와 필수 안내(개인정보처리방침, 환불)가 없는 화면
        if not frame and r!='stockdojo' and not re.search(r'gip-bug\.js|guard-core|gip-shared',s) and (not csp or 'baroapp.kr' in csp) and not re.search(r'/(tower|pay)/',pth):
            k=max([m.start() for m in re.finditer('</body>',s,re.I)],default=-1);s=s[:k]+'<script src="https://baroapp.kr/shared/gip-bug.js?v=6" data-gip-bug="lite" data-gip-set="nopop" defer></script>\n'+s[k:] if k>0 else s
        if not frame and inl and r in HOST and r!='stockdojo':   # 개인정보 안내로 가는 길이 화면과 스크립트 어디에도 없는 화면
            js=''.join(q100.RD(q) for q in (loc(urljoin(u,x.split('?')[0])) for x in re.findall(r'<script[^>]*\ssrc="([^"]+)"',s)) if q)
            if not re.search(r'개인정보 ?처리방침|privacy',s+js,re.I):
                k=max([m.start() for m in re.finditer('</body>',s,re.I)],default=-1)
                if k>0:s=s[:k]+'<p class="gip-priv" style="margin:0;padding:12px 16px;text-align:center;font-size:14px;line-height:1.6;background:#fff;color:#333"><a href="https://www.gipax.kr/#privacy" style="color:#1a4b8c;display:inline-block;padding:6px 4px">'+('개인정보처리방침' if lang.startswith('ko') else 'Privacy policy')+'</a></p>\n'+s[k:]
        # 그림
        def im(k):
            t=k[0];src=re.search(r'\ssrc="([^"]+)"',t)
            if not src or src[1].startswith('data:') or "'" in t or '${' in t:return t
            im.i+=1
            if not re.search(r'\sloading=',t) and im.i>3:t=t.replace('<img','<img loading="lazy"',1)
            if not(re.search(r'\swidth=',t) and re.search(r'\sheight=',t)) and not re.search(r'style="[^"]*(width|aspect)',t):
                q=loc(urljoin(u,src[1].split('?')[0]));w=dim(q) if q else None
                if w and w[0] and w[1] and inl:
                    t=re.sub(r'\s(width|height)="?\d+"?','',t) if not re.search(r'\s(width|height)=',t) else t
                    if re.search(r'\swidth="?(\d+)',t):x=int(re.search(r'\swidth="?(\d+)',t)[1]);t=t.replace('<img',f'<img height="{round(x*w[1]/w[0])}"',1)
                    elif re.search(r'\sheight="?(\d+)',t):x=int(re.search(r'\sheight="?(\d+)',t)[1]);t=t.replace('<img',f'<img width="{round(x*w[0]/w[1])}"',1)
                    else:t=t.replace('<img',f'<img data-gd width="{w[0]}" height="{w[1]}"',1)
            return t
        im.i=0;parts=re.split(r'(?is)(<script\b.*?</script>|<template\b.*?</template>)',s);s=''.join(x if i%2 else re.sub(r'<img\b[^>]*>',im,x) for i,x in enumerate(parts))
        def inp(k):
            t=k[0]
            if 'inputmode' not in t and re.search(r'type="?number',t):t=t.replace('<input','<input inputmode="decimal"',1)
            if 'autocomplete' not in t and re.search(r'type="?(tel|email)\b',t):t=t.replace('<input','<input autocomplete="%s"'%re.search(r'type="?(tel|email)\b',t)[1],1)
            return t
        parts=re.split(r'(?is)(<script\b.*?</script>)',s);s=''.join(x if i%2 else re.sub(r'<input\b[^>]*>',inp,x) for i,x in enumerate(parts))
        # 본문 바로가기, 맨 위 한 줄(늦게 끼어들어 화면이 밀리지 않게 처음부터 넣는다)
        gq=re.search(r'(?is)<style id="gip-q">.*?</style>',s)   # 이미 있으면 그 자리에서 바꾼다(자리만 옮기면 바뀐 것 없이 모든 화면이 달라져 배포 비교가 틀린다)
        x=''
        if '/homes/easy.js' in s:x+='@media screen{body:not(:has(#gip-easy)) :is(main h1,h1:first-of-type){padding-bottom:60px}}'
        if m and '/e24/app.js' in s and len(CC['C'].get(m[1],(0,[]))[1])>1:x+='@media screen and (max-width:480px){header:has(.lg:empty){padding-bottom:52px}}'
        if gq and inl and s.count('<style id="gip-q">')==1:s=s[:gq.start()]+CSS.replace('</style>',x+'</style>')+s[gq.end():]
        else:
            s=re.sub(r'(?is)<style id="gip-q">.*?</style>\n?','',s)
            if inl:add.append(CSS.replace('</style>',x+'</style>'))
        if inl and not frame:
            mm=re.search(r'<main\b([^>]*)>',s);bi=re.search(r'(?i)<body[^>]*>',s).end()
            if mm and not re.search(r'class="[^"]*\bskip|gip-skip|본문(으로)? 바로|skip to',s,re.I):
                i=re.search(r'\bid="([^"]+)"',mm[1])
                if not i:s=s[:mm.start()]+'<main id="gip-main"'+mm[1]+'>'+s[mm.end():]
                s=s[:bi]+f'<a class="gip-skip" href="#{i[1] if i else "gip-main"}">{SKIPT.get(lg,"Skip to content")}</a>'+s[bi:]
            rm=re.search(r'<(?!main)\w+\b(?=[^>]*\brole="main")[^>]*\bid="([^"]+)"',s) if not mm else None   # 본문을 role="main" 으로 적은 화면
            if rm and not re.search(r'class="[^"]*\bskip|gip-skip|본문(으로)? 바로|skip to',s,re.I):s=s[:bi]+f'<a class="gip-skip" href="#{rm[1]}">{SKIPT.get(lg,"Skip to content")}</a>'+s[bi:]
            if 'data-gip-bug="lite"' in s and 'id="gip-top1"' not in s and 'grn-top1' not in s and not re.search(r'data-gip-set="[^"]*(guard|frame)',s) and not (r=='gipax-kr' and re.match(r'/(lifesignal|pay|tower|total)(/|$)',pth)) and not re.search(r'id="bye"|data-safe|class="ex"|tel:(112|109|1366)"|class="[^"]*\bgrn\b',s):
                bi=re.search(r'(?i)<body[^>]*>(\s*<a class="gip-skip".*?</a>)?',s).end();s=s[:bi]+TOP1+s[bi:]
        s=re.sub(r'(?is)(<style(?![^>]*gip-q)[^>]*>)(.*?)(</style>)',lambda k:k[1]+bigger(k[2])+k[3],s)
        s=re.sub(r'(?i)(<p\b[^>]*style="[^"]*font-size:\s*)(1[0-3](?:\.\d+)?)px',lambda k:k[1]+'14px',s)
        # 앱 찾기 창 자리(국내 홈 200곳): 늦게 끼어들어 아래가 밀리지 않게 처음부터 비워 둔다
        a=FIND.get(u) or FIND.get(re.sub(r'\.html$','',u))
        if a and inl and 'id="gip-find"' not in s:
            w=re.sub(r' data-b100="1"','',a['prev']);w=re.sub(r' ?(?:margin|padding)-(?:top|bottom): 24px !important;','',w).replace(' style=""','');i=-1
            for m9 in re.finditer(re.escape(w),s):
                j=END(s,m9.start())
                if j>0 and re.sub(r'\s','',clean(s[m9.start():j]))[:14]==re.sub(r'\s','',a['ptext'])[:14]:i=j;break
            if i>0:s=s[:i]+'<div id="gip-find"></div>'+s[i:];HOLD[0]+=1
        s=heads(s)
        if inl and not frame:s=labels(s)
        k=s.lower().find('</head>');s=s[:k]+'\n'.join(add)+('\n' if add else '')+s[k:]
        if s!=s0:open(f,'w',encoding='utf8').write(s);n+=1
        if not noidx and (not can or unquote(can).rstrip('/').replace('://gipax','://www.gipax')==unquote(u).rstrip('/')) and not frame:sm[r].append(u)
    for r,us in sm.items():
        f=REPO[r]+'/sitemap.xml'
        if not os.path.isfile(f):continue
        t=open(f,encoding='utf8').read();have=q100.sitemap(r);nm=lambda x:unquote(x).rstrip('/').removesuffix('.html');new=[u for u in us if nm(u) not in have and nm(u).replace('://www.','://') not in have]
        if new and '</urlset>' in t:open(f,'w',encoding='utf8').write(t.replace('</urlset>',''.join(f'<url><loc>{E(u)}</loc></url>\n' for u in new)+'</urlset>'));print(r,'사이트맵에 더함',len(new))
        elif new:print(r,'사이트맵 묶음이라 손으로 볼 것',len(new),new[:3])
    print('고친 화면',n,'찾기 창 자리',HOLD[0])
if __name__=='__main__':main()
