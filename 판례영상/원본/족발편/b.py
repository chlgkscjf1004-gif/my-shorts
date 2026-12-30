import json,sys,subprocess,numpy as np,cv2,soundfile as sf
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from multiprocessing import Pool
cv2.setNumThreads(0)
J=json.load(open("t.json"));T=J["T"];DUR=J["DUR"];END=DUR+.6;FPS=30;W,H=1080,1920
A=[0]+[q[0]-.18 for q in T[1:]]+[DUR];sp=lambda i,f:T[i][0]+(T[i][1]-T[i][0])*f
IM={k:cv2.imread(f"P_{k}.png",-1) for k in "meat meat_bg meat_fg store hands clock rice pos appeal court_bg court_fg end stamp".split()}
Gc="eq=brightness=-.10:contrast=1.15:saturation=.6,colorbalance=bm=.07:bs=.04";Ge="eq=brightness=.03:contrast=1.12:saturation=.85,colorbalance=bs=.03"
Cc="crop=iw:iw*16/9:0:(ih-oh)/2";Ce="crop=ih*.8*9/16:ih*.8:iw*.05:ih*.2"
uj=sp(0,.52);ur=sp(1,.66);uh=sp(2,.40);um=sp(2,.66);u3=sp(3,.50);u5=sp(5,.47);u5b=sp(5,.72);u6=sp(6,.42);hm=T[10][0]+.02;g0=hm-.53;ua=sp(11,.56);uw=sp(12,.50);hs=sp(12,.86);ho=sp(13,.68);u14=sp(14,.45)
def cut(*L): return [(L[i][0],L[i+1][0] if i+1<len(L) else DUR,*L[i][1:]) for i in range(len(L))]
# (start, plate, panel height, window from (cx,cy,w), window to)
SH=cut((0,"meat",1200,(1420,640,1500),(1420,640,1180)),(uj,"@e",0,Ce,Ge),(A[1],"court",H,(700,908,1010),(840,890,940)),(ur,"rice",900,(560,430,980),(520,440,760)),
(A[2],"store",820,(420,260,660),(720,262,600)),(uh,"hands",800,(1080,258,640),(960,252,660)),(um,"meat",1200,(1500,650,1080),(1380,640,1300)),
(A[3],"rice",900,(900,420,1000),(620,420,900)),(u3,"meat",900,(600,880,900),(900,860,860)),(A[4],"clock",1080,(690,470,950),(620,480,680)),
(A[5],"rice",900,(560,440,760),(620,430,900)),(u5,"meat",900,(900,860,860),(620,880,900)),(u5b,"store",820,(740,262,560),(460,260,660)),
(A[6],"pos",1000,(640,460,980),(700,430,900)),(u6,"pos",1000,(700,330,620),(690,310,540)),(A[7],"court",H,(860,900,1000),(700,900,1010)),(A[8],"court",H,(1050,700,760),(1080,680,640)),(A[9],"rice",900,(520,440,820),(500,440,560)),(g0,"@c",.1,Cc,Gc),
(A[11],"court",H,(640,900,1010),(560,960,900)),(ua,"appeal",640,(560,250,860),(500,270,640)),(A[12],"meat",1200,(1420,640,1180),(1420,640,1400)),(uw,"end",H,(540,900,1010),(560,860,960)),(A[13],"end",H,(540,1100,980),(520,1300,820)),
(A[14],"pos",1000,(640,460,900),(660,450,980)),(u14,"meat",1200,(1500,650,1080),(1420,640,1400)))
HIT=[(uj+.56,.5),(hm,.75),(hm+.65,.35)]
SHK=[(0,18),(uj+.56,26),(ur,14),(hm,46),(ua,24),(hs,44),(ho,26)]
Wh,Y,Rd,Gr="#ffffff","#ffd84a","#ff4a3d","#d5dce2";CY=1400
def cap(*L): return [(L[i][0],L[i+1][0] if i+1<len(L) else DUR,L[i][1]) for i in range(len(L))]
CP=cap((0,[("5,900원짜리",Y,170),("족발을 먹고",Wh,130)]),(uj,[("재판에",Wh,130),("넘겨졌습니다",Rd,165)]),(A[1],[("그런데 판사가",Wh,120),("따진 건",Wh,120)]),(ur,[("뜻밖에도",Wh,100),("쌀밥",Y,260)]),
(A[2],[("2020년",Wh,100),("일한 지 엿새째",Y,140)]),(uh,[("편의점 알바생이",Wh,130)]),(um,[("족발을 폐기 등록하고",Wh,104),("먹었습니다",Y,150)]),
(A[3],[("도시락은",Wh,110),("저녁 7시 30분",Y,150),("에 버린다",Wh,100)]),(u3,[("냉장식품은",Wh,110),("밤 11시 30분",Y,150),("에 버린다",Wh,100)]),(A[4],[("족발을 먹은 시간",Wh,110),("7시 40분쯤",Y,175)]),
(A[5],[("도시락이면",Wh,120),("버릴 음식",Y,170)]),(u5,[("냉장식품이면",Wh,120)]),(u5b,[("아직",Wh,100),("파는 상품",Rd,180)]),(A[6],[("점주는",Wh,110),("고소했다",Rd,170)]),(u6,[("벌금",Wh,120),("20만 원",Rd,220)]),
(A[7],[("도시락인 줄",Y,140),("알았어요",Y,140)]),(sp(7,.55),[("정식 재판을",Wh,130),("청구했다",Wh,130)]),(A[8],[("판사의 답은",Wh,130)]),(A[9],[("“꼭 쌀밥이 있어야",Y,112)]),(sp(9,.42),[("“꼭 쌀밥이 있어야",Y,112),("도시락이 되는 것은",Y,108),("아니다”",Y,150)]),(g0,[]),(hm-.03,[("무죄",Y,330)]),
(A[11],[("그런데",Wh,100),("끝이 아니었다",Wh,140)]),(ua,[("검찰이",Wh,120),("항소",Rd,240)]),(A[12],[("비난이",Wh,120),("쏟아졌다",Rd,170)]),(uw,[("검찰은 결국",Wh,120)]),(hs-.03,[("항소 취하",Y,200)]),(A[13],[("족발 하나로",Wh,120),("시작된 일이",Wh,120)]),(sp(13,.44),[("2년 만에",Y,190)]),(ho-.03,[("무죄로",Y,210),("끝났다",Wh,130)]),
(A[14],[("여러분이",Wh,110),("점주라면",Y,170)]),(u14,[("고소",Rd,210),("하시겠습니까?",Wh,130)]))
BIG={0,1,3,14,21,23,26,29}
F=lambda z:ImageFont.truetype("k.ttf",z)
def layer(L,cy):
    im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im);y=cy-sum(int(z*1.2) for *_,z in L)/2
    for s,c,z in L:
        w=d.textlength(s,font=F(z));assert w<1010,(s,w);d.text(((W-w)/2,y),s,font=F(z),fill=c,stroke_width=8,stroke_fill="#000");y+=int(z*1.2)
    return glow(im)
