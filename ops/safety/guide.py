"""안전도움 안전 가이드 — 꿀팁 20 · 작은 회사 대응 수칙 10 · 안전도움이 다르게 돕는 12가지 · 사고 유형별 대응책 100.
법령 기준: 중대재해처벌법·같은 법 시행령 제4조, 산업안전보건법, 산업안전보건기준에 관한 규칙, 사업장 위험성평가 고시(2026-12 확인).
"""
import html, json
E = html.escape

TIPS = [
 ('인원부터 정확히 세세요', '상시근로자는 정규직·계약직·단시간 근로자를 합해 셉니다. 본사와 지점을 합쳐 5명이 넘으면 중대재해처벌법 대상입니다.'),
 ('위험성평가 하나로 여러 의무를 채우세요', '위험성평가를 제대로 하고 반기마다 점검하면 시행령 제4조의 ‘유해·위험요인 확인·개선’ 의무를 이행한 것으로 봅니다.'),
 ('경영방침은 한 장이면 됩니다', '“우리 회사는 이렇게 안전을 지킨다”를 쉬운 말로 적고 대표가 서명해 게시하세요. 직원이 볼 수 있어야 의미가 있습니다.'),
 ('안전 예산은 금액보다 ‘쓴 기록’', '보호구·방호장치·교육에 쓸 돈을 정하고, 실제로 쓴 영수증과 사진을 같은 폴더에 모으세요.'),
 ('매일 5분 TBM이 가장 싼 안전 투자', '작업 전에 오늘 위험한 일 하나와 막는 방법 하나를 말하고 서명받으세요. 쌓이면 그대로 의견 청취와 교육 기록이 됩니다.'),
 ('직원 의견은 받은 날짜와 처리 결과까지', '건의함·단체 대화방·종이 무엇이든 좋습니다. 무엇을 듣고 어떻게 고쳤는지 남겨야 반기 점검 때 보여 줄 수 있습니다.'),
 ('반기 점검일을 달력에 고정하세요', '1월·7월처럼 날짜를 정해 9대 조치를 한 번에 점검하면 빠뜨리는 항목이 줄어듭니다.'),
 ('3대 사고부터 막으세요', '작은 사업장 사망사고는 떨어짐·끼임·부딪힘이 큰 비중을 차지합니다. 위험성평가도 이 셋부터 시작하세요.'),
 ('정비할 때는 반드시 전원 차단과 잠금 표시', '기계 끼임 사고는 “잠깐 손만 넣었다가” 일어납니다. 전원을 끄고 열쇠·표지로 다시 켜지지 않게 하세요.'),
 ('높이 2m가 넘으면 발판·난간·안전대', '사다리 대신 작업발판을 쓰고, 끝부분에는 안전난간을, 어쩔 수 없을 때는 안전대를 걸 곳부터 만드세요.'),
 ('지게차와 사람의 길을 나누세요', '바닥 선과 칸막이로 통로를 나누고, 후방 경보·안전띠를 확인하세요. 무자격 운전은 금지입니다.'),
 ('밀폐공간은 들어가기 전에 측정', '맨홀·탱크·정화조는 산소·유해가스를 재고 환기한 뒤 감시인을 두고 들어갑니다. 구하러 들어가다 함께 쓰러지는 사고가 많습니다.'),
 ('화학제품은 MSDS를 게시하고 교육', '세척제·도료·접착제도 해당됩니다. 물질안전보건자료를 작업장에 두고, 보호구와 환기 방법을 알려 주세요.'),
 ('외국인 직원에게는 그 나라 말로', '안전 수칙과 TBM 내용을 직원의 언어로 전하고, 그림 표지를 함께 쓰세요. 이해했다는 서명도 받습니다.'),
 ('새로 온 사람과 일이 바뀐 사람을 챙기세요', '사고는 입사 초기와 작업이 바뀐 직후에 몰립니다. 채용 시 교육과 작업 변경 교육을 꼭 하고 기록하세요.'),
 ('일을 맡길 때는 업체의 안전 능력도 보세요', '도급·용역 업체를 고를 때 안전관리 능력을 평가하고, 우리 사업장에서 일하는 협력업체 직원도 위험 안내를 받게 하세요.'),
 ('비상 연락망은 벽에 붙여 두세요', '119·병원·대표·관할 고용노동관서 번호를 한 장에 적어 게시하고, 반기마다 대피 훈련을 한 번 해 보세요.'),
 ('기록은 한곳에, 날짜와 함께', '위험성평가·교육·점검·TBM 기록을 날짜순으로 모으세요. 위험성평가 기록은 3년간 보존해야 합니다.'),
 ('공공 무료 지원을 먼저 쓰세요', '안전보건공단의 소규모 사업장 컨설팅, 산업안전대진단 자가진단, 클린사업장 조성지원 같은 공공 지원을 먼저 확인하세요.'),
 ('대표가 직접 한 번 둘러보세요', '대표가 정기적으로 현장을 돌고 고칠 점을 지시한 기록은 경영책임자가 의무를 챙겼다는 가장 분명한 흔적이 됩니다.'),
]

