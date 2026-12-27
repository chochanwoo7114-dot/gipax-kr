"""나라 전용 상품 10가지씩(2026-12-27 대표 지시). 글은 ten.txt, 값은 ten.json. 앱 두 가지는 idea.txt 를 그대로 쓴다. 대한민국은 이미 파는 상품을 결제 화면으로 잇는다.
ten.txt: '@나라|말...' 다음 줄마다 '갈래|이름|설명|이름|설명...'(말 차례대로)"""
import os,json,html
e=html.escape;O=os.path.dirname(os.path.abspath(__file__))+'/';R=O+'../../';J=json.load(open(O+'ten.json'))
D={};_c=None
for l in open(O+'ten.txt',encoding='utf8').read().strip().split('\n'):
    p=l.split('|')
    if l[0]=='@':_c=p[0][1:];_L=p[1:];D[_c]={x:[] for x in _L};continue
    assert len(p)==1+2*len(_L) and all(p),l[:60]
    for i,x in enumerate(_L):D[_c][x].append((p[0],p[1+2*i],p[2+2*i]))
assert all(len(v)==8 for c in D.values() for v in c.values())
# 제목({c} 나라) | 안내 | 서식 | 점검표 | 안내문 | 교육 | 영상 | 앱 1년 | 견적 단추 | 메뉴 맨 아래
S={k:v.split('|') for k,v in {
'ko':'{c} 전용 상품 10가지|견적서를 확인하신 뒤 만들기 시작합니다. 예정 가격이며 세금은 따로입니다. 참고 자료이며 법률이나 세무 자문이 아닙니다.|서식 묶음|점검표|안내문|온라인 교육|영상|웹 앱, 1년|견적 받기',
'en':'10 products made for {c}|We start work after you confirm a written quote. Prices are planned and exclude tax. These are reference materials, not legal or tax advice.|Form set|Checklist|Notices|Online class|Video|Web app, 1 year|Get a quote',
'ja':'{c}向けの商品10点|見積書をご確認いただいてから制作を始めます。予定価格で、税は別です。参考資料であり、法律や税務の助言ではありません。|書式セット|確認表|案内文|オンライン研修|動画|ウェブアプリ、1年|見積もりを依頼',
'zh-Hans':'{c}专用产品 10 款|您确认书面报价后我们才开始制作。以下为计划价格，不含税。内容仅供参考，不构成法律或税务建议。|表格套装|检查表|告示|在线课程|视频|网页应用，1年|获取报价',
'zh-Hant':'{c}專用產品 10 款|您確認書面報價後我們才開始製作。以下為預定價格，不含稅。內容僅供參考，並非法律或稅務意見。|表單套裝|檢查表|告示|線上課程|影片|網頁應用程式，1年|索取報價',
'hi':'{c} के लिए 10 उत्पाद|लिखित कोटेशन की पुष्टि के बाद ही काम शुरू होता है। ये प्रस्तावित दाम हैं और टैक्स अलग है। यह संदर्भ सामग्री है, क़ानूनी या टैक्स सलाह नहीं।|फ़ॉर्म सेट|जाँच सूची|सूचनाएँ|ऑनलाइन क्लास|वीडियो|वेब ऐप, 1 साल|कोटेशन माँगें',
'de':'10 Produkte für {c}|Wir beginnen, sobald Sie das schriftliche Angebot bestätigt haben. Geplante Preise ohne Steuern. Die Unterlagen dienen der Orientierung und sind keine Rechts- oder Steuerberatung.|Formularpaket|Checkliste|Aushänge|Online-Kurs|Video|Web-App, 1 Jahr|Angebot anfordern',
'fr':'10 produits conçus pour {c}|Nous commençons après votre accord sur un devis écrit. Prix prévus, hors taxes. Documents de référence, et non un conseil juridique ou fiscal.|Jeu de documents|Liste de contrôle|Affiches|Cours en ligne|Vidéo|App web, 1 an|Demander un devis',
'it':'10 prodotti pensati per {c}|Iniziamo dopo la conferma di un preventivo scritto. Prezzi previsti, tasse escluse. Materiale di riferimento, non consulenza legale o fiscale.|Set di moduli|Lista di controllo|Avvisi|Corso online|Video|App web, 1 anno|Chiedi un preventivo',
'es':'10 productos para {c}|Empezamos cuando usted confirma un presupuesto por escrito. Precios previstos, sin impuestos. Son materiales de referencia, no asesoría legal ni fiscal.|Juego de formularios|Lista de control|Avisos|Clase en línea|Video|App web, 1 año|Pedir presupuesto',
'pt':'10 produtos para {c}|Começamos depois que você confirma um orçamento por escrito. Preços previstos, sem impostos. É material de referência, não consultoria jurídica ou fiscal.|Kit de formulários|Lista de verificação|Avisos|Aula on-line|Vídeo|App web, 1 ano|Pedir orçamento',
'vi':'10 sản phẩm dành cho {c}|Chúng tôi bắt đầu sau khi quý khách xác nhận báo giá bằng văn bản. Đây là giá dự kiến, chưa gồm thuế. Tài liệu tham khảo, không phải tư vấn pháp lý hay thuế.|Bộ biểu mẫu|Danh sách kiểm tra|Thông báo|Lớp trực tuyến|Video|Ứng dụng web, 1 năm|Nhận báo giá',
'id':'10 produk khusus untuk {c}|Kami mulai setelah Anda menyetujui penawaran tertulis. Harga ini rencana dan belum termasuk pajak. Bahan rujukan, bukan nasihat hukum atau pajak.|Paket formulir|Daftar periksa|Pengumuman|Kelas online|Video|Aplikasi web, 1 tahun|Minta penawaran',
'th':'10 สินค้าสำหรับ{c}|เราเริ่มทำหลังจากคุณยืนยันใบเสนอราคา ราคานี้เป็นราคาที่วางแผนไว้และยังไม่รวมภาษี เป็นเอกสารอ้างอิง ไม่ใช่คำปรึกษาทางกฎหมายหรือภาษี|ชุดแบบฟอร์ม|รายการตรวจ|ป้ายประกาศ|คลาสออนไลน์|วิดีโอ|เว็บแอป 1 ปี|ขอใบเสนอราคา',
'ar':'10 منتجات خاصة ب{c}|نبدأ العمل بعد تأكيدكم عرض السعر المكتوب. الأسعار مخطط لها ولا تشمل الضريبة. هذه مواد مرجعية وليست استشارة قانونية أو ضريبية.|مجموعة نماذج|قائمة مراجعة|إعلانات|دورة عبر الإنترنت|فيديو|تطبيق ويب، سنة|طلب عرض سعر'}.items()};assert all(len(v)==9 for v in S.values())
NM={('fr','fr'):'la France',('ch','fr'):'la Suisse',('ca','fr'):'le Canada',('it','it'):'l’Italia',('ch','it'):'la Svizzera',('ch','de'):'die Schweiz',('br','pt'):'o Brasil',('us','es'):'Estados Unidos',('us','en'):'the United States',('gb','en'):'the United Kingdom',('ae','en'):'the United Arab Emirates',('hk','en'):'Hong Kong',('in','hi'):'भारत',('sg','zh-Hans'):'新加坡'}
def price(c,k,app):return app if k=='W' else round(J[k]*J['k'].get(c,1)/10000)*10000
def items(c,l,idea,app):
    """(갈래, 이름, 설명, 값, 누를 주소) 10개"""
    if c=='kr':
        F={x[0]:x for x in json.load(open(R+'200/find.json'))['p']};return [('',F[k][1],F[k][2].split(': ')[0],F[k][3],F[k][5]) for k in J['kr']]
    a=D[c][l]+[('W',idea[i],idea[i+1]) for i in(0,2)];return [(k,n,d,price(c,k,app),'') for k,n,d in a]
