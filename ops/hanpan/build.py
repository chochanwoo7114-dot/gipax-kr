#!/usr/bin/env python3
"""하루한판(/hanpan/): 직접 만든 게임 열 개와 게임 전용 홈. 2026-12-30 대표 지시.
쓰는 법: node ops/hanpan/test.js (틀림 0) → python3 ops/hanpan/build.py [--og] → git add → ops/top100/apply.py --only /hanpan/
지킬 것: 남의 게임 이름, 캐릭터, 그림, 음악을 쓰지 않는다. 확률 뽑기, 결제, 광고, 돈 걸기를 넣지 않는다. 날짜가 같으면 모두에게 같은 판. 낱말을 더할 때는 words.txt."""
import sys,os,json
d=os.path.dirname(os.path.abspath(__file__));src=open(d+'/../trend6/build.py',encoding='utf8').read()
__file__=d+'/../trend6/build.py';exec(src[:src.index("os.makedirs(R+'/trend'")]);d=R+'/ops/hanpan';V='1'
C=('#1d2b53','#b32c4e','#eef3f1','#ffc531')
G=[
('bojagi','보자기','숫자만큼의 칸을 네모로 덮어 조각보를 잇습니다','sq','퍼즐, 3분',['숫자 하나가 네모 하나입니다. 4라고 적혀 있으면 네 칸짜리 네모로 덮습니다.','시작 칸에서 끝 칸까지 끌면 네모가 놓입니다. 다시 누르면 지워집니다.','빈칸 없이 다 덮으면 끝납니다. 답은 하나뿐입니다.'],'<path d="M4 4h38v24H4z" fill="#c8385a"/><path d="M42 4h18v42H42z" fill="#1f5f99"/><path d="M4 28h20v32H4z" fill="#ffc531"/><path d="M24 28h18v18H24z" fill="#7fa52c"/><path d="M24 46h36v14H24z" fill="#7a4b9a"/><path d="M4 4h56v56H4z" fill="none" stroke="#1d2b53" stroke-width="3"/>'),
('deungbul','등불 길','막힐 때까지 미끄러지며 등을 모두 켭니다','sq','퍼즐, 3분',['위, 아래, 왼쪽, 오른쪽 가운데 한쪽으로 밉니다. 바위나 벽에 막힐 때까지 미끄러집니다.','지나간 등에는 불이 켜집니다. 모두 켜면 끝납니다.','가장 짧은 길과 같은 걸음에 도전해 보세요. 내 판을 만들어 친구에게 보낼 수도 있습니다.'],'<path d="M4 4h56v56H4z" fill="#17203a"/><rect x="22" y="16" width="20" height="28" rx="8" fill="#ffc531"/><path d="M32 8v8M26 50h12" stroke="#ffe9a8" stroke-width="4"/><path d="M8 32h8M48 32h8" stroke="#6b7eaa" stroke-width="4"/>'),
('jangdok','장독대','보이는 독의 수를 보고 크고 작은 독을 놓습니다','sq','퍼즐, 4분',['가로줄과 세로줄마다 크기 1, 2, 3, 4인 독이 하나씩 들어갑니다.','바깥 숫자는 그쪽에서 볼 때 보이는 독의 수입니다. 큰 독 뒤의 작은 독은 가려집니다.','칸을 누를 때마다 크기가 커지고, 네 번 다음에는 비워집니다.'],'<path d="M4 50h56v8H4z" fill="#7fa52c"/><path d="M14 20h18c10 10 8 22 2 30H12C6 42 4 30 14 20z" fill="#834223"/><path d="M42 32h10c6 6 5 13 1 18H41c-4-5-5-12 1-18z" fill="#c07a4a"/><path d="M11 14h24v6H11zM39 27h16v5H39z" fill="#2f1a10"/>'),
('changsal','창살 무늬','줄마다 적힌 숫자대로 칠하면 창살이 나타납니다','sq','퍼즐, 5분',['3 2라고 적힌 줄은 세 칸을 이어 칠하고, 한 칸 넘게 띄운 뒤 두 칸을 이어 칠합니다.','확실한 칸부터 칠하세요. 찍지 않아도 끝까지 풀리는 판만 냅니다.','빈칸이 분명한 곳은 빈칸 표시를 해 두면 쉽습니다.'],'<path d="M4 4h56v56H4z" fill="#fff3cf"/><path d="M4 4h56v56H4zM18 4v56M46 4v56M4 18h56M4 46h56M32 18v28M18 32h28" fill="none" stroke="#7a4a26" stroke-width="5"/>'),
('jamo','자모 맞춤','흩어진 자음과 모음으로 뜻에 맞는 낱말을 만듭니다','jm','낱말, 3분',['뜻풀이를 읽고 자모를 첫 글자부터 차례로 누릅니다.','받침은 그다음에 이어서 누르면 저절로 붙습니다.','여섯 낱말을 다 맞히면 끝납니다. 첫소리를 보면 10초가 더해집니다.'],'<path d="M4 4h26v26H4z" fill="#c8385a"/><path d="M34 4h26v26H34z" fill="#1f5f99"/><path d="M4 34h56v26H4z" fill="#ffc531"/><path d="M11 11h12v13M47 9v16M47 17h7" stroke="#fff" stroke-width="4" fill="none"/><path d="M32 40v7M16 48h32" stroke="#1d2b53" stroke-width="4"/>'),
('yut','윷 한 판','말 둘을 먼저 내면 이깁니다. 컴퓨터와 겨룹니다','yu','판놀이, 5분',['윷을 던져 나온 끗만큼 말을 옮깁니다. 도는 한 칸, 개는 두 칸, 걸은 세 칸, 윷은 네 칸, 모는 다섯 칸, 빽도는 뒤로 한 칸입니다.','모서리에 딱 서면 지름길로 갑니다. 상대 말이 있는 자리에 서면 잡고 한 번 더 던집니다.','내 말끼리 만나면 업고 함께 갑니다. 출발 자리를 지나야 말이 납니다.'],'<path d="M4 4h56v56H4z" fill="#f3e6c8"/><path d="M12 12h40v40H12zM12 12l40 40M52 12L12 52" stroke="#1d2b53" stroke-width="3" fill="none"/><circle cx="32" cy="32" r="9" fill="#c8385a"/><circle cx="52" cy="12" r="7" fill="#1f5f99"/>'),
('doltap','돌탑','흔들리는 돌을 떨어뜨려 높이 쌓습니다','cv','손놀림, 1분',['돌이 좌우로 움직입니다. 화면을 누르면 떨어집니다. 스페이스도 됩니다.','위에 얹힌 돌들의 무게중심이 아래 돌 밖으로 나가면 무너집니다.','조금 비켜 놓았다면 다음 돌로 반대쪽에 무게를 실어 바로잡을 수 있습니다.'],'<path d="M4 52h56v8H4z" fill="#4d6b52"/><ellipse cx="32" cy="45" rx="24" ry="8" fill="#75808c"/><ellipse cx="30" cy="31" rx="17" ry="7" fill="#a7a29a"/><ellipse cx="33" cy="19" rx="11" ry="6" fill="#8d99a6"/><ellipse cx="31" cy="9" rx="6" ry="5" fill="#b7ab9b"/>'),
('jinggeom','징검다리','누르는 만큼 뛰어 개울을 건넙니다','cv','손놀림, 1분',['화면이나 스페이스를 누르고 있으면 힘이 찹니다. 떼면 그만큼 멀리 뜁니다.','돌 한가운데에 서면 다음에 얼마나 누를지 흰 줄로 알려 줍니다.','멀리 갈수록 돌이 작아지고, 떠다니는 돌도 나옵니다.'],'<path d="M4 34h56v26H4z" fill="#2f7f97"/><ellipse cx="17" cy="46" rx="12" ry="6" fill="#a9b2ba"/><ellipse cx="48" cy="44" rx="9" ry="5" fill="#a9b2ba"/><ellipse cx="20" cy="28" rx="8" ry="11" fill="#fff" stroke="#1b2838" stroke-width="3"/><path d="M26 25l10 2-10 3z" fill="#f4a62a"/><circle cx="20" cy="15" r="4" fill="#c8385a"/>'),
('yeon','연날리기','누르면 오르고 놓으면 내려옵니다','cv','손놀림, 1분',['화면이나 스페이스를 누르고 있으면 연이 오릅니다.','구름과 나무 사이로 지나가세요. 초록 바람을 타면 잠깐 빨라집니다.','짧게 자주 누르면 덜 흔들립니다.'],'<path d="M4 4h56v56H4z" fill="#dcebf7"/><path d="M20 8h26v32H20z" fill="#fff" stroke="#1b2838" stroke-width="3"/><path d="M21 9h24v7H21z" fill="#1f5f99"/><circle cx="33" cy="27" r="7" fill="#c8385a"/><path d="M33 40q-8 10-24 18" stroke="#c8385a" stroke-width="4" fill="none"/>'),
('bunsik','분식집 90초','주문대로 재료를 담아 90초 동안 팝니다','bn','기억과 손놀림, 90초',['주문에 적힌 순서대로 재료를 누릅니다. 숫자 단추 1부터 9까지로도 됩니다.','같은 음식을 두 번 만들고 나면 만드는 법이 가려집니다. 외워 두세요.','빨리 내면 더 받습니다. 많이 팔수록 새 음식이 나옵니다.'],'<path d="M6 28h52l-6 24q-1 6-7 6H19q-6 0-7-6z" fill="#c8321f"/><path d="M6 24h52v8H6z" fill="#1d2b53"/><path d="M20 6q-6 6 0 12M32 4q-6 6 0 14M44 6q-6 6 0 12" stroke="#9aa5b8" stroke-width="4" fill="none"/><path d="M18 40h14M36 46h12" stroke="#fff4e2" stroke-width="6"/>'),
]
O=R+'/hanpan';os.makedirs(O,exist_ok=True)
open(O+'/g.js','w',encoding='utf8').write(rd(d+'/g.js'));open(O+'/hp.css','w',encoding='utf8').write(rd(d+'/hp.css'))
WD='|'.join(l.strip() for l in rd(d+'/words.txt').splitlines() if l.strip())
for g in G:open(f'{O}/{g[0]}.js','w',encoding='utf8').write(rd(f'{d}/{g[0]}.js').replace('/*W*/',WD))
SZ=dict(sq='aspect-ratio:1',cv='aspect-ratio:600/560',yu='aspect-ratio:1',bn='min-height:430px',jm='min-height:430px')
def game(g,home=0):
    z=SZ[g[3]]
    return f'''<div class="pan hw"><div class="hg" data-game="{g[0]}"><div class="hb"><span class="hd">오늘 판</span><p class="hs" role="status"></p></div><div class="bd" style="{z}"></div><div class="hr" hidden role="status"></div><div class="sd"><h2>{'오늘의 보자기' if home else '하는 법'}</h2><ul>{"".join(f"<li>{E(a)}</li>" for a in g[5])}</ul><div class="hx"></div><div class="ht"><button type="button" class="b o s" data-a="re">처음부터</button><button type="button" class="b o s" data-a="new">새 판</button><button type="button" class="b o s" data-a="today" hidden>오늘 판으로</button><button type="button" class="b o s" data-a="snd" aria-pressed="false">소리 켜기</button></div><p class="sm">기록은 이 기기에만 남습니다.</p></div></div></div>'''