RULES = [
 ('안전 담당자가 따로 없다', '대표나 현장 책임자 한 명을 안전 담당으로 정하고, 할 일 목록과 쓸 시간을 문서로 주세요. 제조업 등 일부 업종 20~49명 사업장은 안전보건관리담당자를 두어야 합니다.'),
 ('위험성평가를 해 본 적이 없다', '업종 예시에서 시작해 우리 현장 작업을 하나씩 적으세요. 처음 평가 뒤에는 매년 정기평가, 기계·작업이 바뀌면 수시평가를 합니다.'),
 ('직원 참여 기록이 없다', '2026년부터 위험성평가에 근로자 참여와 결과 공유가 더 엄격해졌습니다. 평가 회의에 직원을 부르고 결과를 게시·서명으로 남기세요.'),
 ('교육할 시간과 강사가 없다', '정기교육은 공단 온라인 교육과 사내 TBM 기록을 함께 활용하고, 교육 일지에 시간·내용·서명을 남기세요.'),
 ('협력업체·용역에 일을 많이 맡긴다', '맡기기 전 안전 능력 평가표를 받고, 함께 일하는 날은 위험 정보를 알려 주고 합동 점검한 기록을 남기세요.'),
 ('외국인·고령 직원이 많다', '모국어 안내와 그림 표지, 무리한 중량 작업 줄이기, 짝 지어 일하기를 기본 수칙으로 정하세요.'),
 ('기계·설비가 오래됐다', '방호장치 상태를 먼저 점검하고, 고칠 때까지 해당 작업을 멈추거나 사람을 바꾸는 임시 조치를 기록하세요.'),
 ('사고 나면 무엇부터 할지 모른다', '구호 → 작업 중지 → 현장 보존 → 보고 순서를 매뉴얼 한 장으로 만들고 반기마다 훈련하세요. 사망 등 중대재해는 지체 없이 관할 고용노동관서에 보고합니다.'),
 ('서류가 흩어져 있다', '9대 조치 항목별 폴더를 만들고 같은 이름 규칙으로 저장하세요. 반기 점검 때 폴더만 열면 이행 상태가 보입니다.'),
 ('법이 자주 바뀐다', '2026년 10월 국회를 통과한 산업안전보건법 개정(반복 사망사고 과징금, 작업중지 범위 확대 등)처럼 기준이 계속 바뀝니다. 시행일과 세부 기준은 고용노동부 발표로 확인하세요.'),
]

DIFF = [
 ('1분 적용 진단', '직원 수·업종·사업 형태만 넣으면 대상 여부와 첫 할 일을 바로 보여 줍니다.', '#top'),
 ('9대 조치 점수와 빈칸 목록', '시행령 제4조 9가지를 ‘했다·일부·안 했다’로 눌러 18점 만점 점수와 채워야 할 항목을 바로 봅니다.', '#duty'),
 ('반기 점검을 달력에', '반기 점검 일정을 달력 파일로 받아 휴대폰 일정에 넣습니다.', '#duty'),
 ('업종별 위험 예시로 시작하는 위험성평가', '제조·음식점·건설·물류·사무실·서비스 예시를 불러와 우리 현장에 맞게 고칩니다. 3단계와 체크리스트 방식을 바꿔 쓸 수 있습니다.', '#risk'),
 ('발견부터 재확인까지 한 줄로', '위험마다 발견 → 조치 중 → 완료 → 재확인 상태와 기한을 붙여, 고쳤는지 끝까지 따라갑니다.', '#risk'),
 ('5개 언어 TBM 일지', '높은 위험 항목으로 오늘의 TBM을 만들고 한국어·영어·베트남어·중국어·태국어로 바로 바꿉니다.', '#tbm'),
 ('직원 의견이 바로 위험성평가로', '직원이 낸 의견을 눌러 위험성평가 표에 옮깁니다. 근로자 참여 기록이 자연스럽게 남습니다.', '#voice'),
 ('교육 시간 자동 계산', '업무 종류와 인원을 넣으면 반기·연간 교육 시간과 채용 시 교육 시간을 계산하고 일정 파일로 줍니다.', '#edu'),
 ('사고 대응 5단계 카드', '구호·작업 중지·현장 보존·보고·재발 방지 순서를 한 화면에 정리했습니다.', '#accident'),
 ('날짜가 찍히는 기록함', '진단·점검·평가·TBM을 저장하면 날짜와 함께 쌓이고, 파일로 내려받아 보관합니다.', '#log'),
 ('가입 없이, 우리 회사 정보는 내 기기에', '회원 가입 없이 쓰고, 입력한 내용은 쓰는 사람의 브라우저에만 저장됩니다.', '#log'),
 ('공공 무료 지원으로 바로 연결', '안전보건공단 컨설팅·자가진단·지원 사업으로 이어지는 길을 회사 조건에 맞춰 보여 줍니다.', '#support'),
]

