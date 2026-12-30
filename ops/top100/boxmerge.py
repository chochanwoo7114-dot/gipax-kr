"""박스 검사 열 조각을 하나로 모은다. 틀린 것만 today/box.json 에 남긴다"""
import glob,json,os,sys
HERE=os.path.dirname(os.path.abspath(__file__));Z={}
for f in glob.glob(sys.argv[1]+'/**/boxpart*.json',recursive=True):
    try:Z.update(json.load(open(f,encoding='utf8')))
    except ValueError:print('깨진 조각',f)
    os.remove(f)
sys.path.insert(0,HERE);import box;box.show(Z)
R={}
for u,z in Z.items():
    y={w:{k:v for k,v in z.get(w,{}).items() if k!='nbig'} for w in('1280','390')};y={k:v for k,v in y.items() if v};a={k:v for k,v in z.get('act',{}).items() if v and k in('er','dead','bad')}
    if a:y['act']=a
    if 'fail' in z:y['fail']=z['fail']
    if y:R[u]=y
json.dump(dict(pages=len(Z),clicked=sum(z.get('act',{}).get('n',0) for z in Z.values()),bad=R),open(HERE+'/today/box.json','w',encoding='utf8',errors='replace'),ensure_ascii=False,indent=0)
