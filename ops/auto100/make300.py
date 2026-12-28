"""자동화 300 페이지 생성기 — car9 본보기 구조로 한 페이지를 만든다. 사용: python3 ops/auto100/make300.py <slug>"""
import json, sys, os, html
P = {}

CSS = open(os.path.join(os.path.dirname(__file__), '..', '..', 'car9', 'index.html'), encoding='utf-8').read().split('<style>')[1].split('</style>')[0]

P['car10'] = dict(
 name='계약·인도 체크', en='CONTRACT CHECK', grp='GIP 신차 구매 지원 · 구매자 편', ink='#14213D', ac='#D9480F',
 title='계약·인도 체크 — 신차 계약서 대조와 인도 전 점검표',
 desc='신차 계약서를 견적서와 맞춰 보고, 차를 받기 전 점검표로 하자를 확인합니다. 교환·환불(자동차관리법) 요건 안내까지. 신차만 다룹니다.',
 tag='신차 전용 · 계약부터 인도까지', h1='도장 찍기 전, 차 받기 전<br>마지막 두 번 확인',
 lead='견적서와 계약서의 총액이 다르면 서명 전에 바로잡아야 하고, 차를 받는 날 발견한 흠은 그 자리에서 기록해야 합니다. 두 가지를 무료 도구로 먼저 해 보세요.',
 howsub='구매자에게서 정액 이용료만 받고, 딜러로부터 받는 돈은 없습니다.',
 cards=[('① 계약서 대조','견적과 같은지 확인',['최종 총액 차이 계산','끼워 넣은 용품·부가 상품 표시','교환·환불 조항 확인']),
        ('② 인도 전 점검','받는 날 그 자리에서',['외관·실내·서류 12가지','못 한 항목 목록으로','사진·기록 남기는 법']),
        ('③ 계약서 점검(예정)','전문가가 한 번 더',['계약서 사본 검토','고칠 문구 정리','법률 자문은 변호사 연결'])],
 tools='''<div class="tool"><h3>① 계약서·견적서 대조</h3><p class="note">받은 견적서와 계약서의 숫자를 넣으면 차이를 바로 보여 줍니다. 아래 값은 예시입니다.</p><div class="row"><div><label for="q">견적서 최종 총액(원)</label><input id="q" type="number" min="0" step="10000" value="52400000"></div><div><label for="c">계약서 차량 가격(원)</label><input id="c" type="number" min="0" step="10000" value="51800000"></div><div><label for="tk">계약서 탁송·등록 대행비(원)</label><input id="tk" type="number" min="0" step="10000" value="600000"></div><div><label for="ad">계약서에 추가된 용품·부가 상품(원)</label><input id="ad" type="number" min="0" step="10000" value="450000"></div></div><label for="lm">교환·환불(하자 재발 시) 조항</label><select id="lm"><option value="1">계약서에 있다</option><option value="0">계약서에 없다</option></select><div class="out" id="o1" aria-live="polite"></div></div><div class="tool"><h3>② 인도 전 점검표</h3><p class="note">차를 받는 날 하나씩 확인해 체크하세요. 처음에는 예시로 몇 개가 체크되어 있습니다.</p><div class="ck" id="cl"></div><div class="out" id="o2" aria-live="polite"></div></div>''',
 js=r'''var L=['차대번호(VIN)가 계약서·서류와 같다','주행거리가 탁송 거리 수준이다','외관 긁힘·찍힘·도장 얼룩이 없다','유리·램프에 금·습기가 없다','타이어 제조 시기·상태가 정상이다','실내 시트·내장재 오염·손상이 없다','계기판 경고등이 켜지지 않는다','에어컨·히터·전동 장치가 작동한다','계약한 옵션·용품이 실제로 달려 있다','보증서·사용설명서·예비 키를 받았다','임시운행 허가증 또는 등록 서류를 받았다','이상한 소리·냄새가 없다'];
$('cl').innerHTML=L.map(function(t,i){return '<label><input type="checkbox" id="k'+i+'"'+(i<4?' checked':'')+'>'+t+'</label>'}).join('');
function run(){var q=n('q'),c=n('c')+n('tk')+n('ad'),d=c-q,s='계약서 기준 총액: '+won(c)+'\n견적서 총액: '+won(q)+'\n차이: '+(d>0?'계약서가 '+won(d)+' 더 많음':d<0?'계약서가 '+won(-d)+' 적음':'같음');
if(d>0)s+='\n→ 늘어난 금액의 항목과 이유를 서명 전에 서면으로 받으세요.';if(n('ad')>0)s+='\n→ 추가 용품·부가 상품('+won(n('ad'))+')은 원하지 않으면 빼 달라고 요청할 수 있습니다.';
if($('lm').value==='0')s+='\n⚠ 교환·환불 조항이 없으면 하자 재발 때 중재 신청이 어려울 수 있습니다. 조항을 넣어 달라고 요청하세요.';$('o1').textContent=s+'\n※ 일반 정보이며 법률 자문이 아닙니다.';
var miss=L.filter(function(t,i){return !$('k'+i).checked});$('o2').textContent='확인 완료 '+(L.length-miss.length)+' / '+L.length+(miss.length?'\n\n아직 확인할 것\n- '+miss.join('\n- ')+'\n\n흠이 있으면 인수 확인서에 서명하기 전에 사진과 함께 기록하세요.':'\n\n모두 확인했습니다. 인수 확인서에 서명하세요.')}''',
 price=[('계약서 대조·인도 전 점검표(이 페이지 도구)','무료'),('신차 계약서 점검(전문가 1회)','29,000원'),('신차 패키지(AI 신차 흥정 + 견적서 해부기 + 계약·인도 체크)','89,000원')],
 link=('헬로법에서 계약 서식과 법률 상담 연결을','GIP 헬로법에서 계약 관련 서식을 보고, 분쟁이 생기면 변호사 상담으로 이어 가세요.','https://www.gipax.kr/hellawyer/','헬로법 바로 가기'),
 faq=[('차를 받은 뒤 같은 고장이 반복되면 어떻게 하나요?','자동차관리법에 따라 인도 후 1년·주행 2만km 이내 신차에서 하자가 반복되면 국토교통부 자동차안전·하자심의위원회에 교환·환불 중재를 신청할 수 있습니다. 세부 요건은 찾기쉬운 생활법령정보에서 확인하세요.'),
      ('계약서 점검이 법률 자문인가요?','아닙니다. 견적과 다른 숫자, 빠진 조항을 표시해 드리는 정리 서비스이며, 법률 자문이 필요하면 변호사를 연결해 드립니다.'),
      ('계약서 점검 비용은 언제 내나요?','지금은 결제를 받지 않고 상담 신청만 받습니다. 요금은 결제 오픈 후 확정합니다.'),
      ('중고차 계약도 봐 주나요?','아닙니다. 신차만 다룹니다.')],
 foot='신차만 다룹니다(중고차 매매·알선·시세 판정·점검은 하지 않습니다). 딜러·판매사로부터 수수료나 리베이트를 받지 않습니다. 할부·리스는 비교 정보만 드리며 대출이나 금융 상품을 알선하지 않습니다. 표시 내용은 일반 정보이며 차 값 절감액을 보장하지 않습니다. 법률 자문이 아니며 법률 사무를 대리하지 않습니다.',
 sw_cat='money', kw='신차 계약서 인도 점검 하자 교환 환불 레몬법 인수 확인 탁송', d='신차 계약서와 견적서 대조, 인도 전 하자 점검표', free='계약서 대조·인도 전 점검표', paid=('신차 계약서 점검','29,000원(예정)'),
 mark='<path d="M54 30H150L186 66V206H54Z" fill="#fff" stroke="#14213D" stroke-width="12" stroke-linejoin="round"/><path d="M80 82H150M80 110H150M80 138H120" stroke="#94A3B8" stroke-width="10" stroke-linecap="round"/><circle cx="160" cy="168" r="38" fill="#D9480F"/><path d="M142 168L156 182L180 154" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>',
)

