import re,json,numpy as np,soundfile as sf,sherpa_onnx as s,glob
exec(open("g.py").read().split("L=[")[0])
D2=glob.glob("sherpa-onnx-sense*/")[0]; R=s.OfflineRecognizer.from_sense_voice(model=D2+"model.int8.onnx",tokens=D2+"tokens.txt",num_threads=4,language="ko",use_itn=False)
L=["집에 쳐들어온 사람을 다치게 하면, 처벌받을까요?","실제 판결입니다. 어느 날, 한 사람이 아들 일행과 함께, 갑의 아파트를 찾아옵니다.","남편과 갑의 사이를 의심한 겁니다. 현관문을 발로 차며 소란을 피웠죠.","문이 열리자, 갑을 밀치고 신발을 신은 채 들어와, 함께 때리기 시작합니다.","갑은 벗어나려고 손을 휘젓고 발버둥쳤고, 그 과정에서 상대도 다쳤습니다.","보통 서로 싸우면, 정당방위로 인정받기 어렵습니다.","하지만 법원은, 일방적인 공격에서 벗어나려는 저항으로 봤습니다.","그래서 결론은, 위법하지 않다!","단, 방어를 넘어 새로 공격하면, 인정되지 않습니다.","여러분의 생각은 어떠세요?"]
T=[];v=[];p=.25;sr=44100
for j,x in enumerate(L):
    g=s.GenerationConfig(); g.sid=9; g.num_steps=14; g.speed=1.12; g.extra["lang"]="ko"
    y=np.array(t.generate(x,g).samples); k=np.where(abs(y)>.012)[0]; y=y[max(0,k[0]-1200):k[-1]+3500]; y[-500:]*=np.linspace(1,0,500); y=y/np.sqrt((y[abs(y)>.02]**2).mean())*.15
    z=R.create_stream(); z.accept_waveform(sr,y.astype(np.float32)); R.decode_stream(z); print(j,round(len(y)/sr,2),z.result.text)
    T.append([round(p,3),round(p+len(y)/sr,3)]); v.append((p,y)); p+=len(y)/sr+(.38 if j not in(6,) else .5)
DUR=p+1.0; o=np.zeros(int(DUR*sr)+1)
for a,y in v: i=int(a*sr); o[i:i+len(y)]+=y
sf.write("../law/voice.wav",o,sr); json.dump(dict(T=T,DUR=round(DUR,2)),open("../law/t.json","w")); print(T,DUR)
