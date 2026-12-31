"""24개국 홈의 위쪽: 국기 줄, 상품 메뉴, 인사 동영상, 우리 홈과 앱 배너 (2026-12-27 대표 지시). build.py 가 부른다.
동영상 global/v/나라.mp4 는 한류지금 환영 영상(kwave/v)의 얼굴 부분만 잘라 만들었다. 인사말을 바꾸면 소리도 다시 만들어야 한다."""
import os,json,html
e=html.escape;R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
O='kr jp vn id in th sg tw hk au gb de fr it es ch ca br mx ae sa za us cn'.split()  # flags.webp 에 놓인 순서
HI=dict(kr=('ko','안녕하세요, 어서 오세요!'),jp=('ja','韓国へようこそ！'),vn=('vi','Chào mừng bạn đến Hàn Quốc!'),id=('id','Selamat datang di Korea!'),th=('th','ยินดีต้อนรับสู่เกาหลี!'),tw=('zh-Hant','歡迎來到韓國！'),cn=('zh-Hans','欢迎来到韩国！'),de=('de','Willkommen in Korea!'),ch=('de','Willkommen in Korea!'),fr=('fr','Bienvenue en Corée !'),it=('it','Benvenuti in Corea!'),es=('es','¡Bienvenidos a Corea!'),mx=('es','¡Bienvenidos a Corea!'),br=('pt','Bem-vindos à Coreia!'),ae=('ar','أهلًا بكم في كوريا!'),sa=('ar','أهلًا بكم في كوريا!'));HI['in']=('hi','कोरिया में आपका स्वागत है!')
for c in O:HI.setdefault(c,('en','Welcome to Korea!'))
# 상품 | 더 보기 | 한류 | 뷰티 | 병원 | 더빙 | 소리 켜기 | 소리 끄기 | 재생 | 멈춤 | AI 안내
I={k:v.split('|') for k,v in {
'ko':'상품|지팍스 오르빗의 다른 홈과 앱|한류 소식과 영상|한국 화장품을 해외에 파는 일을 돕습니다|한국 병원의 외국어 상담 도구|영상을 여러 나라 말로 더빙|소리 켜기|소리 끄기|재생|멈춤|영상 속 인물과 목소리는 AI로 만들었습니다.',
'en':'Products|More from GIPAX ORBIT|K-culture news and videos|Helps Korean beauty brands sell abroad|Multilingual consultation tools for Korean clinics|Video dubbing into many languages|Sound on|Sound off|Play|Pause|The person and voice in this video were made with AI.',
'ja':'商品|GIPAXのほかのサイトとアプリ|韓流ニュースと動画|韓国コスメの海外販売を支援|韓国の病院向け多言語相談ツール|動画を多言語に吹き替え|音を出す|音を消す|再生|停止|動画の人物と声はAIで作りました。',
'zh-Hans':'产品|GIPAX 的其他网站和应用|韩流资讯和视频|帮助韩国美妆品牌销往海外|韩国医院的多语言咨询工具|把视频配音成多种语言|打开声音|关闭声音|播放|暂停|视频中的人物和声音由 AI 制作。',
'zh-Hant':'產品|GIPAX 的其他網站和應用程式|韓流資訊和影片|協助韓國美妝品牌銷往海外|韓國醫院的多語言諮詢工具|把影片配音成多種語言|開啟聲音|關閉聲音|播放|暫停|影片中的人物和聲音由 AI 製作。',
'hi':'उत्पाद|GIPAX की अन्य साइटें और ऐप|K-कल्चर की ख़बरें और वीडियो|कोरियाई ब्यूटी ब्रांड को विदेश में बेचने में मदद|कोरियाई क्लीनिक के लिए कई भाषाओं में सलाह के टूल|वीडियो की कई भाषाओं में डबिंग|आवाज़ चालू करें|आवाज़ बंद करें|चलाएँ|रोकें|इस वीडियो का व्यक्ति और आवाज़ AI से बनाए गए हैं।',
'de':'Produkte|Mehr von GIPAX ORBIT|Neuigkeiten und Videos zur K-Kultur|Hilft koreanischen Kosmetikmarken beim Verkauf im Ausland|Mehrsprachige Beratung für koreanische Kliniken|Videos in viele Sprachen synchronisieren|Ton an|Ton aus|Abspielen|Pause|Person und Stimme in diesem Video wurden mit KI erstellt.',
'fr':'Produits|Les autres sites et apps de GIPAX|Actualités et vidéos de la K-culture|Aide les marques de beauté coréennes à vendre à l’étranger|Outils de consultation multilingues pour les cliniques coréennes|Doublage de vidéos en plusieurs langues|Activer le son|Couper le son|Lire|Pause|La personne et la voix de cette vidéo ont été créées avec l’IA.',
'it':'Prodotti|Altri siti e app di GIPAX|Notizie e video sulla K-culture|Aiuta i marchi di bellezza coreani a vendere all’estero|Strumenti di consulenza multilingue per le cliniche coreane|Doppiaggio di video in molte lingue|Attiva audio|Disattiva audio|Riproduci|Pausa|La persona e la voce di questo video sono state create con l’IA.',
'es':'Productos|Más sitios y apps de GIPAX|Noticias y videos de la cultura coreana|Ayuda a las marcas de belleza coreanas a vender en el extranjero|Herramientas de consulta en varios idiomas para clínicas coreanas|Doblaje de videos a muchos idiomas|Activar sonido|Quitar sonido|Reproducir|Pausa|La persona y la voz de este video se crearon con IA.',
'pt':'Produtos|Outros sites e apps da GIPAX|Notícias e vídeos da cultura coreana|Ajuda marcas de beleza coreanas a vender no exterior|Ferramentas de atendimento em vários idiomas para clínicas coreanas|Dublagem de vídeos em muitos idiomas|Ligar som|Desligar som|Reproduzir|Pausar|A pessoa e a voz deste vídeo foram criadas com IA.',
'vi':'Sản phẩm|Các trang và ứng dụng khác của GIPAX|Tin tức và video văn hóa Hàn Quốc|Giúp thương hiệu làm đẹp Hàn Quốc bán ra nước ngoài|Công cụ tư vấn đa ngôn ngữ cho phòng khám Hàn Quốc|Lồng tiếng video sang nhiều ngôn ngữ|Bật tiếng|Tắt tiếng|Phát|Dừng|Nhân vật và giọng nói trong video được tạo bằng AI.',
'id':'Produk|Situs dan aplikasi GIPAX lainnya|Berita dan video budaya Korea|Membantu merek kecantikan Korea berjualan di luar negeri|Alat konsultasi banyak bahasa untuk klinik Korea|Sulih suara video ke banyak bahasa|Nyalakan suara|Matikan suara|Putar|Jeda|Orang dan suara dalam video ini dibuat dengan AI.',
'th':'สินค้า|เว็บไซต์และแอปอื่นของ GIPAX|ข่าวและวิดีโอวัฒนธรรมเกาหลี|ช่วยแบรนด์ความงามเกาหลีขายในต่างประเทศ|เครื่องมือให้คำปรึกษาหลายภาษาสำหรับคลินิกเกาหลี|พากย์วิดีโอเป็นหลายภาษา|เปิดเสียง|ปิดเสียง|เล่น|หยุด|บุคคลและเสียงในวิดีโอนี้สร้างด้วย AI',
'ar':'المنتجات|مواقع وتطبيقات أخرى من GIPAX|أخبار ومقاطع عن الثقافة الكورية|نساعد علامات التجميل الكورية على البيع في الخارج|أدوات استشارة بعدة لغات للعيادات الكورية|دبلجة المقاطع إلى لغات كثيرة|تشغيل الصوت|إيقاف الصوت|تشغيل|إيقاف مؤقت|الشخص والصوت في هذا المقطع من صنع الذكاء الاصطناعي.'}.items()};assert all(len(v)==11 for v in I.values())
KW=dict(ko='',en='?lang=en',ja='?lang=en&tl=ja',de='?lang=en&tl=de',fr='?lang=en&tl=fr',es='?lang=en&tl=es',pt='?lang=en&tl=pt',vi='?lang=en&tl=vi',id='?lang=en&tl=id',th='?lang=en&tl=th',ar='?lang=en&tl=ar');KW['zh-Hans']='?lang=en&tl=zh-CN'
fl=lambda c:f'<i class="fl" style="--i:{O.index(c)}"></i>'
def flags(C,cur=''):
    n={'kr':('대한민국','대한민국','ko','/global/')};n.update({c:(ko,nm,p,f'/global/{c}/') for c,ko,nm,p,x in C});assert set(n)==set(O)
    return '<nav class="fb" aria-label="24개국 언어, 24 countries" dir="ltr"><div class="w">'+''.join(f'<a href="{n[c][3]}" lang="{n[c][2]}" title="{e(n[c][1])}" aria-label="{e(n[c][1])}"{" aria-current=true" if c==cur else ""}>{fl(c)}</a>' for c in O)+'</div></nav>'