P['hire-bot'] = dict(
 name='채용 1차 응대 봇', en='HIRE BOT', grp='GIP AI 업무 자동화 · 작은 회사 채용', ink='#123B36', ac='#0F8B6C',
 title='채용 1차 응대 봇 — 지원자 문의 자동 답변과 면접 질문 점검',
 desc='작은 회사 채용 담당자를 위해 지원자 문의에 바로 쓸 답변과 면접 안내 문자를 만들고, 묻지 말아야 할 면접 질문을 걸러 줍니다.',
 tag='AI 업무 자동화 · 채용', h1='지원자 문의 답장,<br>같은 말 반복은 이제 그만',
 lead='근무 시간·급여·면접 일정처럼 매번 같은 질문에 답하느라 일이 밀린다면, 회사 정보를 한 번 넣고 답변을 바로 꺼내 쓰세요. 면접 질문이 채용 관련 법에 맞는지도 점검합니다.',
 howsub='합격·불합격 판단은 하지 않습니다. 답변과 안내를 준비해 드리고, 결정은 회사가 합니다.',
 cards=[('① 문의 자동 답변','회사 정보 한 번 입력',['근무 시간·급여·근무지 답변','면접 일정 안내 문자','복사해 바로 보내기']),
        ('② 면접 질문 점검','묻지 말아야 할 질문',['키·체중·출신 지역','혼인·가족·재산','직무 중심 질문으로 바꾸기']),
        ('③ 응대 봇 운영(예정)','공고마다 자동 응대',['공고별 문답 묶음','면접 일정 회신 정리','지원자 정보는 회사만 보관'])],
 tools='''<div class="tool"><h3>① 지원자 문의 자동 답변</h3><p class="note">회사 정보를 넣고 지원자 질문을 고르면 보낼 답변이 만들어집니다. 아래 값은 예시입니다.</p><div class="row"><div><label for="co">회사 이름</label><input id="co" type="text" value="(회사명)"></div><div><label for="job">모집 직무</label><input id="job" type="text" value="매장 관리"></div><div><label for="hr">근무 시간</label><input id="hr" type="text" value="평일 09:00~18:00"></div><div><label for="pay">월 급여(만 원)</label><input id="pay" type="number" min="0" step="10" value="260"></div><div><label for="loc">근무지</label><input id="loc" type="text" value="서울 영등포구"></div><div><label for="iv">면접 가능 일시</label><input id="iv" type="text" value="다음 주 화·목 오후 2~5시"></div></div><label for="qq">지원자 질문</label><select id="qq"><option value="0">근무 시간이 어떻게 되나요?</option><option value="1">급여는 얼마인가요?</option><option value="2">근무지가 어디인가요?</option><option value="3">면접은 언제 보나요?</option><option value="4">서류 결과는 언제 알 수 있나요?</option></select><div class="out" id="o1" aria-live="polite"></div></div><div class="tool"><h3>② 면접 질문 점검</h3><p class="note">준비한 질문을 한 줄에 하나씩 적으면 직무와 관계없는 개인 정보를 묻는 질문을 표시합니다. 아래는 예시입니다.</p><label for="qs">면접 질문</label><textarea id="qs" rows="6">이전 직장에서 맡았던 일을 말씀해 주세요.
결혼은 하셨나요?
고향이 어디세요?
고객 불만을 해결한 경험이 있나요?</textarea><div class="out" id="o2" aria-live="polite"></div></div>''',
 js=r'''var BAD=[['키가','신체 조건'],['키는','신체 조건'],['체중','신체 조건'],['몸무게','신체 조건'],['용모','용모'],['고향','출신 지역'],['출신','출신 지역'],['결혼','혼인 여부'],['혼인','혼인 여부'],['애인','혼인 여부'],['자녀','가족 상황'],['부모','가족 직업·학력'],['형제','가족 상황'],['재산','재산'],['집이 자가','재산'],['종교','종교']];
function run(){var co=$('co').value||'(회사명)',A=['안녕하세요, '+co+' 채용 담당자입니다. '+$('job').value+' 직무 근무 시간은 '+$('hr').value+'입니다.','안녕하세요, '+co+' 채용 담당자입니다. '+$('job').value+' 직무 급여는 월 '+n('pay').toLocaleString('ko-KR')+'만 원(세전)이며 자세한 조건은 면접 때 안내드립니다.','안녕하세요, '+co+' 채용 담당자입니다. 근무지는 '+$('loc').value+'입니다.','안녕하세요, '+co+' 채용 담당자입니다. 면접은 '+$('iv').value+' 중 편한 시간을 회신해 주시면 확정해 드립니다.','안녕하세요, '+co+' 채용 담당자입니다. 서류 결과는 검토가 끝나는 대로 합격·불합격 모두 문자로 알려 드립니다.'];
$('o1').textContent=A[+$('qq').value]+'\n\n※ 사람 담당자가 확인 후 보내세요.';
var ls=$('qs').value.split('\n').map(function(x){return x.trim()}).filter(Boolean),out=[],ok=0;ls.forEach(function(l){var hit=BAD.filter(function(b){return l.indexOf(b[0])>=0});if(hit.length)out.push('⚠ '+l+' → '+hit[0][1]+' 질문');else ok++});
$('o2').textContent='질문 '+ls.length+'개 중 괜찮은 질문 '+ok+'개'+(out.length?'\n\n'+out.join('\n')+'\n\n직무와 관계없는 신체 조건·출신 지역·혼인 여부·재산·가족 정보는 채용절차법상 요구하지 않아야 합니다. 경험·역량을 묻는 질문으로 바꾸세요.':'\n표시된 질문이 없습니다.')+'\n※ 일반 정보이며 노무 자문이 아닙니다.'}''',
 price=[('지원자 답변·면접 질문 점검(이 페이지 도구)','무료'),('공고 1건 응대 문답 묶음','10,000원'),('채용 응대 봇 운영(1개월 이용권)','29,000원')],
 link=('경력 이음에서 경력 많은 전문가도 함께 찾기','GIP 경력 이음에서 전문직 출신 시니어 전문가에게 자문·프로젝트를 요청할 수 있습니다.','https://www.gipax.kr/seniorpro/','경력 이음 바로 가기'),
 faq=[('봇이 합격·불합격을 정하나요?','아닙니다. 답변과 안내 문구만 준비합니다. 채용 결정은 회사가 합니다.'),
      ('지원자 개인정보는 어디에 저장되나요?','이 페이지 도구는 입력 내용을 이 기기에서만 처리하고 어디에도 보내지 않습니다. 지원자 정보는 회사가 직접 보관하세요.'),
      ('면접 질문 점검이 노무 자문인가요?','아닙니다. 흔히 문제 되는 질문을 표시하는 일반 정보입니다. 구체적인 판단은 노무사와 확인하세요.'),
      ('이용권 비용은 언제 내나요?','지금은 결제를 받지 않고 상담 신청만 받습니다. 요금은 결제 오픈 후 확정합니다.')],
 foot='채용 결정·노무 신고를 대리하지 않습니다(자료 정리·문구 작성 지원과 전문가 연결까지). 표시 내용은 일반 정보이며 채용 성과를 보장하지 않습니다.',
 sw_cat='ai', kw='채용 지원자 문의 답변 면접 일정 안내 문자 면접 질문 채용절차법 작은 회사', d='지원자 문의 자동 답변과 면접 질문 점검', free='지원자 답변·면접 질문 점검', paid=('공고 1건 응대 문답 묶음','10,000원(예정)'),
 mark='<rect x="40" y="52" width="140" height="104" rx="26" fill="#0F8B6C"/><path d="M80 156L70 190L112 156Z" fill="#0F8B6C"/><circle cx="84" cy="104" r="10" fill="#fff"/><circle cx="136" cy="104" r="10" fill="#fff"/><circle cx="178" cy="170" r="30" fill="#FFD166" stroke="#123B36" stroke-width="8"/><path d="M164 170L174 180L192 160" fill="none" stroke="#123B36" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
)

