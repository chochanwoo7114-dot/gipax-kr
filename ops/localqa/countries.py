'''24개국 현지어 기준표. 앱을 새로 만들 때 이 줄을 기준으로 100가지를 검사한다.
코드: (나라, 언어들, 로캘, 통화, 1234567.5 를 그 나라 돈으로 쓴 숫자, 문자, 방향, 길이 단위, 철자 기준)'''
C={
'kr':('한국',['ko'],'ko-KR','KRW','1,234,568','Hang','ltr','km','ko'),
'us':('미국',['en','es'],'en-US','USD','1,234,567.50','Latn','ltr','mi','en-US'),
'gb':('영국',['en'],'en-GB','GBP','1,234,567.50','Latn','ltr','mi','en-GB'),
'jp':('일본',['ja','en'],'ja-JP','JPY','1,234,568','Jpan','ltr','km','ja'),
'cn':('중국',['zh'],'zh-CN','CNY','1,234,567.50','Hans','ltr','km','zh-Hans'),
'hk':('홍콩',['zh','en'],'zh-HK','HKD','1,234,567.50','Hant','ltr','km','zh-Hant'),
'sg':('싱가포르',['en','zh'],'en-SG','SGD','1,234,567.50','Latn','ltr','km','en-GB'),
'in':('인도',['en','hi'],'en-IN','INR','12,34,567.50','Latn','ltr','km','en-GB'),
'ca':('캐나다',['en','fr'],'en-CA','CAD','1,234,567.50','Latn','ltr','km','en-CA'),
'au':('호주',['en'],'en-AU','AUD','1,234,567.50','Latn','ltr','km','en-GB'),
'de':('독일',['de'],'de-DE','EUR','1.234.567,50','Latn','ltr','km','de'),
'fr':('프랑스',['fr'],'fr-FR','EUR','1 234 567,50','Latn','ltr','km','fr'),
'it':('이탈리아',['it'],'it-IT','EUR','1.234.567,50','Latn','ltr','km','it'),
'es':('스페인',['es'],'es-ES','EUR','1.234.567,50','Latn','ltr','km','es'),
'ch':('스위스',['de','fr','it'],'de-CH','CHF','1’234’567.50','Latn','ltr','km','de-CH'),
'vn':('베트남',['vi'],'vi-VN','VND','1.234.568','Latn','ltr','km','vi'),
'id':('인도네시아',['id'],'id-ID','IDR','1.234.568','Latn','ltr','km','id'),
'th':('태국',['th'],'th-TH','THB','1,234,567.50','Thai','ltr','km','th'),
'tw':('대만',['zh'],'zh-TW','TWD','1,234,568','Hant','ltr','km','zh-Hant'),
'br':('브라질',['pt'],'pt-BR','BRL','1.234.567,50','Latn','ltr','km','pt-BR'),
'mx':('멕시코',['es'],'es-MX','MXN','1,234,567.50','Latn','ltr','km','es'),
'ae':('아랍에미리트',['ar','en'],'ar-AE','AED','1,234,567.50','Arab','rtl','km','ar'),
'sa':('사우디아라비아',['ar'],'ar-SA','SAR','1,234,567.50','Arab','rtl','km','ar'),
'za':('남아프리카공화국',['en'],'en-ZA','ZAR','1 234 567,50','Latn','ltr','km','en-GB'),
}
SCRIPT={'Hang':r'[가-힣]','Latn':r'[A-Za-zÀ-ỹ]','Jpan':r'[\u3040-\u30ff\u4e00-\u9fff]','Hans':r'[\u4e00-\u9fff]','Hant':r'[\u4e00-\u9fff]','Thai':r'[\u0e00-\u0e7f]','Arab':r'[\u0600-\u06ff]','Deva':r'[\u0900-\u097f]'}
LS={'ko':'Hang','ja':'Jpan','zh':'Hans','th':'Thai','ar':'Arab','hi':'Deva'}
# 한 나라에서 쓰면 틀리는 철자(영어 미국식·영국식), 자주 틀리는 표기
BAD={'en-US':r'\b(labour|colour|centre|cheque|jewellery|organis\w+|cancelled|favour|neighbour|licence|programme|tyre|kilomet\w+)\b','en-GB':r'\b(labor|color|center|jewelry|canceled|neighbor|favor|gasoline|zip code)\b',
'id':r'\b(di karenakan|nasehat|resiko|ijin|praktek|kwitansi|aktifitas|apotik|sekedar|silahkan|jadual|merubah|himbau\w*|analisa)\b','hi':'(?:फीस|फैसला|दफ्तर|मुफ्त|फाइल)','ja':'(づつ|こんにちわ|しづらく無|出来ません|下さい。)','zh':'(帐号|帐户|登陆|其它|做为|既使|一昼)','es':r'\b(solo si no|aplicacion|numero|telefono|direccion|dias|deposito)\b','ko':'(되요|안되|몇일|금새|할께)'}
