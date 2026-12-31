"""종합 소개 음성 만들기. intro.txt 를 읽어 total/say/말.mp3 와 ops/total/say.json(문장이 시작하는 때)을 만든다.
  TTS=/home/claude/tts python3 ops/total/voice.py [말 ...]
쓰는 음성(모두 무료, 상업 이용 가능): Supertonic 3(OpenRAIL-M) 30개 말, Kokoro(Apache 2.0) 중국어, Piper talesyntese(CC0) 노르웨이어, Piper ISSAI(CC BY 4.0) 카자흐어, Coqui bn(Apache 2.0) 벵골어, Piper google ne(CC BY-SA 4.0) 네팔어.
여기에 없는 말은 상업 이용 조건을 확인하지 못해 만들지 않았고, 손님 기기의 목소리로 읽는다."""
import sys,os,json,re,subprocess,numpy as np,sherpa_onnx as so,soundfile as sf
A=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(A));T=os.environ.get('TTS','/home/claude/tts')+'/';O=R+'/total/say';os.makedirs(O,exist_ok=True)
def intro():
    d={};k=None
    for l in open(A+'/intro.txt',encoding='utf8').read().splitlines():
        if l.startswith('@'):h=l[1:].split('|');k=h[0];d[k]=dict(n=h[1],u=h[2:],s=[])
        elif l and l[0]!='#':d[k]['s'].append(l)
    return d
NM={'zh-CN':'吉派克斯 Orbit','zh-TW':'吉派克斯 Orbit',**dict(ko='지팍스 오르빗',ja='ジパックス・オービット',ar='جيباكس أوربت',hi='जीपैक्स ऑर्बिट',bg='Джипакс Орбит',uk='Джіпакс Орбіт',el='Τζίπαξ Όρμπιτ',ne='जिप्याक्स अर्बिट',bn='জিপ্যাক্স অরবিট',kk='Джипакс Орбит')}
SUP='ko en ja ar bg cs da de el es et fi fr hi hr hu id it lt lv nl pl pt ro sk sl sv tr uk vi'.split()
PIP=dict(no='vits-piper-no_NO-talesyntese-medium',kk='vits-piper-kk_KZ-issai-high',ne='vits-piper-ne_NP-google-medium')
def vits(d,**k):
    p=T+d;m=[f for f in os.listdir(p) if f.endswith('.onnx')][0];return so.OfflineTtsModelConfig(vits=so.OfflineTtsVitsModelConfig(model=f'{p}/{m}',tokens=p+'/tokens.txt',data_dir=p+'/espeak-ng-data' if os.path.isdir(p+'/espeak-ng-data') else '',**k),num_threads=2)
def model(l):
    if l in SUP:
        p=T+'sherpa-onnx-supertonic-3-tts-int8-2026-05-11/';c=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=p+'duration_predictor.int8.onnx',text_encoder=p+'text_encoder.int8.onnx',vector_estimator=p+'vector_estimator.int8.onnx',vocoder=p+'vocoder.int8.onnx',tts_json=p+'tts.json',unicode_indexer=p+'unicode_indexer.bin',voice_style=p+'voice.bin'),num_threads=2)
    elif l.startswith('zh'):
        p=T+'kokoro-int8-multi-lang-v1_1/';c=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=p+'model.int8.onnx',voices=p+'voices.bin',tokens=p+'tokens.txt',data_dir=p+'espeak-ng-data',lexicon=p+'lexicon-us-en.txt,'+p+'lexicon-zh.txt'),num_threads=2)
    elif l in PIP:
        import glob,warnings;warnings.filterwarnings('ignore')
        from piper import PiperVoice
        return PiperVoice.load(glob.glob(T+PIP[l]+'/*.onnx')[0])
    else:c=vits('vits-coqui-bn-custom_female')
    return so.OfflineTts(so.OfflineTtsConfig(model=c,max_num_sentences=1))
def speak(t,l,x):
    if l in SUP:
        g=so.GenerationConfig();g.sid=4;g.speed=1.0;g.num_steps=12;g.extra={'lang':l};a=t.generate(x,g)
    elif l in PIP:
        c=list(t.synthesize(x));return np.concatenate([k.audio_float_array for k in c]).astype(np.float32),c[0].sample_rate
    else:a=t.generate(x,sid=10 if l.startswith('zh') else 0,speed=1.0)
    return np.array(a.samples,dtype=np.float32),a.sample_rate
def main():
    D=intro();f=A+'/say.json';J=json.load(open(f)) if os.path.exists(f) else {};L=sys.argv[1:] or SUP+['zh-CN','zh-TW','no','kk','bn','ne'];cache={}
    for l in L:
        key='sup' if l in SUP else l[:2];cache[key]=cache.get(key) or model(l);t=cache[key];W=[];at=[];n=0
        for x in D[l]['s']:
            if l=='zh-TW':
                import opencc;x=opencc.OpenCC('t2s').convert(x)
            y,sr=speak(t,l,x.replace('GIPAX ORBIT',NM.get(l,'GIPAX Orbit')));q=np.where(np.abs(y)>.01)[0];y=y[max(0,q[0]-int(.03*sr)):q[-1]+int(.1*sr)];at.append(round(n/sr,2));W+=[y,np.zeros(int(.42*sr),np.float32)];n+=len(y)+int(.42*sr)
        sf.write('/tmp/v.wav',np.concatenate(W),sr);subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/v.wav','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ac','1','-ar','24000','-b:a','40k',f'{O}/{l}.mp3'],check=True)
        J[l]=at+[round(n/sr,1)];print(l,J[l][-1],os.path.getsize(f'{O}/{l}.mp3')//1024,flush=True);json.dump(J,open(f,'w'),separators=(',',':'))
if __name__=='__main__':main()