CASES = {
 '떨어짐(추락)': [
  ('사다리 위에서 천장 작업', '이동식 작업대(말비계)로 바꾸고, 사다리를 쓸 때는 2인 1조로 아래에서 잡게 합니다.'),
  ('지붕 위 보수 작업', '채광창·썩은 슬레이트를 밟지 않도록 덮개와 안전망을 먼저 설치합니다.'),
  ('창고 선반 위 물건 꺼내기', '선반을 밟고 올라가지 않게 발판 사다리를 비치하고 높은 곳에는 가벼운 물건만 둡니다.'),
  ('개구부·맨홀 뚜껑이 열린 채 작업', '덮개를 고정하거나 난간·출입 금지 표지를 세웁니다.'),
  ('화물차 적재함 위 작업', '적재함에서 뛰어내리지 않도록 승강 발판을 쓰고 적재함 가장자리 작업을 줄입니다.'),
  ('간판·외벽 작업', '고소작업대를 쓰고 작업대 안에서도 안전대를 겁니다.'),
  ('계단에서 짐을 들고 이동', '양손이 묶이는 운반은 엘리베이터·대차로 바꾸고 계단 미끄럼 방지 테이프를 붙입니다.'),
  ('비계 위 작업', '작업발판을 빈틈없이 깔고 안전난간과 발끝막이판을 설치합니다.'),
  ('젖은 바닥에서 미끄러짐', '물기 즉시 제거, 미끄럼 방지 신발 지급, 청소 중 표지를 세웁니다.'),
  ('안전대 걸 곳이 없음', '작업 전에 안전대 부착 설비(생명줄)를 먼저 설치하고, 설치 전에는 작업을 시작하지 않습니다.'),
 ],
 '끼임': [
  ('컨베이어 걸림 제거', '전원을 끄고 잠금·표지를 단 뒤 제거하고, 비상정지 스위치를 손 닿는 곳에 둡니다.'),
  ('프레스·절곡기 작업', '양손 조작식·광전자식 방호장치가 작동하는지 매일 확인합니다.'),
  ('식품 혼합기·분쇄기 청소', '덮개를 열면 멈추는 연동장치를 확인하고, 청소는 전원 차단 후에 합니다.'),
  ('롤러기 투입', '손 대신 밀대를 쓰고 롤러 앞에 울을 설치합니다.'),
  ('지게차 포크 밑 작업', '포크 아래로 들어가지 않고 받침대로 고정한 뒤 정비합니다.'),
  ('자동 셔터·문', '감지 센서와 비상정지 버튼을 점검하고 사람이 지나는 시간에는 수동 운전합니다.'),
  ('목공 기계 사용', '날 접촉 예방장치와 반발 예방장치를 달고 장갑 착용 금지 구역을 표시합니다.'),
  ('포장기·랩핑기 정비', '정비 담당자만 열쇠를 갖는 잠금 장치를 씁니다.'),
  ('헐렁한 옷·장갑이 말림', '회전체 작업은 소매를 조이고 면장갑을 끼지 않도록 수칙을 게시합니다.'),
  ('두 사람이 함께 하는 정비', '운전 신호를 정하고, 확인 신호 없이는 기계를 켜지 않습니다.'),
 ],
 '부딪힘·운반(지게차 등)': [
  ('지게차와 보행자 충돌', '보행 통로를 선으로 나누고 교차 지점에 반사경·경광등을 둡니다.'),
  ('후진하는 화물차', '유도자를 두고 후방 카메라·경보음을 점검합니다.'),
  ('지게차 짐이 시야를 가림', '높이 쌓아 운반하지 않고, 시야가 가리면 후진 운전하거나 유도자를 둡니다.'),
  ('무자격자 지게차 운전', '열쇠를 관리자가 보관하고 운전 자격자 명단을 게시합니다.'),
  ('지게차 전도', '경사로·급회전을 피하고 좌석 안전띠를 반드시 매게 합니다.'),
  ('대차·핸드카 운반', '바퀴·브레이크를 점검하고 짐 높이를 정해 둡니다.'),
  ('크레인으로 물건 인양', '줄걸이 상태를 확인하고 인양물 아래 출입을 막습니다.'),
  ('적재물 무너짐', '쌓는 높이와 방법을 정하고 기울어진 더미는 바로 다시 쌓습니다.'),
  ('배달 오토바이 사고', '헬멧 착용, 무리한 배달 시간 요구 금지, 악천후 배달 중지 기준을 정합니다.'),
  ('주차장 차량과 직원 충돌', '직원 이동 동선과 차량 동선을 나누고 속도 제한 표지를 붙입니다.'),
 ],
 '화재·폭발': [
  ('용접·절단 불티', '작업 전 주변 가연물을 치우고 소화기와 화재감시자를 둡니다.'),
  ('인화성 물질 보관', '지정 장소에 소량만 두고 환기와 정전기 방지 조치를 합니다.'),
  ('주방 기름 화재', '주방용(K급) 소화기를 두고 후드 기름때를 정기 청소합니다.'),
  ('문어발 전기 배선', '멀티탭 연결을 금지하고 누전차단기 작동을 매달 시험합니다.'),
  ('가스 누출', '가스 경보기 설치, 사용 후 밸브 잠금 확인 표를 씁니다.'),
  ('분진 폭발(목재·밀가루·금속 가루)', '가루가 쌓이지 않게 자주 청소하고 집진기 점검과 정전기 접지를 합니다.'),
  ('배터리 충전 중 발화', '전동 지게차·킥보드 충전 구역을 따로 정하고 밤새 충전을 피합니다.'),
  ('비상구 막힘', '비상구·통로에 물건 적치를 금지하고 매주 확인합니다.'),
  ('대피 경로 모름', '대피도를 게시하고 반기마다 대피 훈련을 합니다.'),
  ('샌드위치 패널 건물', '불이 빨리 번지므로 화기 작업 허가 절차를 두고 초기 대피를 우선합니다.'),
 ],
 '질식·밀폐공간': [
  ('정화조·맨홀 청소', '산소·황화수소 농도를 측정하고 환기한 뒤 감시인을 두고 들어갑니다.'),
  ('쓰러진 동료 구조', '보호구 없이 들어가지 않고 119에 먼저 신고합니다. 구조용 공기호흡기를 준비합니다.'),
  ('탱크 내부 도장', '강제 환기와 송기 마스크를 쓰고 작업 내내 농도를 잽니다.'),
  ('발효·저장 창고', '곡물·과일 저장고는 산소가 부족할 수 있어 출입 전 측정합니다.'),
  ('지하 기계실 작업', '환기 장치를 먼저 켜고 2인 1조로 들어갑니다.'),
  ('냉동 창고에 갇힘', '안에서 여는 장치와 비상벨을 점검합니다.'),
  ('질소·이산화탄소 사용 설비', '가스 누출 경보기를 달고 밸브 표시를 분명히 합니다.'),
  ('밀폐공간이 어디인지 모름', '사업장 안 밀폐공간 목록을 만들고 출입구에 경고 표지를 붙입니다.'),
  ('측정기가 없음', '측정기를 갖추기 전에는 해당 작업을 맡기지 않거나 전문 업체에 맡기고 출입을 통제합니다.'),
  ('밀폐공간 작업 계획 없음', '작업 허가서(측정 결과·환기·감시인·구조 장비)를 쓰고 대표가 확인합니다.'),
 ],
 '화학물질·건강': [
  ('세척제 증기', '국소 배기 장치를 켜고 MSDS의 보호구를 지급합니다.'),
  ('MSDS가 없음', '납품 업체에 물질안전보건자료를 받아 작업장에 비치하고 교육합니다.'),
  ('용기 표시 없음', '옮겨 담은 용기에도 경고 표지를 붙입니다.'),
  ('피부에 화학물질 접촉', '세안·샤워 설비를 가까이 두고 응급 조치 방법을 게시합니다.'),
  ('소음이 큰 작업장', '귀마개를 지급하고 소음 작업이면 작업환경측정과 특수건강진단 대상인지 확인합니다.'),
  ('건강진단 누락', '일반건강진단 주기(사무직 2년 1회, 그 밖 1년 1회)를 직원 명단과 함께 관리합니다.'),
  ('분진 작업', '방진 마스크를 맞춰 지급하고 물 뿌리기·집진으로 가루를 줄입니다.'),
  ('미용실 염모제·약제', '환기, 장갑 착용, 사용 약제 MSDS 비치를 기본으로 합니다.'),
  ('임산부 직원', '유해 화학물질·무거운 물건 작업에서 빼고 업무를 조정합니다.'),
  ('직업성 질병 의심', '증상을 기록하고 진료를 받게 하며, 같은 증상이 반복되면 작업 방법을 다시 평가합니다.'),
 ],
 '폭염·한파·날씨': [
  ('한여름 실외 작업', '물·그늘·휴식을 제공하고, 체감온도에 따른 휴식 기준은 고용노동부 폭염 지침으로 확인합니다.'),
  ('에어컨 없는 실내 작업장', '이동식 냉방기와 환기를 갖추고 가장 더운 시간대 작업을 줄입니다.'),
  ('온열질환 증상', '어지럼·두통이 있으면 즉시 작업을 멈추고 시원한 곳에서 쉬게 하며 119 신고 기준을 정합니다.'),
  ('새로 온 사람의 더위 적응', '첫 주는 작업량을 줄이고 짝을 지어 일하게 합니다.'),
  ('한파 속 작업', '방한복·따뜻한 휴게 공간을 제공하고 빙판 제거를 먼저 합니다.'),
  ('강풍 시 고소·크레인 작업', '풍속 기준을 정해 넘으면 작업을 중지합니다.'),
  ('폭우·침수', '전기 설비 주변 침수 시 전원을 차단하고 지하 작업을 멈춥니다.'),
  ('낙뢰', '실외 고소 작업을 중지하고 건물 안으로 대피합니다.'),
  ('미세먼지 나쁨', '실외 작업자에게 보건용 마스크를 지급하고 고강도 작업을 줄입니다.'),
  ('휴게시설 부족', '일정 규모 이상 사업장은 휴게시설 설치 의무가 있으니 기준을 확인하고 쉴 공간을 만듭니다.'),
 ],
 '사무·서비스·근골격계': [
  ('무거운 물건 반복 들기', '대차·리프트를 쓰고 2인이 함께 들며 중량 표시를 붙입니다.'),
  ('같은 자세로 오래 일함', '작업대 높이를 맞추고 1시간마다 스트레칭 시간을 둡니다.'),
  ('근골격계 부담 작업', '해당 작업이 있으면 유해요인 조사를 3년마다 하고 개선합니다.'),
  ('주방 칼·화상', '베임 방지 장갑, 손잡이 달린 냄비, 뜨거운 물 운반 동선을 정합니다.'),
  ('바닥 기름·물기로 넘어짐', '미끄럼 방지 매트와 신발, 청소 순서를 정합니다.'),
  ('고객 폭언·폭행', '고객 응대 직원 보호 조치(응대 중단 권한, 상담 지원)를 정하고 안내문을 게시합니다.'),
  ('혼자 하는 야간 근무', '비상벨·연락 체계를 두고 정해진 시간마다 안부를 확인합니다.'),
  ('사무실 전열기·전선', '발에 걸리는 전선을 정리하고 퇴근 때 전열기 전원을 끕니다.'),
  ('장시간 운전 업무', '휴식 시간을 정하고 졸음 운전 위험 시간대 운행을 줄입니다.'),
  ('직무 스트레스', '업무량을 점검하고 상담할 수 있는 창구를 안내합니다.'),
 ],
 '도급·협력업체·사람': [
  ('수리 업체가 와서 작업', '우리 사업장의 위험 정보를 알려 주고 작업 구역을 함께 확인한 기록을 남깁니다.'),
  ('공사를 맡김', '안전관리 능력을 평가해 업체를 고르고 공사 기간과 비용을 무리하게 줄이지 않습니다.'),
  ('여러 업체가 동시에 작업', '작업 순서와 구역을 조정하는 협의를 하고 기록합니다.'),
  ('파견·단기 아르바이트', '첫날 위험 안내와 보호구 지급을 하고 채용 시 교육을 기록합니다.'),
  ('일용직이 매일 바뀜', '매일 아침 TBM으로 위험을 알리고 서명을 받습니다.'),
  ('외국인 직원이 수칙을 이해 못 함', '모국어 TBM 카드와 그림 표지로 다시 알리고 이해 여부를 확인합니다.'),
  ('고령 직원', '높은 곳·무거운 작업을 줄이고 짝을 지어 일하게 합니다.'),
  ('신입이 혼자 기계 작업', '숙련자가 함께하는 기간을 정하고 기간 동안 혼자 작업을 금지합니다.'),
  ('작업 방법이 바뀜', '바뀐 작업에 대해 수시 위험성평가와 작업 변경 교육을 합니다.'),
  ('직원이 위험하다며 작업을 거부', '직원은 급박한 위험이 있으면 작업을 멈출 수 있습니다. 불이익을 주지 말고 위험을 확인해 고칩니다.'),
 ],
 '사고 뒤·점검·서류': [
  ('사람이 다침', '응급 조치와 119 신고를 먼저 하고, 같은 위험이 남아 있으면 작업을 중지합니다.'),
  ('사망사고 발생', '현장을 보존하고 지체 없이 관할 고용노동관서에 보고하며, 변호사 등 전문가 도움을 받습니다.'),
  ('3일 이상 쉬는 재해', '발생 1개월 안에 산업재해조사표를 제출하고 재발 방지 대책을 기록합니다.'),
  ('아차 사고(다칠 뻔함)', '아차 사고도 기록해 위험성평가에 반영합니다. 큰 사고를 미리 막는 가장 좋은 자료입니다.'),
  ('근로감독 예정 통보', '9대 조치 폴더와 위험성평가·교육·TBM 기록을 날짜순으로 정리합니다.'),
  ('기록이 하나도 없음', '오늘부터 쓰기 시작하세요. 진단 → 위험성평가 → TBM 순으로 한 주 안에 기본 기록을 만들 수 있습니다.'),
  ('반기 점검을 놓침', '즉시 점검하고 늦어진 이유와 앞으로의 점검일을 함께 기록합니다.'),
  ('대표가 현장을 잘 모름', '반기마다 대표 보고서를 받고 현장을 직접 한 번 돕니다.'),
  ('같은 사고가 또 남', '원인을 사람 탓이 아닌 작업 방법·설비에서 찾고, 고친 뒤 재확인 날짜를 정합니다.'),
  ('직원이 다친 사실을 숨김', '다친 일을 알리면 불이익이 없다는 원칙을 알리고 보고 창구를 쉽게 만듭니다.'),
 ],
}
assert len(TIPS) == 20 and len(RULES) == 10 and len(DIFF) == 12 and sum(len(v) for v in CASES.values()) == 100