JS=lambda g:f'<script src="/hanpan/{g}.js?v={V}" defer></script>'
def post(k,app=''):
    p=f'{R}/{k}{app}/index.html';s=rd(p).replace(f'<link rel="stylesheet" href="/trend/t.css?v={V}">',f'<link rel="stylesheet" href="/trend/t.css?v={V}"><link rel="stylesheet" href="/pro/hi.css?v=2"><link rel="stylesheet" href="/hanpan/hp.css?v=2">').replace('"@type":"WebApplication"','"@type":"VideoGame"' if 0 else '"@type":"WebApplication"').replace('UtilitiesApplication','GameApplication').replace(f'<script src="/hanpan/g.js?v={V}" defer></script>','')
    s=s.replace('<script src="/hanpan/',f'<script src="/hanpan/g.js?v={V}" defer></script><script src="/hanpan/',1)
    if app:s=s.replace(f'<a class="lg" href="/{k}{app}/">',f'<a class="lg" href="/{k}/">').replace('<body style="','<body class="app" style="',1)
    open(p,'w',encoding='utf8').write(s)
IC=lambda b:M(b);LI=lambda L:'<div class="gl">'+''.join(f'<a href="/hanpan/{g[0]}/">{IC(g[6])}<span><b>{g[1]}</b><span>{g[2]}</span><span>{g[4]}</span></span></a>' for g in L)+'</div>'
mk=IC('<path d="M4 4h30v24H4z" fill="#c8385a"/><path d="M34 4h26v36H34z" fill="#1d2b53"/><path d="M4 28h18v32H4z" fill="#ffc531"/><path d="M22 28h12v12H22z" fill="#7fa52c"/><path d="M22 40h38v20H22z" fill="#1f5f99"/>')
ST='<section class="how" id="stamp"><div class="w"><h2>이번 달 도장</h2><p id="stampt">오늘 판을 하나 끝내면 도장이 찍힙니다.</p><ol id="stamps"></ol></div></section>'
main=f'''<div class="w tl">{game(G[0],1)}</div>
<section class="tlx" id="all"><div class="w"><h2>게임 열 가지</h2><p>날마다 새 판이 나옵니다. 같은 날에는 누구에게나 같은 판이라 가족과 견줘 볼 수 있습니다.</p>{LI(G)}</div></section>{ST}
<section class="fq"><div class="w"><h2>놀이답게 지키는 것</h2><div class="pr"><div><h3>한 판이면 끝납니다</h3><p>길어야 5분입니다. 잠을 줄이게 하는 알림도, 하루 빠졌다고 사라지는 기록도 없습니다.</p></div><div><h3>뽑기와 결제가 없습니다</h3><p>돈을 내야 이기는 게임이 없습니다. 확률 뽑기와 돈 걸기는 앞으로도 넣지 않습니다.</p></div><div><h3>모두 직접 만들었습니다</h3><p>규칙은 오래 사랑받은 놀이에서 배우고 그림, 소리, 판은 새로 만들었습니다.</p></div></div><p class="ac"><a class="b" href="/hanpan/deungbul/">내 판 만들어 보내기</a><a class="b o" href="/fingame/">돈 공부 게임 핀게임</a><a class="b o" href="tel:027833114">전화 02-783-3114</a></p></div></section>'''
page('hanpan','하루한판','ONE A DAY',"날마다 새 판이 나오는 무료 게임",C,'하루 한 판이면<br>충분합니다','보자기를 잇고, 등불을 켜고, 윷을 던집니다. 3분이면 끝나는 게임 열 가지입니다.','보자기, 등불 길, 장독대, 창살 무늬, 자모 맞춤, 윷, 돌탑, 징검다리, 연날리기, 분식집. 설치와 가입, 광고와 결제가 없는 무료 게임 열 가지입니다.',main,JS('bojagi'),[],[('#all','게임'),('#stamp','도장'),('/fingame/','핀게임')]);post('hanpan');open(O+'/mark.svg','w',encoding='utf8').write(mk)
for g in G:
    main=f'<div class="w tl">{game(g)}</div><section class="tlx"><div class="w"><h2>다른 게임</h2>{LI([x for x in G if x is not g])}</div></section>{ST}<section class="fq"><div class="w"><h2>이상한 점을 찾으셨나요</h2><p>멈추거나 풀리지 않는 판이 있으면 판 번호와 함께 알려 주세요. 바로 고치겠습니다.</p><p class="ac"><a class="b" href="tel:027833114">전화 02-783-3114</a><a class="b o" href="mailto:news@dailypress.co.kr">메일 보내기</a><a class="b o" href="/hanpan/">하루한판 처음으로</a></p></div></section>'
    page('hanpan/'+g[0],g[1],'ONE A DAY','하루한판 무료 게임',C,g[1],g[2]+'.',g[2]+'. 날마다 새 판이 나오고 설치와 가입, 광고와 결제가 없는 무료 게임입니다.',main,JS(g[0]),[],[('/hanpan/','게임 열 가지'),('#stamp','도장')]);post('hanpan','/'+g[0]);open(f'{O}/{g[0]}/mark.svg','w',encoding='utf8').write(IC(g[6]))
json.dump([[f'/hanpan/{g[0]}/',g[1],g[2]] for g in G],open(d+'/apps.json','w'),ensure_ascii=False,indent=0)
if '--og' in sys.argv:
    from playwright.sync_api import sync_playwright
    AL=[('hanpan','하루한판','하루 한 판이면<br>충분합니다',C,mk)]+[('hanpan/'+g[0],'하루한판',g[1],C,IC(g[6])) for g in G]
    exec('if 1:\n'+src[src.index("    with sync_playwright()"):src.index("print(len(T)")])
print(len(G),'게임')
# 첫 문장과 묻고 답하기(글은 ops/onto/qa/홈.txt)
import subprocess as _q,sys as _y
_q.run([_y.executable,R+'/ops/onto/qa.py','--only','hanpan'],check=True)
