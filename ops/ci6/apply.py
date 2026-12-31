"""CI 여섯 벌을 홈에 넣는다: python3 ops/ci6/apply.py (홈이나 200홈 화면을 다시 만든 뒤에도 돌린다. 여러 번 돌려도 같다)"""
import os,re,sys,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from data import D
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));V='c1'
rd=lambda p:open(R+'/'+p,encoding='utf8').read()
def wr(p,s):
    if rd(p)!=s:open(R+'/'+p,'w',encoding='utf8').write(s);return 1
    return 0
CSS='<style>.ci6{background:#fff;color:#1c2430;padding:57px 20px;margin:0}.ci6 *{box-sizing:border-box}.ci6 .cw{max-width:1120px;margin:0 auto;display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr);gap:28px 60px;align-items:center}.ci6 .cw>img{width:100%;max-width:300px;height:auto;margin:0 auto;display:block}.ci6 h2{font-size:clamp(26px,3.4vw,36px);line-height:1.3;margin:0 0 12px;letter-spacing:-.02em;color:inherit}.ci6 p{margin:0;font-size:17px;line-height:1.7;max-width:42em;color:inherit}.ci6 dl{display:block;margin:20px 0 0}.ci6 dl div{display:block;padding:12px 0;border-top:1px solid #cfd6df}.ci6 dt{font-weight:700;font-size:17px;margin:0}.ci6 dt,.ci6 dd{text-align:left}.ci6 dd{font-weight:400;margin:2px 0 0;font-size:16px;line-height:1.6}.ci6 ul{list-style:none;padding:0;margin:18px 0 0;display:flex;flex-wrap:wrap;gap:8px 22px;font-size:15px}.ci6 li{display:flex;align-items:center;gap:8px;margin:0}.ci6 li i{width:22px;height:22px;border:1px solid #9aa5b3;display:inline-block}@media(max-width:760px){.ci6 .cw{grid-template-columns:minmax(0,1fr)}.ci6 .cw>img{max-width:220px}}</style>'
def sec(x):
    w,h=map(int,re.search(r'viewBox="0 0 (\d+) (\d+)"',rd(x['dir']+'/ci/logo-v.svg')).groups())
    return f'<!--ci6--><section class="ci6" id="ci" aria-labelledby="ci6h">{CSS}<div class="cw"><img src="/{x["dir"]}/ci/logo-v.svg?v={V}" width="{w}" height="{h}" alt="{x["ko"]} {x["en"]} 로고" loading="lazy"><div><h2 id="ci6h">{x["h"]}</h2><p>{x["p"]}</p><dl>'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in x['m'])+f'<div><dt>{x["t"]}</dt><dd>이 마크는 {x["u"]}에 씁니다.</dd></div></dl><ul>'+''.join(f'<li><i style="background:{c}"></i>{n} {c}</li>' for n,c in x['c'])+'</ul></div></div></section><!--/ci6-->'
SM={'insa':('HR PAY AUTO','INSADOUM'),'safety':('SAFETY','SAFETY DOUM'),'pro':('300 APPS FOR COMPANIES','GIPAX PRO'),'aimarketing':('GIPAX AI MARKETING','GIPAX AI')}
def home(k,x,f='index.html'):
    d=x['dir'];p=f'{d}/{f}';s=rd(p)
    s=re.sub(r'<!--ci6-->.*?<!--/ci6-->','',s,flags=re.S);s=re.sub(r'<section class="s" id="ci">.*?</section>\n?','',s,count=1,flags=re.S)
    if d in SM:a,b=SM[d];s=re.sub(r'(<small[^>]*>)%s(</small></span></a>)'%re.escape(a),r'\g<1>%s\2'%b,s)
    if d in('forms','city'):s=re.sub(r'(<a class="br"[^>]*><img[^>]*>)(?:<span class="ci6n">)?(%s)(?:<small[^<]*</small></span>)?</a>'%re.escape(x['ko']),lambda m:m[1]+f'<span class="ci6n">{m[2]}<small class="notranslate" translate="no" style="display:block;font:600 12px/1.2 system-ui,sans-serif;letter-spacing:.02em">{x["en"]}</small></span></a>',s,count=1)
    for o in x['old']:
        s=re.sub(r'((?:src|href)="(?:https://www\.gipax\.kr)?(?:/%s/)?%s)(?:\?v=[^"]*)?"'%(d,re.escape(o)),r'\g<1>?v=%s"'%V,s)
    s=re.sub(r'(<meta property="og:image" content=")[^"]*"',rf'\g<1>https://www.gipax.kr/{d}/og.png?v={V}"',s);s=re.sub(r'(<meta name="twitter:image" content=")[^"]*"',rf'\g<1>https://www.gipax.kr/{d}/og.png?v={V}"',s)
    j=s.find('<!--gip-fam-->');j=j if j>0 else s.rfind('<footer');assert j>0,p
    m=s.rfind('</main>');j=m if d in('pro','aimarketing') and m>0 else j
    return wr(p,s[:j]+sec(x)+s[j:])
n=sum(home(k,x) for k,x in D.items());print('고친 홈',n)
# 200홈 마크 한 장과 목록 그림
if '--sprite' in sys.argv:
    from PIL import Image
    m=Image.open(R+'/200/marks.webp').convert('RGBA');bg=m.convert('RGB').getpixel((0,0))
    for i,(k,b) in {122:('insa','insa'),123:('safe','safety'),126:('form','form-mall'),173:('dongne','city-apps')}.items():
        z=Image.open(f'{R}/{D[k]["dir"]}/ci/icon-1024.png').convert('RGB');z=z.crop((110,110,914,914));m.paste(z.resize((96,96),Image.LANCZOS),(i%15*96,i//15*96));z.resize((144,144),Image.LANCZOS).save(f'{R}/all/b/{b}.webp',quality=90)
    m.save(R+'/200/marks.webp',quality=88,method=6);print('마크 한 장')
