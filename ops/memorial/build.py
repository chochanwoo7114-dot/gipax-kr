#!/usr/bin/env python3
"""마무리 준비 창구(/ending/)의 '작은 추모식 한 시간'과 관련 홈의 길. 다시 돌려도 한 번만 들어간다. 도구는 ending/memorial.js.
기사 글은 옮기지 않는다: 생각의 출처(조선일보 2026-12-30 원혜영 대표 인터뷰)만 밝히고 우리 글로 쓴다."""
import re,os
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..');rd=lambda p:open(R+'/'+p,encoding='utf8',newline='').read()
def wr(p,s):open(R+'/'+p,'w',encoding='utf8',newline='').write(s)
I=lambda l,i,x='':f'<label>{l}<input id="{i}" {x}></label>'
C=lambda k,l,o:f'<fieldset><legend>{l}</legend>'+''.join(f'<label class="mc"><input type="{"checkbox" if k=="p" else "radio"}" name="w{k}" data-wk="{k}" value="{a}">{a}</label>' for a in o)+'</fieldset>'
A=lambda i:f'<p style="margin:12px 0 0"><button class="add" type="button" data-cp="{i}">글 복사하기</button> <button class="add" type="button" data-pr="{i}">인쇄하기</button></p>'
SRC='https://news.nate.com/view/20261230n00502'
S=f"""<!--gip-memorial--><style>#memorial input:not([type=checkbox],[type=radio]),#memorial select,#memorial textarea{{display:block;width:100%;min-height:46px;margin-top:4px;padding:8px 10px;font:inherit;font-size:17px;border:1.5px solid #64748B;border-radius:8px;background:#fff;color:var(--ink)}}#memorial label,#memorial legend{{display:block;font-size:16px;font-weight:700;margin-top:12px}}#memorial fieldset{{border:0;padding:0;margin:14px 0 0}}#memorial .mc{{display:inline-flex;align-items:center;gap:8px;min-height:44px;margin:0 18px 0 0;font-weight:400;font-size:17px}}#memorial .mc input{{width:22px;height:22px;accent-color:var(--c1)}}#memorial .m2{{display:grid;grid-template-columns:1fr 1fr;gap:0 14px}}#memorial pre{{white-space:pre-wrap;font:17px/1.75 inherit;font-family:inherit;margin:10px 0 0;padding:18px;background:var(--bg);border:1px solid var(--line);border-radius:8px;overflow-wrap:anywhere}}#memorial h3{{font-size:21px;margin:0}}#memorial .grid2{{grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);margin-top:18px}}@media(max-width:860px){{#memorial .grid2{{grid-template-columns:minmax(0,1fr)}}}}</style>
<section class="s" id="memorial"><div class="w">
  <h2>빈소를 줄여도 추모는 남기세요: 작은 추모식 한 시간</h2>
  <p class="lead">빈소를 차리지 않는 장례가 늘고 있습니다. 손님맞이는 줄이되, 가까운 사람 10~50명이 모여 고인이 어떤 분이었는지 이야기하는 한 시간은 따로 두자는 제안이 있습니다. 때는 입관과 화장 사이입니다. 칸을 채우면 순서표와 알림 글이 나옵니다.</p>
  <div class="grid2"><div class="card"><h3>추모식 준비</h3><form id="mf1" onsubmit="return false">{I("고인을 부르는 말","mw",'maxlength="30" value="어머니"')}<div class="m2">{I("날짜","md",'type="date"')}{I("시작 시각","mt",'type="time" value="14:00"')}</div>{I("장소","ml",'maxlength="50" placeholder="장례식장 작은 방, 성당 소강당, 집"')}<div class="m2">{I("모이는 사람(명)","mp",'type="number" inputmode="numeric" min="1" max="200" value="20"')}{I("이야기할 사람(명)","mk",'type="number" inputmode="numeric" min="1" max="12" value="8"')}</div>{I("고인이 좋아하던 꽃","mf",'maxlength="30" placeholder="장미"')}{I("고인이 좋아하던 노래","ms",'maxlength="50" placeholder="노래 제목"')}<div class="m2"><label>읽을 글<select id="mr"><option>고인이 남긴 글 읽기</option><option>시 읽기</option><option>성경 읽기</option><option>불경 읽기</option><option>없음</option></select></label><label>화환과 조의금<select id="mg"><option>마음만 받겠습니다</option><option>받지 않습니다</option><option>고인의 이름으로 기부하겠습니다</option></select></label></div></form></div>
  <div class="card"><h3>순서표</h3><p id="m0" role="status" style="font-weight:800;margin:6px 0 0"></p><pre id="m1"></pre>{A("m1")}<h3 style="margin-top:26px">가까운 분께 보낼 알림 글</h3><pre id="m2"></pre>{A("m2")}</div></div>
  <div class="grid2"><div class="card"><h3>내 장례는 내가 정해 두기</h3><p class="note">가족이 가장 어려워하는 일은 값과 방식을 대신 고르는 것입니다. 살아 있을 때 적어 두면 길잡이가 됩니다.</p><form id="mf2" onsubmit="return false">{C("b","빈소",["차리지 말 것","하루만","가족이 정할 것"])}{C("m","모시는 방법",["수목장","봉안당","선산이나 묘지","가족이 정할 것"])}{C("c","입고 갈 옷",["평소 좋아하던 옷","수의","가족이 정할 것"])}{C("p","추모식",["열어 줄 것","가족끼리만","종교 예식으로"])}{I("추모식에 틀어 줄 노래","wn",'maxlength="60"')}<label>내 소식을 꼭 알릴 사람(한 줄에 한 명)<textarea id="wl" rows="5" placeholder="못 들으면 정말 서운해할 사람부터"></textarea></label><label>남기는 말<textarea id="wm" rows="3"></textarea></label></form></div>
  <div class="card"><h3>내 장례에 대한 뜻</h3><pre id="m3"></pre>{A("m3")}<p id="mz" role="status" style="font-weight:700"></p><p class="note">적은 내용은 저장하지 않습니다. 창을 닫으면 사라지니 인쇄하거나 복사해 두세요. 재산을 나누는 일은 법이 정한 방식의 유언장으로 따로 남겨야 합니다. 치료에 관한 뜻은 등록기관에서 쓰는 사전연명의료의향서가 따로 있습니다.</p></div></div>
  <p class="note" style="margin-top:18px">이 도구의 생각은 원혜영 웰다잉문화운동 대표의 인터뷰에서 얻었습니다. 그는 "장례식의 주인공은 고인"이라며 손님맞이보다 추모에 무게를 두자고 말합니다. 출처: 조선일보 2026년 12월 30일. <a href="{SRC}" target="_blank" rel="noopener" style="display:inline-block;padding:9px 0">기사 읽기</a><br>지팍스는 해당 단체, 신문사와 제휴하지 않았습니다.</p>
</div></section><script src="/ending/memorial.js?v=1" defer></script><!--/gip-memorial-->
"""
s=rd('ending/index.html');s=re.sub(r'<!--gip-memorial-->.*?<!--/gip-memorial-->\n?','',s,flags=re.S);k='<section class="s" id="cost">';assert s.count(k)==1;s=s.replace(k,S+k)
if 'href="#memorial"' not in s:
    s=s.replace('<a href="#how">쓰는 법</a>','<a href="#memorial">추모식</a><a href="#how">쓰는 법</a>',1).replace('첫 기일 전에 가족이 함께 정해 두면 좋습니다.','첫 기일 전에 가족이 함께 정해 두면 좋습니다. <a href="#memorial">작은 추모식 순서표 만들기</a>',1)
