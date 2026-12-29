#!/usr/bin/env python3
"""첫 화면(index.html)과 renew.html 의 머리글, 소개 창, 바닥글, 아이콘을 지팍스 공식 마크로 맞춘다. 여러 번 돌려도 같다. python3 ops/minwon/home_ci.py"""
import os,re
R=os.path.abspath(os.path.dirname(__file__)+'/../..')
DLG='''<dialog class="ci-dlg" id="ciDlg" aria-labelledby="ciTitle"><div class="ci-in">
<button type="button" class="ci-x" id="ciX" aria-label="닫기">×</button>
<div class="ci-head"><img decoding="async" loading="lazy" src="/gipax-mark.svg" width="96" height="96" alt=""><div><h2 id="ciTitle">GIPAX 지팍스, 불편 해소 창구</h2><p class="ci-lead">막힌 자리에서 다음 한 걸음</p></div></div>
<h3>마크와 이름의 뜻</h3><ul><li><b>계단, 창구, 앞으로 난 길</b>: 왼쪽 계단은 사람과 조직이 겪던 막힘이고, 오른쪽의 열린 틀은 막힌 곳을 여는 창구입니다. 둘을 가로지르는 길은 AI 전환(AX)으로 바로 내딛는 다음 한 걸음입니다.</li><li><b>GIPAX</b>: 굵고 고른 글자로 믿음과 읽기 쉬움을 담았습니다. 뿌리인 GIP와 넓혀 가는 AX가 한 이름으로 읽힙니다.</li><li><b>불편 해소 창구</b>: 어려운 도구를 파는 곳이 아니라, 일하다 겪는 불편을 듣고 해결로 잇는 입구라는 뜻입니다.</li></ul>
<h3>색의 뜻</h3><ul class="ci-col"><li><i style="background:#0c1f41"></i><span><b>짙은 남색</b>: 기업의 책임감, 자료와 시스템에 대한 믿음, 결정의 무게</span></li><li><i style="background:#00a490"></i><span><b>틸과 초록</b>: 막힘이 풀리는 전환, 실행하는 힘, 사람을 먼저 보는 또렷함</span></li></ul>
<h3>이 마크를 만든 까닭</h3><ul><li><b>GIP와 AX의 만남</b>: 조직이 쌓아 온 것을 지우거나 덮지 않습니다. 그 위에 AI 전환을 더해 현장에서 바로 움직이게 합니다.</li><li><b>기술보다 다음 한 걸음</b>: 큰 계획은 있는데 오늘 무엇을 바꿀지 보이지 않아 멈추는 일이 많습니다. 지팍스는 막힌 자리에서 가장 현실적인 다음 한 걸음을 알려 드립니다.</li><li><b>문턱을 낮추는 창구</b>: 묻기 망설여지는 불편도 고쳐야 할 신호로 받아들입니다. 기술 앞에서 주눅 들지 않고 이야기할 수 있는 자리를 만듭니다.</li></ul>
</div></dialog>'''
for f in('index.html','renew.html'):
    p=R+'/'+f;s=open(p,encoding='utf8').read()
    s,a=re.subn(r'(<button type="button" class="ci-logo-btn" id="ciBtn"[^>]*?aria-label=")[^"]*(">).*?</button>',r'\1지팍스 마크에 담은 뜻 보기\2<img class="gipax-ci" src="/gipax-h-w.svg" width="220" height="62" alt="GIPAX 지팍스 불편 해소 창구"></button>',s,flags=re.S)
    s,b=re.subn(r'<dialog class="ci-dlg" id="ciDlg".*?</dialog>',lambda m:DLG,s,flags=re.S)
    s=re.sub(r'<link rel="icon"[^>]*><link rel="apple-touch-icon"[^>]*>','<link rel="icon" type="image/svg+xml" href="/gipax-mark.svg"><link rel="apple-touch-icon" href="/gipax-ci-192.png">',s,count=1)
    s,c=re.subn(r'<img [^>]*class="ft-ci"[^>]*>','<img loading="lazy" decoding="async" class="ft-ci" src="/gipax-mark.svg" width="44" height="44" alt="지팍스 마크">',s)
    if 'gipax-ci-css' not in s:s=s.replace('<style id="ci-css">','<style id="gipax-ci-css">html body .ci-logo-btn img.gipax-ci{display:block;width:220px!important;height:auto!important;max-width:none}.ci-dlg .ci-head h2::before,.ci-dlg h3::before{content:none!important}</style><style id="ci-css">',1)
    # 제목 서체와 상단 띠를 창구와 같은 모습으로(제미나이 제안, 2026-12-29)
    T='<!--gipax-top--><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hahmlet:wght@600;700&amp;display=swap"><style>html body h1,html body h1 *,html body h2,html body h2 *,html body #gip-sector h2{font-family:"Hahmlet","Noto Sans KR",serif!important;letter-spacing:-.03em!important;font-variant-numeric:lining-nums}html body header{background:#0c1f41!important}html body #twband{background:#0c1f41!important;border-top:1px solid rgba(255,255,255,.2)}html body #twband a{background:none!important;border-radius:0!important}html body #bizband,html body #earnband{background:#bfe6fa!important}html body #bizband a,html body #earnband a{color:#0c1f41!important;border-bottom:1px solid #8fc4de}html body #bizband b,html body #earnband b{color:#0c1f41!important}html body #gip-hook39 a,html body #gip-portal-top,html body #gsa-side{background:#bfe6fa!important;color:#0c1f41!important}html body #gip-hook39 a:hover,html body #gip-portal-top:hover,html body #gsa-side:hover{background:#8fd0f2!important}html body #gip-hook39{border-color:#8fd0f2!important}html body #gip-sector{background:#fff!important;color:#0c1f41!important}html body #gip-sector h2,html body #gip-sector li a,html body #gip-sector li b{color:#0c1f41!important}html body #gip-sector li a{border-top:1px solid #a6c9cb!important}html body #gip-sector .go{background:#0c1f41!important;color:#fff!important}html body #gip-sector .go[href="/minwon/"]{background:#007a6c!important}html body #gip-sector .go[href="/price/"]{background:#fff!important;color:#0c1f41!important;box-shadow:inset 0 0 0 2px #0c1f41}@media(min-width:1000px){html body #bizband,html body #earnband{width:50%;float:left}html body #twband{clear:both}html body #bizband a,html body #earnband a{padding:12px 24px!important;height:104px;align-content:center;overflow:hidden}}</style><!--/gipax-top-->'
    s=re.sub(r'<!--gipax-top-->.*?<!--/gipax-top-->','',s,flags=re.S).replace('</head>',T+'</head>',1)
    # 로고 옆 하얀 띠(정부, 자치단체 민원 24가지)
    ROLL=open(os.path.dirname(os.path.abspath(__file__))+'/roll.html',encoding='utf8').read()
    s=re.sub(r'<!--gipax-roll-->.*?<!--/gipax-roll-->','',s,flags=re.S)
    s,d=re.subn(r'(class="gipax-ci"[^>]*></button></div>)',lambda m:m[1]+'<!--gipax-roll-->'+ROLL+'<!--/gipax-roll-->',s,count=1,flags=re.S);assert d==1
    s=s.replace('</head>','<!--gipax-roll--><link rel="stylesheet" href="/minwon/roll.css?v=2"><script src="/minwon/roll.js?v=2" defer></script><!--/gipax-roll--></head>',1)
    assert a==b==c==1,(f,a,b,c);assert 'aitx-ci' not in s,f;open(p,'w',encoding='utf8').write(s)
