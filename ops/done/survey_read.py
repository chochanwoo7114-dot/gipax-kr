# 설문 결과 읽기. 접수표를 CSV로 내려받은 뒤: python3 ops/done/survey_read.py 접수표.csv
import csv,sys,math,json
def wil(k,n,z=1.96):
    if not n:return(0,0)
    p=k/n;d=1+z*z/n;c=p+z*z/2/n;m=z*math.sqrt(p*(1-p)/n+z*z/4/n/n);return((c-m)/d,(c+m)/d)
def load(f):
    o=[]
    if f.endswith('.csv'):R=list(csv.DictReader(open(f,encoding='utf-8-sig')))
    else:v=json.load(open(f))['values'];R=[dict(zip(v[0],x+['']*9)) for x in v[1:]]
    for r in R:
        if '마침표 설문' not in r['제목'].split(']')[0]:continue
        d=dict(l.split(': ',1) for l in r['내용'].split('\n') if ': ' in l)
        if d.get('온 길')!='시험' and '첫 선택' in d:o.append(d)
    return o
def report(D):
    B=[d for d in D if d['하는 일']!='배우기만 합니다' and d['일하는 곳']!='혼자 일하거나 쉬는 중'];print('모두',len(D),'명, 교육을 사는 사람',len(B),'명')
    res={}
    for m in('1.5','2'):
        G=[d for d in B if d['처음 보여 준 배수']==m];k=sum(d['첫 선택']=='사람' for d in G);a=sum(d['첫 선택']=='AI' for d in G);lo,hi=wil(k,len(G));res[m]=(k,len(G));print(f'{m}배: 사람 {k}/{len(G)} ({k/max(1,len(G)):.0%}, 오차를 넣으면 {lo:.0%}~{hi:.0%}), AI {a}, 안 삼 {len(G)-k-a}')
    h=sum(d['섞은 상품']=='삼' for d in B);print(f'섞은 상품: {h}/{len(B)}')
    for q in('이유','더 낼 만한 것'):
        c={}
        for d in B:c[d[q]]=c.get(d[q],0)+1
        print(q,sorted(c.items(),key=lambda x:-x[1]))
    k,n=res['2'];k5,n5=res['1.5']
    if len(B)<60 or min(n,n5)<25:return print('결정: 아직 모자람. 교육을 사는 사람 60명까지 더 받기')
    print('결정:','2배로 시험 판매' if k/n>=.3 else '1.5배로 시험 판매' if k5/n5>=.3 else '실제 강사 영상은 만들지 않고 섞은 상품을 시험 판매' if h/len(B)>=.3 else 'AI 강사 영상만 팔기')
if __name__=='__main__':report(load(sys.argv[1]))