wr('ending/index.html',s)
B='<!--gip-memo-link--><aside aria-label="작은 추모식" style="background:#FEF3C7;color:#1F2937;padding:20px;font-size:18px;line-height:1.6"><p style="max-width:1120px;margin:0 auto;color:#1F2937"><b>빈소를 줄여도 추모는 남기세요.</b> 한 시간 추모식 순서표와 알림 글을 만들어 드립니다. <a href="https://www.gipax.kr/ending/#memorial" style="display:inline-block;padding:9px 0;color:#1F2937;font-weight:700;text-decoration:underline">작은 추모식 준비하기</a></p></aside><!--/gip-memo-link-->'
for p in ['senior/index.html','elderguide/index.html','staffguide/index.html','in/t/condole/index.html']+[f'teum/{x}/index.html' for x in ('t1','t2','t3',*range(1,11))]:
    if not os.path.exists(R+'/'+p):print('없음',p);continue
    s=re.sub(r'<!--gip-memo-link-->.*?<!--/gip-memo-link-->','',rd(p),flags=re.S);i=s.rfind('<footer');i=i if i>0 else [m.start() for m in re.finditer('</body>',s,re.I)][-1];wr(p,s[:i]+B+s[i:]);print('이음',p,re.search('<title>([^<]*)',s)[1][:40])
# 상을 당한 가족이 보는 화면에서는 본부장 모집 알림창을 띄우지 않는다 (2026-12-30 대표 승인)
s=rd('ending/index.html');k='<script src="https://baroapp.kr/shared/gip-shared.js'
if '__gipBr=1' not in s:assert k in s;wr('ending/index.html',s.replace(k,'<script>window.__gipBr=1</script>'+k,1))
for x in ('t1','t2','t3',*range(1,11)):
    p=f'teum/{x}/index.html';s=rd(p);a='data-gip-bug="lite"';assert a in s,p
    if 'nopop' not in s:wr(p,s.replace(a+' defer',a+' data-gip-set="nopop" defer',1))
    assert 'nopop' in rd(p),p
