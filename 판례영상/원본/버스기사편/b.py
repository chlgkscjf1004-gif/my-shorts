import json,sys,subprocess,numpy as np,cv2,soundfile as sf
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from multiprocessing import Pool
J=json.load(open("t.json"));T=J["T"];DUR=J["DUR"];END=DUR+.6;FPS=30;W,H=1080,1920
A=[0]+[q[0]-.18 for q in T[1:]]+[DUR];sp=lambda i,f:T[i][0]+(T[i][1]-T[i][0])*f
Ga="eq=brightness=-.10:contrast=1.15:saturation=.55,colorbalance=bm=.06:bs=.05";Gb="eq=brightness=.01:contrast=1.12:saturation=.9";Gc="eq=brightness=-.10:contrast=1.15:saturation=.6,colorbalance=bm=.07:bs=.04";Gd="curves=all='0/0 0.12/0.24 0.45/0.68 1/.97',eq=saturation=.85,colorbalance=bs=.04";Ge="eq=brightness=.03:contrast=1.12:saturation=.85,colorbalance=bs=.03"
R="crop=iw*{0}:iw*{0}*16/9:{1}:{2}"
Ca="crop=iw*.71:ih*.71:0:ih*.145";Ca2="crop=iw*.48:ih*.48:0:ih*.36";Cb=R.format(.8,0,"(ih-oh)*.93");Cb2=R.format(.55,"iw*.18","ih*.42");Cc=R.format(1,0,"(ih-oh)/2");Cc2=R.format(.72,"iw*.02","ih*.33");Cd="null";Cd2="crop=iw*.7:ih*.7:iw*.16:0";Ce="crop=ih*.8*9/16:ih*.8:iw*.05:ih*.2"
u1=sp(0,.42);u2=A[1]+1.55;u6=sp(12,.55);h5=A[8]+1.95;h7=A[13]+.02;h13=sp(14,.62)+.56
def cut(*L): return [(L[i][0],L[i+1][0] if i+1<len(L) else DUR,*L[i][1:]) for i in range(len(L))]
SH=cut((0,"b",4,1,Cb,Gb,1.18,1.0),(u1,"d",3,1,Cd,Gd,1.0,1.14),(A[1],"c",.1,1,Cc,Gc,1.0,1.08),(u2,"e",0,1,Ce,Ge,1.0,1.08),
(A[2],"a",5,1,Ca,Ga,1.0,1.1),(sp(2,.55),"d",6,1,Cd2,Gd,1.12,1.0),(A[3],"a",6.6,1,Ca2,Ga,1.0,1.08),(sp(3,.32),"b",0,1,Cb,Gb,1.1,1.0),(A[4],"b",1,1,Cb2,Gb,1.0,1.1),(sp(4,.5),"b",3,1,Cb,Gb,1.0,1.12),(A[5],"d",9,1,Cd,Gd,1.0,1.1),(sp(5,.46),"a",8.6,1,Ca2,Ga,1.0,1.08),
(A[6],"e",0,1,Ce,Ge,1.04,1.14),(A[7],"a",3.5,1,Ca,Ga,1.12,1.0),(sp(7,.55),"c",4.2,1,Cc,Gc,1.0,1.1),(A[8],"c",0,1,Cc2,Gc,1.0,1.06),
(A[9],"d",14,1,Cd,Gd,1.0,1.12),(sp(9,.47),"a",0,.8,Ca,Ga,1.0,1.1),(A[10],"d",20,1,Cd2,Gd,1.0,1.12),(A[11],"b",5,1,Cb2,Gb,1.15,1.28),(sp(11,.42),"c",4.4,1,Cc2,Gc,1.0,1.12),
(A[12],"d",12,1,Cd2,Gd,1.0,1.12),(u6,"c",2.32,.34,Cc2,Gc,1.05,1.2),(A[13],"c",2.0,.5,Cc2,Gc,1.1,1.16),
(A[14],"a",9.8,1,Ca,Ga,1.0,1.08),(sp(14,.27),"b",2,1,Cb,Gb,1.1,1.0),(sp(14,.62),"e",0,1,Ce,Ge,1.0,1.12),
(A[15],"b",6,1,Cb2,Gb,1.0,1.1),(sp(15,.31),"c",4.2,1,Cc,Gc,1.1,1.0),(sp(15,.62),"d",17,1,Cd,Gd,1.12,1.0))
HIT=[(A[1]+.53,.35),(A[1]+1.18,.35),(u2+.56,.3),(A[6]+.56,.45),(A[8]+.63,.35),(A[8]+1.28,.3),(h5,.6),(h7,.75),(h13,.6),(h13+.75,.35)]
SHK=[(0,16),(u1,12),(A[6]+.56,14),(h5,34),(h7,44),(h13,34)]
Wh,Y,Rd,Gr="#ffffff","#ffd84a","#ff4a3d","#d5dce2";CY=1180
def cap(*L): return [(L[i][0],L[i+1][0] if i+1<len(L) else DUR,L[i][1]) for i in range(len(L))]
CP=cap((0,[("단돈",Wh,110),("2,400원에",Y,215)]),(u1,[("17년 직장을",Wh,130),("잃었습니다",Rd,165)]),(A[1],[("그런데",Wh,96),("판사들의 답이",Wh,130)]),(sp(1,.48),[("정반대로",Y,190),("갈렸습니다",Wh,120)]),
(A[2],[("시외버스 기사가",Wh,110),("어른 4명을",Y,170),("태웠다",Wh,120)]),(sp(2,.55),[("요금은 1명에",Wh,110),("11,600원",Y,200)]),(A[3],[("그런데 회사에는",Wh,120)]),(sp(3,.32),[("학생 요금",Wh,130),("11,000원",Y,200),("으로 적었다",Wh,110)]),(A[4],[("1명에 600원씩",Wh,130)]),(sp(4,.45),[("2,400원이",Y,190),("비었다",Wh,130)]),
(A[5],[("회사는",Wh,110),("해고",Rd,220)]),(sp(5,.46),[("기사의 말",Gr,76),("실수였습니다",Y,150)]),(A[6],[("첫 번째 재판",Wh,150)]),(A[6]+.56,[("기사 편",Y,215)]),(A[7],[("17년 동안",Wh,120),("이런 일은 없었다",Y,125)]),(sp(7,.58),[("해고는",Wh,120),("지나치다",Wh,150)]),
(A[8],[("그런데",Wh,110),("두 번째 재판",Wh,150)]),(h5,[("뒤집었다",Rd,230)]),(A[9],[("그 정류장은",Wh,100),("주로 어른이",Y,150),("타는 곳",Wh,110)]),(sp(9,.52),[("착각했을 가능성",Wh,116),("거의 없다",Rd,180)]),
(A[10],[("게다가 회사와의",Wh,100),("약속",Y,220)]),(A[11],[("요금을 빼돌리면",Wh,122)]),(sp(11,.42),[("금액이 얼마든",Y,136),("해고가 원칙",Rd,160)]),(A[12],[("이제 남은 건",Wh,100),("대법원",Y,200)]),(u6,[("최종 결과는",Wh,130)]),
(h7-.03,[("해고 정당",Rd,225)]),(A[14],[("그런데",Wh,110),("비슷한 사건",Y,170)]),(sp(14,.27),[("3,000원을",Y,190),("덜 낸 다른 기사",Wh,122)]),(h13-.03,[("부당 해고",Rd,215),("해고가 잘못됐다",Wh,100)]),
(A[15],[("2,400원은",Wh,130),("해고 정당",Rd,190)]),(sp(15,.31),[("3,000원은",Wh,130),("부당 해고",Y,190)]),(sp(15,.66),[("여러분은",Wh,100),("납득되시나요?",Y,150)]))
BIG={0,10,13,17,25,28}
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
    d.text((x,y),s,font=f,fill="#fff",stroke_width=5,stroke_fill="#000");x+=w+28;d.rounded_rectangle((x,y-8,x+bw,y+84),12,fill="#d92a20" if op else "#050505",outline=None if op else Y,width=5)
    q="해고 정당" if op else "? ? ?";d.text((x+bw/2-d.textlength(q,font=f)/2,y),q,font=f,fill="#fff" if op else Y);return glow(im,14)
