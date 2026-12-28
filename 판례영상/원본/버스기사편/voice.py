import re,glob
import json,numpy as np,soundfile as sf,sherpa_onnx as s
exec(open("g.py").read().split("L=[")[0])
D2=glob.glob("sherpa-onnx-sense*/")[0]; R=s.OfflineRecognizer.from_sense_voice(model=D2+"model.int8.onnx",tokens=D2+"tokens.txt",num_threads=4,language="ko",use_itn=False)
sr=44100
L=["단돈 이천사백 원에, 십칠 년 직장을 잃었습니다.","그런데 판사들의 답이, 정반대로 갈렸습니다.","시외버스 기사가 어른 네 명을 태웠습니다. 요금은 한 사람에 만 천육백 원.","그런데 회사에는, 만 천 원짜리 학생 요금으로 적어 냈습니다.","한 사람에 육백 원씩, 이천사백 원이 빈 겁니다.","회사는 그를 해고했고, 기사는 실수였다고 했습니다.","첫 번째 재판은, 기사 편.","십칠 년 동안 이런 일은 없었다. 해고는 지나치다.","그런데 두 번째 재판에서, 뒤집힙니다.","그 정류장은 주로 어른이 타는 곳. 착각했을 가능성은 거의 없다.","게다가 회사에는, 약속이 하나 있었습니다.","요금을 빼돌리면, 금액이 얼마든 해고.","이제 남은 건 대법원. 최종 결과는.","해고는, 정당하다.","그런데 비슷한 사건에서, 삼천 원을 덜 낸 다른 기사는, 해고가 부당하다는 판결을 받았습니다.","이천사백 원은 해고, 삼천 원은 부당 해고. 여러분은, 납득되시나요?"]
G=[.35,.45,.35,.35,.5,.5,.25,.5,.35,.45,.25,.55,1.3,.9,.5,0]; T=[];V=[];p=.3
for j,x in enumerate(L):
    best=None
    for tr in range(3):
        g=s.GenerationConfig(); g.sid=9; g.num_steps=16; g.speed=1.0; g.extra["lang"]="ko"
        y=np.array(t.generate(x,g).samples); k=np.where(abs(y)>.012)[0]; y=y[max(0,k[0]-1200):k[-1]+4000]; y=y/np.sqrt((y[abs(y)>.02]**2).mean())*.15
        z=R.create_stream(); z.accept_waveform(sr,y.astype(np.float32)); R.decode_stream(z); h=z.result.text
        import difflib; n=lambda q:re.sub(r"[^가-힣]","",q); sc=difflib.SequenceMatcher(None,n(x),n(h)).ratio()
        if best is None or sc>best[0]: best=(sc,y,h)
        if sc>.985: break
    sc,y,h=best; print("OUT",j,round(p,2),round(len(y)/sr,2),round(sc,3),h); T.append([round(p,3),round(p+len(y)/sr,3)]); V.append((p,y)); p+=len(y)/sr+G[j]
DUR=round(p+1.4,2); o=np.zeros(int(DUR*sr))
for a,y in V: i=int(a*sr); o[i:i+len(y)]+=y
sf.write("../real3/v.wav",o,sr); json.dump(dict(T=T,DUR=DUR),open("../real3/t.json","w")); print("OUT",DUR)
