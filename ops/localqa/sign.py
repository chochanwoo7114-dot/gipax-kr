'''Claude 가 원문을 처음부터 끝까지 읽은 뒤에만 실행한다. 지금 글의 지문을 적어 둔다. 글이 바뀌면 다시 읽고 다시 서명해야 한다.'''
import json,sys,run,datetime
S=run.srcs();p=run.H+'/review.json';R=json.load(open(p)) if run.os.path.exists(p) else {}
for u,s in S.items():
    k=u.strip('/')
    if len(sys.argv)>1 and k not in sys.argv[1:]: continue
    R[k]=dict(hash=run.fp(s),ok=list(range(91,101)),by='Claude',date=str(datetime.date.today()),note='현지인 감수는 아님')
json.dump(R,open(p,'w'),ensure_ascii=False,indent=0);print('서명',len(R))
