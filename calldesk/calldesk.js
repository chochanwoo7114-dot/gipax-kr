/* GIP CALLDESK — AI 전화상담원 엔진 v1 (2026-12-20)
   어떤 회사든 상품 목록만 넣으면, 그 상품을 익힌 AI 상담원이 홈페이지에서 말로(음성)·글로 24시간 상담합니다.
   - 24개국(15개 언어) 화면·목소리·답변 문장
   - 음성 인식·음성 합성은 방문자 기기의 브라우저 기능만 사용(녹음·대화 내용을 서버로 보내지 않음)
   - 사람 상담원 전화·문자·신청서로 언제든 넘김
   사용: <script src="https://www.gipax.kr/calldesk/calldesk.js" data-kb='{"name":"우리 가게","tel":"02-000-0000","lang":"ko","products":[{"n":"상품","p":"10,000원","u":"https://...","d":"설명","k":"낱말"}]}'></script>
   또는 window.GipCalldesk.mount(kb) / .open() */
(function () {
  'use strict';
  var D = document, W = window;
  if (W.GipCalldesk) return;

  // ── 15개 언어(24개국) 문장 ──
  var T = {
    ko: { sp: 'ko-KR', title: 'AI 전화상담원', sub: '상품을 익힌 자동 응답 상담원입니다', ph: '말하거나 적어 주세요', send: '보내기', mic: '말로 하기', call: '📞 사람 상담원', sms: '💬 문자', form: '✉ 신청서', note: 'AI가 자동으로 답해 틀릴 수 있어요. 결제·계약은 사람이 확인합니다. 말한 내용은 이 기기 밖으로 보내지 않습니다.', greet: '안녕하세요, {name} AI 전화상담원입니다. 무엇이 필요한지 말씀해 주세요.', miss: '죄송해요, 잘 알아듣지 못했어요. 상품 이름이나 "가격", "무료"처럼 말씀해 주세요.', rec: '말씀하신 내용에는 {p}을(를) 추천드립니다. ', free: '먼저 무료로 {p}부터 해 보세요. ', price: '{p}은(는) {v}입니다. ', more: '아래 버튼으로 바로 가실 수 있어요. 더 궁금한 점을 말씀해 주세요.', human: '사람 상담원에게 연결해 드릴게요. 아래 전화 버튼을 눌러 주세요.', go: '바로 가기 →', chips: ['무료로 할 수 있는 것', '가격이 궁금해요', '사람 상담원 연결'], rxP: /가격|얼마|비용|요금|금액/, rxF: /무료|공짜|체험|처음/, rxH: /사람|상담원|직원|통화|연결/, faq: '자주 묻는 질문: ' },
    en: { sp: 'en-US', title: 'AI Phone Agent', sub: 'An automatic agent trained on our products', ph: 'Speak or type your question', send: 'Send', mic: 'Speak', call: '📞 Call a person', sms: '💬 Text', form: '✉ Request', note: 'AI answers can be wrong. Payments and contracts are confirmed by a person. What you say never leaves this device.', greet: 'Hello, this is the AI phone agent of {name}. How can I help you today?', miss: 'Sorry, I did not catch that. Try a product name, "price" or "free".', rec: 'For that, I recommend {p}. ', free: 'You can start free with {p}. ', price: '{p} is {v}. ', more: 'Tap a button below to go there. Anything else?', human: 'I will connect you to a person. Please tap the call button below.', go: 'Open →', chips: ['What is free?', 'Prices', 'Talk to a person'], rxP: /price|cost|how much|fee|plan/i, rxF: /free|trial|start/i, rxH: /person|human|agent|staff|call me|talk to/i, faq: 'FAQ: ' },
    ja: { sp: 'ja-JP', title: 'AI電話相談員', sub: '当社の商品を学んだ自動応答の相談員です', ph: '話すか入力してください', send: '送信', mic: '話す', call: '📞 担当者に電話', sms: '💬 SMS', form: '✉ 申込み', note: 'AIの回答は誤ることがあります。決済・契約は担当者が確認します。話した内容は端末の外に送信しません。', greet: 'こんにちは、{name}のAI電話相談員です。ご用件をお話しください。', miss: '申し訳ありません、聞き取れませんでした。商品名や「料金」「無料」のようにお話しください。', rec: 'ご用件には{p}をおすすめします。', free: 'まずは無料の{p}からお試しください。', price: '{p}は{v}です。', more: '下のボタンから移動できます。ほかにご質問はありますか。', human: '担当者におつなぎします。下の電話ボタンを押してください。', go: '開く →', chips: ['無料でできること', '料金を知りたい', '担当者と話す'], rxP: /料金|価格|いくら|費用|値段/, rxF: /無料|お試し|最初/, rxH: /担当|人と|オペレーター|電話/, faq: 'よくある質問: ' },
    'zh-CN': { sp: 'zh-CN', title: 'AI电话客服', sub: '已学习我们全部产品的自动应答客服', ph: '请说话或输入问题', send: '发送', mic: '语音', call: '📞 人工客服', sms: '💬 短信', form: '✉ 申请表', note: 'AI回答可能有误。付款和合同由人工确认。您说的话不会离开本设备。', greet: '您好，这里是{name}的AI电话客服。请问需要什么帮助？', miss: '抱歉，没有听清。请说出产品名称，或说"价格""免费"。', rec: '针对您的需求，推荐{p}。', free: '可以先免费试用{p}。', price: '{p}的价格是{v}。', more: '点击下方按钮即可前往。还有其他问题吗？', human: '为您转接人工客服，请点击下方电话按钮。', go: '前往 →', chips: ['有哪些免费', '价格', '转人工'], rxP: /价格|多少钱|费用|收费/, rxF: /免费|试用|开始/, rxH: /人工|客服|真人|电话/, faq: '常见问题：' },
    'zh-TW': { sp: 'zh-TW', title: 'AI電話客服', sub: '已學習我們全部商品的自動應答客服', ph: '請說話或輸入問題', send: '送出', mic: '語音', call: '📞 真人客服', sms: '💬 簡訊', form: '✉ 申請表', note: 'AI回答可能有誤。付款與合約由真人確認。您說的話不會離開本裝置。', greet: '您好，這裡是{name}的AI電話客服。請問需要什麼協助？', miss: '抱歉，沒有聽清楚。請說出商品名稱，或說「價格」「免費」。', rec: '針對您的需求，推薦{p}。', free: '可以先免費試用{p}。', price: '{p}的價格是{v}。', more: '點選下方按鈕即可前往。還有其他問題嗎？', human: '為您轉接真人客服，請點選下方電話按鈕。', go: '前往 →', chips: ['有哪些免費', '價格', '轉真人'], rxP: /價格|多少錢|費用|收費/, rxF: /免費|試用|開始/, rxH: /真人|客服|人工|電話/, faq: '常見問題：' },
    hi: { sp: 'hi-IN', title: 'AI फ़ोन सहायक', sub: 'हमारे उत्पादों पर प्रशिक्षित स्वचालित सहायक', ph: 'बोलें या अपना सवाल लिखें', send: 'भेजें', mic: 'बोलें', call: '📞 व्यक्ति से बात', sms: '💬 संदेश', form: '✉ अनुरोध', note: 'AI के जवाब गलत हो सकते हैं। भुगतान और अनुबंध व्यक्ति द्वारा पुष्टि किए जाते हैं। आपकी बात इस डिवाइस से बाहर नहीं जाती।', greet: 'नमस्ते, यह {name} का AI फ़ोन सहायक है। मैं आपकी क्या मदद करूँ?', miss: 'माफ़ कीजिए, समझ नहीं पाया। उत्पाद का नाम, "कीमत" या "मुफ़्त" कहें।', rec: 'इसके लिए मैं {p} की सलाह देता हूँ। ', free: 'आप {p} से मुफ़्त शुरुआत कर सकते हैं। ', price: '{p} की कीमत {v} है। ', more: 'नीचे दिए बटन से वहाँ जाएँ। और कुछ?', human: 'मैं आपको व्यक्ति से जोड़ता हूँ। नीचे कॉल बटन दबाएँ।', go: 'खोलें →', chips: ['क्या मुफ़्त है?', 'कीमतें', 'व्यक्ति से बात'], rxP: /कीमत|दाम|कितना|शुल्क|price/i, rxF: /मुफ़्त|मुफ्त|फ्री|free/i, rxH: /व्यक्ति|इंसान|एजेंट|कॉल/, faq: 'सामान्य प्रश्न: ' },
    de: { sp: 'de-DE', title: 'KI-Telefonberater', sub: 'Ein automatischer Berater, der unsere Produkte kennt', ph: 'Sprechen oder Frage eingeben', send: 'Senden', mic: 'Sprechen', call: '📞 Mit Person sprechen', sms: '💬 SMS', form: '✉ Anfrage', note: 'KI-Antworten können falsch sein. Zahlungen und Verträge bestätigt ein Mensch. Was Sie sagen, verlässt dieses Gerät nicht.', greet: 'Guten Tag, hier ist der KI-Telefonberater von {name}. Wie kann ich helfen?', miss: 'Entschuldigung, das habe ich nicht verstanden. Nennen Sie ein Produkt, „Preis" oder „kostenlos".', rec: 'Dafür empfehle ich {p}. ', free: 'Sie können kostenlos mit {p} beginnen. ', price: '{p} kostet {v}. ', more: 'Über die Schaltfläche unten gelangen Sie direkt dorthin. Noch etwas?', human: 'Ich verbinde Sie mit einer Person. Bitte tippen Sie unten auf Anrufen.', go: 'Öffnen →', chips: ['Was ist kostenlos?', 'Preise', 'Mit Person sprechen'], rxP: /preis|kost|wie viel|gebühr|tarif/i, rxF: /kostenlos|gratis|test|start/i, rxH: /person|mensch|mitarbeiter|anruf/i, faq: 'Häufige Fragen: ' },
    fr: { sp: 'fr-FR', title: 'Conseiller téléphonique IA', sub: 'Un conseiller automatique formé sur nos produits', ph: 'Parlez ou écrivez votre question', send: 'Envoyer', mic: 'Parler', call: '📞 Parler à une personne', sms: '💬 SMS', form: '✉ Demande', note: "Les réponses de l'IA peuvent être fausses. Paiements et contrats sont confirmés par une personne. Ce que vous dites ne quitte pas cet appareil.", greet: 'Bonjour, ici le conseiller téléphonique IA de {name}. Comment puis-je vous aider ?', miss: "Désolé, je n'ai pas compris. Dites un nom de produit, « prix » ou « gratuit ».", rec: 'Pour cela, je vous recommande {p}. ', free: 'Vous pouvez commencer gratuitement avec {p}. ', price: '{p} coûte {v}. ', more: 'Le bouton ci-dessous vous y mène. Autre chose ?', human: 'Je vous mets en relation avec une personne. Touchez le bouton d\'appel ci-dessous.', go: 'Ouvrir →', chips: ["Qu'est-ce qui est gratuit ?", 'Prix', 'Parler à une personne'], rxP: /prix|co[uû]t|combien|tarif/i, rxF: /gratuit|essai|commencer/i, rxH: /personne|humain|conseiller|appel/i, faq: 'Questions fréquentes : ' },
    it: { sp: 'it-IT', title: 'Consulente telefonico IA', sub: 'Un consulente automatico che conosce i nostri prodotti', ph: 'Parla o scrivi la tua domanda', send: 'Invia', mic: 'Parla', call: '📞 Parla con una persona', sms: '💬 SMS', form: '✉ Richiesta', note: "Le risposte dell'IA possono essere sbagliate. Pagamenti e contratti sono confermati da una persona. Ciò che dici non lascia questo dispositivo.", greet: 'Buongiorno, sono il consulente telefonico IA di {name}. Come posso aiutarla?', miss: 'Mi scusi, non ho capito. Dica il nome di un prodotto, «prezzo» o «gratis».', rec: 'Per questo le consiglio {p}. ', free: 'Può iniziare gratis con {p}. ', price: '{p} costa {v}. ', more: 'Il pulsante qui sotto la porta lì. Altro?', human: 'La metto in contatto con una persona. Tocchi il pulsante di chiamata qui sotto.', go: 'Apri →', chips: ['Cosa è gratis?', 'Prezzi', 'Parla con una persona'], rxP: /prezz|cost|quanto|tariff/i, rxF: /gratis|gratuit|prova|inizi/i, rxH: /persona|umano|operatore|chiam/i, faq: 'Domande frequenti: ' },
    es: { sp: 'es-ES', title: 'Asesor telefónico IA', sub: 'Un asesor automático que conoce nuestros productos', ph: 'Hable o escriba su pregunta', send: 'Enviar', mic: 'Hablar', call: '📞 Hablar con una persona', sms: '💬 SMS', form: '✉ Solicitud', note: 'Las respuestas de la IA pueden fallar. Pagos y contratos los confirma una persona. Lo que dice no sale de este dispositivo.', greet: 'Hola, soy el asesor telefónico IA de {name}. ¿En qué puedo ayudarle?', miss: 'Perdón, no le entendí. Diga el nombre de un producto, «precio» o «gratis».', rec: 'Para eso le recomiendo {p}. ', free: 'Puede empezar gratis con {p}. ', price: '{p} cuesta {v}. ', more: 'El botón de abajo le lleva allí. ¿Algo más?', human: 'Le comunico con una persona. Toque el botón de llamada de abajo.', go: 'Abrir →', chips: ['¿Qué es gratis?', 'Precios', 'Hablar con una persona'], rxP: /precio|cuesta|cu[aá]nto|tarifa|costo/i, rxF: /gratis|gratuito|prueba|empezar/i, rxH: /persona|humano|asesor|llamar/i, faq: 'Preguntas frecuentes: ' },
    vi: { sp: 'vi-VN', title: 'Tư vấn viên điện thoại AI', sub: 'Tư vấn viên tự động đã học toàn bộ sản phẩm của chúng tôi', ph: 'Hãy nói hoặc nhập câu hỏi', send: 'Gửi', mic: 'Nói', call: '📞 Gặp nhân viên', sms: '💬 Nhắn tin', form: '✉ Đăng ký', note: 'Câu trả lời của AI có thể sai. Thanh toán và hợp đồng do nhân viên xác nhận. Lời bạn nói không rời khỏi thiết bị này.', greet: 'Xin chào, đây là tư vấn viên điện thoại AI của {name}. Tôi có thể giúp gì cho bạn?', miss: 'Xin lỗi, tôi chưa nghe rõ. Hãy nói tên sản phẩm, "giá" hoặc "miễn phí".', rec: 'Với nhu cầu này, tôi đề xuất {p}. ', free: 'Bạn có thể bắt đầu miễn phí với {p}. ', price: 'Giá của {p} là {v}. ', more: 'Nhấn nút bên dưới để đến đó. Bạn cần gì thêm không?', human: 'Tôi sẽ kết nối bạn với nhân viên. Hãy nhấn nút gọi bên dưới.', go: 'Mở →', chips: ['Có gì miễn phí?', 'Giá', 'Gặp nhân viên'], rxP: /gi[aá]|bao nhi[eê]u|chi ph[ií]|ph[ií]/i, rxF: /mi[eễ]n ph[ií]|d[uù]ng th[uử]|b[aắ]t đ[aầ]u/i, rxH: /nh[aâ]n vi[eê]n|ng[uư][oờ]i th[aậ]t|g[oọ]i/i, faq: 'Câu hỏi thường gặp: ' },
    id: { sp: 'id-ID', title: 'Agen Telepon AI', sub: 'Agen otomatis yang sudah mempelajari produk kami', ph: 'Bicara atau ketik pertanyaan Anda', send: 'Kirim', mic: 'Bicara', call: '📞 Bicara dengan staf', sms: '💬 SMS', form: '✉ Permintaan', note: 'Jawaban AI bisa salah. Pembayaran dan kontrak dikonfirmasi oleh staf. Ucapan Anda tidak keluar dari perangkat ini.', greet: 'Halo, ini agen telepon AI dari {name}. Ada yang bisa saya bantu?', miss: 'Maaf, saya kurang menangkap. Sebutkan nama produk, "harga" atau "gratis".', rec: 'Untuk itu, saya sarankan {p}. ', free: 'Anda bisa mulai gratis dengan {p}. ', price: 'Harga {p} adalah {v}. ', more: 'Tekan tombol di bawah untuk ke sana. Ada lagi?', human: 'Saya hubungkan dengan staf. Silakan tekan tombol telepon di bawah.', go: 'Buka →', chips: ['Apa yang gratis?', 'Harga', 'Bicara dengan staf'], rxP: /harga|biaya|berapa|tarif/i, rxF: /gratis|coba|mulai/i, rxH: /staf|orang|manusia|telepon/i, faq: 'Pertanyaan umum: ' },
    th: { sp: 'th-TH', title: 'เจ้าหน้าที่โทรศัพท์ AI', sub: 'ผู้ช่วยอัตโนมัติที่เรียนรู้สินค้าทั้งหมดของเรา', ph: 'พูดหรือพิมพ์คำถาม', send: 'ส่ง', mic: 'พูด', call: '📞 คุยกับเจ้าหน้าที่', sms: '💬 ข้อความ', form: '✉ แบบฟอร์ม', note: 'คำตอบของ AI อาจผิดพลาดได้ การชำระเงินและสัญญาจะได้รับการยืนยันโดยเจ้าหน้าที่ สิ่งที่คุณพูดจะไม่ออกจากอุปกรณ์นี้', greet: 'สวัสดีค่ะ นี่คือเจ้าหน้าที่โทรศัพท์ AI ของ {name} ให้ช่วยอะไรดีคะ', miss: 'ขออภัย ฟังไม่ชัด กรุณาบอกชื่อสินค้า หรือพูดว่า "ราคา" หรือ "ฟรี"', rec: 'สำหรับเรื่องนี้ ขอแนะนำ {p} ', free: 'เริ่มใช้ฟรีได้ที่ {p} ', price: '{p} ราคา {v} ', more: 'กดปุ่มด้านล่างเพื่อไปที่นั่น มีอะไรอีกไหมคะ', human: 'จะต่อสายให้เจ้าหน้าที่ กรุณากดปุ่มโทรด้านล่าง', go: 'เปิด →', chips: ['มีอะไรฟรีบ้าง', 'ราคา', 'คุยกับเจ้าหน้าที่'], rxP: /ราคา|เท่าไร|ค่าใช้จ่าย|ค่าบริการ/, rxF: /ฟรี|ทดลอง|เริ่ม/, rxH: /เจ้าหน้าที่|คน|พนักงาน|โทร/, faq: 'คำถามที่พบบ่อย: ' },
    pt: { sp: 'pt-BR', title: 'Atendente telefônico IA', sub: 'Um atendente automático treinado nos nossos produtos', ph: 'Fale ou digite sua pergunta', send: 'Enviar', mic: 'Falar', call: '📞 Falar com uma pessoa', sms: '💬 SMS', form: '✉ Pedido', note: 'As respostas da IA podem errar. Pagamentos e contratos são confirmados por uma pessoa. O que você diz não sai deste aparelho.', greet: 'Olá, aqui é o atendente telefônico IA de {name}. Como posso ajudar?', miss: 'Desculpe, não entendi. Diga o nome de um produto, "preço" ou "grátis".', rec: 'Para isso, recomendo {p}. ', free: 'Você pode começar grátis com {p}. ', price: '{p} custa {v}. ', more: 'O botão abaixo leva você até lá. Mais alguma coisa?', human: 'Vou conectar você a uma pessoa. Toque no botão de ligação abaixo.', go: 'Abrir →', chips: ['O que é grátis?', 'Preços', 'Falar com uma pessoa'], rxP: /pre[cç]o|custa|quanto|tarifa/i, rxF: /gr[aá]tis|gratuito|teste|come[cç]ar/i, rxH: /pessoa|humano|atendente|ligar/i, faq: 'Perguntas frequentes: ' },
    ar: { sp: 'ar-SA', title: 'موظف الهاتف بالذكاء الاصطناعي', sub: 'موظف آلي تعلّم جميع منتجاتنا', ph: 'تحدث أو اكتب سؤالك', send: 'إرسال', mic: 'تحدث', call: '📞 التحدث مع موظف', sms: '💬 رسالة', form: '✉ طلب', note: 'قد تخطئ إجابات الذكاء الاصطناعي. يؤكد موظف المدفوعات والعقود. ما تقوله لا يغادر هذا الجهاز.', greet: 'مرحبًا، معك موظف الهاتف الآلي لدى {name}. كيف أساعدك؟', miss: 'عذرًا، لم أفهم. اذكر اسم منتج أو قل «السعر» أو «مجاني».', rec: 'لهذا الطلب أنصحك بـ {p}. ', free: 'يمكنك البدء مجانًا مع {p}. ', price: 'سعر {p} هو {v}. ', more: 'اضغط الزر أدناه للانتقال. هل من شيء آخر؟', human: 'سأوصلك بموظف. اضغط زر الاتصال أدناه.', go: 'فتح ←', chips: ['ما المجاني؟', 'الأسعار', 'التحدث مع موظف'], rxP: /سعر|أسعار|كم|تكلفة|رسوم/, rxF: /مجان|تجرب|ابدأ/, rxH: /موظف|شخص|إنسان|اتصال/, faq: 'أسئلة شائعة: ' }
  };
  var RTL = { ar: 1 };
  function L(kb) { return T[kb.lang] || T[(kb.lang || '').split('-')[0]] || T.ko; }
  function esc(t) { return String(t == null ? '' : t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function norm(t) { return String(t || '').toLowerCase().replace(/[.,!?;:()\[\]{}"'“”‘’«»「」『』、。！？·•|/\\-]/g, ' ').replace(/\s+/g, ' ').trim(); }
  function toks(t) { return norm(t).split(' ').filter(function (w) { return w.length >= 2; }); }
  function isFree(p, s) { return s.rxF.test(p.p || '') || /^0\D*$|무료|free/i.test(p.p || ''); }
  function num(p) { var t = String(p.p || '').replace(/,/g, ''), m = t.match(/(\d+(?:\.\d+)?)\s*(만|万|k)?/i); return m ? +m[1] * (m[2] ? (/k/i.test(m[2]) ? 1000 : 10000) : 1) : 0; }

  function answer(kb, text) {
    var s = L(kb), q = norm(text); if (!q) return null;
    if (s.rxH.test(text) && !/\bai\b/i.test(text)) return { say: s.human, human: 1 };
    var qw = toks(text);
    var scored = (kb.products || []).map(function (p) {
      var words = toks([p.n, p.d, p.k].join(' ')), sc = 0, nn = norm(p.n);
      if (nn && q.indexOf(nn) > -1) sc += 10;
      words.forEach(function (w) { if (q.indexOf(w) > -1) sc += 2; });
      qw.forEach(function (w) { if (words.some(function (x) { return x.indexOf(w) === 0 || w.indexOf(x) === 0; })) sc += 1; });
      return [sc, p];
    }).sort(function (a, b) { return b[0] - a[0]; });
    // FAQ 먼저
    var fq = (kb.faq || []).map(function (f) { var w = toks(f.q), sc = 0; w.forEach(function (x) { if (q.indexOf(x) > -1) sc += 2; }); return [sc, f]; }).sort(function (a, b) { return b[0] - a[0]; })[0];
    if (fq && fq[0] >= 4 && (!scored[0] || fq[0] > scored[0][0])) return { say: fq[1].a + ' ' + s.more, ps: [] };
    var wantP = s.rxP.test(text), wantF = s.rxF.test(text);
    var all = kb.products || [], free = all.filter(function (p) { return isFree(p, s); }), paid = all.filter(function (p) { return !isFree(p, s); });
    var hit = scored.filter(function (x) { return x[0] >= 2; }).map(function (x) { return x[1]; });
    var say = '', ps = [];
    if (hit.length) {
      var top = hit[0]; ps = hit.slice(0, 3);
      say += s.rec.replace('{p}', top.n);
      if (top.p) say += s.price.replace('{p}', top.n).replace('{v}', top.p);
      if (!isFree(top, s) && free.length) say += s.free.replace('{p}', free[0].n);
    } else if (wantF && free.length) { ps = free.slice(0, 3); say += s.free.replace('{p}', free[0].n); }
    else if (wantP && paid.length) { ps = paid.slice().sort(function (a, b) { return num(a) - num(b); }).slice(0, 3); ps.forEach(function (p) { say += s.price.replace('{p}', p.n).replace('{v}', p.p); }); }
    else return { say: s.miss, ps: free.concat(paid).slice(0, 3) };
    return { say: josa(kb, say + s.more), ps: ps };
  }
  function josa(kb, t) { if ((kb.lang || 'ko') !== 'ko') return t; return t.replace(/(.)(을\(를\)|은\(는\)|이\(가\))/g, function (m, c, j) { var code = c.charCodeAt(0) - 0xAC00, bat = code >= 0 && code <= 11171 ? code % 28 !== 0 : /[136780lmnLMN]$/.test(c); var pair = j.charAt(0) === '을' ? ['을', '를'] : j.charAt(0) === '은' ? ['은', '는'] : ['이', '가']; return c + (bat ? pair[0] : pair[1]); }); }

  // ── 화면 ──
  var KB = null, P, LOG, IN, MIC, mute = false, rec = null, VO = null;
  function css() {
    if (D.getElementById('gcd-css')) return;
    var st = D.createElement('style'); st.id = 'gcd-css';
    st.textContent = '#gcd{position:fixed;z-index:2147483000;right:18px;bottom:18px;width:min(420px,calc(100vw - 24px));max-height:min(680px,calc(100vh - 36px));display:flex;flex-direction:column;background:#fff;border-radius:22px;box-shadow:0 24px 70px rgba(11,25,44,.35);border:1px solid #dbe3ee;font-family:"Pretendard Variable",Pretendard,"Noto Sans KR","Noto Sans",system-ui,sans-serif;color:#0F172A;overflow:hidden}#gcd[hidden]{display:none}' +
      '#gcd .h{display:flex;align-items:center;gap:10px;padding:14px 16px;background:var(--gcd,#0F2A4A);color:#fff}#gcd .h b{font-size:17px;font-weight:900}#gcd .h small{display:block;font-size:12.5px;opacity:.85;font-weight:600}#gcd .av{width:40px;height:40px;border-radius:50%;background:#FDE68A;color:#0F2A4A;display:grid;place-items:center;font-size:21px;flex:0 0 auto}#gcd .sp{flex:1;min-width:0}#gcd .h button{background:none;border:0;color:#fff;font-size:20px;cursor:pointer;padding:6px;border-radius:8px}' +
      '#gcd .l{flex:1;overflow-y:auto;padding:14px;background:#F6F8FB;display:flex;flex-direction:column;gap:10px;min-height:160px}#gcd .m{max-width:88%;padding:10px 13px;border-radius:16px;font-size:15.5px;line-height:1.6;word-break:keep-all}#gcd .m.a{background:#fff;border:1px solid #e2e8f0;align-self:flex-start}#gcd .m.u{background:#1D4ED8;color:#fff;align-self:flex-end}' +
      '#gcd .cards{display:grid;gap:6px;margin-top:8px}#gcd .cards a{display:flex;justify-content:space-between;gap:8px;padding:9px 11px;border-radius:12px;background:#F8FAFC;border:1px solid #e2e8f0;color:#0F172A;text-decoration:none;font-weight:700;font-size:14.5px}#gcd .cards a span{color:#B45309;white-space:nowrap;font-weight:800}#gcd .cards a.tel{background:#0F2A4A;color:#fff;justify-content:center}' +
      '#gcd .c{display:flex;flex-wrap:wrap;gap:6px;padding:8px 12px 0}#gcd .c button{border:1px solid #cbd5e1;background:#fff;border-radius:999px;padding:6px 11px;font:700 13.5px/1.3 inherit;font-family:inherit;color:#0F172A;cursor:pointer}' +
      '#gcd form{display:flex;gap:6px;padding:10px 12px}#gcd input{flex:1;min-width:0;border:1px solid #cbd5e1;border-radius:12px;padding:11px 12px;font:600 15.5px inherit;font-family:inherit}#gcd form button{border:0;border-radius:12px;padding:0 14px;font:800 15px inherit;font-family:inherit;cursor:pointer;background:#0F2A4A;color:#fff}#gcd form .mic{background:#FDE68A;color:#0F2A4A;font-size:19px}#gcd form .mic.on{background:#DC2626;color:#fff}' +
      '#gcd .f{display:grid;grid-template-columns:1fr 1fr 1fr;border-top:1px solid #e2e8f0}#gcd .f a,#gcd .f button{display:block;text-align:center;padding:11px 4px;font:800 13.5px inherit;font-family:inherit;color:#0F2A4A;text-decoration:none;background:#fff;border:0;border-right:1px solid #e2e8f0;cursor:pointer}#gcd .f>*:last-child{border-right:0}#gcd .f a.tel{background:#FFFBEB;color:#B45309}' +
      '#gcd .n{margin:0;padding:6px 14px 10px;font-size:12px;color:#64748B;line-height:1.5}#gcd-fab{position:fixed;z-index:2147482999;right:18px;bottom:18px;border:0;border-radius:999px;padding:13px 18px;background:var(--gcd,#0F2A4A);color:#fff;font:800 15px "Noto Sans KR",system-ui,sans-serif;box-shadow:0 12px 30px rgba(11,25,44,.3);cursor:pointer}' +
      '@media(max-width:760px){#gcd{right:10px;left:10px;bottom:74px;width:auto;max-height:calc(100vh - 90px)}}@media print{#gcd,#gcd-fab{display:none}}';
    (D.head || D.documentElement).appendChild(st);
  }
  function voice(lang) { if (!W.speechSynthesis) return null; var v = speechSynthesis.getVoices().filter(function (x) { return x.lang && x.lang.toLowerCase().indexOf(lang.toLowerCase().split('-')[0]) === 0; }); return v.filter(function (x) { return x.lang === lang; })[0] || v[0] || null; }
  function speak(t) { try { if (!W.speechSynthesis || mute || !P || P.hidden) return; speechSynthesis.cancel(); var s = L(KB), u = new SpeechSynthesisUtterance(t); u.lang = s.sp; u.rate = 1.03; var v = voice(s.sp); if (v) u.voice = v; speechSynthesis.speak(u); } catch (e) {} }
  function add(cls, html) { var d = D.createElement('div'); d.className = 'm ' + cls; d.innerHTML = html; LOG.appendChild(d); LOG.scrollTop = LOG.scrollHeight; }
  function reply(text) {
    add('u', esc(text)); var s = L(KB), r = answer(KB, text); if (!r) return;
    var h = esc(r.say);
    if (r.ps && r.ps.length) h += '<div class="cards">' + r.ps.map(function (p) { return '<a href="' + esc(p.u || '#') + '"' + (p.u ? '' : ' onclick="return false"') + '>' + esc(p.n) + '<span>' + esc(p.p || '') + '</span></a>'; }).join('') + '</div>';
    if (r.human && KB.tel) h += '<div class="cards"><a class="tel" href="tel:' + esc(KB.tel.replace(/[^\d+]/g, '')) + '">' + esc(s.call) + ' ' + esc(KB.tel) + '</a></div>';
    add('a', h); speak(r.say);
  }
  function build() {
    css(); if (P) P.remove();
    var s = L(KB);
    P = D.createElement('section'); P.id = 'gcd'; P.hidden = true; P.setAttribute('role', 'dialog'); P.setAttribute('aria-label', (KB.name || '') + ' ' + s.title);
    if (RTL[KB.lang]) P.dir = 'rtl'; P.lang = KB.lang || 'ko';
    if (KB.color) P.style.setProperty('--gcd', KB.color);
    var tel = KB.tel ? '<a class="tel" href="tel:' + esc(KB.tel.replace(/[^\d+]/g, '')) + '">' + esc(s.call) + '</a>' : '<span></span>';
    var sms = KB.sms ? '<a href="sms:' + esc(KB.sms.replace(/[^\d+]/g, '')) + '">' + esc(s.sms) + '</a>' : (KB.mail ? '<a href="mailto:' + esc(KB.mail) + '">' + esc(s.sms.replace(/💬.*/, '✉')) + ' Mail</a>' : '<span></span>');
    var form = KB.form ? '<a href="' + esc(KB.form) + '">' + esc(s.form) + '</a>' : '<span></span>';
    P.innerHTML = '<div class="h"><div class="av" aria-hidden="true">📞</div><div class="sp"><b>' + esc((KB.name ? KB.name + ' · ' : '') + s.title) + '</b><small>' + esc(s.sub) + '</small></div><button type="button" class="mu" aria-label="sound">🔊</button><button type="button" class="x" aria-label="close">✕</button></div>' +
      '<div class="l" aria-live="polite"></div><div class="c">' + s.chips.map(function (c) { return '<button type="button">' + esc(c) + '</button>'; }).join('') + '</div>' +
      '<form><input type="text" aria-label="' + esc(s.ph) + '" placeholder="' + esc(s.ph) + '"><button type="button" class="mic" aria-label="' + esc(s.mic) + '">🎤</button><button type="submit">' + esc(s.send) + '</button></form>' +
      '<div class="f">' + tel + sms + form + '</div><p class="n">' + esc(s.note) + '</p>';
    (D.body || D.documentElement).appendChild(P);
    LOG = P.querySelector('.l'); IN = P.querySelector('input'); MIC = P.querySelector('.mic');
    P.querySelector('.x').onclick = close;
    P.querySelector('.mu').onclick = function () { mute = !mute; this.textContent = mute ? '🔇' : '🔊'; if (mute && W.speechSynthesis) speechSynthesis.cancel(); };
    P.querySelector('form').onsubmit = function (e) { e.preventDefault(); var t = IN.value.trim(); if (t) { IN.value = ''; reply(t); } };
    [].forEach.call(P.querySelectorAll('.c button'), function (b) { b.onclick = function () { reply(b.textContent); }; });
    var SR = W.SpeechRecognition || W.webkitSpeechRecognition;
    if (!SR) MIC.hidden = true; else MIC.onclick = function () {
      if (rec) { try { rec.stop(); } catch (e) {} return; }
      if (W.speechSynthesis) speechSynthesis.cancel();
      rec = new SR(); rec.lang = L(KB).sp; rec.interimResults = false;
      rec.onresult = function (e) { var t = e.results[0][0].transcript; if (t) reply(t); };
      rec.onend = rec.onerror = function () { rec = null; MIC.classList.remove('on'); };
      MIC.classList.add('on'); try { rec.start(); } catch (e) { rec = null; MIC.classList.remove('on'); }
    };
  }
  function open() { if (!KB) return; if (!P) build(); P.hidden = false; if (!LOG.children.length) { var g = L(KB).greet.replace('{name}', KB.name || ''); add('a', esc(g)); speak(g); } setTimeout(function () { try { IN.focus(); } catch (e) {} }, 60); }
  function close() { if (W.speechSynthesis) speechSynthesis.cancel(); if (rec) try { rec.stop(); } catch (e) {} if (P) P.hidden = true; }
  function mount(kb, opt) {
    KB = kb || {}; P = null; build(); opt = opt || {};
    if (opt.fab !== false && !D.getElementById('gcd-fab')) { var b = D.createElement('button'); b.id = 'gcd-fab'; b.type = 'button'; b.textContent = '📞 ' + L(KB).title; if (KB.color) b.style.setProperty('--gcd', KB.color); b.onclick = open; D.body.appendChild(b); }
    else if (D.getElementById('gcd-fab')) D.getElementById('gcd-fab').textContent = '📞 ' + L(KB).title;
    return api;
  }
  var api = { mount: mount, open: open, close: close, answer: answer, langs: Object.keys(T), T: T };
  W.GipCalldesk = api;
  // 붙여 넣기 설치: <script data-kb='…'>
  var me = D.currentScript;
  if (me && me.getAttribute('data-kb')) {
    try { var kb = JSON.parse(me.getAttribute('data-kb')); var go = function () { mount(kb, { fab: me.getAttribute('data-fab') !== 'off' }); }; if (D.body) go(); else D.addEventListener('DOMContentLoaded', go); } catch (e) {}
  }
})();
