"""24개국 화면과 제안서 외국어 검증 100. 통과해야만 '클로드 OK' 가 붙고, 글이 바뀌면 지문이 달라져 저절로 풀린다.
쓰는 법: python3 ops/global/qa.py [제안서 폴더]   /   Claude 가 글을 처음부터 끝까지 읽은 뒤: python3 ops/global/qa.py --sign
91~100 은 Claude 가 읽고 확인하는 항목이다. 현지인 감수와는 다르다(제안서에도 그렇게 적혀 있다)."""
import sys,os,re,json,hashlib,datetime,unicodedata,collections,subprocess,contextlib,io
H=os.path.dirname(os.path.abspath(__file__));SIGN='--sign' in sys.argv;PD=[a for a in sys.argv[1:] if a[0]!='-']
g={'__file__':H+'/build.py'}
with contextlib.redirect_stdout(io.StringIO()):exec(compile(open(H+'/build.py').read().split("G=R+'/global/'")[0],'b','exec'),g)
C,LN,W,NO=g['C'],g['LN'],g['W'],g['NO'];L=[l for l in LN if l!='ko']
rd=lambda k,l:open(f'{H}/{k}/{l}.txt',encoding='utf8').read()
RAW={(k,l):rd(k,l) for k in'lms' for l in LN};X={q:t.rstrip('\n').split('\n') for q,t in RAW.items()};IDT=open(H+'/idea.txt',encoding='utf8').read().strip().split('\n');ALL={l:'\n'.join([RAW[k,l] for k in'lms']+['\n'.join(x.split('|')[2:]) for x in IDT if x.split('|')[1]==l]) for l in LN}
fp={l:hashlib.sha256((ALL[l]+ALL['ko']).encode()).hexdigest()[:16] for l in L}
CK='''본문 줄 수|메리트 글 줄 수|지원 글 줄 수|본문 칸 수|메리트 글 칸 수|지원 글 칸 수|빈 줄 없음|줄 앞뒤 빈칸 없음|겹친 빈칸·탭 없음|빈 칸 없음
자리표가 한국어와 같음|모르는 자리표 없음|중괄호 짝|구축비 자리|계약금과 잔금 자리|본사 몫 자리|모집 수 자리|개월 자리|소개 몫 자리|수를 넣은 뒤 남은 자리 없음
본문 숫자가 한국어와 같음|메리트 숫자가 한국어와 같음|지원 글 숫자가 한국어와 같음|메리트 30개|불편과 편리 20쌍|수익 방법 10개|수익 모델 100개|14개 분야|5,000의 천 단위 표기|퍼센트 표기
사전에 없는 낱말|같은 낱말 겹침|줄 첫 글자 대문자|한자 부호화 확인|간체·번체 섞임|간체·번체 뜻 대조|태국어 낱말 나누기|베트남어 성조|글자 정규화|보이지 않는 글자
한글 섞임|다른 나라 문자 섞임|전각 부호 오용|반각 부호 오용|괄호 짝|둥근 따옴표|곧은 아포스트로피|부호 앞 빈칸|부호 뒤 빈칸|문장 끝맺음
앱을 부르는 말 통일|구축 파트너를 건설로 읽히게 쓰지 않음|기관을 부르는 말 통일|본사를 부르는 말|존칭 통일|온라인을 부르는 말|보증금을 부르는 말|파는 시스템을 부르는 말|분야와 지역을 다른 말로|AI 표기
스위스 독일어|멕시코 스페인어|미국 스페인어|미국 영어|캐나다 영어|영국식 영어|브라질 포르투갈어|대만·홍콩 중국어|인도네시아어|원화 표기
묶음 값 5개|전문 묶음 값 5개|앱 하나 값|둘째 해 값|처음 구축비|그다음 구축비|계약금|잔금|나라별 구축비가 표와 같음|모집 안 하는 나라에 구축비 없음
제안서 수|쪽수|글꼴 넣음|깨진 글자 없음|남은 자리표 없음|연락처|현지화 지원 쪽|검수 안내 문장|비공식 안내 문장|문서 언어
현지인이 쓰는 말|말투와 높임|한국어와 뜻이 같음|조건과 숫자의 뜻이 같음|수익 약속 표현 없음|돈을 보내라는 말로 읽히지 않음|공식 기관으로 읽히지 않음|오해할 낱말 없음|문화·종교에 어긋남 없음|지금 되는 것과 앞으로 될 것 구분'''.replace('\n','|').split('|')
assert len(CK)==100,len(CK)
F=collections.defaultdict(dict)
def f(n,l,ok,why=''):
    F[n].setdefault(l,'')
    if not ok:F[n][l]=F[n][l] or str(why)[:200] or '틀림'
