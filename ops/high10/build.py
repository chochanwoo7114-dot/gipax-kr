#!/usr/bin/env python3
"""100만 원대부터 1,000만 원대까지 회사용 홈 열 곳과 모음(/pro/). 2026-12-30 대표 지시.
쓰는 법: python3 ops/high10/build.py [--og]  그다음 git add, ops/top100/apply.py --only 주소
화면 틀은 ops/trend6/build.py 의 page() 를 그대로 쓴다. 값은 공급가 S 하나만 고치면 부가세 포함 값이 따라간다.
카드로 바로 받지 않고 견적서와 계약서로 받는다. 할 수 없는 일(x)을 지우지 않는다."""
import sys,os
d=os.path.dirname(os.path.abspath(__file__));src=open(d+'/../trend6/build.py',encoding='utf8').read()
__file__=d+'/../trend6/build.py';exec(src[:src.index("os.makedirs(R+'/trend'")].replace("import os,re,html,json,sys\n","import os,re,html,json,sys\n",1));d=R+'/ops/high10';V='3'
won=lambda n:f'{n:,}원'
P2=lambda a,b,c='':f'<div class="pan {c}"><div>{a}</div><div class="ot">{b}</div></div>'
B=lambda i,t,k='':f'<button type="button" class="b {k}" id="{i}">{t}</button>'
PR_='<button type="button" class="b o" data-print>인쇄하기</button>'
T=dict(
machsound=dict(n='소리점검',e='MACHINE EAR',s='기계 소리를 평소와 견주기',c=('#12313a','#0b6374','#e9f3f4','#ffb703'),S=1500000,wk='3주',u='기계 20대까지, 1년',
 m='<path d="M6 32h8l5-18 8 38 8-46 8 38 5-12h10" stroke="#12313a" stroke-width="6" fill="none" stroke-linejoin="round"/><circle cx="50" cy="14" r="7" fill="#ffb703"/>',
 h='기계가 내는 소리,<br>어제와 같습니까',q='평소 소리를 세 번 모아 두고 오늘 소리를 재면, 어느 높이의 소리가 커졌는지 짚어 줍니다.',
 D='휴대폰 마이크로 펌프, 모터, 압축기 소리를 재어 평소 소리와 견주고 달라진 높이를 찾아 주는 무료 도구입니다. 소리는 기기 밖으로 나가지 않습니다.',
 b=P2('<h2>소리 재기</h2><label>기계 이름<input id="nm" maxlength="40"></label><p id="st" style="margin-top:14px;font-weight:700"></p><p class="ac">'+B('b1','평소 소리 재기','o')+B('b2','오늘 소리 재기')+'</p><p id="ms" role="status" class="sm">휴대폰을 늘 같은 자리, 같은 거리에 두세요.</p><label>녹음 파일로 평소 소리 넣기<input type="file" id="f1" accept="audio/*"></label><label>녹음 파일로 오늘 소리 넣기<input type="file" id="f2" accept="audio/*"></label><p class="ac">'+B('ex','예시 소리로 보기','o s')+B('rz','처음부터','o s')+'</p><p class="wn">돌아가는 기계에 손이나 휴대폰을 넣지 마세요. 덮개 밖에서만 잽니다.</p>','<p class="big" id="rs" role="status"></p><p id="rd"></p><div class="svg" id="gr"></div><div class="tb"><table><thead><tr><th>날</th><th>기계</th><th>결과</th></tr></thead><tbody id="lg"></tbody></table></div>'),
 st=[('멀쩡할 때 세 번','고친 지 얼마 안 된 때나 잘 도는 날에 평소 소리를 모읍니다.'),('날마다 한 번','같은 시간, 같은 자리에서 6초씩 잽니다.'),('달라지면 사람이 확인','빨간 칸이 나오면 한 번 더 재고, 또 나오면 담당자가 봅니다.')],
 inn=['기계 20대의 이름표와 QR, QR을 찍으면 그 기계 화면이 열립니다','기계마다 평소 소리를 모으는 날 화상으로 함께 재기','달라짐 기준을 현장 소음에 맞게 조정','점검 기록을 달마다 표로 내려받는 화면','직원 교육 1시간, 1년 동안 고장 수리와 문구 고침'],x=['소리 센서와 마이크 기계값','고장 이름을 맞히는 진단이나 고장이 나지 않는다는 보장','법에서 정한 안전검사를 대신하는 일'],
 who='펌프, 송풍기, 압축기를 여러 대 돌리지만 진동 센서를 달기에는 부담스러운 공장과 건물',
 q2=[('시끄러운 공장에서도 되나요?','주변 소리가 날마다 비슷하면 견줄 수 있습니다. 옆 기계가 켜졌다 꺼졌다 하면 잘못 짚을 수 있으니 같은 조건에서 재세요.'),('어떤 고장인지 알려 주나요?','아니요. 달라진 소리의 높이와 크기만 알려 줍니다. 까닭은 정비하는 분이 확인해야 합니다.'),('녹음이 밖으로 나가나요?','나가지 않습니다. 소리는 이 기기 안에서 숫자로 바꾼 뒤 버립니다.')]),
proofbox=dict(n='현장증거함',e='SITE PROOF',s='추가 공사 증거를 이어 묶기',c=('#3a2414','#8a4b12','#f8f1e8','#f2b134'),S=2500000,wk='3주',u='현장 5곳까지, 1년',
 m='<path d="M8 20h48v36H8z" fill="#3a2414"/><path d="M8 20l8-12h32l8 12" fill="#8a4b12"/><path d="M22 38l8 8 14-16" stroke="#f2b134" stroke-width="6" fill="none"/>',
 h='말로 시킨 추가 공사,<br>증거는 남기셨습니까',q='사진과 문자 화면을 넣을 때마다 앞의 기록과 이어 묶습니다. 나중에 하나라도 고치면 바로 드러납니다.',
 D='현장 사진, 문자 화면, 도면을 차례로 묶어 나중에 고치면 드러나게 하는 무료 증거 장부입니다. 추가 공사와 하자 다툼에 대비합니다. 파일은 기기 밖으로 나가지 않습니다.',
 b=P2('<h2>증거 넣기</h2><label>현장 이름<input id="nm" maxlength="60"></label><label>무엇의 증거인가<select id="kd"><option>추가 지시</option><option>한 일</option><option>대화</option><option>자재와 폐기물</option><option>도면과 문서</option><option>하자 상태</option></select></label><label>한 줄 설명<input id="mm" maxlength="120" placeholder="누가, 무엇을 시켰는지"></label><label>사진이나 파일<input type="file" id="fl" multiple></label><p id="ms" role="status" class="sm">원본은 휴대폰에 그대로 두세요. 장부에는 파일의 지문만 남습니다.</p><h2 style="margin-top:30px;font-size:22px">받은 장부 확인하기</h2><label>증거장부 파일과 원본을 함께 고르세요<input type="file" id="vf" multiple></label><p id="vr" role="status" style="white-space:pre-line;overflow-wrap:anywhere;margin-top:10px"></p>','<p class="big" id="sm" role="status"></p><p>아래 봉인값을 그날 상대방에게 문자나 메일로 보내 두세요. 그 시각에 이 기록이 있었다는 것을 상대방 기기도 갖게 됩니다.</p><output id="sl" style="overflow-wrap:anywhere;font-size:16px"></output><p class="ac">'+B('cp','봉인값 복사하기')+B('dn','장부 내려받기','o')+PR_+B('rz','새 장부','o')+'</p><div class="tb"><table><thead><tr><th class="n">번호</th><th>시각</th><th>내용</th><th>파일과 지문</th></tr></thead><tbody id="li"></tbody></table></div>'),
 st=[('시킨 날 바로','지시를 들은 자리에서 사진을 찍고 문자로 되묻습니다. 답이 온 화면도 넣습니다.'),('봉인값 보내기','하루 일이 끝나면 봉인값 한 줄을 상대방에게 보냅니다.'),('돈 청구할 때','장부와 원본을 함께 내면 언제 무엇을 했는지 차례로 보입니다.')],
 inn=['우리 회사 이름과 현장 5곳이 들어간 전용 화면','공종에 맞춘 증거 갈래와 빠뜨리기 쉬운 사진 목록','추가 공사 확인을 되묻는 문자 문구 30가지','장부를 청구 서류로 뽑는 인쇄 틀','현장 소장 교육 1시간, 1년 동안 고침'],x=['증거로 반드시 인정된다는 보장. 판단은 법원과 기관이 합니다','법률 상담과 소송 대리','공인 시각 도장(타임스탬프) 이용료'],
 who='추가 공사비를 받지 못한 적이 있는 전문건설, 인테리어, 설비 회사',
 q2=[('휴대폰 시각을 바꾸면 속일 수 있지 않나요?','장부만으로는 막지 못합니다. 그래서 봉인값을 그날 상대방에게 보내 두는 것이 중요합니다. 보낸 문자의 시각이 증거를 받쳐 줍니다.'),('사진이 저장되나요?','아니요. 파일 이름, 크기, 지문만 남습니다. 원본을 지우면 다시 확인할 수 없습니다.'),('기기를 바꾸면요?','장부를 내려받아 두세요. 내려받은 파일은 "받은 장부 확인하기"에서 언제든 확인할 수 있습니다.')]),
redline=dict(n='바뀐곳',e='REDLINE CHECK',s='계약서에서 몰래 바뀐 곳 찾기',c=('#1f1b3a','#4b3f9e','#f0eff8','#ff8a5b'),S=3500000,wk='4주',u='직원 10명까지, 1년',
 m='<path d="M10 6h32l12 12v40H10z" fill="#1f1b3a"/><path d="M18 26h28M18 46h18" stroke="#fff" stroke-width="5"/><path d="M18 36h28" stroke="#ff8a5b" stroke-width="7"/>',
 h='돌아온 계약서,<br>말한 곳만 바뀌었을까요',q='보낸 판과 받은 판을 넣으면 바뀐 곳을 모두 찾고, 돈과 날짜와 책임이 달라진 곳을 먼저 보여 줍니다.',
 D='계약서 두 판을 견주어 바뀐 글을 모두 찾고, 상대가 알려 주지 않은 변화와 금액, 날짜, 해지, 관할 변화를 먼저 보여 주는 무료 도구입니다. 글은 기기 밖으로 나가지 않습니다.',
 b=P2('<h2>두 판 넣기</h2><label>우리가 보낸 판<textarea id="ta" rows="8"></textarea></label><label>워드(docx)나 글자 파일<input type="file" id="fa" accept=".docx,.txt"></label><label>상대가 돌려준 판<textarea id="tb" rows="8"></textarea></label><label>워드(docx)나 글자 파일<input type="file" id="fb" accept=".docx,.txt"></label><label>상대가 바꿨다고 알려 준 것(없으면 비워 두세요)<textarea id="tc" rows="2"></textarea></label><p class="ac">'+B('cl','비우고 새로 하기','o s')+'</p>','<p class="big" id="rs" role="status"></p><p id="hw" hidden></p><div id="li"></div><p class="ac">'+B('cp','확인 부탁 글 복사하기')+PR_+'</p><p id="ms" role="status" class="sm">처음에는 예시 계약서가 들어 있습니다. 넣은 글은 이 기기에서만 읽고 저장하지 않습니다.</p>'),
 st=[('보낸 판을 남겨 두기','계약서를 보낼 때마다 보낸 그대로를 따로 저장합니다.'),('받자마자 견주기','서명하기 전에 두 판을 넣습니다. 새 판이 올 때마다 다시 합니다.'),('빨간 줄부터 묻기','알려 주지 않은 변화는 확인 부탁 글로 물어보고 답을 남깁니다.')],
 inn=['우리 회사가 꼭 보는 조항으로 짚는 규칙 30가지','우리 표준 계약서 5종과 바로 견주는 단추','워드 파일을 끌어다 놓는 사무실용 화면','바뀐 곳 확인서를 결재에 붙이는 인쇄 틀','담당자 교육 2시간, 1년 동안 규칙 고침'],x=['법률 자문과 계약 검토 의견. 변호사에게 맡기셔야 합니다','한글(hwp)과 스캔한 PDF를 자동으로 읽는 일. 워드로 저장해 넣어야 합니다','모든 위험을 찾는다는 보장'],
 who='법무팀 없이 납품, 용역, 임대 계약을 자주 주고받는 회사',
 q2=[('변경 내용 추적 기능과 무엇이 다른가요?','상대가 추적을 끄고 고쳤어도 두 글을 직접 견주기 때문에 드러납니다. 상대가 알려 준 목록과 다른 곳도 따로 짚습니다.'),('회사 계약서를 넣어도 되나요?','글은 어디로도 보내지 않고 이 화면 안에서만 읽습니다. 창을 닫으면 사라집니다.'),('빨간 줄이 없으면 안심해도 되나요?','아닙니다. 글자가 같아도 처음부터 불리한 조항일 수 있습니다. 큰 계약은 변호사에게 보이세요.')]),
cutplan=dict(n='재단표',e='CUT PLAN',s='원판을 가장 적게 쓰는 자르기 그림',c=('#2d3a17','#55701a','#f2f5e9','#f4a300'),S=4500000,wk='5주',u='작업장 1곳, 1년',
 m='<path d="M6 6h52v52H6z" fill="#2d3a17"/><path d="M12 12h22v18H12z" fill="#f4a300"/><path d="M38 12h14v28H38z" fill="#fff"/><path d="M12 34h22v18H12z" fill="#a9c06a"/>',
 h='버리는 자투리가<br>곧 돈입니다',q='조각 크기와 수를 적으면 원판에 어떻게 놓을지 그림으로 그려 줍니다. 남은 자투리부터 먼저 씁니다.',
 D='합판, 유리, 철판, 아크릴 조각을 원판에 가장 알뜰하게 놓는 그림을 그려 주는 무료 재단 도구입니다. 톱날 두께와 남은 자투리까지 셈합니다.',
 b='<div class="pan one"><div><h2>원판과 조각</h2><div class="g3"><label>원판 가로(mm)<input id="w" type="number" inputmode="numeric"></label><label>원판 세로(mm)<input id="h" type="number" inputmode="numeric"></label><label>톱날 두께(mm)<input id="k" type="number" step="any" inputmode="decimal"></label></div><label class="c"><input type="checkbox" id="t"> 조각을 돌려 놓아도 됩니다(결이 있는 나무는 끄세요)</label><div class="ed" id="ep"></div><p class="ac">'+B('ap','조각 더하기','o s')+'</p><h2 style="margin-top:28px;font-size:22px">먼저 쓸 자투리</h2><div class="ed" id="es"></div><p class="ac">'+B('as','자투리 더하기','o s')+'</p></div></div><div class="pan st1"><div class="ot"><p class="big" id="rs" role="status"></p><dl class="kp" id="kp"></dl><p class="ac">'+PR_+'</p><div id="gr"></div><p class="sm">끝에서 끝까지 곧게 자르는 톱에 맞춘 그림입니다. 수백 가지 순서를 견주어 가장 나은 것을 고르지만, 언제나 더 나은 그림이 없다는 뜻은 아닙니다.</p></div></div>',
 st=[('자투리부터 재기','쌓아 둔 자투리를 재어 적으면 새 원판보다 먼저 씁니다.'),('결 방향 정하기','나무와 무늬 자재는 돌리기를 끕니다.'),('그림대로 자르기','인쇄해 톱 옆에 붙이고 판 번호 차례로 자릅니다.')],
 inn=['쓰는 자재 20가지의 원판 크기와 값 미리 넣기','자투리 창고 장부: 자르고 남은 것이 저절로 들어감','견적에 바로 쓰는 자재비 셈','조각마다 붙이는 이름표 인쇄','작업자 교육 2시간, 1년 동안 고침'],x=['CNC 기계와 직접 연결하는 일. 원하시면 따로 견적을 냅니다','둥글거나 휘어진 모양 놓기','줄어드는 자재 비율의 보장'],
 who='가구, 간판, 유리, 판금, 인테리어 공방',
 q2=[('왜 새 원판 수가 그대로일 때도 있나요?','조각 넓이의 합이 이미 원판을 거의 채우면 더 줄일 수 없습니다. 그때는 자투리를 크게 남기는 그림이 이득입니다.'),('몇 조각까지 되나요?','한 번에 300조각까지 셈합니다.'),('파이프나 각재도 되나요?','세로를 같은 값으로 적으면 길이 자르기로 쓸 수 있습니다.')]),
waitline=dict(n='줄셈',e='QUEUE PLAN',s='몇 명이 있어야 줄이 짧아질까',c=('#0f2f57','#1f5fa8','#edf3fa','#ff9f1c'),S=5000000,wk='5주',u='창구 1곳, 1년',
 m='<circle cx="14" cy="22" r="8" fill="#0f2f57"/><circle cx="34" cy="22" r="8" fill="#1f5fa8"/><circle cx="54" cy="22" r="6" fill="#ff9f1c"/><path d="M4 56c0-14 20-14 20 0M24 56c0-14 20-14 20 0M46 56c0-12 16-12 16 0" fill="#0f2f57"/>',
 h='사람을 늘릴 시간,<br>줄일 시간',q='시간마다 오는 사람과 한 사람 보는 시간을 적으면, 120일을 흉내 내어 줄이 얼마나 생기는지 보여 줍니다.',
 D='병원 접수, 민원 창구, 매장 계산대의 기다리는 시간을 120일 모의시험으로 셈하고 시간마다 필요한 사람 수를 알려 주는 무료 도구입니다.',
 b='<div class="pan one"><div><h2>우리 창구 적기</h2><div class="g3"><label>한 사람 보는 시간(분)<input id="s" type="number" step="any" inputmode="decimal"></label><label>목표: 열에 아홉이 이 안에(분)<input id="g" type="number" step="any" inputmode="decimal"></label><label>일마다 걸리는 시간 차이<select id="v"><option value="0.2">거의 같음</option><option value="0.5">조금 다름</option><option value="0.9">많이 다름</option></select></label></div><div class="ed" id="ed"></div><p class="ac">'+B('add','시간 더하기','o s')+'</p></div></div><div class="pan st1"><div class="ot"><p class="big" id="rs" role="status"></p><dl class="kp" id="kp"></dl><div class="tb"><table><thead><tr><th>시간</th><th class="n">오는 사람</th><th class="n">지금</th><th class="n">열에 아홉이 기다리는 시간</th><th class="n">필요한 사람</th><th class="n">차이</th></tr></thead><tbody id="tb"></tbody></table></div><p class="ac">'+PR_+'</p><p class="sm">사람이 제멋대로 온다고 보고 셈합니다. 예약제이거나 한꺼번에 몰리는 곳은 실제와 다를 수 있습니다.</p></div></div>',
 st=[('사흘만 세기','시간마다 몇 명이 왔는지 사흘만 적어 평균을 냅니다.'),('걸린 시간 재기','스무 명을 재어 평균을 넣습니다.'),('시간표 고치기','남는 시간의 사람을 모자란 시간으로 옮겨 보고 다시 셈합니다.')],
 inn=['요일과 달마다 다른 손님 수를 넣은 우리 창구 모형','번호표 기록이나 엑셀을 넣어 저절로 셈하는 화면','사람을 더 쓸 때와 예약으로 나눌 때를 견준 보고서','점심시간과 교대까지 넣은 시간표 초안','담당자 교육 2시간, 석 달 뒤 한 번 다시 셈하기, 1년 동안 고침'],x=['번호표 기계와 카메라','근로시간과 수당에 대한 노무 상담','기다림이 약속한 만큼 줄어든다는 보장'],
 who='병원 원무과, 민원실, 은행 지점, 매장, 고객센터',
 q2=[('왜 평균만으로는 안 되나요?','한 시간에 스무 명이 와도 고르게 오지 않습니다. 몰리는 순간에 줄이 생기고, 그 줄이 다음 시간까지 이어집니다.'),('사람을 줄이라는 뜻인가요?','아닙니다. 같은 사람 수로 시간만 옮겨도 줄이 크게 짧아지는 때가 많습니다.'),('전화 상담실도 되나요?','네. 오는 사람 자리에 걸려 오는 전화 수를 넣으세요. 다만 기다리다 끊는 사람은 셈하지 않습니다.')]),
spare=dict(n='예비셈',e='SPARE COUNT',s='예비 부품을 몇 개 둘지 셈하기',c=('#33202e','#8a2f63','#f8eef4','#ffc145'),S=6000000,wk='6주',u='부품 300가지까지, 1년',
 m='<circle cx="32" cy="32" r="25" fill="#33202e"/><circle cx="32" cy="32" r="10" fill="#ffc145"/><path d="M32 2v12M32 50v12M2 32h12M50 32h12" stroke="#33202e" stroke-width="9"/>',
 h='없으면 멈추고<br>많으면 묶입니다',q='고장 잦기, 사 오는 날수, 멈출 때 손해를 견주어 부품마다 몇 개를 두는 것이 가장 싼지 셈합니다.',
 D='기계가 멈추는 손해와 재고에 묶이는 돈을 견주어 예비 부품을 몇 개 둘지 부품마다 셈해 주는 무료 도구입니다.',
 b='<div class="pan one"><div><h2>부품 적기</h2><label style="max-width:360px">재고를 들고 있는 데 드는 돈(부품값의 한 해 %)<input id="r" type="number" step="any" inputmode="decimal"></label><div class="ed" id="ed"></div><p class="ac">'+B('add','부품 더하기','o s')+'</p></div></div><div class="pan st1"><div class="ot"><p class="big" id="rs" role="status"></p><dl class="kp" id="kp"></dl><div class="tb"><table><thead><tr><th>부품</th><th class="n">지금</th><th class="n">알맞은 수</th><th class="n">지금 모자랄 가능성</th><th class="n">고친 뒤</th><th class="n">한 해 줄어드는 돈</th></tr></thead><tbody id="tb"></tbody></table></div><p class="ac">'+PR_+'</p><p class="sm">고장이 저마다 따로 난다고 보고 셈합니다. 안전에 꼭 필요한 부품은 돈으로 따지지 말고 제조사가 정한 수를 지키세요.</p></div></div>',
 st=[('멈추면 큰일 나는 것부터','부품을 다 적지 말고 이것이 없으면 줄이 서는 것 열 가지만 적습니다.'),('고장 횟수는 장부에서','지난 3년에 바꾼 횟수를 기계 수와 햇수로 나눕니다.'),('줄어드는 돈이 큰 차례로','표 맨 위 부품부터 사 두거나 줄입니다.')],
 inn=['정비 기록을 받아 고장 잦기를 부품마다 셈해 넣기(300가지)','부품이 정한 수보다 적어지면 알려 주는 재고 화면','사 올 부품과 돈을 달마다 정리한 표','같은 부품을 쓰는 기계를 묶어 재고 줄이기','담당자 교육 2시간, 여섯 달 뒤 한 번 다시 셈하기, 1년 동안 고침'],x=['부품 구매 대행','ERP와 자동 연결. 엑셀로 주고받습니다','고장이 줄어든다는 보장'],
 who='수입 기계를 쓰거나 부품이 오는 데 오래 걸리는 공장, 병원 시설팀, 물류센터',
 q2=[('고장 기록이 없으면요?','정비하는 분에게 3년 동안 몇 번 바꿨는지 물어 어림으로 넣으세요. 두 배로 바꿔 넣어도 답이 같으면 믿을 만합니다.'),('0개가 알맞다고 나와요.','빨리 살 수 있고 멈춰도 손해가 작으면 두지 않는 편이 쌉니다. 안전 부품은 예외입니다.'),('수명이 정해진 부품도 되나요?','닳는 시기가 뚜렷한 부품은 정해진 때에 미리 바꾸는 편이 낫습니다. 이 셈은 언제 고장 날지 모르는 부품에 맞습니다.')]),
driftwatch=dict(n='불량조짐',e='EARLY SIGN',s='불량이 나오기 전에 조짐 읽기',c=('#17324a','#1d4e89','#edf2f7','#ef476f'),S=7000000,wk='6주',u='재는 곳 10가지까지, 1년',
 m='<path d="M4 50h56" stroke="#17324a" stroke-width="5"/><path d="M4 14h56" stroke="#ef476f" stroke-width="5" stroke-dasharray="8 5"/><path d="M6 42l12-4 10 3 12-10 10-2 8-9" stroke="#1d4e89" stroke-width="6" fill="none"/>',
 h='불량은 갑자기<br>나오지 않습니다',q='잰 값을 차례대로 붙여 넣으면 한쪽으로 쏠리는 조짐을 찾고, 이대로면 몇 개 뒤에 기준을 벗어날지 셈합니다.',
 D='치수, 무게, 온도처럼 잰 값을 넣으면 관리도를 그리고 불량이 나오기 전의 쏠림과 기준을 벗어날 때를 셈해 주는 무료 품질 도구입니다.',
 b=P2('<h2>잰 값 넣기</h2><label>무엇을 잰 값인가<input id="nm" maxlength="60"></label><div class="g2"><label>기준 아래<input id="a" type="number" step="any"></label><label>기준 위<input id="b" type="number" step="any"></label></div><label>잰 차례대로 붙여 넣기<textarea id="d" rows="9"></textarea></label><p class="sm">엑셀 한 줄을 그대로 복사해 넣어도 됩니다. 처음 절반쯤을 평소로 보고 견줍니다.</p><p class="ac">'+B('cl','비우기','o s')+'</p>','<p class="big" id="rs" role="status"></p><div class="svg" id="gr"></div><dl class="kp" id="kp"></dl><ul id="li" style="margin-top:14px"></ul><p class="ac">'+PR_+'</p>'),
 st=[('만든 차례대로','섞이면 조짐이 사라집니다. 시간 차례를 꼭 지킵니다.'),('기준과 평소를 나눠 보기','기준 안이라도 평소 범위를 벗어나면 까닭이 있습니다.'),('바꾼 것부터 찾기','조짐이 시작된 때에 바뀐 날끝, 재료, 사람, 온도를 봅니다.')],
 inn=['재는 곳 10가지의 기준과 평소 범위를 잡아 드리기','작업자가 숫자만 누르는 현장 화면','조짐이 나오면 무엇을 볼지 정한 순서표','고객사에 내는 품질 보고서 인쇄 틀','작업자와 관리자 교육 각 2시간, 1년 동안 고침'],x=['재는 기계와 자동 연결. 원하시면 따로 견적을 냅니다','ISO 같은 인증 심사와 수수료','불량이 나오지 않는다는 보장'],
 who='고객사가 공정 관리 자료를 달라고 하는 부품, 사출, 식품, 포장 공장',
 q2=[('몇 개를 넣어야 하나요?','여덟 개부터 그리지만 스무 개는 넘어야 평소 범위를 믿을 만합니다.'),('몇 개 뒤라는 말은 얼마나 맞나요?','지금 움직임이 그대로 이어질 때의 셈입니다. 서둘러 볼 때를 알려 주는 숫자이지 약속이 아닙니다.'),('여유(Cpk)는 얼마면 되나요?','고객사마다 다릅니다. 흔히 1.33 이상을 요구하니 계약서를 먼저 보세요.')]),
duedate=dict(n='납기판',e='DUE DATE BOARD',s='이 주문을 받아도 될지 셈하기',c=('#3b1d12','#a63c14','#faf0ea','#ffb35c'),S=8000000,wk='7주',u='기계 15대까지, 1년',
 m='<path d="M4 8h30v12H4zM16 26h34v12H16zM30 44h30v12H30z" fill="#3b1d12"/><path d="M52 2v60" stroke="#ffb35c" stroke-width="6"/>',
 h='이 주문,<br>받아도 됩니까',q='지금 걸린 일과 새 주문의 공정을 적으면 기계마다 순서를 짜 보고, 약속할 수 있는 날을 알려 줍니다.',
 D='공장의 주문과 공정을 넣으면 기계마다 일하는 순서를 짜고, 새 주문을 받아도 되는지와 어느 주문이 밀리는지 알려 주는 무료 납기 도구입니다.',
 b='<div class="pan one"><div><h2>받은 주문</h2><label style="max-width:280px">하루에 기계 돌리는 시간<input id="h" type="number" min="1" max="24" inputmode="numeric"></label><p class="sm">공정은 "절단4, 용접10, 도장6"처럼 이름과 시간을 차례대로 적습니다. 이름이 같으면 같은 기계로 봅니다.</p><div class="ed" id="ed"></div><p class="ac">'+B('add','주문 더하기','o s')+'</p><h2 style="margin-top:28px;font-size:22px">새로 들어온 주문</h2><div class="g3"><label>주문<input id="xn" maxlength="60"></label><label>공정과 시간<input id="xs" maxlength="120"></label><label>원하는 날<input id="xd" type="date"></label></div></div></div><div class="pan st1"><div class="ot"><p class="big" id="nx" role="status"></p><p id="ny"></p><h2 style="margin-top:30px;font-size:22px">지금 받은 주문만 볼 때: <span id="rs"></span></h2><div class="svg" id="gr"></div><div class="tb"><table><thead><tr><th>주문</th><th>납기</th><th>끝나는 날</th><th>결과</th></tr></thead><tbody id="tb"></tbody></table></div><p class="ac">'+PR_+'</p><p class="sm">쉬는 날 없이 날마다 돌린다고 보고 오늘부터 셉니다. 주말에 쉬면 그만큼 더 잡으세요. 여러 순서를 견주어 나은 것을 고르지만 가장 나은 순서라고 장담하지는 않습니다.</p></div></div>',
 st=[('시간은 넉넉하게','준비와 청소 시간을 공정 시간에 더합니다.'),('전화 받으면서 셈하기','새 주문 칸에 적으면 약속할 날이 바로 나옵니다.'),('밀리는 주문 먼저 알리기','받기로 했으면 밀릴 손님에게 먼저 전화합니다.')],
 inn=['기계 15대, 쉬는 날, 교대까지 넣은 우리 공장 판','급한 주문을 끼워 넣어 보고 되돌리는 화면','현장 벽에 띄우는 오늘 할 일 화면','엑셀 주문서를 그대로 넣는 기능','생산과 영업 담당자 교육 각 2시간, 석 달 동안 달마다 점검, 1년 동안 고침'],x=['ERP와 자동 연결. 원하시면 따로 견적을 냅니다','기계에서 진행 상황을 저절로 읽는 일','납기를 모두 지킨다는 보장'],
 who='여러 공정을 거치는 주문 생산 공장: 판금, 금형, 인쇄, 봉제, 가구',
 q2=[('엑셀로 하면 안 되나요?','주문이 서너 건이면 됩니다. 열 건이 넘고 기계를 같이 쓰면 순서 하나가 다른 주문을 모두 밀어 사람이 다 따져 보기 어렵습니다.'),('같은 공정 기계가 두 대면요?','용접1호, 용접2호처럼 나눠 적으세요. 맞춤판에서는 저절로 나눕니다.'),('주문 자료가 밖으로 나가나요?','무료 도구는 이 기기에만 남깁니다.')]),
craftsman=dict(n='솜씨이음',e='CRAFT HANDOVER',s='30년 손맛을 질문으로 남기기',c=('#3d1a0b','#7a2e0e','#f9efe9','#f0b429'),S=9000000,wk='8주',u='기술자 3명, 작업 10가지',
 m='<path d="M12 60V34c0-6 8-6 8 0V12c0-6 8-6 8 0v18-22c0-6 8-6 8 0v22-16c0-6 8-6 8 0v26c0 14-6 20-10 20z" fill="#7a2e0e"/><circle cx="52" cy="14" r="8" fill="#f0b429"/>',
 h='선배가 떠나면<br>누가 압니까',q='"이럴 땐 이렇게"를 네, 아니요 질문으로 바꿔 두면 신입이 폰을 보며 그대로 따라 할 수 있습니다.',
 D='은퇴를 앞둔 기술자의 판단을 네, 아니요 질문으로 바꿔 신입이 현장에서 따라 하게 만드는 무료 도구입니다. 빠진 곳을 찾아 선배에게 물을 것을 알려 줍니다.',
 b=P2('<h2>선배의 판단 적기</h2><label>어떤 때 쓰는가<input id="nm" maxlength="80"></label><div id="ns"></div><p class="ac">'+B('add','질문 더하기')+'</p>','<h2>신입이 보는 화면</h2><p id="pt" style="margin-top:12px;font-weight:700"></p><p class="big" id="pq" role="status" style="margin-top:8px"></p><p id="pw" style="margin-top:8px"></p><p class="ac" id="pa">'+B('py','네')+B('pn','아니요','o')+'</p><p class="ac">'+B('pb','한 걸음 뒤로','o s')+'</p><h2 style="margin-top:36px;font-size:22px" id="hn"></h2><ul id="hl" style="list-style:disc;padding-left:1.2em;margin-top:8px"></ul><p class="ac">'+B('dn','현장용 파일 내려받기')+B('bk','자료 저장','o')+'</p><label>저장한 자료 불러오기<input type="file" id="fl" accept=".json"></label><p id="ms" role="status" class="sm">현장용 파일은 인터넷이 없어도 휴대폰에서 열립니다.</p>'),
 st=[('고장 하나만 고르기','가장 자주 부르는 일 하나로 시작합니다.'),('첫 질문 묻기','"맨 먼저 무엇을 보세요?" 하고 묻고 그 답을 질문으로 바꿉니다.'),('신입에게 시켜 보기','선배는 말하지 않고 지켜봅니다. 막힌 곳이 빠진 질문입니다.')],
 inn=['기술자 세 분과 두 번씩 이야기해 판단을 질문으로 옮기기','작업 10가지의 질문 나무와 사진 자리','기계마다 QR을 붙여 바로 여는 현장 화면','신입 두 분이 혼자 해 보는 시험과 고침','기술자 이름을 남긴 우리 회사 기술책 한 권(파일), 1년 동안 고침'],x=['촬영 감독과 영상 편집. 원하시면 따로 견적을 냅니다','전기, 가스, 고소 작업처럼 자격이 필요한 일을 무자격자에게 맡기는 안내','기술 유출을 막는 법률 업무'],
 who='은퇴를 앞둔 기술자가 있는 뿌리산업 공장, 시설관리, 수리 회사',
 q2=[('선배가 알려 주기 싫어하면요?','일자리를 빼앗는 도구가 아니라 이름을 남기는 책이라고 먼저 말씀하세요. 질문마다 알려 준 분의 이름을 적는 회사도 있습니다.'),('영상으로 찍으면 되지 않나요?','영상은 손의 움직임을 남기고, 이 도구는 판단을 남깁니다. "언제 그렇게 하나"는 영상에 잘 담기지 않습니다.'),('위험한 일에도 쓰나요?','자격과 안전 절차가 정해진 일은 그 절차가 먼저입니다. 이 화면으로 대신하지 마세요.')]),
supplyrisk=dict(n='끊김셈',e='SUPPLY BREAK TEST',s='거래처가 끊기면 얼마를 잃을까',c=('#101f33','#28507d','#ecf1f6','#f25f5c'),S=10000000,wk='8주',u='거래처 50곳까지, 1년',
 m='<path d="M8 32h16M40 32h16" stroke="#101f33" stroke-width="10"/><circle cx="12" cy="32" r="9" fill="#101f33"/><circle cx="52" cy="32" r="9" fill="#101f33"/><path d="M36 10L26 30h10l-8 24" stroke="#f25f5c" stroke-width="6" fill="none"/>',
 h='거래처 한 곳이<br>내일 멈춘다면',q='거래처와 재고를 적으면 2,000해를 흉내 내어 한 해에 잃을 돈과, 어디부터 대비하면 이득인지 보여 줍니다.',
 D='부품과 원료 거래처가 끊길 때 잃을 돈을 2,000해 모의시험으로 셈하고, 재고와 대체 거래처 가운데 무엇이 이득인지 견주어 주는 무료 도구입니다.',
 b='<div class="pan one"><div><h2>거래처</h2><div class="ed" id="es"></div><p class="ac">'+B('as','거래처 더하기','o s')+'</p><h2 style="margin-top:28px;font-size:22px">그 거래처로 만드는 제품</h2><div class="ed" id="ep"></div><p class="ac">'+B('ap','제품 더하기','o s')+'</p><p id="mi" class="wn" hidden></p></div></div><div class="pan st1"><div class="ot"><p class="big" id="rs" role="status"></p><dl class="kp" id="kp"></dl><h2 style="margin-top:30px;font-size:22px">어느 거래처가 위험한가</h2><div class="tb"><table><thead><tr><th>거래처</th><th class="n">한 해 평균 잃는 돈</th><th class="n">몫</th></tr></thead><tbody id="tb"></tbody></table></div><h2 style="margin-top:30px;font-size:22px">무엇부터 대비하면 이득인가</h2><div class="tb"><table><thead><tr><th>대비</th><th class="n">줄어드는 손해</th><th class="n">드는 돈</th><th class="n">남는 것</th></tr></thead><tbody id="fx"></tbody></table></div><p class="ac">'+PR_+'</p><p class="sm">한 해 일하는 날을 250일로 봅니다. 끊길 가능성은 적으신 값이라 틀리면 결과도 틀립니다. 두 배로 바꿔 보고 차례가 그대로인지 확인하세요.</p></div></div>',
 st=[('하나뿐인 거래처부터','다른 곳에서 바로 살 수 없는 것만 먼저 적습니다.'),('가능성은 지난 일로','지난 5년에 며칠 넘게 늦은 해가 몇 번인지로 어림합니다.'),('남는 것이 큰 대비부터','표 맨 위 한 가지만 이번 달에 시작합니다.')],
 inn=['거래처 50곳과 제품을 이은 우리 회사 모형','거래처에 보내는 물음표와 답을 모은 위험 표','나라, 항구, 환율까지 바꿔 보는 열 가지 상황 시험','대체 거래처를 고르는 기준과 시험 순서표','경영진 보고서와 설명회 2시간, 석 달마다 다시 셈하기 네 번, 1년 동안 고침'],x=['새 거래처를 찾아 계약해 주는 일','신용평가 회사의 유료 자료값','공급이 끊기지 않는다는 보장과 투자 판단'],
 who='부품 하나가 없으면 납품이 멈추는 제조업체와, 고객사에서 공급망 대비 자료를 달라고 하는 회사',
 q2=[('끊길 가능성을 어떻게 알아요?','정확히 알 수는 없습니다. 지난 일과 거래처 형편으로 어림하고, 숫자를 바꿔도 대비 차례가 같은지 보세요.'),('제품 하나에 거래처가 여럿이면요?','쉼표로 모두 적으세요. 하나만 끊겨도 그 제품은 멈추는 것으로 셈하고 겹치는 날은 한 번만 셉니다.'),('보험과 무엇이 다른가요?','보험은 잃은 뒤에 받는 돈이고, 이 셈은 잃기 전에 어디에 돈을 쓸지 정하는 일입니다.')]))
