"""새 홈에 앱 정보(app.webmanifest)와 앱 그림을 넣는다. 홈을 다시 만든 뒤 한 번 돌린다.
python3 ops/appinfo.py            앱 정보가 없는 LIST 의 홈을 모두 채움(이미 있으면 그대로 둠)"""
import json,os,re,subprocess,html
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
LIST='''city univ libapp memberproof irroom agm fdd wagesplit napum 200 bill yakjeong vendorqa aikit aikit/ad aikit/admin aikit/buy aikit/care aikit/hire aikit/it aikit/law aikit/make aikit/money aikit/people aikit/plan aikit/safe aikit/sales brief ceoclass/group ceoclass/practice claimask clinicnote coin doneclass doneclass/package doneclass/teacher ease elderguide historybook jip/notice leasecheck memberaid memberforms memberhr monthly newcomer oneday onegoods parentcare pastquote safepack say shopaid staffguide story/genre subpack supplier townguide'''.split()
SHORT={'coin':'천 원 상품','doneclass':'DONE CLASS'}
def short(h,n):
    if h in SHORT:return SHORT[h]
    if h.startswith('aikit/') and ' AI 활용' in n:return n.split(' AI 활용')[0]+' AI'
    o=''
    for w in n.split():
        if len((o+' '+w).strip())>12:break
        o=(o+' '+w).strip()
    return o or n[:12]
def icons(src):
    """그림이 있는 폴더에 192, 512 크기를 만들고 주소를 돌려준다"""
    d=os.path.dirname(src);o=[]
    for z in(192,512):
        u=f'{d}/app-{z}.png';p=R+u[1:]
        if not os.path.exists(p):
            if src.endswith('.svg'):subprocess.run(['rsvg-convert','-w',str(z),'-h',str(z),'-a','-b','white','--page-width',str(z),'--page-height',str(z),R+src[1:],'-o',p],check=True)
            else:
                i=Image.open(R+src[1:]).convert('RGBA').resize((z,z),Image.LANCZOS);b=Image.new('RGBA',i.size,'white');b.alpha_composite(i);b.convert('RGB').save(p,optimize=True)
        o.append({'src':u,'sizes':f'{z}x{z}','type':'image/png'})
    return o
ASK='<script src="/lib/askai.js?v=1" defer></script>'
def foot(h,s):
    """누르면 걸리는 전화와 메일, 환불 규정, AI 질문 칸이 없으면 넣는다"""
    o=s;i=s.rfind('<footer')
    if i>0:
        a,f=s[:i],s[i:]
        if 'tel:' not in f:f=f.replace('02-783-3114, news@dailypress.co.kr','<a href="tel:027833114">02-783-3114</a> <a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a>',1)
        if '환불' not in f:f=f.replace('<a href="/#privacy">','<a href="/pay/#refund">환불 규정</a><a href="/#privacy">',1)
        if h in('say','claimask','clinicnote') and '/homes/' not in f:f=f.replace('<a href="/buy/">','<a href="/homes/">GIP-슈퍼 앱</a><a href="/in/"><img src="https://www.gipax.kr/brand/orbit/badge.svg" alt="" width="26" height="26" style="display:inline-block;width:26px;height:26px;margin:-5px 7px -5px 0;vertical-align:middle">앱 인 지팍스 오르빗</a><a href="/buy/">',1)
        s=a+f
    if 'askai.js' not in s:s=s.replace('</body>',ASK+'</body>',1) if s.count('</body>')==1 else s
    if s!=o:open(f'{R}{h}/index.html','w',encoding='utf8',newline='').write(s)
if __name__=='__main__':
    for h in LIST:
        f=f'{R}{h}/index.html';s=open(f,encoding='utf8').read()
        foot(h,s)
        s=open(f,encoding='utf8').read()
        if 'rel="manifest"' in s:continue
        g=lambda p:html.unescape(re.search(p,s)[1])
        t=g('<title>([^<]*)');n=re.split(r'[:|]',t)[0].strip();ic=g('<link rel="icon"[^>]*href="([^"?]*)');ic=ic if ic[0]=='/' else f'/{h}/{ic}'
        c=g('theme-color" content="([^"]*)')
        m={'name':n,'short_name':short(h,n),'description':g('name="description" content="([^"]*)'),'id':f'/{h}/','start_url':f'/{h}/','scope':f'/{h}/','display':'standalone','lang':'ko','background_color':'#ffffff','theme_color':c,'icons':icons(ic)}
        open(f'{R}{h}/app.webmanifest','w',encoding='utf8').write(json.dumps(m,ensure_ascii=False))
        open(f,'w',encoding='utf8',newline='').write(s.replace('</title>',f'</title><link rel="manifest" href="/{h}/app.webmanifest">'+('' if 'apple-touch-icon' in s else f'<link rel="apple-touch-icon" href="{m["icons"][0]["src"]}">'),1));print(h,m['short_name'],ic)
