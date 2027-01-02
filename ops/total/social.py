"""소셜 현황판 자료. 실제로 올라간 글만 센다. python3 ops/total/social.py  →  total/social.json
base.json(2026-12-10~25 기록) + matgimai-com/ops/threads/ledger.json(스레드, 텔레그램, 페이스북) + 유튜브 공개 목록(rss)"""
import json,os,re,datetime,urllib.request
A=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(A));H=os.path.dirname(R)
S={}
def add(c,when,t,u=''):
    t=re.sub(r'\s+',' ',t or '').strip()[:70];k=(c,when[:10],t[:18])
    if t and k not in S:S[k]=[c,when[:16],t,u or '']
for f in('/base.json','/more_posts.json'):   # more_posts: 엑스와 틱톡처럼 저절로 읽지 못하는 곳에서 눈으로 확인한 글
    for x in json.load(open(A+f,encoding='utf8')):add(*x)
p=next((q for q in(H+'/matgimai-com/ops/threads/ledger.json',R+'/matgimai-com/ops/threads/ledger.json') if os.path.exists(q)),None)
if p:
    N={'스레드':'th','텔레그램':'tg','페이스북':'fb','인스타그램':'ig'}
    for x in json.load(open(p,encoding='utf8')).values():
        if x.get('status')!='게시' or not x.get('at'):continue
        r=x.get('res') or {'스레드':'게시'}
        for n,v in r.items():
            if n in N and str(v).startswith('게시'):
                i=str(v).split(' ')[-1];add(N[n],x['at'],x.get('head'),{'tg':'https://t.me/chochanwoo_jikseol/'+i,'fb':'https://www.facebook.com/'+i}.get(N[n],'') if re.fullmatch(r'[\d_]+',i) else '')
try:
    s=urllib.request.urlopen('https://www.youtube.com/feeds/videos.xml?channel_id=UCl2knSQ3jEAf-mPB1uq5yfw',timeout=15).read().decode()
    for m in re.finditer(r'<entry>.*?<yt:videoId>(.*?)</yt:videoId>.*?<title>(.*?)</title>.*?<published>(.*?)</published>',s,re.S):
        d=datetime.datetime.fromisoformat(m[3])+datetime.timedelta(hours=9);import html;add('yt',d.strftime('%Y-%m-%d %H:%M'),html.unescape(m[2]),'https://www.youtube.com/watch?v='+m[1])
except Exception as e:print('유튜브 목록은 이번에 읽지 못함',type(e).__name__)
L=sorted(S.values(),key=lambda x:x[1]);end=max(x[1][:10] for x in L);a=datetime.date.fromisoformat(end);D=[(a-datetime.timedelta(days=i)).isoformat() for i in range(27,-1,-1) if (a-datetime.timedelta(days=i)).isoformat()>='2026-12-10']   # 기록이 있는 날부터만
o={'at':end,'d':D,'c':{}}
for c in('th','ig','yt','tt','fb','tg','x','bl'):
    v=[x for x in L if x[0]==c];o['c'][c]=dict(n=[sum(x[1][:10]==d for x in v) for d in D],all=len(v),last=[x[1:] for x in v[::-1][:3]])
os.makedirs(R+'/total',exist_ok=True);json.dump(o,open(R+'/total/social.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));print({c:v['all'] for c,v in o['c'].items()},end)
