# 12개 홈에 대표가 정한 마크와 색을 입힌다. 여러 번 돌려도 같다. 각 홈의 build.py 끝에서도 부른다
import re,os,glob,json
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'
NM=dict(global_=('GIPAX ORBIT 24개국','GIPAX ORBIT 24'),aitools=('무료 계산 도구 10','AI TOOLS'),biz=('기관 공급 묶음','BIZ SUPPLY'),buy=('기관 구매 안내','BUY GUIDE'),ideas=('기관별 새 제안','IDEAS 42'),brief=('우리 조합 소식지','BRIEF'),branch=('지역 본부장 안내','BRANCH'),partner=('본부장 지원실','PARTNER ROOM'),salim=('집안일·식비 100','SALIM 100'),jip=('집·이웃 100','JIP 100'),local=('나라별 불편 해소 앱','LOCAL 456'),music=('조용한 재즈','GIPAX MUSIC'))
NM['global']=NM.pop('global_')
TH=dict(aitools='#111D32',biz='#2E4765',buy='#1B4D33',ideas='#2A2461',brief='#0B7A75',branch='#103F8A',partner='#0D1E3D',salim='#C85A32',jip='#6B8C72',local='#9E1B26',music='#331D52');TH['global']='#0A3B73'
old4=('#12241c','#12372a','#e9efe9','#b9c7bd','#f2b632','#40544a','#dfe9e3','#e3ece6','#6d8177')
# 옛 색 → 정한 색
C={'aitools':dict(zip(old4,('#111D32','#111D32','#e4f7fb','#aec6d2','#00D5FF','#43546a','#d9e8ef','#d9e8ef','#5f7488'))),
'buy':dict(zip(old4,('#262D35','#1B4D33','#e7f1eb','#b3c9bc','#cfe9d8','#47525d','#dcebe2','#dcebe2','#66756d'))),
'ideas':dict(zip(old4,('#1d1945','#2A2461','#eeecf9','#c3bfe2','#F5A623','#4d4876','#e2dff5','#e2dff5','#726d9b'))),
'partner':dict(zip(old4,('#0D1E3D','#0D1E3D','#e9edf5','#b7c1d5','#D49D2C','#455270','#dde4f0','#dde4f0','#66738f'))),
'biz':{'#0a4d5c':'#2E4765','#14262b':'#1c2a3b','#e3eff0':'#e6edf4','#9db9bd':'#a9bccf','#ffc93c':'#8fb8dc','#47595e':'#47596c','#60777c':'#5f7388'},
'brief':{'#22409a':'#0B7A75','#1b1d22':'#1D232A','#f0f2f6':'#ecf4f3','#c5cad4':'#bfd0ce','#525a68':'#4d5a62'},
'branch':{'#14213a':'#103F8A','#ffd23f':'#f7d3a0','#c4122f':'#A86E24','#c5112c':'#A86E24','#eef1f6':'#eaf1fb','#fff3c4':'#fbf0e0','#d9b93a':'#d0a672'},
'local':{'#14242f':'#4a1218'},
'music':{'#1c2321':'#331D52','#e8eeea':'#f2edf8','#dbe4df':'#e6dcf0','#c2571a':'#8a6212','#4d5753':'#574b68','#cdd4d0':'#d6cde1','#59635f':'#5f5471','#24302c':'#331D52','#1d4d3c':'#4b2f75'}}
CSS={'global/style.css':{'#1c1d4f':'#0A3B73','#eceefb':'#e8f0f9','#ffcf33':'#eec25a','#b9bddd':'#b7cae0','#4c4f7c':'#46607d'},
'salim/style.css':{'#2fc48d':'#C85A32','#06251a':'#5b2210','#071812':'#1c0f09','#ecf6f1':'#fbf2ea','#10291f':'#33190f'},
'jip/style.css':{'#F2542D':'#6B8C72','#142330':'#33404c','#F1F5F7':'#eef4ef','#0f1b25':'#10181f','#1b2f3e':'#22332a'}}
def sub(t,m):
    for a,b in m.items(): t=re.sub(re.escape(a),b,t,flags=re.I)
    return t
def put(f,t,o):
    if t!=o: open(f,'w',encoding='utf8').write(t);return 1
    return 0
