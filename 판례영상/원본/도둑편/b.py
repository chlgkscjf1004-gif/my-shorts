import json,numpy as np,cv2,subprocess,sys,soundfile as sf
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from multiprocessing import Pool
J=json.load(open("t.json"));T=J["T"];DUR=J["DUR"];FPS=30;W,H=1080,1920;A=[0]+[q[0]-.18 for q in T[1:]]+[DUR]
G1="curves=all='0/0 0.15/0.27 0.5/0.72 1/.95',colorbalance=bm=.12:bs=.07:rm=-.04"; G2="eq=brightness=.02:contrast=1.1:saturation=.85,colorbalance=bs=.03"; G3="eq=brightness=-.13:contrast=1.12:saturation=.6,colorbalance=bm=.07:bs=.04"; G4="eq=gamma=1.12:contrast=1.05"
V4="crop=ih*9/16:ih:iw*0.27:0"; V4F=V4+",hflip"; V1="crop=ih*9/16:ih:iw*0.28:0"; V2="crop=ih*0.8*9/16:ih*0.8:iw*0.05:ih*0.2"; V2H="crop=ih*0.72*9/16:ih*0.72:iw*0.44:ih*0.28"; V3="crop=iw:iw*16/9"
m1=A[1]+2.55; m6=T[6][0]+2.0
# 시작, 끝, 파일, 원본 시작, 속도, 자르기, 색, 확대 시작/끝
SH=[(A[0],A[1],4,13.4,1,V4,G4,1.0,1.06),(A[1],m1,1,0,1,V1,G1,1.10,1.0),(m1,A[2],4,4.5,1,V4,G4,1.0,1.08),(A[2],A[3],4,15.9,1,V4,G4,1.04,1.0),(A[3],A[4],4,20.4,.56,V4,G4,1.0,1.05),
(A[4],A[5],2,6.2,1,V2H,G2,1.0,1.06),(A[5],A[6],2,0,1,V2,G2,1.0,1.05),(A[6],m6,4,9,1,V4F,G4,1.05,1.0),(m6,A[7],2,3.0,.9,V2,G2,1.08,1.0),(A[7],A[8],3,0,1,V3,G3,1.0,1.08),(A[8],A[9],1,4,1,V1,G1,1.0,1.10)]
Wh,Y,Rd,Gr="#ffffff","#ffd84a","#ff5a4d","#c9d3da"
def sp(i,f): return T[i][0]+(T[i][1]-T[i][0])*f
CP=[(0,sp(0,1)+.2,[("집에 든 도둑을 잡았는데",Wh,84),("유죄라고요?",Y,150)]),
(A[1],sp(1,.24),[("실제 사건입니다",Wh,96)]),(sp(1,.24),m1,[("새벽 3시 무렵",Y,120)]),(m1,A[2],[("집에 돌아온 집주인이",Wh,88),("도둑과 마주쳤습니다",Y,96)]),
(A[2],sp(2,.52),[("집주인은 도둑을",Wh,90),("때려 쓰러뜨렸고",Y,100)]),(sp(2,.52),A[3],[("빨래건조대까지",Wh,90),("휘둘렀습니다",Y,100)]),
(A[3],sp(3,.52),[("도둑은 뇌사",Wh,110)]),(sp(3,.52),A[4],[("9개월 뒤",Wh,90),("숨졌습니다",Rd,110)]),
(A[4],sp(4,.47),[("내 집을 지킨 건데",Wh,96)]),(sp(4,.47),A[5],[("정당방위",Y,140),("아닐까요?",Wh,96)]),
(A[5],A[6],[("법원의 판단은",Wh,96),("달랐습니다",Y,120)]),
(A[6],m6,[("처음 막은 것",Wh,96),("방어 O",Y,140)]),(m6,A[7],[("제압한 뒤 이어진 폭행",Wh,90),("방어 X",Rd,140)]),
(A[7],sp(7,.66),[("징역 1년 6개월",Wh,100),("집행유예 3년",Wh,100)]),(sp(7,.66),A[8],[("유죄 확정",Rd,170)]),
(A[8],DUR,[("여러분이라면",Wh,96),("어디서 멈췄을까요?",Y,104)])]
def layer(L,cy=1310):
    im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im);h=sum(int(z*1.22) for *_,z in L);y=cy-h/2
    for t,c,z in L:
        f=ImageFont.truetype("k.ttf",z);assert d.textlength(t,font=f)<1000,t; d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=c,stroke_width=5,stroke_fill="#000"); y+=int(z*1.22)
    s=Image.new("RGBA",im.size); s.putalpha(im.getchannel("A").filter(ImageFilter.GaussianBlur(16)));return np.array(Image.alpha_composite(s,im)).astype(np.float32)
