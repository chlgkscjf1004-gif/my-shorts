import re,glob
import json,numpy as np,soundfile as sf,sherpa_onnx as s
exec(open("g.py").read().split("L=[")[0])
D2=glob.glob("sherpa-onnx-sense*/")[0]; R=s.OfflineRecognizer.from_sense_voice(model=D2+"model.int8.onnx",tokens=D2+"tokens.txt",num_threads=4,language="ko",use_itn=False)
sr=44100
L=["집에 든 도둑을 잡았는데, 유죄가 나왔습니다.","실제 사건입니다. 새벽 세 시 무렵, 집에 돌아온 집주인은 도둑과 마주칩니다.","집주인은 도둑을 때려 쓰러뜨렸고, 빨래건조대까지 휘둘렀습니다.","도둑은 뇌사에 빠졌고, 아홉 달 뒤 숨졌습니다.","내 집을 지킨 건데, 정당방위 아닐까요?","법원의 판단은 달랐습니다.","처음 막은 것은 방어지만, 제압한 뒤 이어진 폭행은, 방어가 아니라고 봤습니다.","징역 일 년 육 개월, 집행유예 삼 년. 유죄가 확정됐습니다.","여러분이라면, 어디서 멈췄을까요?"]
G=[.45,.4,.4,.7,.35,.45,.6,.6,0]; T=[];V=[];p=.3
for j,x in enumerate(L):
    best=None
    for tr in range(3):
        g=s.GenerationConfig(); g.sid=9; g.num_steps=16; g.speed=1.06; g.extra["lang"]="ko"
        y=np.array(t.generate(x,g).samples); k=np.where(abs(y)>.012)[0]; y=y[max(0,k[0]-1200):k[-1]+4000]; y=y/np.sqrt((y[abs(y)>.02]**2).mean())*.15
        z=R.create_stream(); z.accept_waveform(sr,y.astype(np.float32)); R.decode_stream(z); h=z.result.text
        import difflib; n=lambda q:re.sub(r"[^가-힣]","",q); sc=difflib.SequenceMatcher(None,n(x),n(h)).ratio()
        if best is None or sc>best[0]: best=(sc,y,h)
        if sc>.985: break
    sc,y,h=best; print("OUT",j,round(p,2),round(len(y)/sr,2),round(sc,3),h); T.append([round(p,3),round(p+len(y)/sr,3)]); V.append((p,y)); p+=len(y)/sr+G[j]
DUR=round(p+1.4,2); o=np.zeros(int(DUR*sr))
for a,y in V: i=int(a*sr); o[i:i+len(y)]+=y
sf.write("../th/v.wav",o,sr); json.dump(dict(T=T,DUR=DUR),open("../th/t.json","w")); print("OUT",DUR)
