import json,numpy as np,soundfile as sf
J=json.load(open("t6.json"));T=J["T"];v,sr=sf.read("v6.wav");n=len(v);bg=np.zeros(n);fx=np.zeros(n);rs=np.random.default_rng(1)
f=lambda m:440*2**((m-69)/12)
def add(b,at,y,g):
    i=int(at*sr);y=y[:max(0,n-i)]
    if i>=0:b[i:i+len(y)]+=y*g
def pl(m,d=.5,br=6):
    q=np.arange(int(d*sr))/sr;return (np.sin(2*np.pi*f(m)*q)+.35*np.sin(4*np.pi*f(m)*q)+.12*np.sin(6*np.pi*f(m)*q))*np.exp(-q*br)*np.minimum(1,q*300)
def gl(a,b,d,dec=3):
    q=np.arange(int(d*sr))/sr;w=a*(b/a)**(q/d);return np.sin(2*np.pi*np.cumsum(w)/sr)*np.exp(-q*dec)*np.minimum(1,q*200)
B=.27;mel=[72,76,79,76,81,79,76,0,74,77,81,77,79,76,72,0,72,76,79,84,83,81,79,0,77,76,74,79,76,74,72,0];ch=[(48,55,64),(53,57,65),(48,55,64),(55,59,65)]
k=0;t=.1
while t<J["DUR"]-1:
    m=mel[k%32]
    if m:add(bg,t,pl(m,.6),.16)
    c=ch[(k//8)%4]
    if k%4==0:add(bg,t,pl(c[0],.8,4),.2)
    elif k%2==0:
        for q in c[1:]:add(bg,t,pl(q,.4,8),.08)
    t+=B;k+=1
def spark(at,g=.2):
    for j,m in enumerate((84,88,91,96,100,103)):add(fx,at+j*.06,pl(m,.7,6),g)
i=lambda k:T[k][0];e=lambda k:T[k][1]
add(fx,.25,gl(300,900,.2),.3);spark(.4,.15);add(fx,.5,gl(400,1100,.18),.2)
def water(a,b):
    m=int((b-a)*sr);y=np.diff(rs.normal(size=m+1));y=np.convolve(y,np.ones(5)/5,"same")*.5;w=np.arange(m)/sr;y*=np.minimum(1,np.minimum(w*5,(b-a-w)*5));add(fx,a,y,.3)
    z=a
    while z<b-.1:add(fx,z,gl(700+rs.random()*700,1500,.06,10),.14);z+=.09+rs.random()*.08
mag=e(2)-.1;W=mag+.6;VF=e(5)-.15;FA=VF+.6;GR=i(7)-.25;LD=i(8)+.2;UP=LD+.3;TL=max(e(8)-.1,UP+1.5);a4=i(4)+.15
def boing(q,g=.3,f0=220):
    m=np.arange(int(.35*sr))/sr;add(fx,q,np.sin(2*np.pi*(f0*m+14*np.sin(2*np.pi*11*m)/11))*np.exp(-m*9),g)
add(fx,mag,gl(300,1800,.6,1),.22);add(fx,W,gl(900,300,.25,8),.3);spark(W+.05,.26)
for q in range(5):
    add(fx,a4+q*.6,gl(300+q*60,800+q*90,.3,4),.2);add(fx,a4+q*.6+.48,gl(260,130,.1,14),.28)
    if q<4:add(fx,a4+q*.6+.9,gl(260+q*50,650+q*80,.3,4),.15)
for q in range(5):add(fx,i(5)+q*.24,gl(900,880,.08,10),.12)
add(fx,VF,gl(700,200,.25,5),.26);add(fx,VF+.25,gl(1100,220,GR-VF-.35,.5),.17)
boing(LD,.5,150);add(fx,UP,gl(220,1500,TL-UP,.6),.2);boing(UP,.3,260);spark(TL,.28);boing(TL+.95,.25,320)
q=i(10)-.1
rng=np.random.default_rng(3)
while q<J["DUR"]-1.0:
    m=np.arange(int(.5*sr))/sr;add(fx,q,np.convolve(rng.normal(size=len(m)),np.ones(30)/30,"same")*np.exp(-m*9),.35);q+=.55
spark(i(10)+.6,.16);spark(i(11)-.2)
en=np.convolve(abs(v),np.ones(4410)/4410,"same");du=1-.6*np.clip(en/.04,0,1);o=v*1.35+bg*.42*du+fx*.42;o[-sr:]*=np.linspace(1,0,sr);o*=.89/abs(o).max();sf.write("a6.wav",o,sr)
