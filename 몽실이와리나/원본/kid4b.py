import re,glob,json,difflib,numpy as np,soundfile as sf,sherpa_onnx as s
exec(open("g.py").read().split("L=[")[0])
from scipy.signal import resample_poly
D2=glob.glob("sherpa-onnx-sense*/")[0];R=s.OfflineRecognizer.from_sense_voice(model=D2+"model.int8.onnx",tokens=D2+"tokens.txt",num_threads=4,language="ko",use_itn=False)
sr=44100
def pitch(y):
    f=y[len(y)//4:len(y)//4+sr//2]; b=[]
    for i in range(0,len(f)-2048,1024):
        w=f[i:i+2048]; c=np.correlate(w,w,"full")[2047:]; k=np.argmax(c[90:600])+90
        if c[k]>.4*c[0]: b.append(sr/k)
    return round(float(np.median(b))) if b else 0
def say(x,sid,sp):
    g=s.GenerationConfig();g.sid=sid;g.num_steps=12;g.speed=sp;g.extra["lang"]="ko";return np.array(t.generate(x,g).samples)
L=[("N","몽실이와 리나, 네 번째 이야기!"),("L","오늘은, 점프 나라로 모험을 떠나자!"),("L","메롱, 메롱, 메롱!"),("N","뿅! 알록달록 발판이, 하늘에 둥둥 떠 있어요."),("N","리나가 폴짝, 폴짝, 발판을 건너요."),("N","앗! 그만 미끄러지고 말았어요."),("M","괜찮아요! 다시 하면 돼요!"),("L","좋아! 우리 같이 해 보자!"),("N","둘이 함께, 하나, 둘, 셋! 폴짝!"),("L","도착! 와, 보물 상자다!"),("N","상자 속에는, 반짝반짝 우정 왕관이 들어 있었어요."),("M","모험을 했더니, 목이 말라요!"),("L","그럼, 과일 주스를 만들자!"),("N","딸기 퐁당! 오렌지 퐁당! 사과 퐁당!"),("L","메롱, 메롱, 메롱!"),("N","짠! 달콤한 무지개 주스가 완성됐어요. 모두 건배!"),("N","끝! 다음 이야기에서 또 만나요!")]
G=[.6,.35,1.3,.45,1.0,.9,.4,.6,1.5,.6,1.7,.35,.5,.6,1.1,1.6,0]
n=lambda q:re.sub(r"[^가-힣]","",q);T=[];V=[];p=.5
for j,(w,x) in enumerate(L):
    best=None
    for tr in range(2):
        y=say(x,{"N":3,"M":0,"L":1}[w],{"N":1.0,"M":.86,"L":1.0}[w])
        if w=="M": y=resample_poly(y,4,5)
        k=np.where(abs(y)>.012)[0];y=y[max(0,k[0]-1200):k[-1]+4000];y=y/np.sqrt((y[abs(y)>.02]**2).mean())*.15
        z=R.create_stream();z.accept_waveform(sr,y.astype(np.float32));R.decode_stream(z);h=z.result.text
        q=difflib.SequenceMatcher(None,n(x),n(h)).ratio()
        if best is None or q>best[0]: best=(q,y,h)
        if q>.93: break
    q,y,h=best;print("OUT",j,w,round(p,2),round(len(y)/sr,2),round(q,2),h,flush=True);T.append([round(p,3),round(p+len(y)/sr,3),w]);V.append((p,y));p+=len(y)/sr+G[j]
DUR=round(p+1.8,2);o=np.zeros(int(DUR*sr))
for a,y in V:i=int(a*sr);o[i:i+len(y)]+=y
sf.write("../lina/v4b.wav",o,sr);env=[round(float(np.sqrt((o[int(i*sr/24):int((i+1)*sr/24)]**2).mean())),3) for i in range(int(DUR*24))]
json.dump(dict(T=T,DUR=DUR,E=env),open("../lina/t4b.json","w"));print("OUT",DUR)