def over(f,l,a): k=l[...,3:]*(a/255);f*=1-k;f+=l[...,2::-1]*k
yy,xx=np.mgrid[-1:1:H*1j,-1:1:W*1j];VG=(1-.5*np.clip(np.hypot(xx*.75,yy)-.4,0,1)**1.2)[...,None].astype(np.float32)
def comp(im,t,k,Z={}):
    a,b=SH[k][:2];u=(t-a)/(b-a);z=SH[k][7]+(SH[k][8]-SH[k][7])*u;sx=sy=0
    for at,g in SHK:
        if 0<=t-at<.7: e=g*np.exp(-6*(t-at));sx+=e*np.sin(t*97);sy+=e*np.cos(t*83);z+=e*.0022
    M=np.float32([[z,0,min(0,max(W*(1-z),W/2*(1-z)+sx))],[0,z,min(0,max(H*(1-z),H/2*(1-z)+sy))]]);f=cv2.warpAffine(im,M,(W,H),borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    f=(f+cv2.resize(np.random.default_rng(int(t*1000)).normal(0,4.5,(H//2,W//2)).astype(np.float32),(W,H))[...,None])*VG
    if h7<=t<A[14]: f*=np.float32([.6,.6,1.1])
    if A[12]<=t<h7: f*=1-.3*(t-A[12])/(h7-A[12])
    for at in (u1,h5,h7,h13):
        if 0<=t-at<.12: f+=(255-f)*.55*(1-(t-at)/.12)
    for i,(x,y,L) in enumerate(CP):
        if x<=t<y:
            l=Z.setdefault(i,layer(L,CY)) if i not in Z else Z[i];q=min(1,(t-x)/.14);s=1+(1.0 if i in BIG else .2)*(1-q)**2
            if s>1.005 and t>.14: l=cv2.warpAffine(l,np.float32([[s,0,540*(1-s)],[0,s,CY*(1-s)]]),(W,H))
            over(f,l,1 if t<.14 else min(1,.4+q))
    if A[1]<=t<A[14]: over(f,Z["o"] if "o" in Z and t>=h7 else Z.setdefault("o" if t>=h7 else "q",bar(t>=h7)) ,1)
    if "n" not in Z: Z["n"]=small([("이해를 돕기 위한 자료 화면",1800,30,Gr)]);Z["e"]=small([("보도된 판결 내용을 바탕으로 재구성, 법률 상담이 아닙니다",1450,34,Gr),("음성은 AI로 제작했습니다",1500,34,Gr)])
    over(f,Z["n"],.8)
    if t>=A[15]: over(f,Z["e"],.95)
    return np.clip(f,0,255).astype(np.uint8)
def hide(im,k):
    if SH[k][2]!="a": return im
    q,oy=(.71,.145) if SH[k][5]==Ca else (.48,.36);cx,cy,rx,ry=80/q,(1050-oy*H)/q,46/q,42/q
    m=np.exp(-(np.clip(np.hypot((X0-cx)/rx,(Y0-cy)/ry)-.8,0,None)/.18)**2)[...,None];x1,y1=int(cx+rx*1.5),int(cy-ry*1.5);y2=int(cy+ry*1.5)
    p=im[y1:y2,:x1].astype(np.float32);b=cv2.GaussianBlur(p,(0,0),20/q);o=im.copy();mm=m[y1:y2,:x1];o[y1:y2,:x1]=p*(1-mm)+b*mm;return o
Y0,X0=np.mgrid[0:H,0:W].astype(np.float32)
def src(k,N,off=0):
    a,b,i,ss,v,cr,g,*_=SH[k];sl="minterpolate=fps=75:mi_mode=mci," if v<.6 else ""
    return subprocess.Popen(["ffmpeg","-loglevel","error","-threads","2","-ss",str(ss+off*v),"-t",str((b-a)*v+.5),"-i",f"{i}.mp4","-vf",f"{cr},scale={W}:{H}:flags=area,setsar=1,{g},{sl}setpts=PTS/{v},fps={FPS}","-frames:v",str(N),"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
def seg(k):
    cv2.setNumThreads(1);n0,n1=round(SH[k][0]*FPS),round(SH[k][1]*FPS);p=src(k,n1-n0);Z={};last=None;got=0
    o=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","18","-preset","fast","-pix_fmt","yuv420p","-threads","1",f"p{k:02d}.mp4"],stdin=subprocess.PIPE)
    for j in range(n0,n1):
        r=p.stdout.read(W*H*3)
        if len(r)==W*H*3: last=np.frombuffer(r,np.uint8).reshape(H,W,3);got+=1
        o.stdin.write(comp(hide(last,k),j/FPS,k,Z).tobytes())
    o.stdin.close();return k,n1-n0,got,o.wait()
def one(t):
    k=next(i for i,s in enumerate(SH) if s[0]<=t<s[1]);p=src(k,1,t-SH[k][0]);r=p.stdout.read();return cv2.resize(comp(hide(np.frombuffer(r,np.uint8).reshape(H,W,3),k),t,k),(270,480),interpolation=cv2.INTER_AREA)
def cover():
    r=subprocess.run(["ffmpeg","-loglevel","error","-ss","12","-i","d.mp4","-frames:v","1","-vf",f"scale={W}:{H}:flags=lanczos,curves=all='0/0 0.1/0.24 0.42/0.7 1/1',colorbalance=bs=.05","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout
    f=np.frombuffer(r,np.uint8).reshape(H,W,3).astype(np.float32)*(VG**1.2);im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im)
    for s,y,z,c in [("단돈",300,120,"#fff"),("2,400원에",425,228,Y),("17년이",1040,190,"#fff"),("끝났다",1245,250,Rd)]: d.text(((W-d.textlength(s,font=F(z)))/2,y),s,font=F(z),fill=c,stroke_width=11,stroke_fill="#000")
    s="법원은 누구 편?";w=d.textlength(s,font=F(78));x=(W-w-24-250)/2;d.text((x,1575),s,font=F(78),fill="#fff",stroke_width=7,stroke_fill="#000");x+=w+24;d.rounded_rectangle((x,1566,x+250,1672),12,fill="#050505",outline=Y,width=6);d.text((x+125-d.textlength("? ?",font=F(78))/2,1575),"? ?",font=F(78),fill=Y)
    l=glow(im,26);f=f[...,::-1].copy();over(f,l,1);cv2.imwrite("cover.png",np.clip(f,0,255).astype(np.uint8))
def audio():
    sr=44100;v,_=sf.read("v.wav");n=round(END*FPS)*sr//FPS;v=np.pad(v,(0,max(0,n-len(v))))[:n];i7,j7,d7=int((T[13][0]-.02)*sr),int((T[13][1]+.05)*sr),int(.36*sr);w7=v[i7:j7].copy();v[i7:j7]=0;v[i7+d7:j7+d7]+=w7;t=np.arange(n)/sr;rs=np.random.default_rng(3);bg=np.zeros(n)
    for f,a in((55,.5),(55.4,.5),(82.5,.3),(110.3,.14)): bg+=a*np.sin(2*np.pi*f*t)*(.75+.25*np.sin(2*np.pi*.13*t+f))
    bg*=.045
    def add(at,y,g): i=int(at*sr);y=y[:max(0,n-i)];bg[i:i+len(y)]+=y*g
    q=np.arange(int(1.2*sr))/sr;boom=np.sin(2*np.pi*(38*q+18*(1-np.exp(-q*8))/8))*np.exp(-q*3.5);gv=(np.sin(2*np.pi*190*q)*.7+np.sin(2*np.pi*410*q)*.35)*np.exp(-q*28)+rs.normal(size=len(q))*.35*np.exp(-q*90)
    def coin(): b=rs.uniform(2600,4300);return sum(np.sin(2*np.pi*b*m*q)*np.exp(-q*d)*g for m,d,g in((1,16,.6),(1.51,22,.4),(2.27,30,.3),(3.1,45,.2)))
    for x in rs.uniform(.03,1.1,12): add(x,coin(),rs.uniform(.03,.07))
    for x in np.r_[rs.uniform(A[4],A[4]+.8,7),rs.uniform(A[15],A[15]+.6,6)]: add(x,coin(),.05)
    wq=np.arange(int(.5*sr))/sr;wh=np.convolve(rs.normal(size=len(wq)),np.ones(30)/30,"same")*np.sin(np.pi*wq/.5)**2
    for at in(u1-.3,h5-.4,h7-.4,A[2]-.25,A[14]-.2,h13-.4): add(at,wh,.8)
    for at,g in HIT: add(at,gv,g)
    for at,g in((.01,.5),(u1,.55),(A[6]+.56,.35),(h5,.8),(h7,.9),(h13,.75)): add(at,boom,g)
    hb=np.sin(2*np.pi*52*q)*np.exp(-q*16);s=A[12]
    while s<h7-.3: add(s,hb,.5);add(s+.22,hb,.34);s+=.72
    o=v*1.3+bg;o[-13230:]*=np.linspace(1,0,13230);o*=.89/abs(o).max();sf.write("a.wav",o,sr)
if __name__=="__main__":
    cover();P=Pool(4)
    if sys.argv[1:]==["test"]:
        ts=[x+min(.6,(y-x)*.7) for x,y,_ in CP]
        r=P.map(one,ts)+[cv2.resize(cv2.imread("cover.png"),(270,480),interpolation=cv2.INTER_AREA)];cv2.imwrite("s.jpg",np.vstack([np.hstack(r[i:i+10]) for i in range(0,len(r)-len(r)%11,11)]));sys.exit()
    audio()
    for r in P.imap_unordered(seg,range(len(SH)),chunksize=1): print(r,flush=True);assert r[3]==0
    n=round(END*FPS)-round(DUR*FPS);subprocess.run(f"ffmpeg -y -loglevel error -loop 1 -framerate {FPS} -i cover.png -frames:v {n} -c:v libx264 -crf 18 -preset fast -pix_fmt yuv420p p99.mp4",shell=True,check=True)
    open("l.txt","w").write("".join(f"file 'p{k:02d}.mp4'\n" for k in [*range(len(SH)),99]))
    subprocess.run("ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i a.wav -c:v copy -c:a aac -b:a 192k -movflags +faststart /home/user/판례실사/03_버스기사편_긴버전.mp4 && echo DONE",shell=True)
