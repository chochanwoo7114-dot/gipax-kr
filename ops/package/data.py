# 패키지관 자료. 값은 모두 공급가(만 원). 따로 살 때의 값은 이미 화면에 적힌 값만 쓰고, 그 화면 값이 바뀌면 여기도 고친다.
# 부품: 코드=(이름, 공급가 만 원, 값이 적힌 주소, 영어 이름)
_L='/doneclass/package/';_B='/200/';_C='/city/kit/';_U='/univ/price/';_S='/sme/price/';_G='/global/us/'
C=dict(
kit1=('주민 앱 홈페이지: 우리 지역 맞춤 앱 10개, 주민 앱 100개, 부서 앱 100개, 민원 서식 20종',1000,_C),
kit3=('모두 담은 주민 앱 홈페이지: 맞춤 앱 12개, 전용 보이스 봇, 단독 도메인 연결, 1년 관리, 직원 교육 1회',1800,_C),
appkit=('부서 앱 100개와 바로앱 213개, 나라별 앱 456개 1년',490,_C),
edu=('직원 사용 교육 2시간',70,_C),domain=('단독 도메인 연결',30,_C),
lang=('외국어 화면 언어 1개',200,_C),lang2=('외국어 화면 언어 2개',400,_C),
chat=('누리집 자료로 답하는 AI 채팅(새로 만듭니다)',800,_C),
g13=('AI 실무 강의 13강 골드 패키지: 강의, 서식, 전용 강의 홈페이지',590,_L),
g58c=('자치단체 AI 실무 강의 58강 골드 패키지: 강의, 서식, 전용 강의 홈페이지',1390,_L),
g68=('회사와 단체 AI 실무 강의 68강 골드 패키지: 강의, 서식, 전용 강의 홈페이지',1390,_L),
p58c=('자치단체 AI 실무 강의 58강 퍼펙트 패키지(한 편 3~5분)',2490,_L),
p58a=('협회 AI 실무 강의 58강 퍼펙트 패키지(한 편 3~5분)',2490,_L),
p68=('회사와 단체 AI 실무 강의 68강 퍼펙트 패키지(한 편 3~5분)',2490,_L),
p168=('AI 실무 강의 168강 모두 퍼펙트 패키지(한 편 3~5분)',4890,_L),
u500=('강의를 쓰는 사람을 500명까지 늘리기',995,_L),u500a=('168강을 쓰는 사람을 500명까지 늘리기',2245,_L),
news=('소식지 1년: 8쪽씩 네 번, 녹음 4명, 인쇄할 파일과 PDF',1190,'/newsroom/'),
book=('기념책 100쪽 한 권: 녹음 5명, 인쇄할 파일과 PDF',1980,'/newsroom/'),
s1=('홈페이지 정기 점검 1년: 1곳 500쪽, 한 달에 한 번',490,'/sitecheck/'),
s2=('홈페이지 정기 점검 1년: 3곳 3,000쪽, 매주',990,'/sitecheck/'),
s3=('홈페이지 정기 점검 1년: 10곳 10,000쪽, 매주',1900,'/sitecheck/'),
talk=('찾아가는 AI 특강 반나절(교통비 따로)',80,_S),
fore=('외국인 주민 안내관 1년',480,_B),shop=('소상공인 지원 찾기관 1년',480,_B),old=('어르신과 가족 안내관 1년',480,_B),
part=('협력사 서식관 1년: 양식 610종, 협력사 300곳',960,_B),psafe=('협력사 안전 서류 묶음 1년: 협력사 100곳',600,_B),
life=('임직원 생활 안내관 1년: 1,000명',720,_B),par=('부모님 돌봄 안내관 1년: 임직원 1,000명',480,_B),
mform=('회원사 서식관 1년: 양식 610종, 회원사 300곳',360,_B),mhr=('회원사 직원 서류관 1년: 회원사 300곳',300,_B),
mfund=('회원사 지원 사업 찾기관 1년: 회원사 300곳',300,_B),mceo=('회원사 대표 공부방 1년: 회원사 100곳',240,_B),
m100=('조합원 공통 앱 300개와 업종 앱 1년: 100곳',190,_S),m1000=('조합원 공통 앱 300개와 업종 앱 1년: 1,000곳',690,_S),mall=('조합원 공통 앱 300개와 업종 앱 1년: 1,001곳 넘음',990,_S),
mweb=('조합 전용 앱 홈페이지',1000,_S),mapp=('업종 맞춤 앱 10개 새로 만들기',500,_S),
qna=('회원사 물음 100과 답하는 책',70,'/pro/ready/'),story=('회원사 이야기 글 12편',135,'/pro/ready/'),
web=('회사 전용 앱 홈페이지: 맞춤 앱 5개, AI 30일 시작 수업, 직원 50명 미만',390,_S),
intro=('국문과 영문 회사 소개 한 벌',90,'/pro/ready/'),buyer=('첫 해외 손님 맞이 한 벌: 영문 제품표, 견적 답장 20가지',135,'/pro/ready/'),
ear=('소리점검: 기계 20대 소리를 평소와 견주기',150,'/machsound/'),proof=('현장증거함: 추가 공사 증거를 이어 묶기, 현장 5곳',250,'/proofbox/'),
red=('바뀐곳: 계약서에서 몰래 바뀐 곳 찾기, 직원 10명',350,'/redline/'),cut=('재단표: 원판을 적게 쓰는 자르기 그림',450,'/cutplan/'),
wait=('줄셈: 시간마다 몇 명이 있어야 하는지, 창구 1곳',500,'/waitline/'),spare=('예비셈: 예비 부품을 몇 개 둘지, 부품 300가지',600,'/spare/'),
drift=('불량조짐: 불량이 나오기 전 조짐 읽기, 재는 곳 10가지',700,'/driftwatch/'),due=('납기판: 이 주문을 받아도 되는지, 기계 15대',800,'/duedate/'),
craft=('솜씨이음: 기술자 3명의 판단을 질문으로 남기기',900,'/craftsman/'),supply=('끊김셈: 거래처가 끊길 때 잃을 돈, 거래처 50곳',1000,'/supplyrisk/'),
uadm=('대학 행정 앱 100개와 양식 610종 1년, 온라인 교육 1회',490,_U),uai=('AI 배움 묶음 1년: 8주 수업 자료, 교수 연수 4회, 지침 초안, 행정 앱 100개',990,_U),
ufull=('모두 담은 대학 앱 홈페이지: 앱 300개, 맞춤 앱 10개, 학과 첫 화면 5개, AI 배움 묶음',1980,_U),
udept=('학과 첫 화면 3개',90,_U),ulang=('유학생 나라 말 묶음: 앱 456개 연결',150,_U),ufor=('유학생 한국 생활관 1년: 200명',180,_B),uform=('캠퍼스 서식방 1년: 1,000명',240,_B),uroom=('자취방 계약 점검관 1년: 1,000명',120,_B),
g13i=('우리 업종 AI 실무 강의 13강 골드 패키지: 강의, 서식, 전용 강의 홈페이지',590,_L),p13i=('우리 업종 AI 실무 강의 13강 퍼펙트 패키지(한 편 3~5분)',890,_L),
bot=('병원 챗봇 설치: 질문 50개, 증상과 약은 답하지 않음',69,'/pay/#FQB-HOSP'),obot=('홈페이지 챗봇 설치: 질문 100개',129,'/pay/#FQB-ORG'),agent=('업종별 AI 상담원 구축: 홈페이지와 카카오톡, 질문 50개',149,'/pay/#AGB-BUILD'),
site=('회사 홈페이지 제작 5쪽',99,'/pay/#WEB-SITE'),rv=('리뷰 답글 대행 1년',99,'/pay/#RV-YEAR'),mkt=('90일 마케팅 실행 계획',99,'/pay/#HD-MKT'),
sh10=('15초 세로 광고 영상 10편',130,'/pay/#SHT-M10'),sh20=('30초 목소리 광고 영상 20편',520,'/pay/#SHT-M20-30S'),sh15=('15초 세로 광고 영상 20편',260,'/pay/#SHT-M20'),sh60=('60초 목소리 광고 영상 20편',1040,'/pay/#SHT-M20-60S'),sh90=('60초 목소리 광고 영상 30편',1560,'/pay/#SHT-M30-60S'),
dub=('영상 1편 3개 언어 더빙',69,'/pay/#DUB-3'),show=('해외 전시회 참가 준비: 영문 카탈로그, 상담 기록표',99,'/pay/#EX-SHOW'),mail=('바이어 연락 대행 30곳',69,'/pay/#EX-MAIL'),match=('해외 바이어 목록 30곳',49,'/pay/#EX-MATCH'),exm=('수출 실무 동행 1개월, 네 번',149,'/pay/#EX-MONTH'),
pr=('보도자료 3건',89,'/pay/#NEWS-PR3'),ir=('투자자용 회사 자료 10쪽과 보도자료 1건',149,'/pay/#NEWS-IR'),earn=('이야기 영상 월 연재 4편',99,'/pay/#EARN-4'),
staff=('새 직원 첫 일주일 교육판, 음식점',45,'/pro/ready/'),care=('돌봄 시설 서류 묶음 1년: 시설 1곳',120,_B),
)
# 해외: 부품마다 영어 이름이 둘째
W=dict(
w1=('앱 묶음 시작 1년: 무료 앱 100개, 기관 이름이 들어간 첫 화면','App set, Start: 100 apps and a first screen with your organisation name, 1 year',490,_G),
wf=('분야 앱 묶음 1년: 자치단체나 대학 가운데 하나의 전문 앱 100개 더함','App set for one field (local government or university): 100 specialist apps added, 1 year',990,_G),
wp=('앱 묶음 전문 1년: 공통 앱 300개와 고른 분야의 전문 앱 100개','App set, Specialist: 300 common apps and 100 apps for one field, 1 year',1990,_G),
wa=('앱 묶음 전체 1년: 현지 앱 100개, 전용 홈페이지, AI 상담 연결','App set, Complete: 100 local apps, your own website and AI help desk link, 1 year',2990,_G),
wa2=('앱 묶음 전체 1년, 두 나라나 두 기관','App set, Complete, for two countries or two organisations, 1 year',5980,_G),
a1=('맞춤 앱 1개 새로 만들기','1 new app made for you',50,_C),a2=('맞춤 앱 2개 새로 만들기','2 new apps made for you',100,_C),a10=('맞춤 앱 10개 새로 만들기','10 new apps made for you',500,_C),a20=('맞춤 앱 20개 새로 만들기','20 new apps made for you',1000,_C),
l1=('현지어 화면 언어 1개','Screens in 1 local language',200,_C),l2=('현지어 화면 언어 2개','Screens in 2 local languages',400,_C),l4=('현지어 화면 언어 4개','Screens in 4 local languages',800,_C),
v1=('전용 보이스 봇','Voice assistant for your organisation',400,_C),v2=('전용 보이스 봇 2개','2 voice assistants',800,_C),
k1=('1년 관리: 달마다 점검, 내용 고치기 월 5건','1 year of care: monthly check, 5 content changes a month',360,_C),k2=('1년 관리 2곳: 달마다 점검, 내용 고치기 월 5건씩','1 year of care for 2 sites: monthly check, 5 content changes a month each',720,_C),
c1=('홈페이지 자료로 답하는 AI 채팅(새로 만듭니다)','AI chat that answers from your own documents (built for you)',800,_C),c2=('홈페이지 자료로 답하는 AI 채팅 2곳','AI chat from your own documents, 2 sites',1600,_C),
)
TIER=[5,10,20,30,50,100]  # 백만 원. 대표가 정한 여섯 칸
WON={5:'500만 원',10:'1,000만 원',20:'2,000만 원',30:'3,000만 원',50:'5,000만 원',100:'1억 원'}
DAY={5:'4주',10:'8주',20:'12주',30:'5달',50:'8달',100:'12달'}
# 손님: 코드=(이름, 누구, 들어 있지 않은 것)
G=[('SME','중소기업','직원 10명부터 300명까지의 회사',['쓰시는 회계, 재고, 생산 프로그램과 직접 잇는 일','세무, 노무, 법률 대리']),
('GOV','정부','중앙 부처, 소속 기관, 공공기관',['보안 취약점 점검과 보안성 검토 대행','웹 접근성 인증 심사비','내부망 프로그램과 직접 잇는 일']),
('CITY','자치단체','시, 군, 구와 도, 산하 기관',['웹 접근성 인증 심사비','서버 이용료와 도메인 등록비','새올 같은 행정 시스템과 직접 잇는 일']),
('UNIV','대학교','대학 본부, 도서관, 학과, 국제교류 부서',['학사 시스템, 성적, 수강 신청과 잇는 일','서버 이용료와 도메인 등록비']),
('ASSN','협회','협회, 협동조합, 단체와 그 회원사',['인쇄와 우편','찾아가서 하는 인터뷰와 사진 찍기','회원 관리 프로그램과 직접 잇는 일'])]
WG=('WORLD','150개국','해외 정부, 자치단체, 대학, 협회, 회사',['현지 법률 검토','현지인 감수비와 통역','출장 교통비와 숙박비','AI 사용료와 서버 이용료'])
# 손님-값: (이름, 손님이 하는 말, 부품들)
P={
('SME',5):('거래처에 보일 회사','소개서를 달라는데 보낼 것이 없어요','web intro buyer'),
('SME',10):('한 부서 AI로 바꾸기','AI를 쓰라는데 무엇부터 시켜야 할지 모르겠어요','g13 web intro'),
('SME',20):('온 회사 AI 배우기','부서마다 따로 배우니 쓰는 사람만 써요','g68 web red'),
('SME',30):('배우고, 지키고, 물려주기','일 잘하는 분이 그만두면 일이 멈춰요','g68 web red craft intro'),
('SME',50):('수출하는 중소기업 한 벌','바이어가 공급망 자료와 영문 자료를 함께 달래요','p68 web craft supply red buyer'),
('SME',100):('협력사까지 함께 쓰는 한 벌','우리만 바뀌어서는 일이 안 됩니다','p68 u500 part psafe life par craft supply book red web'),
('GOV',5):('누리집 살피기 첫해','누리집 어디가 깨졌는지 민원으로 알아요','s1 talk'),
('GOV',10):('한 부서 AI 실무','AI를 쓰고 싶어도 규칙과 서식이 없어요','g13 s1'),
('GOV',20):('묻고 답하는 누리집','누리집에 다 있는데 전화로 물어요','g58c chat'),
('GOV',30):('배우고 답하고 살피기','교육, 상담, 점검을 따로 발주해요','g58c chat s2'),
('GOV',50):('기관 전체 AI 실무','소속 기관마다 수준이 달라요','p58c s3 chat fore'),
('GOV',100):('소속 기관까지 한 해','한 해 사업으로 묶어 한 번에 하고 싶어요','p168 u500a s3 book'),
('CITY',5):('부서 앱 한 해','계산과 안내문에 하루가 다 가요','appkit edu'),
('CITY',10):('우리 지역 주민 앱 홈페이지','주민이 어디에 물어야 할지 몰라요','kit1 edu domain'),
('CITY',20):('주민 앱과 가게 지원','지원 사업을 해도 가게 사장님이 몰라요','kit3 shop'),
('CITY',30):('외국인 주민까지 함께','외국인 주민 문의가 늘었는데 말이 안 통해요','kit3 s2 fore'),
('CITY',50):('주민과 직원 함께','주민 앱도, 직원 교육도 올해 해야 해요','kit3 g58c s2 fore shop old'),
('CITY',100):('우리 지역 한 해 모두','지역 기록과 디지털 전환을 함께 남기고 싶어요','kit3 p58c u500 s3 book fore shop old lang2'),
('UNIV',5):('본부 행정 덜기','공문과 계산표를 해마다 새로 만들어요','uadm talk'),
('UNIV',10):('AI 바르게 쓰기','막을 수도, 그냥 둘 수도 없어요','uai udept'),
('UNIV',20):('대학 이름의 앱 홈페이지','학생이 앱을 따로따로 찾아다녀요','ufull ulang'),
('UNIV',30):('유학생이 머무는 대학','유학생이 방과 아르바이트에서 어려움을 겪어요','ufull ulang ufor uform uroom s1'),
('UNIV',50):('개교 기념의 해','몇십 주년인데 자료가 흩어져 있어요','ufull ulang ufor uform s2 book'),
('UNIV',100):('대학 전체 AI 전환','교직원 교육과 학생 서비스를 함께 바꾸려 해요','ufull ulang ufor uform p68 u500 s3 book news'),
('ASSN',5):('회원사 서류 덜기','회원사가 똑같은 서식을 자꾸 물어요','m100 mform'),
('ASSN',10):('회원사 1,000곳 앱','회비만큼 해 주는 것이 없다고 해요','m1000 mhr talk'),
('ASSN',20):('소식 전하는 협회','소식지를 맡을 사람이 없어요','m1000 news mfund'),
('ASSN',30):('협회 이름의 앱 홈페이지','협회 홈페이지에 들어올 까닭이 없대요','mweb m1000 news mhr'),
('ASSN',50):('창립 기념의 해','20년, 30년인데 기록이 없어요','mweb mapp m1000 news book'),
('ASSN',100):('회원사와 함께 바꾸는 한 해','회원사 교육, 홍보, 기록을 한 번에 하고 싶어요','mweb mapp mall news book p58a s2 mform mhr mfund mceo qna story'),
}
WP={5:('첫 나라 열기','Open your first country','w1 a1'),10:('한 분야 깊게','One field in depth','wf a2'),20:('분야 전문과 현지어','Specialist set in your language','wp l1'),30:('현지 홈페이지까지','With your own local website','wa l1'),50:('말하고 답하는 현지 홈페이지','A website that speaks and answers','wa l2 a10 v1 k1 c1'),100:('두 나라 함께','Two countries together','wa2 l4 a20 v2 k2 c2')}
WSAY={5:('작게 써 보고 정하고 싶어요','We want to try it small first'),10:('우리 분야에 꼭 맞는 것만 원해요','We only want what fits our field'),20:('직원과 주민이 영어를 못 읽어요','Our staff and residents do not read English'),30:('우리 기관 이름의 홈페이지가 필요해요','We need a site under our own name'),50:('같은 질문에 하루 종일 답해요','We answer the same questions all day'),100:('두 나라에서 같은 날 시작하고 싶어요','We want to start in two countries at once')}
WDAY={5:('6주','6 weeks'),10:('10주','10 weeks'),20:('16주','16 weeks'),30:('6달','6 months'),50:('8달','8 months'),100:('12달','12 months')}
# 업종 열넷: [코드, 이름, 누구, 들어 있지 않은 것, [(이름, 손님 말, 부품) 여섯]]
IND=[
('MED','병원·의료','병원, 의원, 치과, 한의원, 검진센터',['진단, 처방, 치료 안내','의료광고와 그 심의','전자의무기록(EMR)과 잇는 일'],[('접수 창구 줄 줄이기', '접수 줄은 긴데 전화까지 계속 와요', 'bot wait'), ('접수와 직원 교육', '새 직원이 올 때마다 처음부터 가르쳐요', 'bot wait g13i'), ('병원 안팎 정리', '홈페이지도, 계약서도, 접수도 손볼 때가 됐어요', 'bot wait g13i red site s1'), ('장비가 멈추지 않는 병원', '부품 하나가 없어 검사를 미뤘어요', 'bot wait p13i spare s2 site'), ('부서가 여럿인 병원', '부서마다 일하는 방식이 달라요', 'bot wait g13i g68 spare supply red s2'), ('의료재단 한 해', '재단 안 병원이 저마다 따로 해요', 'bot wait p168 u500a spare supply red s2')]),
('BLD','건설·인테리어','종합건설, 전문건설, 인테리어, 설비 회사',['설계와 구조 계산','법정 안전 검사와 안전관리 대행','소송과 법률 대리'],[('추가 공사비 지키기', '말로 시킨 추가 공사비를 못 받았어요', 'proof red'), ('현장 돈 새는 곳 막기', '자재는 버리고 계약은 바뀌고 증거는 없어요', 'proof red cut'), ('안전 서류까지 한 벌', '원청이 안전 서류를 자꾸 더 달래요', 'proof red cut g13i psafe site'), ('공정이 밀리지 않는 현장', '한 공정이 늦으면 뒤가 다 밀려요', 'proof red cut g13i psafe due site'), ('협력사와 함께 쓰는 현장', '협력사마다 서류 모양이 달라요', 'proof red cut g13i psafe due part supply site intro'), ('종합건설 한 해', '현장도, 협력사도, 사람도 한꺼번에 챙겨야 해요', 'proof red cut psafe due part supply craft p68 u500 book')]),
('MAT','건축 자재','목재, 유리, 철강, 석재, 창호, 타일 만들고 파는 회사',['자재 시험과 인증','CNC 기계와 직접 잇는 일','자재 구매 대행'],[('자투리 줄이기', '버리는 자투리가 너무 많아요', 'cut intro'), ('자르고 견적 내기', '견적 한 장 쓰는 데 반나절이 가요', 'cut g13i'), ('납기 지키는 자재 공장', '급한 주문을 받으면 다른 현장이 기다려요', 'cut g13i due red'), ('원자재가 끊겨도 버티기', '들여오던 원판이 한 달 늦었어요', 'cut g13i due red supply'), ('자재 공장 전체', '재고, 품질, 기술자가 다 걱정이에요', 'cut g13i due red supply spare drift craft'), ('자재 제조와 유통 그룹', '공장과 대리점이 서로 다른 표를 써요', 'cut due red supply spare drift craft part psafe p68 u500 ear intro buyer show site')]),
('KGD','K-뷰티·푸드·패션','화장품, 식품, 옷과 잡화를 해외에 파는 회사',['나라별 허가와 인증 수수료','광고비와 해외 운송비','판매량 보장'],[('첫 수출 준비', '바이어를 어디서 찾는지 모르겠어요', 'buyer show mail match exm dub'), ('알리고 만나기', '제품은 좋은데 해외에서 아무도 몰라요', 'buyer show mail match exm dub sh20'), ('영상으로 파는 수출', '나라마다 보여 줄 영상이 없어요', 'buyer show mail match exm dub sh60 g13i'), ('끊기지 않는 수출', '원료가 늦어 납품을 놓쳤어요', 'buyer show mail match exm dub sh90 supply'), ('품질 자료까지 갖춘 수출', '바이어가 품질 기록을 보여 달래요', 'buyer show mail match exm dub sh90 supply drift g68'), ('세계로 가는 브랜드 한 해', '여러 나라에 한꺼번에 나가야 해요', 'buyer show mail match exm dub sh90 supply drift due spare p68 u500 book')]),
('KCT','K-콘텐츠','음악, 공연, 드라마, 웹툰, 게임 회사',['저작권 등록과 분쟁 대리','광고비와 방송 송출료','조회수와 팔로워 보장'],[('해외에 첫 소개', '작품은 있는데 소개할 자료가 없어요', 'dub earn mail match pr ir'), ('예고 영상까지', '짧은 영상이 없어 알릴 길이 없어요', 'dub earn mail match pr ir sh20'), ('연재하고 배우기', '만드는 사람이 홍보까지 다 해요', 'dub earn mail match pr ir sh60 g13i'), ('계약까지 지키기', '해외 계약서가 돌아올 때마다 달라져 있어요', 'dub earn mail match pr ir sh90 g13i red site'), ('팬이 묻고 답하는 누리집', '팬 문의를 사람이 다 못 받아요', 'dub earn mail match pr ir sh90 g68 red site chat s1'), ('제작사 한 해 모두', '작품, 공연, 해외를 한 해에 다 해야 해요', 'dub earn mail match pr ir sh90 p68 u500 chat s2 red site book lang2 wait')]),
('KHT','K-첨단 부품','반도체, 이차전지, 조선, 방산, 자동차 협력사',['방산과 국가 핵심 기술 자료 다루기','재는 기계와 자동 연결','품질 인증 심사와 수수료'],[('고객사에 보일 자료', '고객사가 회사 자료를 영어로 달래요', 'red intro buyer'), ('불량 조짐 먼저 보기', '불량이 나온 뒤에야 알아요', 'drift red'), ('공급망 자료 갖추기', '고객사가 공급망 대비 자료를 달래요', 'drift supply red intro'), ('멈추지 않는 생산', '부품 하나 때문에 줄이 섰어요', 'drift supply spare due'), ('기술이 남는 공장', '은퇴를 앞둔 분만 아는 일이 많아요', 'drift supply spare due craft g13i red intro buyer'), ('1차 협력사 한 해', '우리 밑의 협력사까지 챙기래요', 'drift supply spare due craft red intro buyer part psafe p68 u500 ear life')]),
('MFG','제조 공장','기계 가공, 사출, 식품, 포장, 금형 공장',['센서, 카메라 같은 기계값','ERP와 자동 연결','안전 검사와 인증을 대신하는 일'],[('기계 소리와 자르기', '기계가 갑자기 서고 자재는 버려져요', 'ear cut'), ('기계와 부품 지키기', '멈춘 뒤에야 부품을 주문해요', 'ear cut spare'), ('납기와 품질 함께', '급한 주문을 받으면 다른 납기가 밀려요', 'due drift spare'), ('기술자가 떠나기 전에', '30년 일한 분이 내년에 그만둬요', 'due drift spare craft ear'), ('공장 운영 열 가지 모두', '기계, 품질, 납기, 사람을 따로따로 챙겨요', 'ear proof red cut wait spare drift due craft supply'), ('제조 그룹 한 벌', '공장과 협력사가 서로 다른 표를 써요', 'ear proof red cut wait spare drift due craft supply p68 u500 part psafe')]),
('EAT','음식점·프랜차이즈','음식점, 카페, 가맹 본사',['가맹 계약서와 정보공개서 작성 대리','광고비','위생 검사와 인증'],[('바쁜 시간 버티기', '점심에만 줄이 길고 사람은 모자라요', 'staff wait'), ('사람 키우는 매장', '알바가 바뀔 때마다 처음부터 가르쳐요', 'staff wait g13i'), ('손님 부르는 매장', '새 손님이 안 와요', 'staff wait g13i sh20 mkt rv site obot'), ('재료가 끊기지 않는 본사', '재료값이 뛰고 물건이 안 와요', 'staff wait g13i sh60 supply'), ('가맹점 수십 곳 본사', '매장마다 맛과 응대가 달라요', 'staff wait g68 sh90 supply mkt rv site obot red'), ('가맹 본사 한 해', '점주 교육, 홍보, 공급을 한 번에 바꿔야 해요', 'staff wait p68 u500 sh90 supply part book red mkt rv site obot')]),
('SHP','도소매·온라인 판매','온라인 쇼핑몰, 도매상, 수입 판매 회사',['광고비와 입점 수수료','쇼핑몰 프로그램과 직접 잇는 일','판매량 보장'],[('영상과 후기 챙기기', '후기에 답할 시간이 없어요', 'sh20 rv'), ('팔면서 배우기', '상품 글 하나 쓰는 데 한 시간이 걸려요', 'sh20 g13i'), ('묻는 손님 놓치지 않기', '밤에 온 문의를 아침에 봐요', 'sh60 g13i agent rv site mkt'), ('물건이 끊기지 않는 가게', '잘 팔릴 때 물건이 없어요', 'sh90 g13i agent rv site mkt supply'), ('국내와 해외 함께 팔기', '해외 주문도 받고 싶어요', 'sh90 g68 agent rv site mkt supply red dub exm intro buyer'), ('유통 회사 한 해', '거래처와 직원이 늘어 손으로는 안 돼요', 'sh90 p68 u500 agent rv site mkt supply red part due s2 life')]),
('TUR','숙박·관광','호텔, 펜션, 여행사, 관광지, 체험장',['예약 프로그램과 직접 잇는 일','현지인 감수비','광고비'],[('외국 손님 맞이', '외국 손님 물음에 답을 못 해요', 'dub obot rv site lang'), ('외국 손님 부르기', '좋은 곳인데 해외에 알려지지 않았어요', 'dub obot rv site lang sh20'), ('직원까지 준비된 곳', '성수기마다 새 직원을 가르쳐요', 'dub obot rv site lang sh60 g13i'), ('줄 서지 않는 관광지', '주말이면 줄이 두 시간이에요', 'dub obot rv site lang2 sh90 wait red'), ('말이 통하는 리조트', '같은 질문을 네 나라 말로 받아요', 'dub obot rv site lang2 chat sh90 g68 wait s1'), ('관광 단지 한 해', '개장 기념과 해외 홍보를 함께 해야 해요', 'dub obot rv site lang2 chat sh90 p68 u500 wait s2 book red')]),
('EDU','학원·교육','학원, 직업학교, 평생교육원, 유치원 재단',['교재 저작권 이용료','광고비','합격과 성적 보장'],[('상담 놓치지 않기', '수업 중에 온 상담 전화를 놓쳐요', 'agent site mkt rv sh10'), ('선생님 일 덜기', '공지와 평가 글을 밤마다 써요', 'agent site mkt rv sh10 g13i'), ('새 학기 모집', '모집 철마다 처음부터 만들어요', 'agent site mkt intro sh60 g13i'), ('지점이 있는 학원', '지점마다 안내가 달라요', 'agent site mkt rv sh90 g13i wait'), ('교직원 모두 배우기', '선생님마다 AI 쓰는 수준이 달라요', 'agent site mkt rv sh90 p68 s1 red'), ('교육재단 한 해', '여러 학교와 학원을 한 번에 바꾸려 해요', 'agent site mkt rv sh90 p168 s2 book red wait')]),
('LOG','운송·물류','화물 운송, 창고, 택배, 포장 이사 회사',['배차 프로그램과 직접 잇는 일','차량 정비와 보험','위치 추적 장치값'],[('상차장 줄 줄이기', '차가 몰리는 시간에 한 시간씩 기다려요', 'wait intro'), ('사무실 일 덜기', '배차표와 정산표를 손으로 맞춰요', 'wait g13i'), ('차와 계약 지키기', '차가 서고 운임 계약은 바뀌어요', 'wait g13i spare red intro'), ('거래처가 끊겨도 버티기', '큰 화주 한 곳에 기대고 있어요', 'wait g13i spare red intro supply'), ('사고 줄이는 물류', '사람이 바뀔 때마다 사고가 나요', 'wait g68 spare red supply psafe craft'), ('물류 그룹 한 해', '협력 운송사까지 함께 바꿔야 해요', 'wait p68 u500 spare red supply psafe craft part book intro')]),
('AGR','농업·농식품','농업법인, 산지 유통센터, 전통식품 공장',['식품 시험과 인증 수수료','운송비와 통관비','수확량과 판매량 보장'],[('첫 해외 바이어', '해외에 팔고 싶은데 첫 메일부터 막혀요', 'buyer show mail intro exm dub'), ('팔고 배우기', '젊은 직원이 없어 서류가 밀려요', 'buyer show mail intro exm dub g13i'), ('고른 품질로 팔기', '철마다 맛과 크기가 달라 반품이 와요', 'buyer show mail intro exm dub g13i drift sh15'), ('이야기로 파는 농산물', '우리 이야기를 보여 줄 영상이 없어요', 'buyer show mail intro exm dub g13i drift sh60 red'), ('농식품 수출 회사', '원료 한 가지가 모자라면 공장이 서요', 'buyer show mail intro exm dub g68 drift sh90 supply'), ('농식품 그룹 한 해', '산지, 공장, 수출을 함께 키우려 해요', 'buyer show mail intro exm dub p68 u500 drift sh90 supply spare due book')]),
('CAR','요양·돌봄','요양원, 주야간보호, 방문요양, 복지 법인',['장기요양 청구 대행','간호와 의료 판단','평가 등급 보장'],[('서류와 첫 안내', '서류 때문에 어르신 볼 시간이 없어요', 'care talk obot site intro'), ('직원 교육까지', '새 요양보호사가 일을 배우기 어려워요', 'care talk obot site intro g13i'), ('가족이 믿는 시설', '가족 문의에 늘 늦게 답해요', 'care talk obot site intro g13i wait s1'), ('베테랑의 손길 남기기', '오래 일한 분이 그만두면 어르신이 힘들어해요', 'care talk obot site intro g13i wait s2 craft'), ('시설 여러 곳 법인', '시설마다 소식과 기록이 달라요', 'care talk obot site intro g68 wait s2 craft news'), ('복지 법인 한 해', '설립 기념과 직원 교육을 함께 하려 해요', 'care talk obot site intro p68 u500 wait s2 craft news book red spare')])]
for a,b,c,d,e in IND:
    for t,x in zip(TIER,e):P[a,t]=x
