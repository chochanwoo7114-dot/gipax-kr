"""겹치는 홈 14묶음(2026-12-29 대표 승인): 대표 홈에 함께 쓰는 홈을 모아 보이고, 나머지 홈에는 대표 홈으로 가는 길을 둔다. 주소는 없애지 않는다. 다시 돌려도 결과가 같다."""
import json,os,re,html
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));J=json.load(open(R+'/ops/sector/sectors.json',encoding='utf8'));H={h['name']:h for s in J['sectors'] for h in s['homes']};E=html.escape
def f(u):
    p=u.replace('https://www.gipax.kr','').split('#')[0].strip('/')
    if u.startswith('http') and 'gipax.kr' not in u or not p:return
    return next((x for x in(R+'/'+p+'/index.html',R+'/'+p+'.html') if os.path.isfile(x)),None)
def put(p,b):
    s=open(p,encoding='utf8').read();s=re.sub(r'\n?<!--gip-fam-->.*?<!--/gip-fam-->','',s,flags=re.S);i=s.rfind('</main>');i=s.find('<footer') if i<0 else i;i=s.rfind('</body>') if i<0 else i;assert i>0,p
    open(p,'w',encoding='utf8').write(s[:i]+'\n<!--gip-fam-->'+b+'<!--/gip-fam-->'+s[i:])
C='''<style>#gip-fam{background:#ffe14d!important;color:#10231b!important;padding:28px 20px!important;margin:40px 0 0!important;max-width:none!important;width:auto!important;border:0!important;box-shadow:none!important;border-radius:0!important;clear:both;text-align:left;grid-column:1/-1}#gip-fam>div{max-width:1080px;margin:0 auto}#gip-fam h2{font-size:1.5rem!important;line-height:1.35!important;margin:0 0 12px!important;color:#10231b!important;font-weight:800!important}#gip-fam h2::before,#gip-fam h2::after{content:none!important}#gip-fam ul{list-style:none!important;margin:0!important;padding:0!important;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,230px),1fr));gap:0 24px}#gip-fam li{margin:0!important;padding:0!important}#gip-fam a{display:block!important;color:#10231b!important;padding:11px 0!important;border-top:2px solid #10231b!important;text-decoration:none!important;font-size:1rem!important;line-height:1.5!important;min-height:48px;background:none!important}#gip-fam a:hover{text-decoration:underline!important}#gip-fam b{display:block;font-size:1.1rem;color:#10231b!important}</style>'''
n=0
for s in J['sectors']:
    for m in s['merge']:
        L=H[m['lead']];lp=f(L['url']);A=lambda h:f'<li><a href="{E(h["url"])}"><b>{E(h["name"])}</b>{E(h["what"])}</a></li>'
        if lp:put(lp,f'<section id="gip-fam" aria-labelledby="gip-fam-h">{C}<div><h2 id="gip-fam-h">{E(m["lead"])}에서 함께 쓰는 도구</h2><ul>{"".join(A(H[u]) for u in m["under"])}</ul></div></section>');n+=1
        for u in m['under']:
            p=f(H[u]['url'])
            if p:put(p,f'<section id="gip-fam" aria-labelledby="gip-fam-h">{C}<div><h2 id="gip-fam-h">{E(m["lead"])} 안에 있는 도구입니다</h2><ul>{A(L)}{"".join(A(H[x]) for x in m["under"] if x!=u)}</ul></div></section>');n+=1
print('넣은 화면',n)