PH=re.compile(r'\{(\w+)\}');KEYS=set('n f1 f2 f3 f4 g1 mo s1 s2 q1 q2 q3 y2'.split())
# 10 이하는 나라에 따라 글자로 쓰므로 11 이상만 견준다
nz=lambda s:sorted({x for x in num(s) if int(x or 0)>10})
num=lambda s:(re.sub(r'[.,\u202f\u00a0 ]','',x).lstrip('0') for x in re.findall(r'\d{1,3}(?:[.,\u202f\u00a0 ]\d{3})+|\d+',PH.sub(' ',s)))
AL=json.load(open(H+'/words.json')) if os.path.exists(H+'/words.json') else {}
DIC={'en':'en_GB','de':'de_DE','fr':'fr_FR','it':'it_IT','es':'es_ES','pt':'pt_BR','vi':'vi_VN','id':'id_ID','ar':'ar'};NEWW={}
WR=re.compile(r"[^\W\d_]+(?:[\u064b-\u0652’'-][^\W\d_]+)*[\u064b-\u0652]*")
BADT=dict(ja=[r'アプリ\d*個',r'構築会社'],de=[r'Verkaufssystem',r'\bApplikation'],fr=[r'\bapplis?\b',r'constructeur'],es=[r'\baplicaci[oó]n',r'constructor'],pt=[r'\baplicativo',r'construtor'],it=[r'costruttor',r'applicazion'],vi=[r'đối tác xây dựng'],id=[r'mitra pembangunan'],hi=[r'निर्माण साझेदार'],ar=[r'شريك بناء',r'شركاء بناء'])
BADT['zh-Hant']=[r'應用(?!程式|講座)'];BADT['zh-Hans']=[r'应用程序'];BADT['en']=[r'(?<!Paper )\bapplications?\b(?! (?:process|form|are prepared))'];BADT['th']=[r'แอพ']
ORG=dict(es=r'institucion|institución',pt=r'institui',vi=r'cơ quan(?! (?:nhà nước|công|phụ trách|và)|, )',ar=r'مؤسس(?:ة|ات)',ja=r'(?<!公的)(?<!担当)機関',it=r'\bistituzion',fr=r'institution',de=r'Institution',id=r'\binstitusi\b',hi=r'संस्थान')
SM=dict(it=r'\bSuo\b|\bSua\b|vostr[oaie]\b',es=r'\b(?:tú|tu|tus|puedes|tienes)\b',de=r'\b(?:du|dein\w*|dich)\b',fr=r'\b(?:tu|ton|ta|tes|toi)\b',pt=r'\b(?:tu|teu|tua)\b',id=r'\bkamu\b',hi=r'\b(?:तुम|तू|तुम्हार\S*)\b',ja=r'あなた')
for l in L:
    t=ALL[l]
    for i,(k,n) in enumerate((('l',147),('m',47),('s',17)),1):
        a,b=X[k,l],X[k,'ko'];f(i,l,len(a)==n,len(a));z=[(j+1,x.count('|'),y.count('|')) for j,(x,y) in enumerate(zip(a,b)) if x.count('|')!=y.count('|')];f(i+3,l,not z,z)
        f(7,l,all(x.strip() for x in a),k);z=[x for x in a if x!=x.strip()];f(8,l,not z,z);z=[x for x in a if re.search(r'  |\t',x)];f(9,l,not z,z);z=[x for x in a if any(not p.strip() for p in x.split('|'))];f(10,l,not z,z)
        z=[(j+1,x) for j,(x,y) in enumerate(zip(a,b)) if sorted(PH.findall(x))!=sorted(PH.findall(y))];f(11,l,not z,z)
        z=[(j+1,nz(x),nz(y)) for j,(x,y) in enumerate(zip(a,b)) if nz(x)!=nz(y)];f(20+i,l,not z,z)
    f(12,l,set(PH.findall(t))<=KEYS);f(13,l,t.count('{')==t.count('}')==len(PH.findall(t)))
    a=X['l',l]
    for n,ks in((14,('f1','f2')),(15,('f3','f4')),(16,('s1','s2')),(17,('q1','q2','q3')),(18,('mo',)),(19,('g1',))):f(n,l,all('{'+q+'}' in t for q in ks),ks)
    f(20,l,not PH.findall(g['fill'](t.replace('{n}','7'),'jp')))
    m=X['m',l];f(24,l,sum(len(x.split('|')) for x in m[3:9])==30);f(25,l,len(m[11:31])==20 and all(x.count('|')==1 for x in m[11:31]));f(26,l,len(m[33].split('|'))==10);f(27,l,all(len(x.split('|'))==11 for x in m[36:46]))
    f(28,l,len(X['l',l][53:67])==14);f(29,l,{'de':'5.000','it':'5.000','es':'5.000','pt':'5.000','id':'5.000','vi':'5.000','fr':'5\u00a0000'}.get(l,'5,000') in t or l=='fr' and re.search(r'5[ \u202f]000',t),re.findall(r'5.?000',t))
    z=re.findall(r'.{4}\d*\}?\s?%',t);f(30,l,all((re.search(r'[ \u00a0\u202f]%$',x) is not None)==(l in('de','fr')) for x in z),z)
    if l in DIC:
        import phunspell
        h=phunspell.Phunspell(DIC[l]);w=set(WR.findall(PH.sub(' ',t)));q=[x for x in w if not any(h.lookup(y) for y in(x,x.lower(),x.replace('’',"'"),x.lower().replace('’',"'")))]
        z=sorted(set(q)-set(AL.get(l,[])));NEWW[l]=z;f(31,l,not z,z)
    z=re.search(r'\b([^\W\d_]{2,})[ ]+\1\b',t,re.I) if l not in('ja','th','zh-Hans','zh-Hant') else re.search(r'(的的|をを|がが|にに|是是|を、を)',t);f(32,l,not z,z and z[0])
    if l in('en','de','fr','it','es','pt','vi','id'):
        z=[x for k in'lms' for x in X[k,l] for x in[x.lstrip('¿¡“')] if x[0].islower()];f(33,l,not z,z)
    if l in('zh-Hans','zh-Hant','ja'):
        enc={'zh-Hans':'gb2312','zh-Hant':'big5','ja':'cp932'}[l];z=''.join(sorted({c for c in t if '\u4e00'<=c<='\u9fff' and not c.encode(enc,'ignore')}));f(34,l,not z,z)
    if l in('zh-Hans','zh-Hant'):
        from opencc import OpenCC
        y=OpenCC('t2s' if l=='zh-Hans' else 's2t').convert(t);z=[(a_,b_) for a_,b_ in zip(t,y) if a_!=b_] if len(y)==len(t) else ['길이'];z=[x for x in z if x[0] not in '台只系准托群里于后面表复' ] ;f(35,l,not z,z[:12])
        o='zh-Hant' if l=='zh-Hans' else 'zh-Hans';nn=[(j,k) for k in'lms' for j,(p,q) in enumerate(zip(X[k,l],X[k,o])) if nz(p)!=nz(q) or p.count('|')!=q.count('|')];f(36,l,not nn,nn)
    if l=='th':
        from pythainlp.tokenize import word_tokenize;from pythainlp.corpus import thai_words
        D=thai_words();w=[x for x in word_tokenize(t,engine='newmm') if re.fullmatch('[\u0e00-\u0e7f]+',x)];z=sorted({x for x in w if x not in D}-set(AL.get(l,[])));NEWW[l]=z;f(37,l,not z,z)
    if l=='vi':f(38,l,len(re.findall('[ạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹđ]',t))>1500)
    f(39,l,unicodedata.normalize('NFC',t)==t or l=='hi');z=re.findall('[\u200b-\u200f\ufeff\u00ad\u2028\ufffd]',t);f(40,l,not z,z)
    z=re.findall('[가-힣]+',t);f(41,l,not z,z)
    OK={'ja':'\u3040-\u30ff\u4e00-\u9fff','zh-Hans':'\u4e00-\u9fff','zh-Hant':'\u4e00-\u9fff','hi':'\u0900-\u097f','th':'\u0e00-\u0e7f','ar':'\u0600-\u06ff'}.get(l,'')
    z=[c for c in set(t) if c.isalpha() and ord(c)>0x24f and not(0x1e00<=ord(c)<=0x1eff) and not(OK and re.match(f'[{OK}ー々]',c)) and l!='ko'];f(42,l,not [c for c in z if not unicodedata.combining(c)],z)
    CJ=l in('ja','zh-Hans','zh-Hant');z=re.findall('.{6}[，。：；？！（）]',t);f(43,l,CJ or not z,z);z=re.findall(r'[\u3040-\u30ff\u4e00-\u9fff][,:;?!][^\d]|[\u3040-\u30ff\u4e00-\u9fff]\.(?=\s|$)',t);f(44,l,not CJ or not z,z)
    f(45,l,all(t.count(a_)==t.count(b_) for a_,b_ in('()','（）','「」','“”','«»')));f(46,l,'"' not in t);z=re.findall(r".{5}'.{3}",t);f(47,l,not z,z)
    z=re.findall(r'.{5}[ ][,.;:!?،。](?:\s|$)',t);z=[x for x in z if not(l=='fr' and re.search('[;:!?]',x))];f(48,l,not z,z)
    z=re.findall(r'[^\W\d_][,;](?=[^\W\d_])',t) if not CJ else [];f(49,l,not z,z)
    E_={'hi':'।?!','ja':'。？！','zh-Hans':'。？！','zh-Hant':'。？！','ar':'.؟!'}.get(l,'.?!');z=[X['l',l][j] for j in(1,13,30,31,44,49,50,52)+(() if l=='th' else ()) if l!='th' and X['l',l][j][-1] not in E_];f(50,l,not z,z)
    z=[x for r in BADT.get(l,[]) for x in re.findall(r,t)];f(51,l,not z,z);z=[x for x in re.findall('constructeur|constructor|construtor|costruttor|xây dựng khu|pembangunan|شريك بناء|निर्माण साझेदार|建設パートナー|建筑商',t)];f(52,l,not z,z)
    z=re.findall(ORG[l],t) if l in ORG else [];f(53,l,not z,z)
    f(54,l,len(re.findall({'en':'[Hh]ead office','ja':'本社','zh-Hans':'总部','zh-Hant':'總部','de':'Zentrale','fr':'siège','it':'sede','es':'sede','pt':'sede','vi':'trụ sở','id':'kantor pusat','th':'สำนักงานใหญ่','hi':'मुख्यालय','ar':'المقر'}[l],t,re.I))>=5)
    z=re.findall(SM[l],t) if l in SM else [];f(55,l,not z,z);z=re.findall(r'\bonline\b',t) if l=='id' else re.findall(r'\bonline\b',t) if l=='pt' else [];f(56,l,not z,z)
    z=re.findall({'es':'[Dd]epósito','de':'Anzahlung','ar':'تأمين مالي','zh-Hant':'訂金'}.get(l,'@@'),t);f(57,l,not z,z);z=re.findall({'de':'Verkaufssystem','ja':'営業システム'}.get(l,'@@'),t);f(58,l,not z,z)
    a_,b_=X['l',l][42],X['l',l][128];f(59,l,a_!=b_,(a_,b_));z=re.findall(r'\bAI\b',t) if l in('de','fr','it','es','pt') else re.findall(r'\bKI\b|\bIA\b',t);f(60,l,not z,z)
