"""관련 홈에 새 상품 안내 띠 넣기(다시 돌리면 새 내용으로 바뀐다). python3 ops/adfilm/band.py"""
import re,os,glob
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));W=os.path.dirname(R);U='https://www.gipax.kr'
S=('shorts','제품 사진 한 장으로 한 달 쇼츠 광고','사진과 몇 마디를 넣으면 15초 세로 광고를 한 달 치 미리 봅니다. 1편은 무료로 받고, 맡기면 15초 기준 월 10편 1,300,000원, 20편 2,600,000원, 30편 3,900,000원입니다(부가세 별도).','/adfilm/shorts/','내 제품 사진 넣어 보기')
B=('faqbot','같은 질문에는 챗봇이 먼저 답합니다','배송, 예약, 주차처럼 되풀이되는 질문에 확인해 둔 답만 보여 줍니다. 설치비 190,000원부터, 월 관리비 39,000원부터이고(부가세 별도) 우리 가게 질문으로 먼저 시험해 볼 수 있습니다.','/calldesk/chatbot/','우리 가게 질문으로 시험하기')
T=[('gipax-kr/content.html',S),('gipax-kr/adshorts/index.html',S),('gipax-kr/proshorts/index.html',S),('gipax-kr/intro/index.html',S),('gipax-kr/earn/index.html',S),('gipax-kr/calldesk/index.html',B),('gipax-kr/calldesk/shop/index.html',B),('gipax-kr/calldesk/hospital/index.html',B),('gipax-kr/calldesk/restaurant/index.html',B),('gipax-kr/calldesk/realestate/index.html',B),('gipax-kr/agentbuild.html',B),('gipax-kr/meditour.html',B),('gipax-kr/unicorn/agents/index.html',B),('gipax-kr/review/index.html',B),('gipax-kr/kbeauty.html',S)]
def html(x):
    k,h,p,u,b=x;return f'''<section id="gip-new-{k}" data-no-art style="box-sizing:border-box;width:min(1080px,100% - 32px);margin:40px auto;padding:26px 28px;background:#fff;border:2px solid #14243a;border-radius:6px;color:#14243a;text-align:left"><h2 style="margin:0 0 6px;font-size:clamp(22px,2.6vw,29px);line-height:1.3;color:#14243a;text-align:left;letter-spacing:-.02em">{h}</h2><p style="margin:0 0 14px;font-size:17px;line-height:1.65;color:#14243a;max-width:44em;text-align:left">{p}</p><a href="{U}{u}" style="display:inline-flex;align-items:center;min-height:48px;padding:8px 20px;border-radius:6px;background:#14243a;color:#fff;font-weight:700;font-size:17px;text-decoration:none">{b}</a></section>
'''
for f,x in T:
    p=W+'/'+f
    if not os.path.exists(p):print('없음',f);continue
    s=open(p,encoding='utf8',newline='').read();s=re.sub(r'<section id="gip-new-%s".*?</section>\n?'%x[0],'',s,flags=re.S)
    m=[k.start() for k in re.finditer(r'</main>',s)] or [k.start() for k in re.finditer(r'<footer',s)][-1:]
    if not m:print('자리 없음',f);continue
    i=m[-1];s=s[:i]+html(x)+s[i:];open(p,'w',encoding='utf8',newline='').write(s);print('넣음',f)
