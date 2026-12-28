"""조합 단가 근거 양식(엑셀). 전략 75. python3 ops/buy/unitproof.py  만드는 곳: buy/files/조합_단가_근거_양식.xlsx
제품 하나의 재료값만 다룬다. 조합원끼리 판매 가격을 나누는 칸은 넣지 않는다."""
import os
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.datavalidation import DataValidation
R=os.path.dirname(os.path.abspath(__file__))+'/../../'
F=lambda s=11,b=False,c='222222':Font(name='맑은 고딕',size=s,bold=b,color=c)
Y=PatternFill('solid',fgColor='FFF2CC');G=PatternFill('solid',fgColor='E9EFE9');T=Side(style='thin',color='9AA5A0');B=Border(left=T,right=T,top=T,bottom=T)
L=Alignment(vertical='center',wrap_text=True);C=Alignment(horizontal='center',vertical='center',wrap_text=True);N=Alignment(horizontal='right',vertical='center')
W=Workbook()
def sheet(ws,x):
    for k,v in dict(A=23,B=11,C=9,D=14,E=14,F=15,G=27).items():ws.column_dimensions[k].width=v
    def put(a,v='',fill=None,f=None,al=L,bd=True,h=None,to=None,nf=None):
        if to:
            ws.merge_cells(f'{a}:{to}')
            for r in ws[f'{a}:{to}']:
                for c in r:
                    if bd:c.border=B
        c=ws[a];c.value=v if v!='' else None;c.font=f or F();c.alignment=al
        if fill:c.fill=fill
        if bd:c.border=B
        if nf:c.number_format=nf
        if h:ws.row_dimensions[c.row].height=h
    g=lambda k,d='':x.get(k,d) if x else d
    put('A1',g('t','[조합 이름] 조합원 납품단가 근거'),f=F(18,True),bd=False,to='G1',h=36)
    put('A2','노란 칸만 채우면 나머지는 저절로 셉니다. 제품 하나에 한 장씩 쓰세요. 값은 모두 부가세를 뺀 원 단위입니다.',f=F(10,c='555555'),bd=False,to='G2',h=22)
    for r,(a,k,b,m) in enumerate([('우리 회사','co','받는 회사','to'),('제품 이름과 규격','pn','쓴 날','dt'),('지금 단가(1개)','p','한 달 납품 수량(개)','q')],4):
        put(f'A{r}',a,G,F(11,True),h=26);put(f'B{r}',g(k),Y,to=f'D{r}',nf='#,##0' if k=='p' else None,al=N if k=='p' else L);put(f'E{r}',b,G,F(11,True),to=f'F{r}');put(f'G{r}',g(m),Y,nf='#,##0' if m=='q' else None,al=N if m=='q' else L)
    for c,h in zip('ABCDEFG',['원재료','1개에 쓰는 양','단위','기준 때 값\n(단위당)','지금 값\n(단위당)','1개에 오른 돈','근거 자료와 날짜']):put(f'{c}8',h,G,F(11,True),C,h=36)
    M=(x or {}).get('m',[])
    for i in range(6):
        r=9+i;v=M[i] if i<len(M) else ['']*6
        for c,z in zip('ABCDE',v):put(f'{c}{r}',z,Y,al=L if c in'AC' else N,nf='#,##0.###' if c in'BDE' else None,h=26)
        put(f'F{r}',f'=IF(COUNT(B{r},D{r},E{r})=3,B{r}*(E{r}-D{r}),"")',al=N,nf='#,##0.0');put(f'G{r}',v[5],Y)
    b=lambda r,n,f,nf,fill=None,bold=False:(put(f'A{r}',n,G,F(11,True),to=f'E{r}',h=26),put(f'F{r}',f,fill,F(12 if bold else 11,bold),N,nf=nf))
    b(15,'재료값이 오른 돈, 1개 합계 (가)','=SUM(F9:F14)','#,##0.0')
    b(16,'함께 나눌 비율 (나): 약정서에 적힌 비율, 없으면 서로 정한 비율',g('s',1),'0%',Y)
    b(17,'반영을 청하는 돈, 1개 (가 × 나)','=F15*F16','#,##0.0')
    b(18,'청하는 새 단가, 1개','=IF(COUNT(B6)=1,ROUND(B6+F17,0),"")','#,##0',None,True)
    b(19,'지금 단가와 견준 비율','=IF(COUNT(B6)=1,IF(B6>0,F17/B6,""),"")','0.0%')
    b(20,'한 달에 달라지는 돈','=IF(COUNT(B6,G6)=2,(F18-B6)*G6,"")','#,##0')
    put('G15',f=F(10),to='G20',v='값이 내린 재료도 함께 적으면 근거가 더 믿을 만합니다. 내린 것은 빼기로 셉니다.',al=L)
    put('A22','덧붙일 말',G,F(11,True),h=48);put('B22',g('n'),Y,to='G22')
    put('A23','붙인 자료',G,F(11,True),h=30);put('B23',g('a'),Y,to='G23')
    put('A25','참고용 양식입니다. 약정서가 있으면 약정서의 기준과 절차를 먼저 따르세요. 법률 상담을 대신하지 않습니다. 만든 곳: 지팍스(GIPAX), www.gipax.kr/sme',f=F(9,c='555555'),bd=False,to='G25',h=28)
    d=DataValidation(type='decimal',operator='between',formula1='0',formula2='1',showErrorMessage=True,errorTitle='비율',error='0%에서 100% 사이로 적어 주세요');ws.add_data_validation(d);d.add('F16')
    ws.sheet_view.showGridLines=False;ws.print_area='A1:G25';ws.page_setup.orientation='portrait';ws.page_setup.paperSize=9;ws.page_setup.fitToWidth=1;ws.page_setup.fitToHeight=1;ws.sheet_properties.pageSetUpPr.fitToPage=True;ws.page_margins.left=ws.page_margins.right=0.5
