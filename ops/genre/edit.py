#!/usr/bin/env python3
"""만화 드라마 자동 편집기. 그림과 목소리를 넣으면 자막이 들어간 영상, 자막 파일, 검수표가 나온다.
쓰는 법: python3 edit.py 작업폴더 [--wide]
작업폴더: 편집표.csv(번호,그림,대사,초)  그림/01.png 또는 01.mp4 ...  목소리/01.wav|mp3(없어도 됨)  음악.mp3(없어도 됨)
필요: ffmpeg, 한글 글꼴(Noto Sans CJK KR 또는 맑은 고딕)"""
import csv,sys,subprocess as sp,json,re
from pathlib import Path
def run(*a):
    r=sp.run(a,capture_output=True,text=True)
    if r.returncode:sys.exit('편집이 멈췄습니다: '+r.stderr[-600:])
    return r.stdout
def dur(p):return float(run('ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(p)))
def find(d,n,ex):
    for e in ex:
        p=d/f'{n:02d}.{e}'
        if p.exists():return p
def ts(t,c=','):
    ms=round(t*1000);return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d}{c}{ms%1000:03d}'
def at(t):
    cs=round(t*100);return f'{cs//360000}:{cs//6000%60:02d}:{cs//100%60:02d}.{cs%100:02d}'
def wrap(s,n):
    o=[''];
    for w in s.split():
        if len(o[-1])+len(w)+1>n and o[-1]:o.append(w)
        else:o[-1]=(o[-1]+' '+w).strip()
    return o
def main():
    a=[x for x in sys.argv[1:] if not x.startswith('--')];D=Path(a[0]);wide='--wide' in sys.argv;W,H=(1920,1080) if wide else (1080,1920);T=D/'중간';T.mkdir(exist_ok=True)
    rows=list(csv.DictReader(open(D/'편집표.csv',encoding='utf-8-sig')));bad=[]
    for i,r in enumerate(rows,1):
        if not find(D/'그림',i,('mp4','png','jpg','jpeg','webp')):bad.append(f'그림 {i:02d} 없음')
        if len(r['대사'])>60:bad.append(f'{i:02d} 대사가 60자를 넘음')
    if bad:sys.exit('먼저 고칠 것:\n- '+'\n- '.join(bad))
    t=0;ev=[];srt=[];parts=[]
    for i,r in enumerate(rows,1):
        v=find(D/'목소리',i,('wav','mp3','m4a')) if (D/'목소리').exists() else None
        s=dur(v)+.6 if v else max(float(r.get('초') or 0),2.5,len(r['대사'])*.16+1.2);s=round(s*30)/30
        g=find(D/'그림',i,('mp4','png','jpg','jpeg','webp'));o=T/f'{i:02d}.mp4';n=round(s*30)
        fit=f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}'
        if g.suffix=='.mp4':vi=['-stream_loop','-1','-i',str(g)];vf=fit+',fps=30'
        else:
            z=f"1+0.07*on/{n}" if i%2 else f"1.07-0.07*on/{n}"
            vi=['-i',str(g)];vf=f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps=30"
        au=['-i',str(v)] if v else ['-f','lavfi','-i','anullsrc=r=48000:cl=stereo']
        run('ffmpeg','-y','-v','error',*vi,*au,'-filter_complex',f'[0:v]{vf},format=yuv420p[v];[1:a]aresample=48000,aformat=channel_layouts=stereo,apad[a]','-map','[v]','-map','[a]','-t',f'{s:.4f}','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-b:a','160k',str(o));parts.append(o)
        if r['대사'].strip():
            L=wrap(r['대사'],30 if wide else 16);ev.append(f"Dialogue: 0,{at(t+.1)},{at(t+s-.1)},D,,0,0,0,,"+r'\N'.join(L).replace('{','(').replace('}',')'));srt.append(f"{len(srt)+1}\n{ts(t+.1)} --> {ts(t+s-.1)}\n{r['대사']}\n")
        t+=s
    (T/'list.txt').write_text(''.join(f"file '{p.name}'\n" for p in parts));run('ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',str(T/'list.txt'),'-c','copy',str(T/'all.mp4'))
    fs,mv=(58,70) if wide else (74,330)
    (T/'s.ass').write_text(f"[Script Info]\nPlayResX: {W}\nPlayResY: {H}\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\nStyle: D,Noto Sans CJK KR,{fs},&H00FFFFFF,&H00000000,&H00000000,1,1,5,0,2,70,70,{mv}\nStyle: N,Noto Sans CJK KR,{round(fs*.55)},&H00FFFFFF,&H00000000,&H00000000,1,1,4,0,8,60,60,{60 if wide else 190}\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\nDialogue: 1,{at(0)},{at(min(t,4))},N,,0,0,0,,AI로 만든 그림과 목소리입니다. 이야기는 허구입니다.\n"+'\n'.join(ev),encoding='utf-8')
    m=next((D/f'음악.{e}' for e in('mp3','m4a','wav') if (D/f'음악.{e}').exists()),None);out=D/('완성_가로.mp4' if wide else '완성_세로.mp4');ap=str(T/'s.ass').replace(':','\\:')
    if m:run('ffmpeg','-y','-v','error','-i',str(T/'all.mp4'),'-stream_loop','-1','-i',str(m),'-filter_complex',f"[0:v]ass='{ap}'[v];[1:a]volume=0.16,afade=t=out:st={max(0,t-2):.2f}:d=2[b];[0:a][b]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5,aresample=48000[a]",'-map','[v]','-map','[a]','-c:v','libx264','-preset','medium','-crf','20','-c:a','aac','-b:a','192k','-movflags','+faststart',str(out))
    else:
        voiced=(D/'목소리').exists() and any((D/'목소리').iterdir());run('ffmpeg','-y','-v','error','-i',str(T/'all.mp4'),'-vf',f"ass='{ap}'",*(['-af','loudnorm=I=-14:TP=-1.5,aresample=48000'] if voiced else []),'-c:v','libx264','-preset','medium','-crf','20','-c:a','aac','-movflags','+faststart',str(out))
    (D/'자막.srt').write_text('\n'.join(srt),encoding='utf-8')
    q=dur(out);bl=sp.run(['ffmpeg','-v','info','-i',str(out),'-vf','blackdetect=d=1:pix_th=0.05','-an','-f','null','-'],capture_output=True,text=True).stderr.count('black_start')
    C=[('영상 길이가 편집표와 맞음',abs(q-t)<.3),('1분을 넘음(틱톡 보상 조건)',q>=60),('3분 안(쇼츠)',wide or q<=180),('1초 넘는 검은 화면 없음',bl==0),('첫 장면 대사가 20자 안',len(rows[0]['대사'])<=20),('장면마다 목소리 있음',all(find(D/'목소리',i,('wav','mp3','m4a')) for i in range(1,len(rows)+1)) if (D/'목소리').exists() else False)]
    H2=['그림마다 주인공 얼굴과 옷이 같다','손가락, 글씨, 간판이 이상하지 않다','실제 사람이나 다른 작품과 닮지 않았다','지난 화와 시작, 갈등, 끝이 다르다','영상 설명에 AI로 만들었다고 적고 유튜브의 변경된 콘텐츠 표시를 골랐다']
    (D/'검수표.txt').write_text('기계가 본 것\n'+''.join(f"[{'O' if k else 'X'}] {n}\n" for n,k in C)+'\n사람이 볼 것(모두 O가 되어야 올립니다)\n'+''.join(f'[ ] {x}\n' for x in H2),encoding='utf-8')
    print(out,f'{q:.1f}초');print(open(D/'검수표.txt',encoding='utf-8').read())
main()
