import re,glob
import json,numpy as np,soundfile as sf,sherpa_onnx as s
exec(open("g.py").read().split("L=[")[0])
D2=glob.glob("sherpa-onnx-sense*/")[0]; R=s.OfflineRecognizer.from_sense_voice(model=D2+"model.int8.onnx",tokens=D2+"tokens.txt",num_threads=4,language="ko",use_itn=False)
sr=44100
L=["오천구백 원짜리 족발을 먹고, 재판에 넘겨졌습니다.","그런데 판사가 따진 건, 뜻밖에도, 쌀밥이었습니다.","이천이십 년, 일한 지 엿새째인 편의점 알바생이, 족발을 폐기로 등록하고 먹었습니다.","이 가게는 도시락을 저녁 일곱 시 반에, 냉장식품은 밤 열한 시 반에 버립니다.","족발을 먹은 시간은, 일곱 시 사십 분쯤.","도시락이면 버릴 음식. 냉장식품이면, 아직 파는 상품이었습니다.","점주는 고소했고, 벌금 이십만 원이 나왔습니다.","알바생은 도시락인 줄 알았다며, 정식 재판을 청구했습니다.","판사의 답은, 이랬습니다.","꼭 쌀밥이 있어야, 도시락이 되는 것은 아니다.","무죄.","그런데 끝이 아니었습니다. 검찰이, 항소합니다.","가혹하다는 비난이 쏟아졌고, 검찰은 결국, 항소를 취하합니다.","족발 하나로 시작된 일이, 이 년 만에, 무죄로 끝났습니다.","여러분이 점주라면, 고소하시겠습니까?"]
G=[.3,.5,.4,.45,.35,.5,.45,.5,.45,.8,.9,.5,.6,.6,0]; T=[];V=[];p=.3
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
sf.write("../jok/v.wav",o,sr); json.dump(dict(T=T,DUR=DUR),open("../jok/t.json","w")); print("OUT",DUR)
