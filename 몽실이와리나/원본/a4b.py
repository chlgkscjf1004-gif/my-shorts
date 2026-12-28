import json,numpy as np,soundfile as sf
J=json.load(open("t4b.json"));T=J["T"];v,sr=sf.read("v4b.wav");n=len(v);bg=np.zeros(n);fx=np.zeros(n);rs=np.random.default_rng(1)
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
mag=e(2)-.1;W=mag+.6;add(fx,mag,gl(300,1800,.6,1),.22);add(fx,W,gl(900,300,.25,8),.3);spark(W+.05,.26)
F=i(5)-.45;RS=F+1.75;a4=i(4)+.35;d8=e(8)-i(8);J8=i(8)+d8*.80;J9=J8+1;OP=i(10)+.35;CR=OP+1
def jump(q,d=.6):add(fx,q,gl(300,900,.32,4),.24);add(fx,q+d,gl(260,120,.12,14),.35)
for q in (a4,a4+.8,a4+1.6,RS+.1,J8,J9):jump(q)
add(fx,F,gl(400,700,.25,4),.22);add(fx,F+.35,gl(1000,160,1.0,.8),.22);spark(RS,.24)
for q in(.42,.54,.66):add(fx,i(8)+d8*q,gl(320,620,.18),.25)
spark(J9+.7,.26);add(fx,OP,gl(160,420,.4,3),.3);spark(OP+.2,.28);spark(CR+.65,.28)
for j,m in enumerate((72,76,79,84,84)):add(fx,CR+.7+j*.13,pl(m,.6,4),.3)
DN=i(15)+.1;CK=e(15)-.35;ds=e(13)-i(13)
add(fx,i(12)+.1,gl(300,900,.2),.28)
for z in(.12,.42,.74):add(fx,i(13)+ds*z,gl(900,380,.45,2),.12);add(fx,i(13)+ds*z+.5,gl(260,760,.14,10),.42)
m=int((DN-i(14))*sr);w=np.arange(m)/sr;y=np.sin(2*np.pi*(150+25*np.sin(w*9))*w)+.4*np.sin(2*np.pi*305*w);y*=np.minimum(1,np.minimum(w*6,(w[-1]-w)*8));add(fx,i(14),y,.11)
spark(DN,.3);add(fx,CK,pl(96,.9,4),.4);add(fx,CK+.02,pl(103,.9,5),.28);spark(CK+.1,.2);spark(i(16)-.2)
en=np.convolve(abs(v),np.ones(4410)/4410,"same");du=1-.6*np.clip(en/.04,0,1);o=v*1.35+bg*.42*du+fx*.42;o[-sr:]*=np.linspace(1,0,sr);o*=.89/abs(o).max();sf.write("a4b.wav",o,sr)
