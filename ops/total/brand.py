"""지팍스 오르빗(GIPAX ORBIT) CI 소개(2026-12-31 대표 지시). 글은 대표가 주신 설명을 손님이 읽기 쉽게 줄였다. 위성, 우주 관제처럼 우리가 하지 않는 일은 적지 않는다.
로고 파일은 ops/orbit/ci.py 가 만든다."""
SP=[('G','Global','한국에서 만들어 24개국 바이어에게 보입니다.','Made in Korea, shown to buyers in 24 countries.'),
('I','Invest','고객의 일이 오래 가도록 시간과 기술을 먼저 들입니다.','We put time and skill in first, so your work lasts.'),
('P','Partner','팔고 끝내지 않고 옆에서 함께 풉니다.','We stay beside you after the sale.'),
('A','AI','되풀이되는 일은 AI가 맡습니다.','AI takes over the work that repeats.'),
('X','Transformation','일하는 방식을 바꿉니다. 영어에서 전환을 X 한 글자로 줄여 씁니다.','We change how work is done. X is the usual short form of transformation.')]
MK=[('가운데 G와 붉은 점','G는 GIPAX의 첫 글자이고 붉은 점은 모든 일이 시작하는 중심입니다. 여기에서 홈과 앱, 상품으로 길이 뻗어 나갑니다.','The G and the red core','G is the first letter of GIPAX. The red point is the centre where every job starts, and from it the paths run out to homes, apps and products.'),
('엇갈려 도는 고리','자료와 서비스, 만드는 사람과 쓰는 사람이 끊기지 않고 이어져 돈다는 뜻입니다.','The crossing rings','Data, services, makers and users stay linked and keep moving.'),
('고리 위의 점','나라와 기관, 회사, 가게입니다. 점은 언제든 더할 수 있습니다.','The points on the rings','Countries, public offices, companies and shops. There is always room for one more.'),
('딥 네이비와 코스믹 블루','지팍스는 딥 네이비로 단단한 바탕을, 오르빗은 코스믹 블루로 멈추지 않는 움직임을 나타냅니다.','Deep navy and cosmic blue','GIPAX in deep navy is the solid base. ORBIT in cosmic blue is the movement that does not stop.')]
PH=[('끌어당기는 중심','기술과 책임으로 고객 곁의 든든한 축이 됩니다.','Gravity and core','We stay a steady centre for our clients, with skill and responsibility.'),
('함께 도는 상생','저마다 자기 길을 돌면서 서로의 일을 돕습니다.','Co-revolution','Each keeps its own path and helps the others along.'),
('넓혀 가는 궤도','새 나라와 새 일로 길을 조금씩 넓힙니다.','Boundless exploration','We widen the path, one country and one kind of work at a time.')]
US=[('화면','누리집 머리글, 앱 아이콘, SNS 프로필','작은 화면에는 마크만, 소개 화면에는 글자까지 함께 씁니다.','Screens','Website header, app icon, social profile','Mark alone when small, full logo on introduction pages.'),
('문서','회사소개서, 견적서, 제안서, 명함, 메일 서명','둘레를 넉넉히 비우고 본문은 네이비와 회색으로 씁니다.','Documents','Company profile, quotes, proposals, cards, email','Leave clear space. Set text in navy and grey.'),
('공간과 현장','사무실 간판, 안내 배너, 출입증, 작업복','바탕이 어둡거나 복잡하면 흰색이나 네이비 한 색을 씁니다.','Places','Office signs, banners, passes, workwear','On dark or busy backgrounds use one colour, white or navy.'),
('물건과 포장','상자, 라벨, 노트, 행사 키트','인쇄에 제약이 있으면 한두 가지 색으로 줄입니다.','Goods','Boxes, labels, notebooks, event kits','Reduce to one or two colours when printing is limited.')]
FL=[('한글 세로형','Korean, stacked','logo'),('영문 세로형','English, stacked','logo-en'),('한글 가로형','Korean, horizontal','logo-h'),('영문 가로형','English, horizontal','logo-h-en'),('마크','Mark','mark'),('흰색','White','logo-white'),('앱 아이콘','App icon','icon')]
def html(ko):
    P=lambda a,b:a if ko else b
    sp=''.join(f'<li><b>{a}</b><strong lang="en">{w}</strong><p>{P(k,e)}</p></li>' for a,w,k,e in SP)
    d3=lambda L:''.join(f'<dt>{P(x[0],x[2])}</dt><dd>{P(x[1],x[3])}</dd>' for x in L)
    us=''.join(f'<tr><th scope="row">{P(x[0],x[3])}</th><td>{P(x[1],x[4])}</td><td>{P(x[2],x[5])}</td></tr>' for x in US)
    fl=''.join(f'<a href="/brand/orbit/{f}.svg" download="GIPAX-ORBIT-{f}.svg">{P(a,b)}</a>' for a,b,f in FL)
    return f'''<section class="ci" id="ci" aria-labelledby="h2ci"><div class="w"><h2 id="h2ci">{P('GIPAX ORBIT, 이름과 마크의 뜻','What the name and the mark mean')}</h2><p class="ld">{P('GIPAX는 GIP(Global Invest Partner)에 AI 전환을 뜻하는 AX를 더한 이름입니다. 오르빗은 궤도입니다. 홈과 앱, 상품과 책이 GIPAX를 가운데 두고 끊기지 않고 돈다는 뜻입니다.','GIPAX joins GIP, Global Invest Partner, with AX, short for AI transformation. Orbit is the path around a centre: homes, apps, products and books keep moving around GIPAX.')}</p><ol class="cs5">{sp}</ol>
<div class="cg"><div class="cl"><img src="{P('/total/ci/logo-white.svg?v=2','/brand/orbit/logo-en-white.svg')}" width="{P(600,732)}" height="{P(690,618)}" alt="GIPAX ORBIT" loading="lazy" decoding="async"></div><div><h3>{P('마크를 이렇게 그린 까닭','Why the mark looks this way')}</h3><dl>{d3(MK)}</dl></div></div>
<div class="cg c2"><div><h3>{P('CI를 만든 까닭','Why we made it')}</h3><p>{P('GIPAX PRO와 GIPAX AI처럼 따로 자라던 서비스를 한 궤도로 잇고, 협력 회사와 고객이 함께 도는 자리를 만들려고 정했습니다. 한 번 쓰고 버리는 기술이 아니라 돌수록 값이 더해지는 서비스를 지향합니다.','We drew it to bring services that grew separately, such as GIPAX PRO and GIPAX AI, onto one path shared with partners and clients. We aim for services that gain value the longer they run.')}</p></div><div><h3>{P('지키는 세 가지','Three things we hold to')}</h3><dl>{d3(PH)}</dl></div></div>
<h3>{P('쓰는 곳','Where it is used')}</h3><div class="cu" tabindex="0" role="region" aria-label="{P('로고를 쓰는 곳','Where the logo is used')}"><table>{us}</table></div><p class="cf">{P('로고 내려받기','Download the logo')} {fl}</p></div></section>
'''
CSS='''
.ci{padding:clamp(60px,7vw,110px) 0;background:var(--s)}.ci h3{font:800 clamp(23px,2.1vw,30px)/1.35 var(--dp)}.cs5{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));margin-top:44px;border-top:5px solid var(--k)}.cs5 li{padding:18px 20px 6px 0}.cs5 b{display:block;font:800 clamp(64px,7.4vw,112px)/1 var(--nu);color:var(--k)}.cs5 li:nth-child(n+4) b{color:#0b7f93}.cs5 strong{display:block;margin:8px 0 4px;font-size:21px}.cs5 p{color:var(--m)}.cg{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:57px;align-items:center;margin-top:57px}.cl{background:var(--k);padding:clamp(36px,4.6vw,68px)}.cl img{display:block;width:min(100%,330px);height:auto;margin:0 auto}.ci dt{margin-top:20px;font-weight:700;font-size:20px}.ci dd{margin:4px 0 0;max-width:40em;color:var(--m)}.c2{grid-template-columns:repeat(2,minmax(0,1fr));align-items:start;margin-bottom:57px}.c2 p{margin-top:16px;max-width:36em;color:var(--m)}.cu{margin-top:14px;overflow-x:auto}.cu table{width:100%;border-collapse:collapse;border-top:3px solid var(--k)}.cu th,.cu td{padding:14px 20px 14px 0;border-bottom:1px solid #b9c1d3;text-align:left;vertical-align:top}.cu th{width:9em;font-weight:700}.cf{display:flex;flex-wrap:wrap;align-items:center;gap:12px;margin-top:30px;font-weight:700}.cf a{display:flex;align-items:center;min-height:46px;padding:0 18px;border:2px solid var(--k);background:#fff;text-decoration:none}.cf a:hover{background:var(--k);color:#fff}
@media(max-width:1080px){.cs5{grid-template-columns:repeat(3,minmax(0,1fr))}}@media(max-width:760px){.cs5{grid-template-columns:minmax(0,1fr)}.cs5 li{display:grid;grid-template-columns:78px minmax(0,1fr);padding:14px 0;border-bottom:1px solid #b9c1d3}.cs5 b{grid-row:1/3;font-size:62px}.cs5 strong{margin:0}.cg,.c2{grid-template-columns:minmax(0,1fr)}.cu tr{display:block;padding:12px 0;border-bottom:1px solid #b9c1d3}.cu th,.cu td{display:block;width:auto;padding:2px 0;border:0}}
'''