RG=g['regional'];pg=lambda c,l:RG(c,l,g['page'](*[x for x in C if x[0]==c][0][:4],l,[l,'ko']))
tx=lambda h:re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style|head)\b.*?</\1>','',h,flags=re.S))
z=re.findall(r'\S*ß\S*',tx(pg('ch','de')));f(61,'de',not z,z)
for n,c in((62,'mx'),(63,'us')):z=re.findall(r'\b(?:móvil|coste|ordenador|fianza|vídeos?)\b',tx(pg(c,'es')),re.I);f(n,'es',not z,z)
z=re.findall(r'\b\w*(?:rganis|ocalis|olour|abour(?!g)|eighbour)\w*',tx(pg('us','en')));f(64,'en',not z,z);z=re.findall(r'\b\w*(?:rganis|ocalis)\w*',tx(pg('ca','en')));f(65,'en',not z,z);z=re.findall(r'\b\w*(?:rganiz|ocaliz|color(?!-)|\bcenter\b)\w*',ALL['en']);f(66,'en',not z,z)
z=re.findall(r'telemóvel|ecrã|equipa\b|utilizador|ficheiro|a fazer\b',ALL['pt']);f(67,'pt',not z,z);z=re.findall(r'軟件|信息|視頻|網絡|打印|屏幕|上報|電子表格|鏈接|質量',ALL['zh-Hant']);f(68,'zh-Hant',not z,z);z=re.findall(r'\b(?:awak|percuma|boleh dapatkan|telefon)\b',ALL['id']);f(69,'id',not z,z)
z=re.findall(r'₩|\bwon\b',''.join(ALL[l] for l in L));f(70,'en',not z,z)
# 값: 화면(74~)과 제안서 PDF 에서 직접 읽는다
K=lambda n:f'{n:,}'
def money(c,l,s,part):
    r=g['rate'](c);s=re.sub(r'\s+',' ',s);fe,dn=g['fee'](c),g['dn'](c)
    if part!='기관':
        for n,v in((75,fe[0]),(76,fe[1]),(77,dn),(78,fe[1]-dn)):f(n,l,K(v) in s,(c,part,K(v)))
        o={x for y in list(W['cof'].values())+[W['fee']] for x in y}-set(fe)-{dn,fe[1]-dn}-set(r['pk']+r['pk2']);z=[x for x in o if 'KRW '+K(x) in s];f(79,l,not z,(c,part,z))
    for n,v in((71,r['pk']),(72,r['pk2']),(73,r['app']),(74,[r['y2']])):f(n,l,all(K(x) in s for x in v),(c,part))