# 견본 미리 보기(2026-12-27 대표 지시). 그림은 global/pv/
PV={('jp',3):['jp1','jp2'],('vn',2):['vn1','vn2'],('ae',4):['ae1','ae2']};PL={'ko':'견본 미리 보기','en':'Sample preview','ja':'見本を見る','vi':'Xem trước mẫu','ar':'معاينة النموذج'}
def prev(c,l,i,n):
    v=PV.get((c,i))
    if not v:return ''
    from PIL import Image
    t=PL[l];z=lambda x:Image.open(f'{R}global/pv/{x}.webp').size
    return f'<div class="pv"><small>{e(t)}</small>'+''.join(f'<a href="/global/pv/{x}.webp?v=1" target="_blank" rel="noopener" aria-label="{e(n)}, {e(t)} {k}"><img src="/global/pv/{x}.webp?v=1" width="{z(x)[0]}" height="{z(x)[1]}" alt="" loading="lazy"></a>' for k,x in enumerate(v,1))+'</div>'
krw=lambda n:f'KRW {n:,}'
def section(c,l,cn,idea,app,add=''):
    s=S[l];K='FGNTVW';return f'<section class="k" id="ten"><div class="w"><h2>{e(s[0].replace("{c}",NM.get((c,l),cn)))}</h2><p class="lead">{e(s[1])}</p><ol class="tn">'+''.join(f'<li id="t{i}"><div><small>{e(s[2+K.index(k)])}</small><b>{e(n)}</b><p>{e(d)}</p>{prev(c,l,i,n)}</div><div class="tp"><strong class="nw" dir="ltr">{krw(p)}</strong>{f'<label class="gk"><input type="checkbox" data-add="G-{c.upper()}-{i:02d}" aria-label="{e(add)}: {e(n)}"><span>{e(add)}</span></label>' if add else ""}<button class="btn l" data-pr="{e(n)}, {krw(p)}">{e(s[8])}</button></div></li>' for i,(k,n,d,p,_) in enumerate(items(c,l,idea,app),1))+'</ol></div></section>'