def guide_html():
    tips = ''.join(f'<li><b>{E(t)}</b><span>{E(d)}</span></li>' for t, d in TIPS)
    rules = ''.join(f'<li><b>{E(t)}</b><span>{E(d)}</span></li>' for t, d in RULES)
    diff = ''.join(f'<li><a href="{E(h)}"><b>{E(t)}</b><span>{E(d)}</span></a></li>' for t, d, h in DIFF)
    cats = list(CASES)
    chips = '<button type="button" class="gc-c on" data-c="all" aria-pressed="true">전체 100</button>' + ''.join(
        f'<button type="button" class="gc-c" data-c="{i}" aria-pressed="false">{E(c)} {len(CASES[c])}</button>' for i, c in enumerate(cats))
    n = 0; rows = []
    for i, c in enumerate(cats):
        for s, a in CASES[c]:
            n += 1
            rows.append(f'<li data-c="{i}"><em>{n}</em><div><b>{E(s)}</b><span>{E(a)}</span><small>{E(c)}</small></div></li>')
    css = ('<style>.gd ol,.gd ul{list-style:none;padding:0;margin:18px 0 0}'
     '.gd .tips{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;counter-reset:t}.gd .tips li{counter-increment:t;background:#fff;border:1px solid var(--rule);border-left:5px solid var(--gold);border-radius:8px;padding:14px 16px 14px 52px;position:relative}'
     '.gd .tips li::before{content:counter(t);position:absolute;left:14px;top:13px;width:26px;height:26px;border-radius:50%;background:#0B192C;color:#fff;font-weight:700;font-size:13px;display:grid;place-items:center}'
     '.gd li b{display:block;color:#0B192C;font-size:16px;margin-bottom:3px}.gd li span{color:var(--sub);font-size:14.5px;line-height:1.6}'
     '.gd .rules{display:grid;gap:10px;counter-reset:r}.gd .rules li{counter-increment:r;background:#fff;border:1px solid var(--rule);border-radius:8px;padding:14px 16px;display:grid;grid-template-columns:200px 1fr;gap:14px}'
     '.gd .rules li b::before{content:"수칙 " counter(r) " · ";color:var(--gold)}.gd .rules li b{margin:0}'
     '.gd .diff{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}.gd .diff a{display:block;height:100%;background:#0B192C;color:#fff;border-radius:10px;padding:16px;text-decoration:none;border-top:4px solid var(--gold)}'
     '.gd .diff a b{color:#fff}.gd .diff a span{color:#C9D3E3}.gd .diff a:hover,.gd .diff a:focus-visible{background:#16294A}'
     '.gc-f{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px;align-items:center}.gc-c{border:1px solid #0B192C;background:#fff;color:#0B192C;border-radius:999px;padding:7px 13px;font:inherit;font-size:14px;cursor:pointer}.gc-c.on{background:#0B192C;color:#fff}'
     '.gc-q{flex:1 1 220px;min-width:0;padding:9px 12px;border:1px solid var(--rule);border-radius:8px;font:inherit}'
     '.gd .cases{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}.gd .cases li{display:flex;gap:12px;background:#fff;border:1px solid var(--rule);border-radius:8px;padding:12px 14px}'
     '.gd .cases li[hidden]{display:none}.gd .cases em{font-style:normal;font-weight:700;color:#B4480F;min-width:28px}.gd .cases small{display:block;color:#6B7585;font-size:12px;margin-top:4px}.gc-n{font-size:14px;color:var(--sub);margin-top:10px}'
     '@media(max-width:860px){.gd .tips,.gd .cases{grid-template-columns:1fr}.gd .diff{grid-template-columns:1fr 1fr}.gd .rules li{grid-template-columns:1fr;gap:4px}}@media(max-width:520px){.gd .diff{grid-template-columns:1fr}}</style>')
    js = ('<script>(function(){var b=document.querySelectorAll(".gc-c"),q=document.getElementById("gc-q"),L=document.querySelectorAll("#gc-l li"),n=document.getElementById("gc-n"),cur="all";'
     'function run(){var t=(q.value||"").trim(),k=0;L.forEach(function(li){var ok=(cur==="all"||li.dataset.c===cur)&&(!t||li.textContent.indexOf(t)>-1);li.hidden=!ok;if(ok)k++});n.textContent=k+"가지 대응책";}'
     'b.forEach(function(x){x.addEventListener("click",function(){cur=x.dataset.c;b.forEach(function(y){var on=y===x;y.classList.toggle("on",on);y.setAttribute("aria-pressed",on?"true":"false")});run()})});q.addEventListener("input",run);run();})();</script>')
    return (css +
     '<section class="s gd" id="tips"><div class="w"><h2>중대재해처벌법 대비 꿀팁 20가지</h2>'
     '<p class="lead">돈과 사람이 넉넉하지 않은 작은 회사가 먼저 하면 효과가 큰 일부터 골랐습니다.</p>'
     f'<ol class="tips">{tips}</ol></div></section>'
     '<section class="s gd" id="rules"><div class="w"><h2>작은 회사가 더 약한 10가지, 이렇게 대응하세요</h2>'
     '<p class="lead">안전 담당자, 기록, 교육 시간이 부족한 것은 작은 회사의 공통된 약점입니다. 약점마다 지킬 수칙을 하나씩 정리했습니다.</p>'
     f'<ol class="rules">{rules}</ol></div></section>'
     '<section class="s gd" id="diff"><div class="w"><h2>안전도움이 다르게 돕는 12가지</h2>'
     '<p class="lead">설명만 하지 않고, 이 화면에서 바로 만들고 기록으로 남기게 돕습니다. 눌러서 해당 도구로 이동하세요.</p>'
     f'<ul class="diff">{diff}</ul></div></section>'
     '<section class="s gd" id="cases100"><div class="w"><h2>사고 유형별 대응책 100가지</h2>'
     '<p class="lead">현장에서 자주 생기는 상황과 바로 할 수 있는 대응을 10가지 유형으로 묶었습니다. 우리 회사에 해당하는 것을 위험성평가에 옮겨 쓰세요.</p>'
     f'<div class="gc-f" role="group" aria-label="사고 유형 고르기">{chips}<input class="gc-q" id="gc-q" type="search" placeholder="상황 검색 (예: 지게차, 사다리)" aria-label="대응책 검색"></div>'
     f'<p class="gc-n" id="gc-n" aria-live="polite">100가지 대응책</p><ol class="cases" id="gc-l">{"".join(rows)}</ol>'
     '<p class="gc-n">일반 안내입니다. 실제 법 적용과 세부 기준은 고용노동부·안전보건공단 기준과 전문가 확인이 필요합니다.</p>'
     '</div></section>' + js)