P['quote-compare'] = dict(
 name='구매·견적 비교 에이전트', en='QUOTE COMPARE', grp='GIP AI 업무 자동화 · 구매 담당', ink='#1F2A44', ac='#C2410C',
 title='구매·견적 비교 에이전트 — 납품 업체 견적을 총액으로 비교',
 desc='납품 업체 세 곳의 견적을 단가·배송비·납기·결제 조건까지 넣어 총액으로 비교하고, 같은 조건의 견적 요청서를 바로 만듭니다.',
 tag='AI 업무 자동화 · 구매', h1='단가만 보면 놓칩니다,<br>견적은 총액으로 비교',
 lead='단가가 싸도 배송비·납기·결제 조건까지 합치면 순위가 바뀝니다. 업체 세 곳 견적을 한 표에 넣고, 다음 견적은 모두 같은 조건으로 받으세요.',
 howsub='특정 업체를 추천·알선하지 않고, 업체로부터 받는 돈도 없습니다.',
 cards=[('① 총액 비교','한 표에 세 곳',['단가×수량+배송비','납기·결제 조건 함께','가장 낮은 총액 표시']),
        ('② 같은 조건 요청서','비교되는 견적 받기',['품목·규격·수량 고정','납기·납품지 명시','유효 기간 요청']),
        ('③ 비교 에이전트(예정)','매달 자동으로',['정기 구매 품목 등록','업체 회신 정리','비교표 자동 갱신'])],
 tools='''<div class="tool"><h3>① 견적 3곳 총액 비교</h3><p class="note">업체별 숫자를 넣으면 총액과 순위가 나옵니다. 아래 값은 예시입니다.</p><label for="qn">구매 수량(개)</label><input id="qn" type="number" min="0" step="1" value="200"><div class="row"><div><label for="a1">A사 단가(원)</label><input id="a1" type="number" min="0" step="10" value="4800"></div><div><label for="b1">A사 배송비(원)</label><input id="b1" type="number" min="0" step="1000" value="60000"></div><div><label for="a2">B사 단가(원)</label><input id="a2" type="number" min="0" step="10" value="4950"></div><div><label for="b2">B사 배송비(원)</label><input id="b2" type="number" min="0" step="1000" value="0"></div><div><label for="a3">C사 단가(원)</label><input id="a3" type="number" min="0" step="10" value="4700"></div><div><label for="b3">C사 배송비(원)</label><input id="b3" type="number" min="0" step="1000" value="90000"></div><div><label for="d1">A사 납기(일)</label><input id="d1" type="number" min="0" step="1" value="7"></div><div><label for="d2">B사 납기(일)</label><input id="d2" type="number" min="0" step="1" value="3"></div><div><label for="d3">C사 납기(일)</label><input id="d3" type="number" min="0" step="1" value="14"></div><div><label for="vat">견적 금액 기준</label><select id="vat"><option value="0">부가세 포함</option><option value="1">부가세 별도</option></select></div></div><div class="out" id="o1" aria-live="polite"></div></div><div class="tool"><h3>② 같은 조건 견적 요청서</h3><p class="note">빈칸을 채우면 업체에 보낼 요청서가 만들어집니다. 아래 값은 예시입니다.</p><label for="it">품목·규격</label><input id="it" type="text" value="A4 복사용지 80g, 2,500매 박스"><div class="row"><div><label for="rq">수량</label><input id="rq" type="number" min="0" step="1" value="200"></div><div><label for="dd">희망 납기</label><input id="dd" type="text" value="발주 후 7일 이내"></div><div><label for="pl">납품지</label><input id="pl" type="text" value="본사 창고"></div><div><label for="pm">결제 조건</label><select id="pm"><option>납품 후 30일 이내</option><option>납품 즉시</option><option>월말 마감 후 지급</option></select></div></div><div class="out" id="o2" aria-live="polite"></div></div>''',
 js=r'''function run(){var q=n('qn'),f=$('vat').value==='1'?1.1:1,R=['A','B','C'].map(function(k,i){return {k:k+'사',t:(n('a'+(i+1))*q+n('b'+(i+1)))*f,d:n('d'+(i+1))}});
var s=R.map(function(r){return r.k+': 총액 '+won(r.t)+' · 납기 '+r.d+'일'}).join('\n'),lo=R.slice().sort(function(a,b){return a.t-b.t})[0],fa=R.slice().sort(function(a,b){return a.d-b.d})[0],hi=R.slice().sort(function(a,b){return b.t-a.t})[0];
s+='\n\n총액이 가장 낮은 곳: '+lo.k+'\n납기가 가장 빠른 곳: '+fa.k+'\n가장 높은 곳과의 차이: '+won(hi.t-lo.t);if(lo.k!==fa.k)s+='\n→ 총액과 납기 중 무엇이 더 중요한지 정해 고르세요.';$('o1').textContent=s+(f>1?'\n(부가세 10% 포함해 계산)':'')+'\n※ 품질·보증·반품 조건은 따로 확인하세요.';
$('o2').textContent='[견적 요청]\n품목·규격: '+$('it').value+'\n수량: '+Math.round(n('rq')).toLocaleString('ko-KR')+'\n희망 납기: '+$('dd').value+'\n납품지: '+$('pl').value+'\n결제 조건: '+$('pm').value+'\n\n요청 사항\n1) 부가세·배송비를 포함한 최종 총액\n2) 견적 유효 기간\n3) 불량·반품 처리 기준\n※ 여러 업체에 같은 내용으로 요청합니다.'}''',
 price=[('견적 총액 비교·요청서(이 페이지 도구)','무료'),('맞춤 비교표(품목 1건)','10,000원'),('견적 비교 에이전트(1개월 이용권)','29,000원')],
 link=('조달도움에서 공공 입찰도 함께 준비','공공기관에 납품하려면 GIP 조달도움에서 나라장터 공고 읽기와 입찰 준비도를 무료로 진단하세요.','https://www.gipax.kr/jodal/','조달도움 바로 가기'),
 faq=[('가장 싼 업체를 골라 주나요?','총액·납기를 비교해 보여 드릴 뿐, 특정 업체를 추천하거나 알선하지 않습니다. 품질·보증 조건까지 보고 직접 고르세요.'),
      ('업체로부터 수수료를 받나요?','아닙니다. 업체로부터 받는 돈이 없고 이용하는 회사에서만 이용료를 받을 예정입니다.'),
      ('얼마나 아낄 수 있나요?','품목과 시장 상황에 따라 다르며 절감액을 보장하지 않습니다.'),
      ('이용권 비용은 언제 내나요?','지금은 결제를 받지 않고 상담 신청만 받습니다. 요금은 결제 오픈 후 확정합니다.')],
 foot='특정 업체를 추천·알선하지 않으며 업체로부터 수수료를 받지 않습니다. 표시 내용은 일반 정보이며 구매 비용 절감액을 보장하지 않습니다.',
 sw_cat='ai', kw='견적 비교 구매 납품 업체 단가 배송비 납기 견적 요청서 구매 담당', d='납품 업체 견적을 총액·납기로 비교하고 요청서 만들기', free='견적 총액 비교·요청서', paid=('맞춤 비교표(품목 1건)','10,000원(예정)'),
 mark='<rect x="36" y="120" width="40" height="70" rx="8" fill="#94A3B8"/><rect x="96" y="80" width="40" height="110" rx="8" fill="#C2410C"/><rect x="156" y="100" width="40" height="90" rx="8" fill="#94A3B8"/><path d="M30 204H206" stroke="#1F2A44" stroke-width="10" stroke-linecap="round"/><path d="M104 52L116 64L140 38" fill="none" stroke="#1F2A44" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
)

