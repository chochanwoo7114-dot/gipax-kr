"""상품 구조. 홈 이름이 아니라 손님의 불편으로 묶는다. 한 줄: 갈래 | 상품 묶음 | 손님이 겪는 불편 | 덜어 주는 일
값과 상품 이름은 pay/products.js 에만 있다. 여기에는 적지 않는다."""
CAT=[('cash','돈이 막혔어요'),('cost','새는 돈을 막고 싶어요'),('people','사람 쓰는 일이 어려워요'),('duty','기한과 규칙이 무서워요'),('hand','손이 모자라요'),('sell','손님이 안 와요'),('out','더 넓은 곳에 팔고 싶어요'),('start','새로 시작해요'),('boss','혼자 결정하기 벅차요'),('house','집과 가게, 땅이 걱정돼요'),('parent','부모님과 내 노후가 걱정돼요'),('life','관청 일을 혼자 하기 힘들어요')]
RAW='''cash|baddon|외상값을 달라고 말하기가 어렵고, 자꾸 밀려요|독촉 글, 장부, 지급명령 준비를 순서대로 놓아 줍니다
cash|cash|석 달 뒤에도 월급을 줄 수 있을지 모르겠어요|들어올 돈과 나갈 돈을 13주 표 한 장으로 만듭니다
cash|inv|물건은 나갔는데 돈은 몇 달 뒤에 들어와요|거래처마다 돈 받는 조건을 나란히 놓고 고칠 말을 정합니다
cash|stock|안 팔린 재고가 창고비만 먹고 있어요|재고를 나누고, 값을 정하고, 넘길 곳까지 찾습니다
cash|refi|이자가 너무 많이 나가는데 갈아타도 되는지 모르겠어요|지금 대출과 바꿀 조건을 비용까지 넣어 견줍니다
cash|bizcredit|신용 점수 때문에 대출이 막혔어요|점수를 깎는 습관을 찾아 90일 할 일로 바꿉니다
cash|rbf|담보가 없어서 자금을 못 구해요|제안받은 조건의 진짜 비용을 같은 자로 잽니다
cash|fxg|환율이 오를 때마다 이익이 사라져요|버틸 수 있는 환율을 셈하고 미리 할 일을 정합니다
cash|policy|정책자금 서류를 어디서부터 써야 할지 막막해요|사업계획서 칸을 하나씩 채우게 합니다
cost|margin|열심히 파는데 남는 게 없어요|단가를 다시 셈하고 올려 달라고 할 근거를 만듭니다
cost|unitcosth|원재료 값이 올라도 납품 단가는 그대로예요|개당 원가를 셈하고 협의할 자료로 바꿉니다
cost|subcuth|통장에서 매달 뭐가 빠져나가는지 모르겠어요|정기 결제와 보험을 골라내 끊을 것을 정합니다
cost|spend|법인카드를 어디에 쓰는지 관리가 안 돼요|쓰는 규칙과 점검표를 만들어 줍니다
cost|energyh|전기요금이 왜 이렇게 나오는지 모르겠어요|고지서 숫자를 풀어 줄일 곳을 짚어 줍니다
cost|logisticsh|택배비가 이익을 다 가져가요|크기별 단가와 반품비를 갈라 줄일 곳을 찾습니다
cost|together|혼자 사면 비싸고, 여럿이 사려니 복잡해요|품목과 수량을 모아 한 장 요청서로 견적을 받습니다
cost|usedmachineh|새 장비는 비싸고, 노는 장비는 처치 곤란이에요|살 때와 팔 때 값을 견줄 표를 만듭니다
people|insa|직원을 뽑았는데 계약서와 급여가 자신 없어요|계약서, 명세서, 급여 셈을 파일로 바로 씁니다
people|hireh|공고를 올려도 지원자가 없어요|공고 문장을 고치고 올릴 곳을 정합니다
people|foreignh|외국인 직원 비자와 신고 날짜를 놓칠까 불안해요|직원마다 챙길 날과 서류를 정리합니다
people|shifth|매달 근무표 짜느라 하루를 다 써요|휴가와 규칙을 넣은 한 달 근무표를 만듭니다
people|ewah|직원이 급여를 미리 달라는데 줘도 되나 싶어요|한도와 정산 방법, 신청서를 갖춥니다
people|trainshorth|신입이 올 때마다 같은 말을 되풀이해요|가르칠 일을 짧은 영상 대본으로 바꿉니다
people|equityh|성과급을 주고 싶은데 기준을 못 정하겠어요|손익에서 줄 수 있는 돈과 나누는 기준을 정합니다
people|voiceh|직원 불만이 터지고 나서야 알아요|건의 받는 창구와 답변 서식을 만듭니다
people|workcare|부모님을 돌보느라 직원이 그만둬요|휴가 규정과 근무 조정표를 만듭니다
duty|firstsub|챙길 의무가 많아서 꼭 하나씩 놓쳐요|날짜를 알려 주고, 전화와 경리까지 나눠 맡습니다
duty|safety|사고가 나면 대표가 책임진다는데 준비한 게 없어요|위험성평가부터 교육 일지까지 서류를 갖춥니다
duty|guard|해킹 당하면 어쩌나 싶은데 볼 사람이 없어요|위험한 곳을 찾고 막는 순서를 정합니다
duty|tax|신고철만 되면 밤을 새워요|신고 자료를 모으고 나누는 일을 덜어 줍니다
duty|taxpro|거래처 자료를 받는 데만 며칠이 걸려요|자료 요청과 분류를 한곳에서 합니다
duty|law|내용증명, 계약서를 쓰려니 겁부터 나요|상황에 맞는 서식을 골라 칸만 채웁니다
duty|rulekeep|지원금 정산이 틀려서 돌려줄까 봐 불안해요|기준이 바뀌면 알리고, 내기 전에 점검합니다
duty|bugcatch|홈페이지가 고장 난 걸 손님이 먼저 알아요|화면을 직접 열어 보고 급한 것부터 적어 줍니다
duty|bugzero|컴퓨터가 느리고 자꾸 멈춰요|사무실 PC의 문제를 찾아 정리합니다
hand|cdoutcome|바쁠 때 전화를 못 받아 손님을 놓쳐요|묻는 말에 AI가 먼저 답하고 내용을 남깁니다
hand|agentbuild|밤에 온 문의에 답할 사람이 없어요|우리 업종에 맞춘 상담원을 만들어 드립니다
hand|faqbot|배송 언제 와요, 주차 되나요, 같은 질문에 하루가 다 가요|확인해 둔 답을 홈페이지 챗봇이 바로 보여 줍니다
hand|bizauto|같은 일을 날마다 손으로 하고 있어요|되풀이하는 일 하나를 자동으로 바꿉니다
hand|aitx|AI를 쓰라는데 어디에 써야 할지 모르겠어요|우리 일을 살펴 먼저 바꿀 곳을 짚습니다
hand|mtg|글 쓰고 정리하는 데 시간이 다 가요|할 일을 말하면 AI가 초안을 만듭니다
hand|bundle|서비스를 따로따로 사려니 비싸고 헷갈려요|인사, 세무, 안전 같은 일을 한 이용권으로 묶었습니다
hand|allaccess|이것저것 조금씩 다 필요해요|여러 홈의 자료를 한 번에 엽니다
hand|carecenter|센터 일보다 서류가 더 많아요|평가 서류와 보호자 문의를 나눠 맡습니다
hand|govai|민원 답변과 안내문이 끝이 없어요|자주 묻는 답과 쉬운 안내문을 만들어 둡니다
sell|review|나쁜 리뷰에 뭐라고 답해야 할지 모르겠어요|답글을 쓰고 가게 정보를 바로잡습니다
sell|webstudio|홈페이지가 없거나 너무 낡았어요|손님이 볼 화면을 만들고 돌봅니다
sell|news|좋은 소식이 있어도 아무도 몰라요|보도자료를 쓰고 내보냅니다
sell|content|블로그와 영상을 올릴 시간이 없어요|한 달 치 글과 짧은 영상을 만들어 드립니다
sell|shortsad|광고 영상을 올려야 하는데 찍을 사람도 시간도 없어요|제품 사진 한 장을 한 달 치 쇼츠 광고로 바꿔 드립니다
sell|brand100|옆집과 다른 점을 설명하지 못하겠어요|이름, 약속, 이야기, 값을 차례로 정합니다
out|export|해외에 팔고 싶은데 첫 바이어를 못 찾겠어요|관세 확인부터 바이어 연락까지 순서로 갑니다
out|kbeauty|화장품을 수출하려니 나라마다 규정이 달라요|갈 나라를 정하고 첫 준비를 함께합니다
out|dub|우리 영상을 외국 사람이 못 알아들어요|다른 나라 말로 목소리를 입힙니다
out|meditour|외국인 환자 문의에 답을 못 해요|여러 나라 말로 묻는 말에 먼저 답합니다
out|superapp|해외에서 팔릴지 작게 시험해 보고 싶어요|적은 양으로 시험하는 계획을 세웁니다
out|jodal|관공서에 팔고 싶은데 입찰이 어려워요|서류, 공고 읽기, 제안서를 차례로 돕습니다
start|bigday|첫 직원, 개업, 납품 날이 코앞이에요|그날 필요한 서류를 한 벌로 묶었습니다
hand|ready|자료는 있는데 끝까지 해 줄 사람이 없어요|보내 주신 자료로 교육판, 작업 책, 소개서를 완성해 드립니다
start|who|뭘 사야 할지 모르겠어요, 제 처지에 맞는 걸 골라 주세요|쓰는 분의 처지에 맞춰 한 벌로 묶었습니다
start|solo|혼자 시작하는데 뭐부터 할지 모르겠어요|첫 달에 할 일을 순서로 놓았습니다
start|challenge|정부 창업 대회에 나가 보고 싶어요|신청서와 발표를 심사 기준에 맞춥니다
start|rejob|일을 그만두고 다시 시작해야 해요|이력서를 고치고 첫 수익까지 30일 계획을 세웁니다
start|seniorpro|오래 쌓은 경력을 쓸 곳이 없어요|경력을 한 장으로 줄이고 자문 메뉴로 만듭니다
start|creator|내 경험을 책으로 내고 싶어요|원고를 읽고 고칠 곳을 적어 드립니다
boss|ceo|물어볼 사람이 없어 혼자 끙끙 앓아요|고민 여덟 가지를 점검하고 먼저 풀 것을 정합니다
boss|halfday|임원을 뽑을 돈은 없는데 판단이 어려워요|필요한 분야 전문가를 반나절만 씁니다
boss|ceoclass|배우고 싶은데 시간도 순서도 없어요|내 고민에 맞춰 4주 수업으로 짭니다
boss|ieum|회사를 누구에게 어떻게 넘길지 막막해요|세금, 가족, 후계자를 10년 계획으로 폅니다
boss|qlens|숫자를 봐도 무슨 뜻인지 모르겠어요|숫자 읽는 법을 한 달 동안 배웁니다
house|jeonse|전세금을 떼일까 봐 무서워요|계약 전과 후에 볼 것을 순서대로 짚습니다
house|precheck|새 집 하자를 어떻게 적어 내야 하나요|방마다 사진과 하자를 정리해 제출합니다
house|landlord|세입자 날짜와 돈을 자꾸 잊어요|계약, 만료, 월세를 장부 하나로 봅니다
house|vacancy|가게가 비어 있어 관리비만 나가요|비어 있는 비용을 셈하고 모집 글을 만듭니다
house|lease|건물주가 임대료를 올려 달래요|올릴 수 있는 폭을 알고 협의 글을 씁니다
house|safehome|부모님이 집에서 넘어질까 걱정돼요|위험한 곳을 찾고 공사 견적을 견줍니다
house|binjip|물려받은 빈집을 어떻게 할지 모르겠어요|팔기, 고치기, 빌려주기를 놓고 견줍니다
house|landplan|개발된다는 땅 이야기가 진짜인지 모르겠어요|정부 계획에 있는지 확인하는 순서를 줍니다
house|landpension|땅은 있는데 쓸 돈이 없어요|연금, 보상, 임대 가운데 맞는 길을 찾습니다
house|auction|경매를 배우고 싶은데 실수할까 겁나요|권리와 상한가를 표로 확인하며 배웁니다
house|npl|부실채권이 뭔지 설명을 들어도 모르겠어요|구조와 위험을 쉬운 지도로 봅니다
parent|carer|부모님 돌봄이 나한테만 몰려요|쓸 수 있는 제도와 가족 분담표를 만듭니다
parent|dfamily|치매 진단을 받았는데 뭘 신청해야 하나요|신청할 순서를 우리 가족에 맞춥니다
parent|ansim|멀리 계신 부모님이 잘 계신지 불안해요|살펴볼 것과 형제끼리 나눌 일을 정합니다
parent|donghaeng|병원에 가도 뭘 물어야 할지 몰라요|물을 말과 약을 노트 하나에 적습니다
parent|senior|요양원, 재활, 장례를 한꺼번에 알아봐야 해요|지금 상황에서 갈 길을 순서로 놓습니다
parent|ending|갑자기 떠나면 가족이 아무것도 몰라요|재산, 연락처, 바람을 한 권에 적습니다
parent|digital|부모님이 스마트폰 사기를 당할까 걱정돼요|막는 설정과 거절하는 말을 큰 글씨로 줍니다
parent|baeum|나이 들어 배우려니 따라가기 힘들어요|큰 글씨와 느린 순서로 배웁니다
parent|remarry|재혼하고 싶은데 재산과 자녀가 걸려요|미리 정할 약속을 서식으로 적습니다
life|teum|상속, 법원, 관청 일을 물어볼 데가 없어요|주제마다 할 일, 서류, 물을 말을 알려 줍니다
life|debt|빚 상담 온 주민에게 뭐라고 안내해야 하나요|제도를 비교한 교육 자료를 드립니다'''
R=[r.split('|') for r in RAW.split('\n')]
# 이어서 필요한 것: 앞의 일을 끝낸 사람이 다음에 겪는 불편
NEXT=dict(ready='halfday',faqbot='agentbuild',shortsad='content',baddon='cash',cash='refi',inv='baddon',stock='margin',refi='bizcredit',bizcredit='policy',rbf='cash',fxg='unitcosth',policy='cash',margin='unitcosth',unitcosth='margin',subcuth='spend',spend='subcuth',energyh='subcuth',logisticsh='margin',together='logisticsh',usedmachineh='cash',insa='safety',hireh='insa',foreignh='insa',shifth='insa',ewah='insa',trainshorth='safety',equityh='insa',voiceh='insa',workcare='insa',firstsub='insa',safety='insa',guard='bugzero',tax='cash',taxpro='bizauto',law='baddon',rulekeep='govai',bugcatch='webstudio',bugzero='guard',cdoutcome='firstsub',agentbuild='cdoutcome',bizauto='firstsub',aitx='bizauto',mtg='bizauto',bundle='firstsub',allaccess='bundle',carecenter='rulekeep',govai='rulekeep',review='webstudio',webstudio='content',news='content',content='dub',brand100='webstudio',export='dub',kbeauty='export',dub='export',meditour='dub',superapp='export',jodal='rulekeep',bigday='insa',who='bigday',solo='firstsub',challenge='policy',rejob='solo',seniorpro='creator',creator='content',ceo='cash',halfday='cash',ceoclass='ceo',ieum='halfday',qlens='ceoclass',jeonse='precheck',precheck='safehome',landlord='lease',vacancy='landlord',lease='vacancy',safehome='carer',binjip='landpension',landplan='landpension',landpension='landplan',auction='npl',npl='auction',carer='workcare',dfamily='carer',ansim='donghaeng',donghaeng='safehome',senior='ending',ending='senior',digital='baeum',baeum='digital',remarry='ending',teum='ending',debt='govai')
