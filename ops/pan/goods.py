#!/usr/bin/env python3
"""직원 교육 문제 상품 네 가지(PAN-1~4)를 인사도움과 안전도움에 넣는다. 2026-12-30 대표 승인 값: 10,000 / 33,000 / 330,000 / 3,300,000원.
문제 원고와 받는 파일은 저장소에 두지 않는다. PAN-4 는 카드로 받지 않고 견적서와 계약서로 받는다. 법정교육을 대신한다고 쓰지 않는다.
쓰는 법: python3 ops/pan/goods.py (다시 돌려도 결과가 같다)"""
import os,re,json,html,urllib.parse
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));E=html.escape
P=[('PAN-1','새 직원 첫 출근 교육 문제 10개',10000,'처음 온 직원이 휴대폰으로 푸는 상황 문제 10개입니다. 화면으로 여는 파일, 인쇄용 문제지와 답, 우리 회사 첫날 안내장과 교육 확인지를 만드는 화면을 함께 받습니다','결제하면 바로 받습니다'),
('PAN-2','업종별 직원 교육 문제 30개씩 여섯 업종',33000,'음식점, 소매점, 요양, 사무실, 공장, 건설 여섯 업종 파일이 모두 들어 있습니다. 업종마다 상황 문제 30개, 인쇄용 문제지와 답, 첫날 안내장과 교육 확인지를 만드는 화면을 받습니다','결제하면 바로 받습니다'),
('PAN-3','우리 회사 규정으로 만드는 교육 문제 20개',330000,'보내 주신 규정과 실제 있었던 일로 상황 문제 20개를 새로 만듭니다. 회사 이름과 로고, 회사가 올린 주소로 만드는 QR 포스터, 고치기 1번이 들어 있습니다','자료를 받은 날부터 5영업일'),
('PAN-4','회원사가 함께 쓰는 교육 문제 100개, 한 해',3300000,'협회나 기관 이름으로 상황 문제 100개를 만들어 회원사 수 제한 없이 한 해 동안 씁니다. 석 달마다 10개를 새로 바꾸고 배포 안내문을 드립니다. 강사 방문과 법정교육 이수증은 들어 있지 않습니다','5주, 견적서와 계약서로')]
# 받는 파일(pay/dl/코드.gpk)이 있는 것과 주문받아 만드는 것만 올린다. 파일을 잠가 넣고 다시 돌리면 나머지가 붙는다
P=[p for p in P if p[0] in('PAN-3','PAN-4') or os.path.exists(R+f'/pay/dl/{p[0]}.gpk')]
def main():
    f=R+'/pay/products.js';s=open(f,encoding='utf8').read();s=re.sub(r"\n        \{ id: 'PAN-\d'.*?\},?(?=\n)",'',s);i=s.index("{ id: 'INSA-SUB'");j=s.index('\n',i)
    add=''.join(f",\n        {{ id: '{c}', name: '{n}', price: {w}, desc: '{d} · 공급가 {round(w/1.1):,}원 + 부가세' }}" for c,n,w,d,_ in P if c!='PAN-4');s=s[:j].rstrip(',')+add+s[j:];open(f,'w',encoding='utf8').write(s)
    f=R+'/pay/worker/confirm.js';s=open(f,encoding='utf8').read();s=re.sub(r"\n  'PAN-\d'.*",'',s);a="  'INSA-KIT': 11000";assert s.count(a)==1;s=s.replace(a,"  "+' '.join(f"'{c}': {w}," for c,_,w,*_ in P if c!='PAN-4')+'\n'+a);open(f,'w',encoding='utf8').write(s)
    f=R+'/200/find.json';j=json.load(open(f,encoding='utf8'));j['p']=[p for p in j['p'] if not p[0].startswith('PAN-')]
    j['p']+=[[c,n,d,w,123,'/pay/#'+c if c!='PAN-4' else '/insa/#eduq'] for c,n,w,d,_ in P];json.dump(j,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    f=R+'/ops/made/made.json';m=json.load(open(f,encoding='utf8'));m['PAN-3']=dict(ask='회사 규정이나 작업 순서, 실제 있었던 일 5가지 이상, 로고(직원 이름과 주민등록번호는 빼고)',do='상황 문제 20개를 쓰고 맞는 답이 유난히 길지 않은지, 법과 안전 내용이 맞는지 확인한 뒤 회사 담당자의 확인을 받는다. 받은 자료는 납품하고 30일 뒤 지운다',give='화면 파일, 인쇄용 문제지와 답(DOCX), QR 포스터(PDF), 고치기 1번',by='ops/made/ORDERS.md');open(f,'w',encoding='utf8').write(json.dumps(m,ensure_ascii=False,indent=1))
    f=R+'/ops/made/ORDERS.md';s=open(f,encoding='utf8').read();x=m['PAN-3'];l=f"| PAN-3 | {x['ask']} | {x['do']} | {x['give']} |\n";s=re.sub(r'\| PAN-3 \|.*\n','',s);k=[q.end() for q in re.finditer(r'^\| [A-Z0-9-]+ \|.*\n',s,re.M)][-1];open(f,'w',encoding='utf8').write(s[:k]+l+s[k:])
    mail='mailto:news@dailypress.co.kr?subject='+urllib.parse.quote('[견적] 회원사가 함께 쓰는 교육 문제 100개')+'&body='+urllib.parse.quote('기관 이름:\n회원사 수와 업종:\n바라는 시작 날짜:\n받으실 분 연락처:')
    li=''.join(f'<li><div><h3>{E(n)}</h3><p>{E(d)}.</p><small>{E(t)}</small></div><div class="ew"><strong>{w:,}원</strong><span>부가세 포함</span><a href="{"/pay/#"+c if c!="PAN-4" else mail}">{"결제 센터에서 보기" if c!="PAN-4" else "견적서 받기"}</a></div></li>' for c,n,w,d,t in P)
    css='#eduq .el{list-style:none;margin:24px 0 0;padding:0}#eduq .el li{display:grid;grid-template-columns:minmax(0,1fr) 210px;gap:12px 36px;padding:22px 0;border-top:1px solid #b9c0ca;margin:0}#eduq h3{margin:0 0 6px;font-size:20px;line-height:1.4;color:#0B192C}#eduq .el p{margin:0;font-size:16.5px;line-height:1.65;max-width:none}#eduq small{display:block;margin-top:6px;font-size:15px;font-weight:700;color:#3d4a5c}#eduq .ew{text-align:right}#eduq .ew strong{display:block;font-size:24px;color:#0B192C}#eduq .ew span{font-size:14px;color:#4A5668}#eduq .ew a{display:flex;align-items:center;justify-content:center;min-height:48px;margin-top:8px;background:#0B192C;color:#fff;font-weight:700;text-decoration:none;border-radius:6px}#eduq .en{margin:18px 0 0;padding:16px 0 0;border-top:1px solid #b9c0ca;font-size:15.5px;line-height:1.7;max-width:none}#eduq .en a{font-weight:700;color:#0B192C;display:inline-block;padding:10px 0}@media(max-width:640px){#eduq .el li{grid-template-columns:minmax(0,1fr)}#eduq .ew{text-align:left}}'
    for h,lead in(('insa','새 직원이 올 때마다 같은 말을 되풀이하고 계시면, 실제로 겪는 일을 문제로 풀게 해 보세요. 하루 10분이면 됩니다.'),('safety','안전 수칙은 읽기만 하면 잊습니다. “이럴 때 나는 어떻게 할까”를 골라 보면 오래 남습니다. 작업 전 회의에서 한 문제씩 써도 좋습니다.')):
        f=R+f'/{h}/index.html';s=open(f,encoding='utf8').read();s=re.sub(r'<!--gip-edu-->.*?<!--/gip-edu-->','',s,flags=re.S);sec=f'<!--gip-edu--><section class="s" id="eduq" data-no-art><style>{css}</style><div class="w"><h2>직원 교육, 상황 문제로 합니다</h2><p class="lead">{lead}</p><ul class="el">{li}</ul><p class="en"><a href="#pan">무료 문제 10개 먼저 풀어 보기</a><br>산업안전보건교육과 성희롱 예방교육 같은 법정교육은 따로 받으셔야 합니다. 이 문제는 이수 시간으로 인정되지 않습니다. 누가 무엇을 틀렸는지는 모으지 않습니다.</p></div></section><!--/gip-edu-->'
        a='<!--gip-pan-->';assert s.count(a)==1;s=s.replace(a,sec+a);open(f,'w',encoding='utf8').write(s)
    print('넣음')
if __name__=='__main__':main()