def video(c,nm,l,lead=False):
    a=I[l];g=HI[c];return f'''<figure class="hv"{' id="st"' if lead else ''}><video id="hv" src="/global/v/{c}.mp4" poster="/global/v/{c}.jpg" width="768" height="800" muted playsinline preload="{'auto' if lead else 'metadata'}"{'' if lead else ' loop'} aria-label="{e(nm)}, {e(g[1])}"></video><figcaption><span id="hc">{fl(c)}{e(nm)}</span><b id="hg" lang="{g[0]}"{' dir="rtl"' if g[0]=='ar' else ''}>{e(g[1])}</b></figcaption><div class="hb">{'<button id="hp" aria-label="앞 나라">‹</button>' if lead else ''}<button id="hy" data-a="{e(a[8])}" data-b="{e(a[9])}">{e(a[8])}</button>{'<button id="hn" aria-label="다음 나라">›</button>' if lead else ''}<button id="hs1" data-a="{e(a[6])}" data-b="{e(a[7])}">{e(a[6])}</button>{'<a id="ho" href="/global/">이 나라 홈 열기</a>' if lead else ''}</div></figure>'''
def local(c,l,p):
    """그 나라 생활 앱 주소. 다섯 나라는 나라 첫 화면, 나머지는 앱 목록을 그 말로 연다"""
    return f'/local/{c}/' if c in('us','cn','jp','in','id') else f'/local/{c}/apps/'+('' if l==p else '?l='+l.split('-')[0])