PENAL = [('사망 1명 이상', '경영책임자: 1년 이상 징역 또는 10억 원 이하 벌금', '법인: 50억 원 이하 벌금'),
         ('같은 사고로 6개월 이상 치료가 필요한 부상자 2명 이상', '경영책임자: 7년 이하 징역 또는 1억 원 이하 벌금', '법인: 10억 원 이하 벌금'),
         ('같은 유해요인으로 1년 안에 직업성 질병자 3명 이상', '경영책임자: 7년 이하 징역 또는 1억 원 이하 벌금', '법인: 10억 원 이하 벌금')]

CAL = [('1월', '안전 목표·경영방침 다시 확인, 올해 안전 예산 정하기, 하반기 반기 점검 결과 정리'),
       ('2월', '정기 위험성평가 계획, 해빙기 무너짐·떨어짐 위험 점검'),
       ('3월', '해빙기 점검 마무리, 신규 채용자 교육 기록 확인'),
       ('4월', '상반기 정기교육 진행, 협력업체 안전 능력 평가'),
       ('5월', '폭염 대비 물·그늘·휴식 공간 준비, 건강진단 일정 확인'),
       ('6월', '상반기 정기교육 마감, 장마 전 전기·배수 시설 점검'),
       ('7월', '9대 조치 반기 점검, 폭염 대응 시작'),
       ('8월', '폭염 대응, 휴가철 대체 인력 위험 안내'),
       ('9월', '명절 전후 작업 재개 때 TBM 강화, 하반기 정기교육 시작'),
       ('10월', '대피 훈련 등 비상 대응 훈련, 화재 예방 점검'),
       ('11월', '한파·화재 대비, 난방기·전열기 점검'),
       ('12월', '하반기 정기교육 마감, 1년 기록 정리, 내년 안전 예산 준비')]