a=W.active;a.title='양식';sheet(a,None)
sheet(W.create_sheet('보기'),dict(t='보기: 지어낸 숫자입니다',co='보기 회사',to='보기 거래처',pn='받침대 A형',dt='2026-12-28',p=10000,q=2000,m=[['철판',2.5,'kg',1100,1250,'구매 명세서 두 장'],['포장 상자',1,'개',400,380,'구매 명세서 두 장'],['도장 재료',0.2,'kg',5000,5600,'견적서 두 장']],s=0.8,n='기준 때는 계약한 달, 지금은 이번 달 산 값입니다.',a='계약한 달과 이번 달 구매 명세서'))
h=W.create_sheet('쓰는 법');h.column_dimensions['A'].width=6;h.column_dimensions['B'].width=92;h.sheet_view.showGridLines=False
h['A1']='쓰는 법';h['A1'].font=F(18,True);h.row_dimensions[1].height=36;r=3
for k,v in [('조합이 할 일',['양식 첫 줄의 [조합 이름]을 우리 조합 이름으로 바꾸고 조합원에게 나눕니다.','채운 양식은 조합이 모으지 않습니다. 조합원 회사가 자기 거래처에 직접 냅니다.','조합원끼리 판매 가격이나 거래처를 서로 알려 주지 않도록 안내해 주세요. 가격을 함께 정하면 담합이 될 수 있습니다.']),
 ('회사가 할 일',['계약한 때와 지금의 구매 명세서를 찾아 재료값 두 개를 적습니다.','값이 내린 재료도 빼지 않고 적습니다.','거래처와 맺은 약정서에 기준과 비율이 있으면 그대로 적습니다. 없으면 청하는 비율을 적고 의논합니다.','보내기 전에 보기 장과 견주어 숫자 자리를 한 번 더 봅니다. 재료값 명세에 거래처가 알 필요 없는 내용은 가리고 붙입니다.']),
 ('이어서 볼 곳',['휴대폰으로 바로 셈하기: www.gipax.kr/unitcost','중소기업 앱 모음: www.gipax.kr/sme'])]:
    h[f'A{r}']=k;h[f'A{r}'].font=F(13,True);h.row_dimensions[r].height=26;r+=1
    for i,t in enumerate(v,1):h[f'A{r}']=i;h[f'A{r}'].font=F();h[f'A{r}'].alignment=C;h[f'B{r}']=t;h[f'B{r}'].font=F();h[f'B{r}'].alignment=L;h.row_dimensions[r].height=36 if len(t)>52 else 22;r+=1
    r+=1
h.page_setup.paperSize=9;h.page_setup.fitToWidth=1;h.page_setup.fitToHeight=0;h.sheet_properties.pageSetUpPr.fitToPage=True
W.properties.creator='GIPAX';W.save(R+'buy/files/조합_단가_근거_양식.xlsx')
