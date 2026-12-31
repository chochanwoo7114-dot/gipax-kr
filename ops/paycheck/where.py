"""이용권마다 쓰는 화면 주소표 pay/gpx-where.js 를 만든다. 학생 심화 앱이나 중소기업 앱의 주소를 바꾸면 다시 돌린다."""
import re,os,json,glob
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
F={p[0]:p[5] for p in json.load(open('200/find.json'))['p']}
W={}
for f in glob.glob('univ/up-*/index.html')+glob.glob('sme/*/index.html')+glob.glob('aikit/*/index.html'):
    s=open(f,encoding='utf8').read();m=re.search(r'<body[^>]*data-p="(\d+)"',s)
    if m:W[('U' if f.startswith('univ') else 'M')+m[1]]=f.split('/')[1]
for k,u in F.items():
    m=re.match(r'(UNIV|SME)-P(\d+)$',k)
    if m:assert W[('U' if m[1]=='UNIV' else 'M')+str(int(m[2]))]==u.strip('/').split('/')[1],(k,u)
NM={p[0]:p[1] for p in json.load(open('200/find.json'))['p'] if re.match(r'(UNIV|SME)-P\d+$',p[0])}
js='/* 이용권마다 쓰는 화면 주소. 만드는 곳 ops/paycheck/where.py. 고치지 말고 다시 만든다 */\nwindow.GPXWHERE=(function(){var U="%s".split(","),M="%s".split(",");return function(id){var H=window.GPXHOME,p=H&&H.item(id);if(!p)return "/pay/pass/";if(p.k==="A")return ((window.GPXAPPN||[])[p.h-1]||[0,"/pay/pass/"])[1];if(p.k==="U")return p.h?"/univ/"+U[p.h-1]+"/":"/univ/p/";if(p.k==="M")return p.h?"/sme/"+M[p.h-1]+"/":"/sme/work/";if(p.k==="G")return "/aikit/";if(p.r)return "/relief/h-"+p.h+"/";if(p.h)return "/teum/"+p.h+"/";if(p.hs)return "/teum/"+p.hs[0]+"/";if(p.t)return "/teum/"+((p.t-1)*10+1)+"/";return "/teum/"}})();\n'%(','.join(W[f'U{i}'] for i in range(1,101)),','.join(W[f'M{i}'] for i in range(1,201)))
js+='window.GPXWHERE.n=%s;window.GPXWHERE.nm=function(id){var p=window.GPXHOME&&window.GPXHOME.item(id);return window.GPXWHERE.n[id]||(p?p.name:id)};\n'%json.dumps(NM,ensure_ascii=False,separators=(',',':'))
open('pay/gpx-where.js','w',encoding='utf8').write(js)
print('화면 주소표를 만듦')
