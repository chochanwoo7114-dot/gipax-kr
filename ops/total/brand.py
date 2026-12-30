"""GIPAX TOTAL CI 소개(2026-12-31 대표 지시): 철자의 뜻, 마크와 색, 만든 까닭, 철학, 쓰는 곳. 글은 대표가 주신 설명을 손님이 읽기 쉽게 줄였다.
철자 풀이는 GIP(Global Invest Partner)에 AI 전환을 뜻하는 AX 를 더한 것이다. 로고 파일은 ops/total/ci.py 가 만든다."""
SP=[('G','Global','한국에서 만들어 24개국 바이어에게 보입니다.','Made in Korea, shown to buyers in 24 countries.'),
('I','Invest','고객의 일이 오래 가도록 시간과 기술을 먼저 들입니다.','We put time and skill in first, so your work lasts.'),
('P','Partner','팔고 끝내지 않고 옆에서 함께 풉니다.','We stay beside you after the sale.'),
('A','AI','되풀이되는 일은 AI가 맡습니다.','AI takes over the work that repeats.'),
('X','Transformation','일하는 방식을 바꿉니다. 영어에서 전환을 X 한 글자로 줄여 씁니다.','We change how work is done. X is the usual short form of transformation.')]
MK=[('육각형과 G','벌집처럼 튼튼하고 옆으로 이어 붙일 수 있는 육각형 안에 GIPAX의 G를 두었습니다. 맞물린 면과 선은 서로 다른 일이 끊기지 않고 하나로 이어진다는 뜻입니다.','The hexagon and the G','A hexagon is stable and joins neatly to the next one. The G of GIPAX sits at its centre, and the interlocking faces show separate jobs working as one system.'),
('네이비와 시안','딥 네이비는 신뢰와 기술, 책임입니다. 밝은 시안은 디지털 전환과 빠른 움직임, 새로운 연결입니다.','Navy and cyan','Deep navy stands for trust, skill and responsibility. Cyan stands for digital change, speed and new connections.'),
('GIPAX와 TOTAL','굵은 GIPAX로 이름을 먼저 알리고, 그 아래 글자 사이를 넓힌 TOTAL로 모두를 한곳에 모았다는 뜻을 더했습니다.','GIPAX over TOTAL','A bold GIPAX gives the name first. The widely spaced TOTAL below says that everything is gathered in one place.')]
PH=[('연결된 완성','한 부분만 하고 끝내지 않고 처음부터 마무리까지 책임집니다.','Connected completeness','We answer for the whole job, from the first step to the last.'),
('명료한 구조','복잡한 일을 한눈에 보이게 정리해 결정에 드는 품을 줄입니다.','Clarity in complexity','We lay complex work out plainly, so decisions cost you less.'),
('지속 가능한 정밀함','한 번 잘하는 것보다 매번 같은 품질을 먼저 지킵니다.','Precision at scale','The same quality every time comes before one great result.')]
US=[('화면','누리집 머리글, 앱 아이콘, SNS 프로필','작은 화면에는 마크만, 소개 화면에는 글자까지 함께 씁니다.','Screens','Website header, app icon, social profile','Mark alone when small, full logo on introduction pages.'),
('문서','회사소개서, 견적서, 제안서, 명함, 메일 서명','둘레를 넉넉히 비우고 본문은 네이비와 회색으로 씁니다.','Documents','Company profile, quotes, proposals, cards, email','Leave clear space. Set text in navy and grey.'),
('공간과 현장','사무실 간판, 안내 배너, 출입증, 작업복','바탕이 어둡거나 복잡하면 흰색이나 네이비 한 색을 씁니다.','Places','Office signs, banners, passes, workwear','On dark or busy backgrounds use one colour, white or navy.'),
('물건과 포장','상자, 라벨, 노트, 행사 키트','인쇄에 제약이 있으면 한두 가지 색으로 줄입니다.','Goods','Boxes, labels, notebooks, event kits','Reduce to one or two colours when printing is limited.')]
FL=[('세로형','Stacked','logo'),('가로형','Horizontal','logo-h'),('마크','Mark','mark'),('흰색','White','logo-white'),('앱 아이콘','App icon','icon')]
def html(ko):
    P=lambda a,b:a if ko else b
    sp=''.join(f'<li><b>{a}</b><strong lang="en">{w}</strong><p>{P(k,e)}</p></li>' for a,w,k,e in SP)
    d3=lambda L:''.join(f'<dt>{P(x[0],x[2])}</dt><dd>{P(x[1],x[3])}</dd>' for x in L)
    us=''.join(f'<tr><th scope="row">{P(x[0],x[3])}</th><td>{P(x[1],x[4])}</td><td>{P(x[2],x[5])}</td></tr>' for x in US)
    fl=''.join(f'<a href="/total/ci/{f}.svg" download="GIPAX-TOTAL-{f}.svg">{P(a,b)}</a>' for a,b,f in FL)
    return f'''<section class="ci" id="ci" aria-labelledby="h2ci"><div class="w"><h2 id="h2ci">{P('GIPAX TOTAL, 이름과 마크의 뜻','What the name and the mark mean')}</h2><p class="ld">{P('GIPAX는 GIP(Global Invest Partner)에 AI 전환을 뜻하는 AX를 더한 이름입니다. TOTAL은 홈과 앱, 상품과 책을 모두 더하면 한 곳이라는 뜻입니다.','GIPAX joins GIP, Global Invest Partner, with AX, short for AI transformation. TOTAL means that homes, apps, products and books all add up to one place.')}</p><ol class="cs5">{sp}</ol>
<div class="cg"><div class="cl"><img src="/total/ci/logo-white.svg" width="528" height="686" alt="GIPAX TOTAL" loading="lazy" decoding="async"></div><div><h3>{P('마크를 이렇게 그린 까닭','Why the mark looks this way')}</h3><dl>{d3(MK)}</dl></div></div>
<div class="cg c2"><div><h3>{P('CI를 만든 까닭','Why we made it')}</h3><p>{P('하는 일이 늘수록 제안서와 간판, 앱의 모습이 제각각이 되기 쉽습니다. 어디에서 어떤 크기로 보아도 같은 GIPAX로 알아보시도록 기준을 하나로 정했습니다. 새 서비스가 더해져도 같은 모양과 색을 이어 씁니다.','The more we do, the easier it is for proposals, signs and apps to drift apart. We set one standard, so you recognise the same GIPAX at any size and in any place. New services will carry the same shapes and colours.')}</p></div><div><h3>{P('지키는 세 가지','Three things we hold to')}</h3><dl>{d3(PH)}</dl></div></div>
<h3>{P('쓰는 곳','Where it is used')}</h3><div class="cu" tabindex="0" role="region" aria-label="{P('로고를 쓰는 곳','Where the logo is used')}"><table>{us}</table></div><p class="cf">{P('로고 내려받기','Download the logo')} {fl}</p></div></section>
'''
CSS='''
.ci{padding:clamp(60px,7vw,110px) 0;background:var(--s)}.ci h3{font:800 clamp(23px,2.1vw,30px)/1.35 var(--dp)}.cs5{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));margin-top:44px;border-top:5px solid var(--k)}.cs5 li{padding:18px 20px 6px 0}.cs5 b{display:block;font:800 clamp(64px,7.4vw,112px)/1 var(--nu);color:var(--k)}.cs5 li:nth-child(n+4) b{color:#0b7f93}.cs5 strong{display:block;margin:8px 0 4px;font-size:21px}.cs5 p{color:var(--m)}.cg{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:57px;align-items:center;margin-top:57px}.cl{background:var(--k);padding:clamp(36px,4.6vw,68px)}.cl img{display:block;width:min(100%,330px);height:auto;margin:0 auto}.ci dt{margin-top:20px;font-weight:700;font-size:20px}.ci dd{margin:4px 0 0;max-width:40em;color:var(--m)}.c2{grid-template-columns:repeat(2,minmax(0,1fr));align-items:start;margin-bottom:57px}.c2 p{margin-top:16px;max-width:36em;color:var(--m)}.cu{margin-top:14px;overflow-x:auto}.cu table{width:100%;border-collapse:collapse;border-top:3px solid var(--k)}.cu th,.cu td{padding:14px 20px 14px 0;border-bottom:1px solid #b9c1d3;text-align:left;vertical-align:top}.cu th{width:9em;font-weight:700}.cf{display:flex;flex-wrap:wrap;align-items:center;gap:12px;margin-top:30px;font-weight:700}.cf a{display:flex;align-items:center;min-height:46px;padding:0 18px;border:2px solid var(--k);background:#fff;text-decoration:none}.cf a:hover{background:var(--k);color:#fff}
@media(max-width:1080px){.cs5{grid-template-columns:repeat(3,minmax(0,1fr))}}@media(max-width:760px){.cs5{grid-template-columns:minmax(0,1fr)}.cs5 li{display:grid;grid-template-columns:78px minmax(0,1fr);padding:14px 0;border-bottom:1px solid #b9c1d3}.cs5 b{grid-row:1/3;font-size:62px}.cs5 strong{margin:0}.cg,.c2{grid-template-columns:minmax(0,1fr)}.cu tr{display:block;padding:12px 0;border-bottom:1px solid #b9c1d3}.cu th,.cu td{display:block;width:auto;padding:2px 0;border:0}}
'''