FAQ = [('직원이 5명 미만이면 아무것도 안 해도 되나요?', '중대재해처벌법의 중대산업재해 규정은 상시근로자 5명 미만 사업장에 적용되지 않습니다. 하지만 산업안전보건법의 위험성평가·안전보건교육·보호구 지급 같은 의무는 작은 사업장에도 적용되니 기본 안전 조치는 꼭 하세요.'),
       ('아르바이트도 인원에 들어가나요?', '네. 상시근로자를 셀 때는 정규직뿐 아니라 계약직·단시간 근로자(아르바이트)도 포함합니다. 본사와 여러 매장·지점을 합쳐서 셉니다.'),
       ('중대재해는 정확히 무엇인가요?', '중대산업재해는 사망자 1명 이상, 같은 사고로 6개월 이상 치료가 필요한 부상자 2명 이상, 같은 유해요인으로 1년 안에 직업성 질병자 3명 이상이 생긴 경우를 말합니다.'),
       ('처벌은 누가 받나요?', '안전·보건 확보 의무를 지키지 않아 중대재해가 생기면 사업을 대표하고 총괄하는 경영책임자(보통 대표)가 처벌받고, 법인도 벌금을 받습니다. 고의나 중대한 과실이 있으면 손해액의 5배까지 배상 책임을 질 수 있습니다.'),
       ('안전관리자를 꼭 뽑아야 하나요?', '50명 미만 사업장은 대부분 안전관리자 선임 의무가 없습니다. 다만 제조업 등 일부 업종의 20~49명 사업장은 안전보건관리담당자를 두어야 합니다. 업종·인원별 기준은 고용노동부 안내로 확인하세요.'),
       ('위험성평가는 누가 하나요?', '사업주가 주관하고 관리감독자와 직원이 함께 참여합니다. 2026년부터 직원 참여와 결과 공유가 더 중요해졌으니 평가 회의에 직원을 부르고 결과를 알려 주세요. 기록은 3년간 보존합니다.'),
       ('안전 업무를 외부에 맡기면 책임이 없어지나요?', '아닙니다. 전문기관에 안전관리 업무를 위탁할 수는 있지만, 안전·보건 확보 의무와 책임은 경영책임자에게 남습니다.'),
       ('산재보험에 들었으면 괜찮지 않나요?', '산재보험은 다친 직원의 치료와 보상을 위한 제도이고, 중대재해처벌법의 처벌과는 별개입니다. 예방 조치와 기록이 따로 필요합니다.'),
       ('안전도움을 쓰면 처벌을 피할 수 있나요?', '안전도움은 의무를 이해하고 기록을 만들도록 돕는 도구입니다. 처벌 면제를 약속하지 않으며, 실제로 현장의 위험을 고치고 꾸준히 기록하는 것이 가장 중요합니다.'),
       ('입력한 우리 회사 정보는 어디에 저장되나요?', '회원 가입 없이 쓰며, 입력한 내용은 쓰는 사람의 브라우저에만 저장됩니다. 브라우저 기록을 지우면 사라지니 기록함에서 파일로 내려받아 보관하세요.')]