def more(c,l,t,world,loc):
    a=I[l];z=[('/app/' if l=='ko' else world,'GIPAX ORBIT Super App',t['lw'],'75')]+([(loc,'LOCAL 456',t['la'].replace('{n}','19'),'180')] if loc else [])+[('/kwave/'+KW.get(l,'?lang=en').replace('&','&amp;'),'HALLYU NOW',a[2],'95'),('/kbeauty' if l=='ko' else '/en/kbeauty.html','K-Beauty Export',a[3],'93'),('/meditour' if l=='ko' else '/en/meditour.html','K-Meditour',a[4],'92'),('/dub' if l=='ko' else '/en/dub.html','GIPAX Dub',a[5],'94')]
    if c=='ae':z.append(('/dubai/'+{'ko':'ko/','ar':'ar/'}.get(l,''),'GIPAX ORBIT Dubai','',0))
    return f'<section class="k" id="more"><div class="w"><h2>{e(a[1])}</h2><ul class="bn">'+''.join(f'<li><a href="{u}">{mk(int(i)) if i else fl("ae")}<span><b dir="ltr">{n}</b>{d}</span></a></li>' for u,n,d,i in z)+'</ul></div></section>'
def mk(i):i-=1;return f'<i class="mk" style="--x:{i%15};--y:{i//15}"></i>'
def homes():
    t=open(R+'/200/index.html',encoding='utf8').read();return {h[3].replace('https://www.gipax.kr',''):(i,h[0],h[2]) for i,h in enumerate(json.JSONDecoder().raw_decode(t[t.index('H=[[')+2:])[0],1)}
