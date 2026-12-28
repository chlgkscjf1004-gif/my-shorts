import sherpa_onnx as s,soundfile as sf,numpy as np,glob,sys
D=glob.glob("sherpa-onnx-supertonic*/")[0]
c=s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(duration_predictor=D+"duration_predictor.int8.onnx",text_encoder=D+"text_encoder.int8.onnx",vector_estimator=D+"vector_estimator.int8.onnx",vocoder=D+"vocoder.int8.onnx",tts_json=D+"tts.json",unicode_indexer=D+"unicode_indexer.bin",voice_style=D+"voice.bin"),num_threads=4,provider="cpu"))
t=s.OfflineTts(c)
L=["여기, 동남아 아닙니다.","일본, 미야코지마예요.","시월인데, 물빛이 이 정도입니다.","바다만 있냐고요? 이런 길도 있어요.","그리고 하루의 끝은, 이 노을.","여러분이 본 최고의 바다는 어디예요?"]
def f0(x,sr):
    o=[]
    for i in range(0,len(x)-2048,2048):
        w=x[i:i+2048]
        if w.std()<.03: continue
        w=w-w.mean(); a=np.correlate(w,w,"full")[2047:]; lo,hi=sr//350,sr//70; k=lo+a[lo:hi].argmax()
        if a[k]>.4*a[0]: o.append(sr/k)
    return np.median(o) if o else 0
for sid in range(10):
    ds=[];ps=[]
    for j,x in enumerate(L):
        g=s.GenerationConfig(); g.sid=sid; g.num_steps=10; g.speed=1.05; g.extra["lang"]="ko"
        a=t.generate(x,g); y=np.array(a.samples); sf.write(f"v{sid}_{j}.wav",y,a.sample_rate,subtype="PCM_16"); ds.append(round(len(y)/a.sample_rate,2)); ps.append(f0(y,a.sample_rate))
    print(sid,"f0",round(np.median(ps)),ds,a.sample_rate,flush=True)
