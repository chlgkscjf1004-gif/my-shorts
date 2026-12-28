import json,numpy as np,soundfile as sf
J=json.load(open("t.json"));T=J["T"];v,sr=sf.read("v.wav");n=len(v);bg=np.zeros(n);fx=np.zeros(n);rs=np.random.default_rng(1)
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
add(fx,.25,gl(300,900,.2),.3);spark(.4,.15);add(fx,i(1)+.85,gl(95,60,.5,2)*(1+.6*np.sin(np.arange(int(.5*sr))/sr*2*np.pi*22)),.35)
add(fx,i(3)+1.0,gl(350,1300,.18),.35);spark(i(3)+1.1);mag=e(5)-.1;add(fx,mag,gl(500,2200,.5,2),.18);spark(mag+.5,.24);add(fx,i(6)+.7,gl(300,1000,1.5,1),.16)
d=e(8)-i(8)
for q in(.40,.52,.64):add(fx,i(8)+d*q,gl(320,620,.18),.3)
J0=i(8)+d*.8;add(fx,J0,gl(260,1200,.45,2),.32);spark(J0+.75,.24);add(fx,J0+1.5,gl(170,70,.2,10),.6);spark(i(11)-.2);spark(i(11)+.8,.15)
en=np.convolve(abs(v),np.ones(4410)/4410,"same");du=1-.6*np.clip(en/.04,0,1);o=v*1.35+bg*.42*du+fx*.42;o[-sr:]*=np.linspace(1,0,sr);o*=.89/abs(o).max();sf.write("a.wav",o,sr)