for c,ko,nm,p,x in C:
    for l in[p]+x:
        if c in NO:
            h=tx(pg(c,l));z=[v for y in list(W['cof'].values())+[W['fee']] for v in y if 'KRW '+K(v) in h];f(80,l,not z,(c,z))
        else:money(c,l,tx(pg(c,l)),'화면')
if PD:
    B=PD[0];n=[0,0];pc=collections.defaultdict(set)
    for q,d in enumerate(('기관용','판매파트너용')):
        for fn in sorted(os.listdir(f'{B}/{d}')):
            if fn[:2]=='00':continue
            no,ko,lang=fn[:-4].split('_');c=[x[0] for x in C if x[1]==ko][0];l=[a for a,b in LN.items() if b==unicodedata.normalize('NFC',lang)][0];n[q]+=1;P=f'{B}/{d}/{fn}'
            s=subprocess.run(['pdftotext','-layout',P,'-'],capture_output=True,text=True).stdout;i=subprocess.run(['pdfinfo',P],capture_output=True,text=True).stdout;pc[q].add(int(re.search(r'Pages:\s+(\d+)',i)[1]))
            money(c,l,s,'기관' if q==0 else '파트너')
            fo=subprocess.run(['pdffonts',P],capture_output=True,text=True).stdout.split('\n')[2:];z=[x for x in fo if x and not re.search(r'\byes\s+(?:yes|no)\s+(?:yes|no)\s+\d+\s+\d+$',x)];f(83,l,not z,(c,z));f(84,l,not re.search('\ufffd|□|\x00',s),c);z=re.findall(r'\{\w+\}|undefined|NaN',s);f(85,l,not z,(c,z))
            f(86,l,all(y in s for y in('783-3353','news@dailypress.co.kr','www.gipax.kr/global/'+c)),c);cn=g['cnt'](c);f(87,l,all(K(v) in s for v in cn if v),(c,cn));flat=re.sub(r'\s','',s)
            u=lambda j:re.sub(r'\s','',RG(c,l,X['l',l][j]))
            for k,j in((88,49),(89,50)):
                w=u(j);f(k,l,l in('ar','hi','th') or w[:12] in flat,(c,w[:12]))
            f(90,l,re.search(r'Tagged|Title',i),c)
    nt=sum(1+len(x[4]) for x in C);np=sum(1+len(x[4]) for x in C if x[0] not in NO);f(81,'en',n==[nt,np],(n,nt,np));f(82,'en',all(len(v)==1 for v in pc.values()),dict(pc))
