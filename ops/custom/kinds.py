'''기관 다섯 갈래: 지금 쓰는 앱, 틈새, 먼저 권할 앱 10, 맞춤 앱 100, 고르는 값. python3 ops/custom/kinds.py → kinds.json'''
import json,os,subprocess
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
JS="global.window={};const fs=require('fs');new Function(fs.readFileSync('ops/city/lib.js','utf8')+fs.readFileSync('ops/city/g.js','utf8')+';window.DB=DB')();console.log(JSON.stringify(Object.keys(window.DB).map(k=>({id:k,n:window.DB[k].n,h:window.DB[k].h}))))"
G=json.loads(subprocess.check_output(['node','-e',JS],cwd=R));UA=[x for x in json.load(open(R+'ops/univ/apps.json')) if x['id'].startswith('ua-')];SA=json.load(open(R+'ops/sme/apps.json'))['common']
A={}
for l,p in((G,'/city/g/'),(UA,'/univ/'),(SA,'/sme/')):
    for x in l: assert x['id'] not in A;A[x['id']]=dict(n=x['n'],h=x['h'],u=p+x['id']+'/')
g=lambda i,n=10:[x['id'] for x in G[i:i+n]]
def w(s): return s.split()
sc=lambda c,n=10:[x['id'] for x in SA if x['c']==c][:n]
GC=['민원실','총무와 인사','기획과 예산','의회와 감사','계약과 회계','복지','안전과 건설','교통과 환경','홍보와 문화관광','농정, 경제, 인구']
uc={};[uc.setdefault(x['c'],[]).append(x['id']) for x in UA]
AI=w('sa-ai-first sa-ai-ask sa-ai-rule sa-ai-30 sa-ai-check sa-data-ready sa-auto-find sa-hack sa-know-how sa-file-name')
MO='행정안전부 2026년 공공앱 운영 성과평가(2026년 12월 22일 발표)'
K=dict(
g=dict(used=[['주민용 공공앱','시·도와 시·군·구 116곳이 263개를 운영합니다. 올해 평가에서 57개가 폐기 권고를 받았습니다.'],['부서 업무','접수와 결재는 행정 시스템에서 하고, 그 앞뒤의 날짜 계산과 표, 답변 초안은 엑셀과 한글로 만드는 일이 남습니다.']],
 gap='주민에게 앱을 하나 더 깔아 달라고 하기보다, 직원이 날마다 되풀이하는 계산과 글을 먼저 줄이는 쪽이 비어 있습니다. 설치 없이 주소로 열려 내려받기 수를 채울 걱정도 없습니다.',src=[MO],
 ten=[('due-calc','휴일을 빼고 세다 하루를 놓치는 일'),('reply-make','비슷한 답변을 처음부터 다시 쓰는 일'),('easy-words','주민이 되묻게 만드는 어려운 말'),('info-due','청구마다 다른 답변 날짜'),('mask-info','공개 전에 손으로 지우는 전화번호'),('subsidy-settle','영수증과 돌려줄 돈 맞추기'),('council-list','부서마다 흩어진 자료 요구'),('contract-way','금액마다 달라지는 계약 방법'),('visit-note','방문 뒤 다시 적는 기록'),('damage-sum','전화로 받은 피해 숫자 더하기')],
 cats=[(GC[i],g(i*10)) for i in range(10)],
 opt=[['무료로 쓰기','부서 앱 100개를 주소로 바로 엽니다','0원'],['한 분야 키트','민원 업무, 돌봄과 안전, 지역 살림 가운데 하나','1년 1,900,000원'],['모두 담은 앱 키트','부서 앱 100개와 가게, 외국인 주민용 앱까지','1년 4,900,000원'],['우리 지역 앱 홈페이지','이름과 마크, 맞춤 앱 10개와 주민 앱 100개','10,000,000원부터']]),
p=dict(used=[['국민용 공공앱','공공기관 128곳이 230개를 운영합니다. 올해 평가에서 12개가 폐기 권고를 받았습니다.'],['내부 업무','결재와 회계는 기관 시스템을 쓰고, 정보공개 날짜, 자료 요구, 과업지시서 초안은 담당자가 따로 챙기는 일이 남습니다.']],
 gap='국민용 앱을 늘리는 일보다 담당자 한 사람이 따로 만든 표에 기대는 업무가 비어 있습니다. 날짜와 계산을 한 화면으로 옮기면 담당자가 바뀌어도 일이 이어집니다.',src=[MO],
 ten=[('info-due','정보공개 답변 날짜'),('mask-info','공개 문서의 개인정보 가리기'),('council-list','국회와 감사 자료 요구 모으기'),('hard-questions','심사와 국정감사 앞 예상 질문'),('work-spec','지난 문서를 베껴 쓰는 과업지시서'),('quote-compare','업체마다 다른 견적 양식'),('inspect-note','계약과 결과물 맞춰 보기'),('split-check','나눠 산 것으로 보일 계약 찾기'),('handover','담당자가 바뀔 때 끊기는 일'),('sa-ai-rule','직원마다 다른 AI 사용 기준')],
 cats=[('민원과 답변',g(0)),('총무와 인사',[x for x in g(10) if x!='leave-days']+['sa-one-on-one']),('기획과 예산',w('one-page kpi-rate spend-rate subsidy-settle match-fund back-plan contest-plan sa-year-plan sa-week-goal sa-meeting-cut')),('자료 요구와 감사',g(30)),('계약과 회계',g(40)),('사람과 근무',w('sa-hire-day sa-leave-day sa-parent-leave sa-flex-week sa-interview-score sa-harass sa-disabled sa-notice-staff sa-first-90 sa-gap-cover')),('안전과 시설',w('patrol work-safe crowd-safe alert-text work-notice defect-term sa-risk sa-heat sa-fire sa-contractor')),('홍보와 행사',w('press-draft title-check card-news visitor-count public-notice sample-size visitor-words photo-consent sa-insta-week sa-event')),('AI와 자료 정리',AI),('협력사와 중소기업',w('biz-visit sa-gov-shop sa-sub-60 sa-index-price sa-mou sa-accept sa-vendor-score sa-nda sa-new-client sa-partial-pay'))],
 opt=[['무료로 쓰기','이 제안서의 앱을 주소로 바로 엽니다','0원'],['직원 실습','AI 특강 반나절, 직원이 하는 일로 연습합니다','800,000원'],['기관에 맞춘 앱','기관 양식과 규정을 넣어 새로 만듭니다','하는 일을 듣고 견적']]),
o=dict(used=[['모금과 후원 관리','온라인 모금 서비스와 비영리용 회계 프로그램이 자동이체, 기부금 영수증을 맡습니다.'],['활동 기록과 정산','봉사자 배치, 방문 기록, 보조금 정산표는 엑셀과 메신저로 따로 챙기는 일이 남습니다.']],
 gap='돈을 받는 앞쪽은 좋은 프로그램이 많습니다. 받은 돈을 쓰고, 기록하고, 보고하는 뒤쪽이 비어 있습니다. 지금 쓰는 회계 프로그램은 그대로 두고 그 앞뒤 일을 줄입니다.',src=['비영리 회계 프로그램 얼마에요 비영리의 공개 안내글','온라인 모금 플랫폼 도너스 관련 보도(더나은미래)'],
 ten=[('subsidy-settle','보조금 정산과 돌려줄 돈'),('contest-plan','공모 마감에 몰리는 준비'),('one-page','사업마다 새로 쓰는 계획서'),('helper-match','봉사자 자리 나누기'),('visit-note','방문 뒤 다시 적는 기록'),('care-cycle','누구에게 언제 연락할지'),('photo-consent','행사 사진을 쓸 때 받는 동의'),('card-news','활동 소식을 카드로 나누기'),('sa-receipt-miss','빠진 증빙 찾기'),('handover','한 사람이 도맡은 일 넘기기')],
 cats=[('사업과 보조금',w('one-page kpi-rate spend-rate subsidy-settle match-fund back-plan contest-plan award-draft per-head sa-support-fit')),('돌봄과 방문',g(50)),('봉사와 행사',w('event-order crowd-safe photo-consent visitor-count festival-money sample-size sa-event job-fair sa-accident staff-poll')),('알림과 홍보',w('press-draft title-check card-news public-notice visitor-words easy-words faq-card sa-insta-week sa-notice-staff sa-news')),('회의와 총무',w('handover duty-roster trip-cost meeting-note meeting-cost new-staff hard-questions data-reuse sa-week-goal sa-file-name')),('돈과 장부',w('sa-cash-days sa-fixed-cut sa-receipt-miss sa-withhold sa-keep-tax sa-close-month sa-receipt-money sa-partial-pay sa-crisis-30 sa-tax-ask')),('계약과 구매',w('quote-compare vat-split work-spec inspect-note split-check sa-mou sa-nda sa-contract-end sa-accept sa-contract-read')),('사람과 근무',w('sa-hire-day sa-leave-day sa-parent-leave sa-interview-score sa-offer sa-harass sa-first-90 sa-one-on-one sa-gap-cover sa-know-how')),('상담과 응대',w('reply-make delay-note transfer-note abuse-log repeat-close mask-info sa-sorry sa-reply-speed sa-privacy gift-check')),('AI와 안전',w('sa-ai-first sa-ai-ask sa-ai-rule sa-ai-30 sa-ai-check sa-auto-find sa-hack sa-fire sa-safety-edu sa-duty-year'))],
 opt=[['무료로 쓰기','이 제안서의 앱을 주소로 바로 엽니다','0원'],['모임 운영 서식 묶음','회칙, 회의록, 회비 장부, 총무 넘겨주기','1년 480,000원'],['복지 단체 신청 글 묶음','복지관과 상담 단체용','1년 900,000원'],['단체에 맞춘 앱','단체 양식으로 새로 만듭니다','하는 일을 듣고 견적']]),
a=dict(used=[['회원 앱','공지, 회원 수첩, 회원 검색, 알림을 묶은 앱이 많습니다. 한국전기공업협동조합 e수첩, 협회용 서비스 스마트 모임이 그런 예입니다.'],['교육과 출결','연수 교육과 출결을 맡는 협회용 앱도 따로 있습니다.']],
 gap='지금 앱은 협회 소식을 회원에게 보냅니다. 회원사가 자기 회사 일을 하는 데 쓰는 앱은 드뭅니다. 원가, 대금, 안전, 급여처럼 날마다 쓰는 화면을 협회 이름으로 드리면 회원이 협회를 찾을 까닭이 늘어납니다.',src=['애플 앱스토어의 한국전기공업협동조합 e수첩, 스마트 모임, 올댓페이(협회회원관리) 소개'],
 ten=[('easy-words','회원이 되묻는 어려운 공문'),('faq-card','같은 질문에 답하는 전화'),('subsidy-settle','협회 사업 정산'),('meeting-note','이사회와 위원회 뒤 정리'),('sa-index-price','재료값이 올랐을 때 단가 요청'),('sa-sub-60','하도급대금 60일 확인'),('sa-price-floor','팔면 손해 보는 값 찾기'),('sa-demand-1','밀린 대금 첫 연락'),('sa-risk','위험성평가 점수'),('sa-duty-year','회원사가 놓치는 법정 교육')],
 cats=[('사무국 총무',w('handover duty-roster trip-cost meeting-note meeting-cost new-staff event-order award-draft staff-poll sa-file-name')),('회원 알림과 홍보',w('easy-words faq-card title-check card-news press-draft public-notice photo-consent sample-size sa-news hard-questions')),('협회 사업과 계약',w('one-page kpi-rate spend-rate subsidy-settle back-plan contest-plan quote-compare work-spec inspect-note sa-mou')),('회원사 돈과 자금',sc('돈과 자금')),('회원사 세금과 장부',sc('세금과 장부')),('회원사 사람과 급여',sc('사람과 급여')),('회원사 계약과 대금',w('sa-demand-1 sa-demand-2 sa-cert-mail sa-time-limit sa-sub-60 sa-index-price sa-contract-read sa-nda sa-late-penalty sa-tech-ask')),('회원사 영업과 견적',sc('영업과 견적')),('회원사 생산과 품질',sc('생산과 품질')),('회원사 안전과 의무',w('sa-risk sa-safety-edu sa-accident sa-serious sa-heat sa-msds sa-duty-year sa-ladder sa-fire sa-privacy'))],
 opt=[['무료로 쓰기','이 제안서의 앱을 주소로 바로 엽니다','0원'],['회원사 모두 쓰기','회원사 수에 따라 정한 값입니다. 100곳까지, 300곳까지, 1,000곳까지, 1,001곳부터','1년 1,900,000 / 3,900,000 / 6,900,000 / 9,900,000원'],['업종 맞춤 앱 10개','회원사가 바라는 일로 새로 만듭니다','5,000,000원'],['전용 앱 홈페이지','협회나 조합 이름과 마크, 업종 앱, 전용 첫 화면','10,000,000원']]),
s=dict(used=[['학부모 알림','아이엠스쿨, 하이클래스, e알리미, 학교종이가 가정통신문, 설문, 방과후 신청을 맡고 있습니다.'],['학사와 행정','성적과 등록은 학사 시스템에서 하고, 반환금 계산, 분반 수, 안내문 초안은 담당자가 따로 만드는 일이 남습니다.']],
 gap='알림 앱은 이미 많습니다. 행정실과 교무, 학과 사무실이 학기마다 되풀이하는 계산과 안내문이 비어 있습니다. 알림은 지금 쓰는 앱으로 보내고, 보낼 글과 숫자를 저희 화면에서 만듭니다.',src=['지디넷코리아 2023년 6월 14일 아이엠스쿨·하이클래스 비교 기사','한국교육신문의 e알리미 기사','애플 앱스토어의 학교종이 소개'],
 ten=[('ua-refund','날짜마다 달라지는 등록금 반환'),('ua-section-count','학기마다 다시 정하는 분반'),('ua-room-use','비어 있는 강의실 찾기'),('ua-syllabus','빠진 칸이 많은 강의계획서'),('ua-double-aid','장학금 이중 지원'),('ua-ai-level','과제마다 다른 AI 허용 단계'),('ua-visa-remind','유학생 체류 연장 날짜'),('ua-labor-cost','연구비 인건비 계산'),('ua-info-open','정보공시 숫자 다시 보기'),('ua-student-reply','학생회 요구에 답하는 글')],
 cats=list(uc.items()),
 opt=[['무료로 쓰기','이 제안서의 앱을 주소로 바로 엽니다','0원'],['행정 효율 묶음','대학 행정 앱 100개와 서식 610종, 직원 교육 1회','1년 4,900,000원'],['맞춤 앱 10개','학칙과 업무에 맞춰 새로 만듭니다','5,000,000원'],['전용 홈페이지 묶음','학교 이름과 마크, 맞춤 앱 10개, 교직원과 학생용 앱','첫해 19,800,000원, 둘째 해부터 9,900,000원']]))
for k,v in K.items():
    ids=[i for c,l in v['cats'] for i in l];assert len(ids)==100==len(set(ids)) and all(len(l)==10 for c,l in v['cats']) and len(v['cats'])==10,(k,len(ids),[i for i in ids if ids.count(i)>1],[(c,len(l)) for c,l in v['cats']])
    assert len(v['ten'])==10
    for i in ids: assert os.path.exists(R+A[i]['u'][1:]+'index.html'),i
    v['cats']=[[c,[A[i] for i in l]] for c,l in v['cats']];v['ten']=[dict(A[i],w=y) for i,y in v['ten']]
json.dump(K,open(H+'/kinds.json','w'),ensure_ascii=False);print('갈래',len(K))