NR=lambda k:[(x['n'],x['s'],f'/{q}/') for q,x in T.items() if q!=k]
def price(x):
    v=round(x['S']*1.1);big=v>=5e6
    if big:a=round(v*.3/1e4)*10000;p=f'계약할 때 {won(a)}, 첫 화면을 보신 뒤 {won(a)}, 모두 받아 확인한 뒤 {won(v-2*a)}을 냅니다.'
    else:a=v//2;p=f'계약할 때 {won(a)}, 모두 받아 확인한 뒤 {won(v-a)}을 냅니다.'
    return v,p
for i in('hi.css','hi.js'):open(R+'/pro/'+i,'w',encoding='utf8').write(rd(d+'/'+i)) if os.path.isdir(R+'/pro') else (os.makedirs(R+'/pro'),open(R+'/pro/'+i,'w',encoding='utf8').write(rd(d+'/'+i)))
def post(k,x=None):
    p=R+f'/{k}/index.html';s=rd(p).replace(f'<link rel="stylesheet" href="/trend/t.css?v={V}">',f'<link rel="stylesheet" href="/trend/t.css?v={V}"><link rel="stylesheet" href="/pro/hi.css?v={V}">')
    if x:
        v=price(x)[0];s=s.replace('<script type="application/ld+json">[','<script type="application/ld+json">['+J({"@context":"https://schema.org","@type":"Service","name":x['n']+' 회사 맞춤판',"url":f'https://www.gipax.kr/{k}/#price',"provider":{"@type":"Organization","name":"지팍스(GIPAX)"},"areaServed":"KR","offers":{"@type":"Offer","price":v,"priceCurrency":"KRW"}})+',',1)
    open(p,'w',encoding='utf8').write(s)