rv=json.load(open(H+'/review.json')) if os.path.exists(H+'/review.json') else {}
if SIGN:
    for l in L:rv[l]=dict(hash=fp[l],by='Claude',date=str(datetime.date.today()),note='현지인 감수는 아님')
    json.dump(rv,open(H+'/review.json','w'),ensure_ascii=False,indent=0)
for l in L:
    for n in range(91,101):f(n,l,rv.get(l,{}).get('hash')==fp[l],'Claude 가 다시 읽어야 함')
bad={n:{l:w for l,w in d.items() if w} for n,d in sorted(F.items())};bad={n:d for n,d in bad.items() if d}
un=[n for n in range(1,101) if n not in F]
if '--words' in sys.argv:json.dump(NEWW,open('/tmp/words_new.json','w'),ensure_ascii=False)
for n,d in bad.items():
    if n<91 or not SIGN:print(n,CK[n-1],d)
ok=[l for l in L if not any(l in d for d in bad.values())] if not un else []
json.dump(dict(date=str(datetime.date.today()),ok=ok,hash=fp,note='클로드 OK. 100가지 통과. 현지인 감수는 아님'),open(H+'/ok.json','w'),ensure_ascii=False,indent=0)
print('통과한 항목',100-len(bad)-len(un),'/100','안 본 항목',un,'클로드 OK 언어',len(ok),'/',len(L));sys.exit(bool(bad or un))