def glow(im,r=20): g=Image.new("RGBA",im.size);g.putalpha(im.getchannel("A").filter(ImageFilter.GaussianBlur(r)));return np.array(Image.alpha_composite(g,im)).astype(np.float32)
def small(L):
    im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im)
    for s,y,z,c in L: d.text(((W-d.textlength(s,font=F(z)))/2,y),s,font=F(z),fill=c,stroke_width=3,stroke_fill="#000")
    return np.array(im).astype(np.float32)
def bar(op):
    im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im);f=F(66);s="최종 결과";w=d.textlength(s,font=f);bw=330;x=(W-w-28-bw)/2;y=210
    d.text((x,y),s,font=f,fill="#fff",stroke_width=5,stroke_fill="#000");x+=w+28;d.rounded_rectangle((x,y-8,x+bw,y+84),12,fill="#1f8a4c" if op else "#050505",outline=None if op else Y,width=5)
    q="무죄 확정" if op else "? ? ?";d.text((x+bw/2-d.textlength(q,font=f)/2,y),q,font=f,fill="#fff" if op else Y);return glow(im,14)
def over(f,l,a): k=l[...,3:]*(a/255);f*=1-k;f+=l[...,2::-1]*k
yy,xx=np.mgrid[-1:1:H*1j,-1:1:W*1j];VG=(1-.5*np.clip(np.hypot(xx*.75,yy)-.4,0,1)**1.2)[...,None].astype(np.float32)