for k,x in T.items():
    v,p=price(x);x['m']=M(x['m']);L=lambda a:''.join(f'<li>{E(z)}</li>' for z in a);ks=list(T);i=ks.index(k);near=[ks[(i+j)%10] for j in(1,2,3,9)]
    main=f'''<div class="w tl">{x['b']}</div>
<section class="how" id="how"><div class="w"><h2>처음이면 이 순서로</h2><ol class="st">{"".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a,b in x['st'])}</ol></div></section>
<section id="price"><div class="w"><h2>우리 회사에 맞춰 드립니다</h2><p>위 도구는 계속 무료입니다. 회사 자료를 넣고 여럿이 쓰려면 맞춤판을 맡기세요. {E(x['who'])}에 맞습니다.</p><div class="pr2"><div><p class="won">{won(v)}</p><p>{x['u']} 기준이고 부가세가 들어 있습니다(공급가 {won(x['S'])}). 계약하고 자료를 받은 날부터 {x['wk']} 안에 드립니다.</p><p style="margin-top:12px">{p} 견적서와 계약서를 먼저 보내 드리고, 세금계산서를 끊어 드립니다.</p><p class="ac"><a class="b" href="#ask">견적과 설명 부탁하기</a></p></div><div><h3>받으시는 것</h3><ul>{L(x['inn'])}</ul><h3 style="margin-top:22px">들어 있지 않은 것</h3><ul>{L(x['x'])}</ul></div></div></div></section>
<section id="ask"><div class="w"><h2>견적과 설명 부탁하기</h2><p>적으면 보낼 글이 만들어집니다. 복사하거나 메일로 보내 주세요. 전화는 02-783-3114입니다.</p><div class="ask"><div><label>회사 이름<input id="q1" maxlength="60" autocomplete="organization"></label><label>하는 일<input id="q2" maxlength="80"></label><label>지금 가장 급한 것<input id="q3" maxlength="120"></label><label>원하는 것<select id="q4"><option>견적서와 계약서 초안</option><option>전화로 먼저 설명 듣기</option><option>우리 자료로 한 번 시험해 보기</option></select></label></div><div><label>보낼 글<textarea id="qa" rows="11" readonly></textarea></label><p class="ac"><button type="button" class="b" id="qc">글 복사하기</button><a class="b o" id="qm" href="mailto:news@dailypress.co.kr">메일로 보내기</a></p><p id="qs" role="status" class="sm"></p></div></div></div></section>
<section class="nrs"><div class="w"><h2>같이 쓰는 회사용 홈</h2><div class="nr" style="grid-template-columns:repeat(auto-fit,minmax(230px,1fr))">{"".join(f'<a href="/{q}/"><b>{T[q]["n"]}</b><span>{T[q]["s"]}</span></a>' for q in near)}</div><p class="ac"><a class="b o" href="/pro/">회사용 앱 300 모두 보기</a></p></div></section>
<section class="fq" id="faq"><div class="w"><h2>자주 묻는 것</h2>{"".join(f"<details><summary>{E(a)}</summary><p>{E(b)}</p></details>" for a,b in x['q2'])}</div></section>'''
    page(k,x['n'],x['e'],x['s'],x['c'],x['h'],x['q'],x['D'],main,f'<script>var HOME={J([x["n"]+" 회사 맞춤판",won(v)])}</script><script src="/trend/base.js?v={V}" defer></script><script src="/pro/hi.js?v={V}" defer></script><script src="/{k}/a.js?v={V}" defer></script>',x['q2'],[('/pro/','회사용 앱 300'),('#how','순서'),('#price','회사 맞춤판'),('#faq','묻고 답하기')]);post(k,x)
    open(f'{R}/{k}/a.js','w',encoding='utf8').write(rd(f'{d}/{k}.js'));open(f'{R}/{k}/mark.svg','w',encoding='utf8').write(x['m'])
