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
L=[("N","몽실이와 리나, 다섯 번째 이야기!"),("N","어느 날, 작은 젤리가 땅바닥에 떨어져 있었어요."),("L","어머, 혼자 있네? 우리 집에 같이 가자!"),("N","리나는 젤리를 집으로 데려왔어요."),("L","젤리라서, 네 이름은 탱탱이야!"),("M","탱탱아, 물 먹고 쑥쑥 자라요!"),("L","메롱, 메롱, 메롱!"),("N","탱탱이는 점점 커지더니, 엄청 큰 대왕 젤리가 되었어요!"),("T","나는, 대왕 젤리 탱탱이다!"),("M","와! 엄청 말랑말랑해요!"),("N","모두 탱탱이 위에서, 신나게 뛰어놀았답니다."),("N","끝! 다음 이야기에서 또 만나요!")]
G=[.6,.5,.9,.5,.5,1.0,.7,.7,.5,.8,1.0,0]
n=lambda q:re.sub(r"[^가-힣]","",q);T=[];V=[];p=.5
for j,(w,x) in enumerate(L):
    best=None
    for tr in range(2):
        y=say(x,{"N":3,"M":0,"L":1,"T":4}[w],{"N":1.0,"M":.86,"L":1.0,"T":1.05}[w])
        if w=="M": y=resample_poly(y,4,5)
        if w=="T": y=resample_poly(y,9,8)
        k=np.where(abs(y)>.012)[0];y=y[max(0,k[0]-1200):k[-1]+4000];y=y/np.sqrt((y[abs(y)>.02]**2).mean())*.15
        z=R.create_stream();z.accept_waveform(sr,y.astype(np.float32));R.decode_stream(z);h=z.result.text
        q=difflib.SequenceMatcher(None,n(x),n(h)).ratio()
        if best is None or q>best[0]: best=(q,y,h)
        if q>.93: break
    q,y,h=best;print("OUT",j,w,round(p,2),round(len(y)/sr,2),round(q,2),h,flush=True);T.append([round(p,3),round(p+len(y)/sr,3),w]);V.append((p,y));p+=len(y)/sr+G[j]
DUR=round(p+1.8,2);o=np.zeros(int(DUR*sr))
for a,y in V:i=int(a*sr);o[i:i+len(y)]+=y
sf.write("../lina/v5.wav",o,sr);env=[round(float(np.sqrt((o[int(i*sr/24):int((i+1)*sr/24)]**2).mean())),3) for i in range(int(DUR*24))]
json.dump(dict(T=T,DUR=DUR,E=env),open("../lina/t5.json","w"));print("OUT",DUR)