def build(slug):
  c = P[slug]; U = f'https://www.gipax.kr/{slug}/'; e = html.escape
  css = CSS.replace('#14213D', c['ink']).replace('#D9480F', c['ac']).replace('#24365f', c['ink'])
  ld1 = {"@context": "https://schema.org", "@type": "WebApplication", "name": c['name'], "url": U, "applicationCategory": "BusinessApplication", "operatingSystem": "Web", "description": c['desc'], "publisher": {"@type": "Organization", "name": "지팍스(GIPAX)", "telephone": "02-783-3114"}}
  ld2 = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c['faq']]}
  cards = ''.join(f'<article class="card"><div class="k">{k}</div><h3>{h}</h3><ul>' + ''.join(f'<li>{x}</li>' for x in li) + '</ul></article>' for k, h, li in c['cards'])
  rows = ''.join(f'<tr><td>{a}</td><td>{b}</td><td><a class="btn" href="tel:02-783-3114">상담 신청</a></td></tr>' for a, b in c['price'])
  faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in c['faq'])
  lk = c['link']
  return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(c['title'])}</title>
<link rel="icon" type="image/svg+xml" href="/{slug}/mark.svg?v=1"><link rel="icon" type="image/png" sizes="192x192" href="/{slug}/mark-192.png?v=1"><link rel="apple-touch-icon" href="/{slug}/mark-192.png?v=1">
<meta name="description" content="{e(c['desc'])}">
<link rel="canonical" href="{U}">
<meta name="theme-color" content="{c['ink']}">
<link rel="manifest" href="/app/manifest.webmanifest">
<meta property="og:title" content="{e(c['title'])}">
<meta property="og:description" content="{e(c['desc'])}">
<meta property="og:url" content="{U}">
<meta property="og:type" content="website">
<meta property="og:image" content="{U}mark-og.png?v=1">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld1, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(ld2, ensure_ascii=False)}</script>
<style>{css}</style>
</head>
<body>
<header class="top"><div class="w">
<a class="logo" href="{U}" style="display:inline-flex;align-items:center;gap:10px"><img src="/{slug}/mark.svg?v=1" alt="" width="46" height="46" style="flex:none;width:46px;height:46px;"><span>{c['name']}<small>{c['grp']}</small></span></a>
<nav aria-label="이 페이지 메뉴"><a href="#how">하는 일</a><a href="#free">무료 상품</a><a href="#price">요금</a><a href="https://www.gipax.kr/app/">GIP 슈퍼앱</a></nav>
</div></header>
<main>
<div class="hero"><div class="w">
<span class="tag">{c['tag']}</span>
<h1>{c['h1']}</h1>
<p>{c['lead']}</p>
<a class="btn p" href="#free">무료로 먼저 해 보기</a><a class="btn o" href="#price">요금 보기</a>
</div></div>

