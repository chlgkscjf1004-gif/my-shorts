import json,numpy as np,soundfile as sf
J=json.load(open("t3b.json"));T=J["T"];v,sr=sf.read("v3b.wav");n=len(v);bg=np.zeros(n);fx=np.zeros(n);rs=np.random.default_rng(1)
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
mag=e(2)-.1;W=mag+.6;IN=e(12)+.45
add(fx,mag,gl(300,1800,.6,1),.22);add(fx,W,gl(900,300,.25,8),.35);spark(W+.05,.26)
add(fx,i(4)+.05,gl(300,620,.16),.2);add(fx,i(8)+.3,gl(520,190,1.6,1),.14)
b0,b1=i(10)-.0,e(10)-.8
for q in np.arange(b0+.1,b1,.16):
    m=np.arange(int(.12*sr))/sr;add(fx,q,(np.sin(2*np.pi*(170+rs.random()*70)*m)+.5*rs.normal(size=len(m)))*np.exp(-m*45),.3)
spark(b1,.28);spark(e(10)-.3,.2)
for q in range(6):add(fx,i(11)+q*.28,gl(1500,2300,.07,12),.12)
q=i(9)+.15
while q<i(9)+1.1:add(fx,q,gl(300,460,.09,8),.14);q+=.2
z=i(13)+1.4
while z<i(14)-.3:add(fx,z,gl(210,150,.8,2),.12);z+=1.2
spark(i(14)-.2)
CT=i(7)-.15;q=i(5)-.1
while q<e(5)-.1:add(fx,q,gl(420,760,.1,8),.18);q+=.31
q=i(6)+.3
while q<CT-.1:add(fx,q,gl(480,860,.09,8),.18);add(fx,q+.15,gl(260,420,.08,9),.14);q+=.31
spark(CT,.28)
nt=np.interp(np.arange(n)/sr,[i(8),i(8)+1.5,i(9)-.2,i(10),IN,IN+1],[1,.55,.55,1,1,.6]);bg*=nt;en=np.convolve(abs(v),np.ones(4410)/4410,"same");du=1-.6*np.clip(en/.04,0,1);o=v*1.35+bg*.42*du+fx*.42;o[-sr:]*=np.linspace(1,0,sr);o*=.89/abs(o).max();sf.write("a3b.wav",o,sr)