# 파는 상품: 200홈 명단의 주소로 적는다. 명단에서 빠지면 만들 때 멈춘다
SELL=[('기관과 회사',['/city/','/libapp/','/univ/','/sme/','/biz/','/calldesk/','/sitecheck/','/newsroom/']),('서식과 문서',['/forms/','/library/','/coin/','/pdfxl/','/contract/','/subpack/','/safepack/','/memberforms/']),('교육과 책',['/doneclass/','/academy/','/solutioncheck/','/onelifebook.html','/historybook/','/campus/']),('해외와 콘텐츠',['/kbeauty','/meditour','/dub','/unicorn/d2c/','/export/','/avatar/','/proshorts/']),('이용권',['/sub/','https://chochanwoo7114-dot.github.io/gip-reserve/?p=ALL-ACCESS','/aikit/','/ten/'])]
SHOW=['/boss/','https://bojo24.co.kr/','https://policyfund.co.kr/','/welfare/','/cashflow/','/margin/','/baddon/','/tax/','/insa/','/safety/','/payslip/','/annual/','/bugcatch/','/agency/','/relief/','/senior/','/ansim/','/binjip/','/kwave/','/local/','https://matgimai.com/','https://baroapp.kr/','https://intelcore.kr/','https://newsengineai.com/']
H=homes()
def dm(t,h,c=''):return f'<details class="mn {c}" name="mn"><summary>{e(t)}</summary><div class="mp">{h}</div></details>'
def menu():return ''.join(dm(g,'<ul>'+''.join(f'<li><a href="{u}">{e(H[u][1])}</a></li>' for u in v)+'</ul>') for g,v in SELL)
def nations(P):
    """나라별 상품 메뉴: 국기를 고르면 그 나라 상품 10가지. P = {나라: (이름, [(이름, 값, 주소)])}"""
    return dm('나라별 상품','<div class="w"><div class="nf" role="group" aria-label="나라 고르기">'+''.join(f'<button data-n="{c}" aria-pressed="{"true" if c=="kr" else "false"}">{fl(c)}{e(P[c][0])}</button>' for c in O)+'</div>'+''.join(f'<ol data-l="{c}"{"" if c=="kr" else " hidden"}>'+''.join(f'<li><a href="{u}"><span>{e(n)}</span><b>{v:,}원</b></a></li>' for n,v,u in P[c][1])+'</ol>' for c in O)+'</div>','wide')
def tile(u):i,n,d=H[u];return f'<li><a href="{u}">{mk(i)}<span><b>{e(n)}</b>{e(d)}</span></a></li>'
def apps():
    import re;s=open(R+'/ops/in_build.py',encoding='utf8').read();A=eval(s[s.index('A=[')+2:s.index('\nGR=')],{});return ''.join(f'<li><a href="/in/{a[0]}/"><img class="ai" src="/in/{a[0]}/icon.svg?v=2" alt="" width="52" height="52" loading="lazy"><span><b>{e(a[1])}</b>{e(a[2])}</span></a></li>' for a in A),len(A)

def cross():
    """200홈의 십자 연결표를 그대로 가져온다(2026-12-27 대표 지시). 칸을 누르면 위, 아래, 왼쪽, 오른쪽 홈과 상품이 열린다. 이름과 상품은 누를 때 받는다"""
    t=open(R+'/200/index.html',encoding='utf8').read();d=json.JSONDecoder();h=d.raw_decode(t[t.index('H=[[')+2:])[0];x=d.raw_decode(t[t.index('X=[[')+2:])[0]
    ids=[i for r in x for i in r[1:]];assert len(h)==200 and sorted(ids)==list(range(1,201)),'200홈 연결표가 맞지 않습니다'
    i=t.index('id="bd">')+8;b=t[i:t.index('</section></div></div>',i)+10];assert b.count('data-i=')==200
    json.dump(dict(h=[[r[0],r[2],r[3].replace('https://www.gipax.kr/','/'),r[9]] for r in h],x=x),open(R+'/global/cross.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    return '<section class="k" id="link"><div class="w"><h2>GIPAX ORBIT 200개 홈에서 여러분의 불편을 도와드립니다</h2><p class="ld2">정부 + 단체 + 협회 + 기업 + 학교의 불편 해소와 혁신적인 경비 절감, 우선 무료 이용으로 확인해 보세요.</p><p class="lead">칸을 누르면 그 홈과 함께 쓰는 위, 아래, 왼쪽, 오른쪽 홈이 십자로 열리고 상품과 값도 나옵니다.</p><p class="xw">옆으로 밀면 다음 십자가 나옵니다.</p><label class="xf" for="xq">홈 이름으로 찾기<input id="xq" type="search" list="xl" autocomplete="off" placeholder="예: 남는장사"></label><datalist id="xl">'+''.join(f'<option value="{e(r[0])}">' for r in h)+'</datalist><p id="xs" role="status" class="asx"></p><div class="bw"><div id="bd">'+b.replace('https://www.gipax.kr/','/')+'</div></div></div></section><dialog id="xd" class="xd" aria-labelledby="xn"><button type="button" class="btn l" id="xc">닫기</button><div class="xg"><div id="xr"></div><div><p id="xt"></p><h2 id="xn" tabindex="-1"></h2><p id="xe"></p><p><a class="btn" id="xu">이 홈 열기</a></p><h3 id="xh"></h3><ul id="xp"></ul></div></div></dialog>'