def small(L):
    im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im)
    for t,y,z,c in L: f=ImageFont.truetype("k.ttf",z);d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=c,stroke_width=3,stroke_fill="#000")
    return np.array(im).astype(np.float32)
def over(f,l,a): k=l[...,3:]*(a/255);f*=1-k;f+=l[...,2::-1]*k
yy,xx=np.mgrid[-1:1:H*1j,-1:1:W*1j];VG=(1-.42*np.clip(np.hypot(xx*.75,yy)-.45,0,1)**1.3)[...,None].astype(np.float32)
def seg(k):
    a,b,i,ss,sp_,cr,g,z0,z1=SH[k];n0,n1=round(a*FPS),round(b*FPS);N=n1-n0
    p=subprocess.Popen(["ffmpeg","-loglevel","error","-threads","1","-ss",str(ss),"-i",f"in{i}.mp4","-vf",f"{cr},scale={W}:{H}:flags=area,{g},setpts=PTS/{sp_},fps={FPS}","-frames:v",str(N),"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
    o=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-threads","1",f"p{k:02d}.mp4"],stdin=subprocess.PIPE)
    top=small([("대법원 2016도2794",150,42,Gr),("이해를 돕기 위한 자료 화면",1780,32,Gr)]);end=small([("보도된 판결 내용을 바탕으로 재구성 · 법률 상담이 아닙니다",1560,32,Gr),("음성은 AI로 제작했습니다",1606,32,Gr)])
    C=[(x,y,layer(L)) for x,y,L in CP if x<b+.05 and y>a-.05];rs=np.random.default_rng(k);last=None;got=0
    for j in range(N):
        r=p.stdout.read(W*H*3)
        if len(r)==W*H*3: last=np.frombuffer(r,np.uint8).reshape(H,W,3);got+=1
        u=j/N;z=z0+(z1-z0)*u;M=np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]);f=cv2.warpAffine(last,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        gr=cv2.resize(rs.normal(0,5,(H//2,W//2)).astype(np.float32),(W,H));f=(f+gr[...,None])*VG
        t=(n0+j)/FPS
        if k==len(SH)-1: f*=min(1,max(0,(DUR-t)/.5)) if t>DUR-.5 else 1
        over(f,top,.8)
        if k==len(SH)-1: over(f,end,.9)
        for x,y,l in C:
            if x<=t<y: over(f,l,1 if x==0 else min(1,(t-x)/.12+.15))
        o.stdin.write(np.clip(f,0,255).astype(np.uint8).tobytes())
    o.stdin.close();o.wait();p.stdout.close();p.wait();return k,N,got
def audio():
    sr=44100;v,_=sf.read("v.wav");n=len(v);t=np.arange(n)/sr;rs=np.random.default_rng(2);bg=np.zeros(n)
    for f,a in ((55,.5),(55.4,.5),(82.5,.25),(110.3,.12)): bg+=a*np.sin(2*np.pi*f*t)*(.75+.25*np.sin(2*np.pi*.11*t+f))
    w=np.convolve(rs.normal(size=n),np.ones(180)/180,"same");bg=bg*.05+w*.25*(.6+.4*np.sin(2*np.pi*.13*t))
    k=0.
    def add(at,y,g):
        i=int(at*sr);y=y[:max(0,n-i)];bg[i:i+len(y)]+=y*g
    q=np.arange(int(.9*sr))/sr;boom=np.sin(2*np.pi*(38*q+16*(1-np.exp(-q*8))/8))*np.exp(-q*4);gv=(np.sin(2*np.pi*190*q)*.7+np.sin(2*np.pi*410*q)*.35)*np.exp(-q*28)+rs.normal(size=len(q))*.35*np.exp(-q*90)
    for at in (0.05,A[3],m6): add(at,boom,.42)
    for at in (A[5]+.56,A[5]+1.31): add(at,gv,.4)
    for at in (.63,1.28,2.0): add(A[7]+at,gv,.34)
    add(sp(7,.66),boom,.55)
    hb=np.sin(2*np.pi*52*q)*np.exp(-q*16);s=A[2]
    while s<A[3]: add(s,hb,.32);add(s+.24,hb,.22);s+=.85
    o=v*1.3+bg;o[-22050:]*=np.linspace(1,0,22050);o*=.89/abs(o).max();sf.write("a.wav",o,sr)
if __name__=="__main__":
    audio()
    with Pool(4) as p:
        for r in p.imap_unordered(seg,range(len(SH)),chunksize=1): print(r,flush=True)
    open("l.txt","w").write("".join(f"file 'p{k:02d}.mp4'\n" for k in range(len(SH))))
    subprocess.run("ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i a.wav -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart /home/user/판례실사/02_도둑편_무료영상판.mp4 && echo DONE",shell=True)