<section id="how"><div class="w">
<h2>이렇게 돕습니다</h2><p class="sub">{c['howsub']}</p>
<div class="grid">
{cards}
</div></div></section>

<section id="free"><div class="w">
<h2>무료 상품 2가지</h2><p class="sub">가입 없이 바로 써 보세요. 입력한 내용은 이 기기에서만 계산되고 어디에도 보내지 않습니다. 처음 보이는 숫자는 예시 값입니다.</p>
<div class="grid">
{c['tools']}
</div></div></section>

<section id="price"><div class="w">
<h2>요금(예정)</h2><p class="sub">모두 예정 가격이며 결제 오픈 후 확정합니다. 지금은 결제를 받지 않고 상담 신청만 받습니다.</p>
<table><thead><tr><th>상품</th><th>예정 요금</th><th>신청</th></tr></thead><tbody>
{rows}
</tbody></table>
<p class="note">가격은 부가세 포함 예정가입니다. 상담 <a href="tel:02-783-3114">02-783-3114</a></p>
</div></section>

<section id="link"><div class="w">
<div class="link"><h2>{lk[0]}</h2><p>{lk[1]}</p><a class="btn p" href="{lk[2]}" target="_blank" rel="noopener">{lk[3]}</a></div>
</div></section>

<section id="faq"><div class="w">
<h2>자주 묻는 질문</h2>
{faq}
</div></section>
</main>
<footer><div class="w">
<p>{c['name']} · {c['grp'].split(' · ')[0]} · 판매·운영 지팍스(GIPAX, 대표 조광진, 사업자등록번호 882-01-04477 · 통신판매업 신고번호 제2026-서울강남-07366호) · 대표전화 <a href="tel:02-783-3114">02-783-3114</a> · <a href="mailto:news@dailypress.co.kr">news@dailypress.co.kr</a></p>
<p><a href="https://www.gipax.kr/#privacy">개인정보처리방침</a> · <a href="https://www.gipax.kr/#terms">이용약관</a> · <a href="https://globalinvestpartner.com/">GIP 지주</a> · <a href="https://www.gipax.kr/app/">GIP 슈퍼앱</a></p>
<p>{c['foot']}</p>
</div></footer>
<script>
(function(){{
function $(i){{return document.getElementById(i)}}
function n(i){{var v=parseFloat($(i).value);return isFinite(v)&&v>0?v:0}}
function won(x){{return Math.round(x).toLocaleString('ko-KR')+'원'}}
{c['js']}
document.querySelectorAll('#free input,#free select,#free textarea').forEach(function(e){{e.addEventListener('input',run);e.addEventListener('change',run)}});run();
}})();
</script>
<script src="https://baroapp.kr/shared/gip-shared.js?v=50" defer></script>
<script src="/pay/gpx-member.js" data-home="{slug}" defer></script></body>
</html>
'''

def mark_svg(slug):
  c = P[slug]
  return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240" role="img" aria-label="{c["name"]} 마크"><title>{c["name"]} · {c["en"]}</title><rect width="240" height="240" rx="52" fill="#fff"/>{c["mark"]}</svg>'

if __name__ == '__main__':
  root = os.path.join(os.path.dirname(__file__), '..', '..')
  for slug in sys.argv[1:]:
    d = os.path.join(root, slug); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(build(slug))
    open(os.path.join(d, 'mark.svg'), 'w', encoding='utf-8').write(mark_svg(slug))
    print('made', slug)