def extra_html():
    pen = ''.join(f'<tr><th scope="row">{E(a)}</th><td>{E(b)}</td><td>{E(c)}</td></tr>' for a, b, c in PENAL)
    cal = ''.join(f'<li><b>{E(m)}</b><span>{E(t)}</span></li>' for m, t in CAL)
    faq = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in FAQ)
    ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}, ensure_ascii=False)
    css = ('<style>.lw table{width:100%;border-collapse:collapse;background:#fff;margin-top:16px;font-size:15px}.lw th,.lw td{border:1px solid var(--rule);padding:12px 14px;text-align:left;vertical-align:top}'
           '.lw thead th{background:#0B192C;color:#fff}.lw tbody th{background:#FFF1E8;color:#0B192C;width:34%}.lw .tw{overflow-x:auto}'
           '.cal{list-style:none;padding:0;margin:18px 0 0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}.cal li{background:#fff;border:1px solid var(--rule);border-top:4px solid #0B192C;border-radius:8px;padding:12px 14px}'
           '.cal li.now{border-top-color:var(--gold);box-shadow:0 0 0 2px var(--gold)}.cal b{display:block;font-size:18px;color:#0B192C}.cal span{font-size:14px;color:var(--sub);line-height:1.6}'
           '.sos .grid2{display:grid;grid-template-columns:1fr 1fr;gap:10px 16px;margin-top:14px}.sos-card{margin-top:16px;border:3px solid #C53030;border-radius:10px;background:#fff;padding:18px 20px;max-width:560px}'
           '.sos-card h3{margin:0 0 10px;color:#C53030}.sos-card dl{display:grid;grid-template-columns:auto 1fr;gap:6px 14px;margin:0}.sos-card dt{font-weight:700;color:#0B192C}.sos-card dd{margin:0}'
           '.fq details{background:#fff;border:1px solid var(--rule);border-radius:8px;margin-top:8px}.fq summary{cursor:pointer;padding:14px 16px;font-weight:700;color:#0B192C}.fq details p{margin:0;padding:0 16px 14px;color:var(--sub);line-height:1.7}'
           '@media(max-width:860px){.cal{grid-template-columns:1fr 1fr}.sos .grid2{grid-template-columns:1fr}}'
           '@media print{body.sos-print *{visibility:hidden}body.sos-print .sos-card,body.sos-print .sos-card *{visibility:visible}body.sos-print .sos-card{position:absolute;left:0;top:0}}</style>')
    js = ('<script>(function(){var m=new Date().getMonth();var c=document.querySelectorAll(".cal li");if(c[m])c[m].classList.add("now");'
          'var K="safety-sos-v1",F=["co","addr","hosp","boss","mgr","office"],d={};try{d=JSON.parse(localStorage.getItem(K))||{}}catch(e){}'
          'function g(i){return document.getElementById("sos-"+i)}function esc(s){return String(s||"").replace(/[&<>"]/g,function(x){return{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[x]})}'
          'function draw(){var v={};F.forEach(function(f){v[f]=g(f).value.trim()});try{localStorage.setItem(K,JSON.stringify(v))}catch(e){}'
          'document.getElementById("sos-card").innerHTML="<h3>비상 연락망 — "+esc(v.co||"우리 회사")+"</h3><dl><dt>화재·구급</dt><dd>119</dd><dt>사업장 주소</dt><dd>"+esc(v.addr||"-")+"</dd><dt>가까운 병원</dt><dd>"+esc(v.hosp||"-")+"</dd><dt>대표</dt><dd>"+esc(v.boss||"-")+"</dd><dt>안전 담당</dt><dd>"+esc(v.mgr||"-")+"</dd><dt>관할 고용노동관서</dt><dd>"+esc(v.office||"-")+"</dd><dt>고용노동부 상담</dt><dd>1350</dd></dl><p style=\\"margin:10px 0 0;font-size:13px\\">다친 사람 구호 → 작업 중지 → 현장 보존 → 보고</p>"}'
          'F.forEach(function(f){g(f).value=d[f]||"";g(f).addEventListener("input",draw)});draw();'
          'document.getElementById("sos-print").addEventListener("click",function(){document.body.classList.add("sos-print");window.print();setTimeout(function(){document.body.classList.remove("sos-print")},500)});})();</script>')
    return (css +
     '<section class="s lw" id="law"><div class="w"><h2>중대재해가 나면 어떤 책임을 지나요</h2>'
     '<p class="lead">안전·보건 확보 의무를 지키지 않아 중대산업재해가 생기면 경영책임자와 법인이 함께 처벌받습니다.</p>'
     f'<div class="tw"><table><thead><tr><th scope="col">중대산업재해</th><th scope="col">경영책임자</th><th scope="col">법인</th></tr></thead><tbody>{pen}</tbody></table></div>'
     '<p class="note">고의 또는 중대한 과실로 의무를 어겨 중대재해가 생기면 손해액의 5배 이내에서 배상 책임을 질 수 있습니다. 산업안전보건법 위반 책임은 별도로 따집니다.</p></div></section>'
     '<section class="s" id="cal"><div class="w"><h2>1년 안전 달력</h2><p class="lead">달마다 챙길 일을 정리했습니다. 이번 달은 주황색 테두리로 표시됩니다. 법정 기한이 아닌 권장 일정이니 회사 사정에 맞게 옮기세요.</p>'
     f'<ol class="cal">{cal}</ol></div></section>'
     '<section class="s sos" id="sos"><div class="w"><h2>비상 연락망 카드 만들기</h2><p class="lead">빈칸을 채우면 벽에 붙일 비상 연락망 카드가 바로 만들어집니다. 입력한 내용은 이 기기에만 저장됩니다.</p>'
     '<div class="grid2"><label class="f">회사·사업장 이름<input id="sos-co" autocomplete="organization"></label><label class="f">사업장 주소(119에 알릴 주소)<input id="sos-addr" autocomplete="street-address"></label>'
     '<label class="f">가까운 병원·응급실<input id="sos-hosp"></label><label class="f">대표 이름·전화<input id="sos-boss"></label>'
     '<label class="f">안전 담당 이름·전화<input id="sos-mgr"></label><label class="f">관할 지방고용노동관서 전화<input id="sos-office"></label></div>'
     '<div class="sos-card" id="sos-card" aria-live="polite"></div><div class="btns noprint"><button class="btn" type="button" id="sos-print">카드만 인쇄하기</button></div></div></section>'
     '<section class="s fq" id="faq"><div class="w"><h2>자주 묻는 질문</h2>' + faq + '</div></section>'
     f'<script type="application/ld+json">{ld}</script>' + js)
