import json,urllib.request,urllib.parse,sys
from playwright.sync_api import sync_playwright
B=sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:8377'
def call(n,a):
    r=urllib.request.Request(B+'/mcp',json.dumps({"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":n,"arguments":a}}).encode(),{'content-type':'application/json'});return json.loads(json.load(urllib.request.urlopen(r))['result']['content'][0]['text'])
F=__import__('os').environ.get('BARO','/home/claude/baroapp-kr')
T=[('age','korean_age',[({'bd':'1990-05-15','on':'2026-12-25'},dict(birth='1990-05-15',on='2026-12-25'),['만나이','다음생일까지']),({'bd':'2008-12-26','on':'2026-12-25'},dict(birth='2008-12-26',on='2026-12-25'),['만나이','세는나이','다음생일까지'])]),
('dday','dday',[({'fr':'2026-12-25','to':'2027-03-12'},{'from':'2026-12-25','to':'2027-03-12'},['디데이'])]),
('pyeong','pyeong_convert',[({'py':'32'},{'pyeong':32},['평','제곱미터']),({'m2':'84'},{'m2':84},['평'])]),
('vat','korea_vat',[({'A':'1234567'},{'amount':1234567},['공급가액','부가세','합계'])]),
('freelance33','freelancer_withholding',[({'amt':'1234567'},{'gross':1234567},['소득세','지방소득세','실수령액'])]),
('loan','loan_repayment',[({'P':'100000000','R':'4.5','N':'360'},dict(principal=1e8,rate=4.5,months=360),['첫달낼돈','총이자','총갚을돈']),({'P':'30000000','R':'6.2','N':'36','T':'pr'},dict(principal=3e7,rate=6.2,months=36,type='equal_principal'),['첫달낼돈','총이자'])]),
('weeklypay','weekly_holiday_pay',[({'wg':'10320','hd':'8','dw':'5'},dict(wage=10320,hours=8,days=5),['주휴수당_한주','월급_주휴포함']),({'wg':'11000','hd':'5','dw':'4'},dict(wage=11000,hours=5,days=4),['주휴수당_한주','월급_주휴포함'])]),
('severance','severance_pay',[({'S':'2021-03-02','E':'2026-12-31','W':'10500000','B':'3000000','L':'600000'},dict(start='2021-03-02',end='2026-12-31',pay3m=10500000,bonus=3000000,leave=600000),['예상퇴직금_세전','하루평균임금']),({'S':'2024-02-29','E':'2026-05-31','W':'7777777','B':'0','L':'0'},dict(start='2024-02-29',end='2026-05-31',pay3m=7777777),['예상퇴직금_세전'])]),
('rentconv','jeonse_wolse_convert',[({'J':'300000000','D':'100000000','RT':'5'},dict(deposit=3e8,new_deposit=1e8,rate=5),['월세'])]),
('bep','break_even',[({'fx':'8000000','pr':'15000','vc':'6000','dy':'26'},dict(fixed=8e6,price=15000,variable=6000,days=26),['손익분기매출','하나팔때남는돈'])])]
import http.server,threading,functools
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8378),functools.partial(Q,directory=F));threading.Thread(target=sv.serve_forever,daemon=True).start()
bad=0;n=0
with sync_playwright() as p:
    c=p.chromium.launch().new_context(timezone_id='UTC');c.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort())
    for app,t,cs in T:
        for pg,a,ks in cs:
            g=c.new_page();g.goto(f'http://127.0.0.1:8378/apps/{app}/',wait_until='domcontentloaded')
            for k,v in pg.items():g.evaluate("([k,v])=>{let e=document.getElementById(k);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))}",[k,v])
            o=g.inner_text('#out').replace(',','');r=call(t,a)
            for k in ks:
                v=str(r[k]).replace(',','').replace('.0','' if str(r[k]).endswith('.0') else '.0');n+=1;hit=v in o or v.replace('D-','D-') in o
                if not hit:bad+=1;print('다름',app,k,v,'|',o[:200].replace('\n',' '))
            g.close()
print('비교',n,'다름',bad)
for m in ({"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18"}},{"jsonrpc":"2.0","id":2,"method":"tools/list"},{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"korean_age","arguments":{"birth":"2026-02-30"}}},{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"constructor"}}):
    r=urllib.request.Request(B+'/mcp',json.dumps(m).encode(),{'content-type':'application/json'});print(urllib.request.urlopen(r).read().decode()[:230].replace('\n',''))
