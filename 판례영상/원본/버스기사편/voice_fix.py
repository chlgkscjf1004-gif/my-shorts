import re,glob
import json,numpy as np,soundfile as sf,sherpa_onnx as s
exec(open("g.py").read().split("L=[")[0])
D2=glob.glob("sherpa-onnx-sense*/")[0]; R=s.OfflineRecognizer.from_sense_voice(model=D2+"model.int8.onnx",tokens=D2+"tokens.txt",num_threads=4,language="ko",use_itn=False)
sr=44100
import difflib
o,_=sf.read("../real3/v.wav");T=json.load(open("../real3/t.json"))["T"];p,q=T[3];room=T[4][0]-p-.15;best=None
n=lambda q:re.sub(r"[^가-힣0-9]","",q)
for x in ["그런데 회사에는, 더 싼 학생 요금으로 적어 냈습니다."]:
  for tr in range(5):
    g=s.GenerationConfig();g.sid=9;g.num_steps=16;g.speed=1.02;g.extra["lang"]="ko"
    y=np.array(t.generate(x,g).samples);k=np.where(abs(y)>.012)[0];y=y[max(0,k[0]-1200):k[-1]+4000];y=y/np.sqrt((y[abs(y)>.02]**2).mean())*.15
    z=R.create_stream();z.accept_waveform(sr,y.astype(np.float32));R.decode_stream(z);h=z.result.text;ok=("더싼학생요금으로" in n(h)) and len(y)/sr<room
    print("OUT",ok,round(len(y)/sr,2),round(room,2),h)
    if ok and best is None: best=y
if best is not None:
    i,j=int((p-.02)*sr),int((T[4][0]-.02)*sr);o[i:j]=0;i=int(p*sr);o[i:i+len(best)]+=best;sf.write("../real3/v.wav",o,sr);print("OUT replaced")