c=('#1a1f2b','#2f4b7c','#eef1f6','#ffb000');mk=M('<path d="M6 58V44h10v14zM20 58V34h10v24zM34 58V22h10v36z" fill="#1a1f2b"/><path d="M48 58V8h10v50z" fill="#ffb000"/>')
GR=[('공장','만들고, 재고, 납품하는 회사',[('duedate','약속한 날을 자꾸 넘긴다'),('driftwatch','불량이 나온 뒤에야 안다'),('spare','부품이 없어 기계가 선다'),('machsound','기계 소리가 전과 다르다'),('cutplan','버리는 자재가 아깝다'),('craftsman','기술자가 곧 그만둔다'),('supplyrisk','거래처 한 곳에 매여 있다')]),
('공사와 계약','현장과 서류로 다투기 싫은 회사',[('proofbox','추가 공사비를 못 받았다'),('redline','계약서가 말없이 바뀌었다')]),
('손님 창구','손님이 줄 서는 병원, 민원실, 매장',[('waitline','기다리다 그냥 가는 손님이 있다')])]
assert sorted(k for g in GR for k,_ in g[2])==sorted(T)
card=lambda k,q:f'<a href="/{k}/"><i style="background:{T[k]["c"][2]};padding:12px">{T[k]["m"]}</i><span style="color:inherit"><b>{q}</b><span>{T[k]["n"]}, {T[k]["s"]}</span></span><em>{won(price(T[k])[0])}</em></a>'
rows=''.join(f'<div class="grp" id="g{i}"><h2>{a}</h2><p>{b}</p><div class="gd" data-no-art>{"".join(card(k,q) for k,q in c)}</div></div>' for i,(a,b,c) in enumerate(GR,1))
# 회사용 앱 300(2026-12-31 대표 지시로 이름 바꿈): 이미 열려 있는 회사 실무 200, 건설 현장 50, 제조 공장 50 을 앱 목록에서 그대로 읽는다. 300이 안 되면 멈춘다
AG={g[0]:g[2] for g in json.load(open(R+'/global/all-apps.json',encoding='utf8'))['g']}
AP=[('회사 실무','돈, 세금, 직원, 거래, 손님',AG['회사 실무']),('건설 현장','철근콘크리트, 방수, 타일, 전기, 배관',AG['건설 현장']),('제조 공장','정밀 가공, 용접, 사출, 도금, 판금',AG['제조 공장'])]
AN=len({x[2] for g in AP for x in g[2]});assert AN==300,AN
apps=f'''<section id="apps"><div class="w"><h2>앱 {AN}개를 바로 열어 보세요</h2><p>{", ".join(f"{a} {len(l)}개" for a,_,l in AP)}입니다. 설치하지 않고 휴대폰과 컴퓨터에서 엽니다.</p><label class="af">찾는 일<input id="af" type="search" maxlength="30" placeholder="예: 재고, 철근, 견적" autocomplete="off"></label><p id="an" role="status"></p>{"".join(f'<details class="ag"><summary><b>{a} {len(l)}</b><span>{b}</span></summary><ul>'+"".join(f'<li><a href="{x[2]}" title="{E(x[1])}">{E(x[0])}</a></li>' for x in l)+"</ul></details>" for a,b,l in AP)}</div></section>'''
AJ="""<script>(function(){var f=document.getElementById('af'),n=document.getElementById('an'),D=[].slice.call(document.querySelectorAll('.ag')),L=[].slice.call(document.querySelectorAll('.ag li'));L.forEach(function(l){var a=l.firstChild;l._t=(a.textContent+' '+a.title).replace(/\\s/g,'')});f.addEventListener('input',function(){var q=f.value.replace(/\\s/g,''),c=0;L.forEach(function(l){var o=!q||l._t.indexOf(q)>=0;l.hidden=!o;if(o)c++});D.forEach(function(d){var o=!!d.querySelector('li:not([hidden])');d.hidden=!o;d.open=!!q&&o});n.textContent=q?(c?c+'개를 찾았습니다.':'맞는 앱이 없습니다. 다른 말로 찾아보시거나 아래에 적어 보내 주세요.'):''})})()</script>"""
main=f'''<div class="w tl"><div class="pan one"><div><p style="margin-bottom:28px">가장 어려운 문제 열 가지부터 골랐습니다. 누르면 <b>무료 도구</b>가 바로 열립니다. 적힌 값은 우리 회사에 맞춰 드리는 맞춤판 값이고 부가세가 들어 있습니다.</p>{rows}</div></div></div>
{apps}<section class="how" id="how"><div class="w"><h2>맡기는 순서</h2><ol class="st"><li><h3>무료 도구로 먼저</h3><p>우리 숫자를 넣어 쓸 만한지 직접 확인합니다.</p></li><li><h3>견적서와 계약서</h3><p>받는 것, 받지 않는 것, 날짜를 글로 정하고 시작합니다.</p></li><li><h3>확인한 뒤 마지막 돈</h3><p>모두 받아 써 보고 나서 남은 값을 냅니다.</p></li></ol></div></section>
<section id="ask" class="fq"><div class="w"><h2>무엇이 맞는지 모르겠으면</h2><p>걱정되는 일을 적어 보내 주세요. 맞는 도구를 골라 답해 드립니다. 맞는 것이 없으면 없다고 말씀드립니다. 전화는 02-783-3114입니다.</p><div class="ask"><div><label>회사 이름<input id="q1" maxlength="60" autocomplete="organization"></label><label>하는 일<input id="q2" maxlength="80"></label><label>지금 가장 급한 것<input id="q3" maxlength="120"></label><label>관심 있는 것<select id="q4"><option>맞는 것을 골라 주세요</option>{"".join(f"<option>{T[k]['n']}</option>" for g in GR for k,_ in g[2])}</select></label></div><div><label>보낼 글<textarea id="qa" rows="11" readonly></textarea></label><p class="ac"><button type="button" class="b" id="qc">글 복사하기</button><a class="b o" id="qm" href="mailto:news@dailypress.co.kr">메일로 보내기</a></p><p id="qs" role="status" class="sm"></p></div></div></div></section>'''
page('pro','회사용 앱 300','300 APPS FOR COMPANIES','현장의 어려운 문제를 셈으로 풀기',c,'우리 회사는<br>무엇이 걱정입니까','걱정되는 일을 고르면 그 일을 셈해 주는 도구가 열립니다. 먼저 무료로 써 보세요.</p><p class="ac"><a class="b" href="#apps">앱 300개 바로 보기</a>','기계 소리 견주기부터 공급 끊김 모의시험까지, 회사 실무와 건설 현장, 제조 공장에서 쓰는 앱 300개와 회사 맞춤판 값을 한눈에 보여 드립니다.',main,f'{AJ}<script>var HOME={J(["회사용 앱 300","회사 맞춤판"])}</script><script src="/trend/base.js?v={V}" defer></script><script src="/pro/hi.js?v={V}" defer></script>',[],[('#g1','공장'),('#g2','공사와 계약'),('#g3','손님 창구'),('#apps','앱 300'),('#ask','문의')]);post('pro');open(R+'/pro/mark.svg','w',encoding='utf8').write(mk)
if '--og' in sys.argv:
    from playwright.sync_api import sync_playwright
    a=src.index("    with sync_playwright()");e=src.index("print(len(T)");AL=[(k,x['n'],x['h'],x['c'],x['m']) for k,x in T.items()]+[('pro','회사용 앱 300','우리 회사는<br>무엇이 걱정입니까',c,mk)]
    exec('if 1:\n'+src[a:e])
print(len(T),'홈',[price(x)[0] for x in T.values()])
