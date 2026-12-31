"""시간을 덜어 주는 앱을 관련 홈에 건다. python3 ops/need/link.py (홈을 다시 지은 뒤에도 돌린다)"""
import os,re
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
N={'remindall':('달력이 대신 기억','되풀이되는 일을 한 번 적으면 달력이 때마다 알려 줍니다'),'manymsg':('이름만 바꿔 여러 통','글 하나와 명단으로 사람마다 다른 글을 만듭니다'),'onlychange':('바뀐 줄만 보기','표 두 장에서 달라진 줄만 남깁니다'),'freeslot':('빈 시간 보내기','비는 때를 주소로 보내면 손님이 골라 답합니다'),'worthpay':('이 서비스에 돈을 낼까','고객이 얻는 시간으로 받을 값을 셈합니다'),'onepageplan':('한 장 장사 계획','아홉 칸으로 모으기, 팔기, 다시 오게 하기를 정합니다'),'datedgoal':('날짜 박은 목표','숫자와 날짜를 적고 매주 볼 날을 달력에 넣습니다'),'waitbuy':('묵혔다가 사기','사고 싶은 것을 며칠 뒤에 다시 묻습니다')}
H={'aianswer':('손님을 모으기 전에 정할 것',['onepageplan','worthpay']),'money100':('돈이 새기 전에',['waitbuy','datedgoal']),'pro':('사무실 시간을 덜어 주는 앱',['onlychange','manymsg','freeslot','remindall']),'sme':('작은 회사의 시간을 덜어 주는 앱',['remindall','manymsg','onlychange','freeslot'])}
for h,(t,L) in H.items():
    f=f'{R}/{h}/index.html';s=open(f,encoding='utf8').read();s=re.sub(r'<section id="gpx-time".*?</section>','',s,flags=re.S)
    b=f'<section id="gpx-time" style="max-width:1120px;margin:0 auto;padding:57px 20px"><style>#gpx-time ul{{list-style:none;margin:18px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:18px 28px}}#gpx-time li{{border-top:2px solid currentColor;padding:12px 0 0}}#gpx-time a{{color:inherit;text-decoration:none;display:block;min-height:48px}}#gpx-time a b{{display:block;font-size:1.15em;text-decoration:underline;text-underline-offset:4px}}</style><h2>{t}</h2><ul>'+''.join(f'<li><a href="/in/t/{i}/"><b>{N[i][0]}</b>{N[i][1]}</a></li>' for i in L)+'</ul></section>'
    k=s.rfind('</main>');assert k>0,h;t2=s[:k]+b+s[k:];open(f,'w',encoding='utf8').write(t2);print(h,len(L))