n=0
for f,m in CSS.items():
    o=open(R+f,encoding='utf8').read();t=sub(o,m)
    if f[0] in'sj' and '/*마크*/' not in t:
        t+='\n/*마크*/nav a:first-child{display:inline-flex;align-items:center;gap:10px}nav a img{border-radius:6px;background:#fff}.hero{background:'+('#F7EBE1' if f[0]=='s' else '#dfe9e1')+'}.or{background:'+('#F7EBE1' if f[0]=='s' else '#dfe9e1')+'}.ai .row button,.gd .pk button{background:'+('#fff' if f[0]=='s' else '#dfe9e1')+';color:var(--k)}'
    n+=put(R+f,t,o)
for s,(ko,en) in NM.items():
    for f in (glob.glob(R+s+'/**/index.html',recursive=True) if s in('global','salim','jip') else [R+s+'/index.html']):
        o=open(f,encoding='utf8').read();t=sub(o,C.get(s,{}))
        ic=f'<link rel="icon" href="/{s}/mark.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/{s}/icon-192.png">'
        if f'/{s}/mark.svg" type' not in t:
            t=re.sub(r'<link rel="apple-touch-icon"[^>]*>','',t);t=re.sub(r'<link rel="icon"[^>]*>',ic,t,count=1)
        if 'theme-color' in t: t=re.sub(r'<meta name="theme-color" content="[^"]*">',f'<meta name="theme-color" content="{TH[s]}">',t)
        else: t=t.replace(ic,ic+f'<meta name="theme-color" content="{TH[s]}">')
        img=f'<img src="/{s}/mark.svg" alt="" width="40" height="40">'
        if img not in t:
            if s in('aitools','buy','ideas','partner'):
                t=re.sub(r'<header class="w top"><a href="/"><img[^>]*>지팍스 오르빗</a><nav([^>]*)>',lambda m:f'<header class="w top"><a href="/{s}/">{img}{ko}</a><nav{m[1]}><a href="/">지팍스 오르빗</a>',t)
            elif s=='global': t=re.sub(r'<img src="/icon-192.png?v=2"[^>]*>GIPAX',img+'GIPAX ORBIT 24',t)
            elif s=='biz': t=t.replace('<b>GIP 패키지 사업부</b>',f'<b style="display:inline-flex;align-items:center;gap:10px">{img}{ko}</b>')
            elif s=='brief': t=t.replace('<a href="/brief/">우리 조합 소식지</a>',f'<a href="/brief/" style="display:inline-flex;align-items:center;gap:10px">{img}{ko}</a>')
            elif s in('salim','jip'): t=t.replace(f'<a href="/{s}/"><b>',f'<a href="/{s}/">{img}<b>',1)
            elif s=='local': t=t.replace('<header><div class="w"><a href="/homes/">GIP-슈퍼 앱</a>',f'<header><div class="w" style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:0 20px"><a href="/local/" style="gap:10px">{img}{ko}</a><a href="/homes/">GIP-슈퍼 앱</a>')
            elif s=='music': t=t.replace('<a href="/music/">지팍스 오르빗 AI 음원</a>',f'<a href="/music/" style="display:inline-flex;align-items:center;gap:10px">{img}지팍스 오르빗 AI 음원</a>')
            elif s=='branch': t=t.replace('<div class="w top"><a href="/"><strong>GIPAX ORBIT</strong></a><span>',f'<div class="w top"><a href="/branch/" style="gap:10px;font-weight:700;text-decoration:none">{img}{ko}</a><span><a href="/" style="margin-right:16px">지팍스 오르빗</a>')
            if img not in t: print('머리에 마크를 못 넣음',f)
        if s!='global' and s!='music' and f==R+s+'/index.html': t=re.sub(r'(<meta property="og:image" content=")[^"]*',rf'\1https://www.gipax.kr/{s}/og.png',t)
        if s in('global','salim','jip'): t=re.sub(rf'/{s}/style\.css\?v=(\d+)(?!m)',rf'/{s}/style.css?v=\1m',t)
        n+=put(f,t,o)
for s in('salim','jip','music'):
    f=R+s+'/app.webmanifest';o=open(f,encoding='utf8').read();j=json.loads(o);j['theme_color']=TH[s]
    j['icons']=[dict(src=f'/{s}/icon-{z}.png',sizes=f'{z}x{z}',type='image/png',purpose='any') for z in(192,512)];n+=put(f,json.dumps(j,ensure_ascii=False,separators=(',',':')),o)
print('마크 적용, 고친 파일',n)
