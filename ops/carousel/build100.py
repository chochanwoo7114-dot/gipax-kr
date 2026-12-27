#!/usr/bin/env python3
"""주제 100(topics.txt)으로 분야별 프롬프트(prompts.md)와 30일 주제표(plan.txt)를 만든다. 주제를 바꾸면 이것만 다시 돌린다."""
import os,json,datetime
O=os.path.dirname(os.path.abspath(__file__));R=O+'/../..'
F=[];T=[]
for l in open(O+'/topics.txt',encoding='utf8'):
    l=l.strip()
    if l.startswith('## '):n,name,who,tpl,home=l[3:].split('|');F.append(dict(n=int(n),name=name,who=who,tpl=tpl,home=home))
    elif l and l[0]!='#':
        t,h,a=l.split('|');T.append(dict(id=f'T{len(T)+1:03d}',f=F[-1]['n'],t=t,h=h,a=a));assert os.path.exists(f'{R}/{h}/index.html'),h;assert len(t)<=30,(t,len(t))
assert len(T)==100 and len({x['t'] for x in T})==100 and all(sum(x['f']==f['n'] for x in T)==10 for f in F)
HOW={1:'받을 수 있다고 단정하지 말고 스스로 확인하는 순서로 쓴다. 금액과 자격은 해마다 바뀌므로 공식 조회처를 카드 한 장에 넣는다.',2:'상시 5명 미만 사업장에 적용되지 않는 규정은 반드시 카드에 적는다. 셈은 예시 숫자로 끝까지 보여 준다.',3:'한 달 돈을 1년 돈으로 바꾸어 보여 준다. 해지나 갈아타기에 드는 돈도 함께 셈한다.',4:'계약 전, 계약하는 날, 이사한 뒤처럼 시간 순서로 쓴다. 안전하다고 말하지 말고 확인할 것을 말한다.',5:'겁주지 않고 다정하게 쓴다. 병을 판단하거나 약을 권하지 않는다. 가족이 나눠 할 수 있게 쓴다.',6:'붙여 넣을 수 있는 짧은 지시문을 카드 한 장에 넣는다. 사람이 확인할 것을 꼭 적고 AI 이름을 추천하지 않는다.',7:'숫자 하나를 정해 처음부터 끝까지 이어서 셈한다. 부가세를 넣었는지 뺐는지 적는다.',8:'사장님을 나무라지 않는다. 오늘 할 일과 이번 달 할 일을 나눈다. 5명 미만과 이상을 갈라 적는다.',9:'기한을 맨 앞에 쓴다. 주말이면 밀리는지, 사업자 종류에 따라 다른지 확인해 적는다.',10:'이길 수 있다고 쓰지 않는다. 기록하고 확인하고 묻는 순서로 쓴다. 급한 위험은 공식 신고 창구를 먼저 적는다.'}
COMMON='''아래 조건으로 카드 10장 글을 써 줘.
1. 표지: 볼 사람이 멈출 말. 30자 안. 질문, 뜻밖의 사실, 숫자, 내 이야기 가운데 하나로 쓰고 바로 앞 글과 다른 꼴로 쓴다. "8가지"는 하루 한 편까지만 쓴다.
2. 본문 8장: 1장은 가장 급한 것, 2~7장은 할 일 하나씩, 8장은 가장 자주 놓치는 것. 제목 24자 안, 설명 두세 문장 110자 안.
3. 마지막 장: 오늘 할 일 하나와 무료 도구 한 곳.
4. 숫자와 제도는 확인한 근거 주소를 적고, 확인하지 못하면 뺀다. 예시 숫자는 예시라고 쓴다.
5. 과장, 겁주기, 수익 약속, 지어낸 사례를 쓰지 않는다.
6. 쓴 뒤 세 가지를 스스로 물어 고친다. 저장해 두고 다시 볼 만한가? 가족이나 동료에게 보내 줄 만한가? 카드만 보고 바로 할 수 있는가?'''
def main():
    P=['# 분야별 프롬프트 10가지\n글을 쓰기 전에 그 분야 글을 그대로 따른다. [ ] 안만 주제표의 내용으로 채운다.\n\n## 모든 글에 함께 붙이는 조건\n'+COMMON]
    for f in F:
        L='\n'.join(f"- {x['id']} {x['t']} | 답할 것: {x['a']} | https://www.gipax.kr/{x['h']}/" for x in T if x['f']==f['n'])
        P.append(f"## {f['n']}. {f['name']}\n너는 {f['who']}에게 쉬운 말로 알려 주는 생활 경제 기자야. 주제는 [주제], 답할 것은 [답할 것], 데려갈 곳은 [홈 주소]야. {HOW[f['n']]} 틀은 {'군청 판' if f['tpl']=='a' else '점검표'}(tpl {f['tpl']}).\n\n주제 10가지\n{L}")
    open(O+'/prompts.md','w',encoding='utf8').write('\n\n'.join(P)+'\n')
    ix={x['t']:x for x in T};by=lambda *n:[x for k in range(10) for f in n for x in [[y for y in T if y['f']==f][k]]]
    fixed={'2026-12-29':['근로계약서, 이 8가지가 빠지면 안 됩니다','전세 계약 전, 8가지만 확인하세요','금리 1%p 오르면 이자는 얼마 늘까'],'2026-12-30':['1월 1일부터 바뀌는 최저임금 준비 8가지','내 연차는 며칠일까, 8가지로 확인','만 원에 팔면 정말 얼마가 남을까'],
     '2026-12-31':['이 서류, 버려도 될까',None,'새해 전에 끊을 자동 결제 찾는 법'],'2027-01-01':[None,'새해에 부모님께 여쭤볼 것',None],'2027-01-02':['1월에 사장님이 챙길 날짜','겨울 수도와 보일러 지키기','AI로 돈 번 이야기, 어디까지 맞나'],
     '2027-01-08':['연말정산, 회사가 준비할 순서',None,None],'2027-01-12':['부가세 신고 전에 모을 것',None,None],'2027-01-25':['명절에 문 열면 수당은 어떻게',None,None]}
    used={t for v in fixed.values() for t in v if t}
    pool={1:[x for x in by(7,8,9) if x['t'] not in used]+[ix['우리 가게가 받을 지원금 찾기']],2:[x for x in by(2,4,5,10) if x['t'] not in used],3:[x for x in by(1,3,6) if x['t'] not in used and x['t']!='우리 가게가 받을 지원금 찾기']}
    rows=[];d=datetime.date(2026,12,29);last={}
    for i in range(30):
        k=str(d+datetime.timedelta(i));row=[]
        for s in(1,2,3):
            t=(fixed.get(k) or [None]*3)[s-1]
            if t:x=ix[t]
            else:x=next((y for y in pool[s] if y['f']!=last.get(s) and y['h'] not in {r['h'] for r in row}),pool[s][0]);pool[s].remove(x)
            last[s]=x['f'];row.append(x)
        rows.append((k,row))
    use=[x['id'] for _,r in rows for x in r];assert len(set(use))==90,len(set(use));rest=[x for x in T if x['id'] not in use]
    open(O+'/plan.txt','w',encoding='utf8').write('# 날짜 | 07:00 | 12:20 | 19:00   (번호 주제=홈). 이미 만든 날은 data/날짜.json 이 우선. 바꿀 때는 topics.txt 나 이 표의 글자만 고친다.\n'+'\n'.join(k+'|'+'|'.join(f"{x['id']} {x['t']}={x['h']}" for x in r) for k,r in rows)+'\n# 예비 10\n'+'\n'.join(f"# {x['id']} {x['t']}={x['h']}" for x in rest)+'\n')
    json.dump(dict(fields=[dict(f,how=HOW[f['n']]) for f in F],topics=T,plan=rows,rest=[x['id'] for x in rest],common=COMMON),open(O+'/topics.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
if __name__=='__main__':main()