RS=np.random.default_rng(5);NZ=cv2.GaussianBlur(RS.normal(size=(900,300)).astype(np.float32),(0,0),22);NZ=(NZ-NZ.mean())/NZ.std()
WD=[(RS.uniform(80,1000),RS.uniform(330,1130),int(RS.uniform(56,120)),RS.uniform(-14,14),i*.085+.35) for i in range(17)]
def word(z):
    im=Image.new("RGBA",(700,240));d=ImageDraw.Draw(im);d.text((350,120),"가혹하다",font=F(z),fill="#ffffff",anchor="mm",stroke_width=5,stroke_fill="#000");return np.array(im).astype(np.float32)
def put(f,l,M):
    k=cv2.warpAffine(l,np.float32(M),(f.shape[1],f.shape[0]),flags=cv2.INTER_LINEAR);a=k[...,3:]/255;f*=1-a;f+=k[...,:3]*a
def plate(k,t):
    a,b,n,HP,p,q=SH[k];u=(t-a)/(b-a);u=u*u*(3-2*u)*.5+u*.5;cx,cy,w=[p[i]+(q[i]-p[i])*u for i in range(3)];s=W/w
    mat=lambda dx=0,dy=0,z=1:np.float32([[s*z,0,W/2-(cx-dx)*s*z],[0,s*z,HP/2-(cy-dy)*s*z]])
    base=IM[{"meat":"meat_bg","court":"court_bg"}.get(n,n)];ph=base.shape[0]
    if HP==H: cy=min(max(cy,H/2/s),ph-H/2/s) if ph*s>H else ph/2
    f=cv2.warpAffine(base[...,:3],mat(),(W,HP),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    if n=="meat":
        e=min(1,(t-a)/.55);lift=60*(1-e)**3;put(f,IM["meat_fg"].astype(np.float32) if False else FG["m"],mat(6*np.sin(t*2.1),lift-10*np.sin(t*1.7)-14*(t-a)/(b-a),1.0+.012*np.sin(t*1.3)))
        r=int(t*70)%900;st=np.roll(NZ,-r,0)[:HP//4,:270];st=cv2.resize(np.clip(st*.5,0,1.3),(W,HP),interpolation=cv2.INTER_LINEAR);yy1=np.linspace(0,1,HP)[:,None];st*=np.clip(1.15-abs(yy1-.38)*2.1,0,1);f+=st[...,None]*46
    if n=="court": put(f,FG["c"],mat(-26*(t-a)/(b-a)+5*np.sin(t*1.1),4*np.sin(t*1.9),1.0+.03*(t-a)/(b-a)))
    if n=="clock":
        g=(np.floor(t*2)/2*2+min(1,(t*2%1)/.12));th=np.radians(200+g*6);M=mat();c=M@np.float32([767,413,1]);L=330*s
        e=(int(c[0]+np.sin(th)*L),int(c[1]-np.cos(th)*L));e2=(int(c[0]-np.sin(th)*70*s),int(c[1]+np.cos(th)*70*s));sh=f.copy();cv2.line(sh,(e2[0]+7,e2[1]+9),(e[0]+7,e[1]+9),(90,90,95),7,cv2.LINE_AA);f=f*.7+sh*.3;cv2.line(f,e2,e,(35,30,205),7,cv2.LINE_AA);cv2.circle(f,(int(c[0]),int(c[1])),13,(35,30,205),-1,cv2.LINE_AA)
    if n in("store","hands","pos"): f*=1+.035*np.sin(t*31)*(np.sin(t*5.3)>.55)
    if n=="end" and t>=hs:
        e=min(1,(t-hs+.1)/.1);z=1+1.4*(1-e);M=mat();c=np.float32([540,745]);M2=np.float32([[s*z,0,0],[0,s*z,0]]);pt=M@np.float32([c[0],c[1],1]);M2[:,2]=pt-c*s*z;put(f,FG["s"],M2)
    if n=="end" and uw<=t<hs: f*=.72
    if HP==H: return f
    sm=cv2.resize(f,(60,int(60*HP/W)),interpolation=cv2.INTER_AREA);h0=sm.shape[0];need=107;z=need/h0;sm=cv2.resize(sm,(int(60*z)+1,need));x0=(sm.shape[1]-60)//2;bg=cv2.resize(cv2.GaussianBlur(sm[:,x0:x0+60],(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC)*.42
    y0=max(0,800-HP//2);m=np.clip(np.minimum(np.arange(HP),HP-1-np.arange(HP))/130,0,1);m=(m*m*(3-2*m))[:,None,None].astype(np.float32);bg[y0:y0+HP]=bg[y0:y0+HP]*(1-m)+f*m;return bg
FG={"m":IM["meat_fg"].astype(np.float32),"c":IM["court_fg"].astype(np.float32),"s":IM["stamp"].astype(np.float32)}
def comp(im,t,k,Z):
    sx=sy=0;z=1
    for at,g in SHK:
        if 0<=t-at<.7: e=g*np.exp(-6*(t-at));sx+=e*np.sin(t*97);sy+=e*np.cos(t*83);z+=e*.0028
    f=im.astype(np.float32) if im is not None else plate(k,t)
    if z>1.0005: f=cv2.warpAffine(f,np.float32([[z,0,W/2*(1-z)+sx],[0,z,H/2*(1-z)+sy]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    f=(f+cv2.resize(np.random.default_rng(int(t*1000)).normal(0,4,(H//2,W//2)).astype(np.float32),(W,H))[...,None])*VG
    if A[11]<=t<ua: f*=np.float32([1.0,.8,.72])
    if hm-.55<=t<hm: f*=.75
    if A[12]<=t<uw:
        f*=.5
        for i,(x,y,z2,an,d) in enumerate(WD):
            q=t-A[12]-d
            if q>0:
                l=Z.setdefault(("w",i),word(z2));sc=1+1.2*max(0,1-q/.12)**2;R=cv2.getRotationMatrix2D((350,120),an,sc);R[:,2]+=np.array([min(max(x,200),880)-350,y-120]);l2=l.copy();l2[...,3]*=min(1,q/.1)*.92;put(f,l2,R)
    for at in (0,uj,ur,hm,ua,hs,ho):
        if 0<=t-at<.12: f+=(255-f)*.5*(1-(t-at)/.12)
    for i,(x,y,L) in enumerate(CP):
        if x<=t<y and L:
            l=Z.setdefault(i,layer(L,CY)) if i not in Z else Z[i];q=min(1,(t-x)/.14);s=1+(1.0 if i in BIG else .2)*(1-q)**2
            if i==19: s=1
            if s>1.005 and t>.14: l=cv2.warpAffine(l,np.float32([[s,0,540*(1-s)],[0,s,CY*(1-s)]]),(W,H))
            over(f,l,1 if t<.14 or i==19 else min(1,.4+q))
    if A[1]<=t<A[14]:
        op=t>=ho;key="o" if op else "q"
        if key not in Z: Z[key]=bar(op)
        over(f,Z[key],1)
    if "n" not in Z: Z["n"]=small([("이해를 돕기 위해 AI로 만든 화면과 자료 화면",1800,30,Gr)]);Z["e"]=small([("보도된 판결 내용을 바탕으로 재구성, 법률 상담이 아닙니다",1640,34,Gr),("음성과 화면 일부는 AI로 제작했습니다",1690,34,Gr)])
    over(f,Z["n"],.85)
    if t>=A[14]: over(f,Z["e"],.95)
    return np.clip(f,0,255).astype(np.uint8)
def src(k,N,off=0):
    a,b,i,ss,cr,g=SH[k];return subprocess.Popen(["ffmpeg","-loglevel","error","-threads","2","-ss",str(ss+off),"-t",str(b-a+.5),"-i",f"{i[1:]}.mp4","-vf",f"{cr},scale={W}:{H}:flags=area,setsar=1,{g},fps={FPS}","-frames:v",str(N),"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
def seg(k):
    n0,n1=round(SH[k][0]*FPS),round(SH[k][1]*FPS);v=SH[k][2][0]=="@";p=src(k,n1-n0) if v else None;Z={};last=None;got=0
    o=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","18","-preset","fast","-pix_fmt","yuv420p","-threads","1",f"p{k:02d}.mp4"],stdin=subprocess.PIPE)
    for j in range(n0,n1):
        if v:
            r=p.stdout.read(W*H*3)
            if len(r)==W*H*3: last=np.frombuffer(r,np.uint8).reshape(H,W,3);got+=1
        o.stdin.write(comp(last,max(j/FPS,SH[k][0]),k,Z).tobytes())
    o.stdin.close();return k,n1-n0,got if v else n1-n0,o.wait()
def one(t):
    k=next(i for i,s in enumerate(SH) if s[0]<=t<s[1]);im=None
    if SH[k][2][0]=="@": im=np.frombuffer(src(k,1,t-SH[k][0]).stdout.read(),np.uint8).reshape(H,W,3)
    return cv2.resize(comp(im,t,k,{}),(270,480),interpolation=cv2.INTER_AREA)
def cover():
    f=np.zeros((H,W,3),np.float32);M=IM["meat"];s=.86;p=cv2.warpAffine(M,np.float32([[s,0,540-1430*s],[0,s,640-640*s]]),(W,1280),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    bg=cv2.resize(cv2.GaussianBlur(cv2.resize(p,(54,64),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC)*.3;y0=330;m=np.clip(np.minimum(np.arange(1280),1279-np.arange(1280))/220,0,1);m=(m*m*(3-2*m))[:,None,None];bg[y0:y0+1280]=bg[y0:y0+1280]*(1-m)+p*m;f=(bg*1.05*VG).astype(np.float32)
    im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im)
    for s_,y,z,c in [("5,900원짜리",215,150,"#fff"),("족발 먹고",375,215,Y),("재판에",1190,170,"#fff"),("넘겨졌다",1360,245,Rd)]: d.text(((W-d.textlength(s_,font=F(z)))/2,y),s_,font=F(z),fill=c,stroke_width=12,stroke_fill="#000")
    s_="판사가 따진 건";w=d.textlength(s_,font=F(78));x=(W-w-24-250)/2;d.text((x,1665),s_,font=F(78),fill="#fff",stroke_width=7,stroke_fill="#000");x+=w+24;d.rounded_rectangle((x,1656,x+250,1762),12,fill="#050505",outline=Y,width=6);d.text((x+125-d.textlength("? ?",font=F(78))/2,1665),"? ?",font=F(78),fill=Y)
    over(f,glow(im,26),1);cv2.imwrite("cover.png",np.clip(f,0,255).astype(np.uint8))
def audio():
    sr=44100;v,_=sf.read("v.wav");n=round(END*FPS)*sr//FPS;v=np.pad(v,(0,max(0,n-len(v))))[:n];t=np.arange(n)/sr;rs=np.random.default_rng(3);bg=np.zeros(n)
    for f,a in((55,.5),(55.4,.5),(82.5,.3),(110.3,.14)): bg+=a*np.sin(2*np.pi*f*t)*(.75+.25*np.sin(2*np.pi*.13*t+f))
    bg*=.045
    def add(at,y,g): i=int(at*sr);y=y[:max(0,n-i)];bg[i:i+len(y)]+=y*g
    q=np.arange(int(1.2*sr))/sr;boom=np.sin(2*np.pi*(38*q+18*(1-np.exp(-q*8))/8))*np.exp(-q*3.5);gv=(np.sin(2*np.pi*190*q)*.7+np.sin(2*np.pi*410*q)*.35)*np.exp(-q*28)+rs.normal(size=len(q))*.35*np.exp(-q*90)
    wq=np.arange(int(.5*sr))/sr;wh=np.convolve(rs.normal(size=len(wq)),np.ones(30)/30,"same")*np.sin(np.pi*wq/.5)**2
    siz=np.diff(rs.normal(size=int(1.6*sr)+1))*np.repeat(rs.uniform(.2,1,161),441)[:int(1.6*sr)]*np.linspace(1,0,int(1.6*sr))
    tick=np.sin(2*np.pi*2300*q)*np.exp(-q*140)+rs.normal(size=len(q))*.4*np.exp(-q*260)
    bp=(np.sin(2*np.pi*1900*q)*(q<.09)).astype(float)
    add(0,siz,.035);add(um,siz,.03)
    s=np.ceil(A[4]*2)/2
    while s<A[5]: add(s,tick,.13);s+=.5
    for at in(A[2]+.05,u5b): add(at,bp,.05)
    for at in(uj-.25,ur-.3,A[2]-.25,A[7]-.25,g0-.3,ua-.4,uw-.2,hs-.4,ho-.35,A[14]-.2): add(at,wh,.75)
    for at,g in HIT: add(at,gv,g)
    for x in WD: add(A[12]+x[4],gv,.05)
    add(hs,gv,.55)
    for at,g in((.01,.45),(uj+.56,.5),(ur,.45),(u6,.4),(hm,.85),(ua,.7),(hs,.8),(ho,.6)): add(at,boom,g)
    hb=np.sin(2*np.pi*52*q)*np.exp(-q*16);s=A[8]
    while s<hm-.35: add(s,hb,.42);add(s+.22,hb,.3);s+=.76
    o=v*1.3+bg;o[-13230:]*=np.linspace(1,0,13230);o*=.89/abs(o).max();sf.write("a.wav",o,sr)
if __name__=="__main__":
    cover();P=Pool(4)
    if sys.argv[1:]==["test"]:
        ts=[x+min(.6,(y-x)*.7) for x,y,_ in CP if _]
        r=P.map(one,ts)+[cv2.resize(cv2.imread("cover.png"),(270,480),interpolation=cv2.INTER_AREA)];r+=[r[-1]*0]*(-len(r)%10);cv2.imwrite("s.jpg",np.vstack([np.hstack(r[i:i+10]) for i in range(0,len(r),10)]));sys.exit()
    audio()
    for r in P.imap_unordered(seg,range(len(SH)),chunksize=1): print(r,flush=True);assert r[3]==0
    n=round(END*FPS)-round(DUR*FPS);subprocess.run(f"ffmpeg -y -loglevel error -loop 1 -framerate {FPS} -i cover.png -frames:v {n} -c:v libx264 -crf 18 -preset fast -pix_fmt yuv420p p99.mp4",shell=True,check=True)
    open("l.txt","w").write("".join(f"file 'p{k:02d}.mp4'\n" for k in [*range(len(SH)),99]))
    subprocess.run("ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i a.wav -c:v copy -c:a aac -b:a 192k -movflags +faststart /home/user/판례실사/04_족발편.mp4 && echo DONE",shell=True)
