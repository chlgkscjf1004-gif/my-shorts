import numpy as np,soundfile as sf,json
J=json.load(open("t.json"));T=J["T"];sr=44100;v,_=sf.read("voice.wav");N=len(v);rs=np.random.default_rng(3);fx=np.zeros(N);mu=np.zeros(N)
def add(b,t,y,g):
    i=int(t*sr); y=y[:max(0,N-i)]; b[i:i+len(y)]+=y*g
tt=lambda d:np.arange(int(d*sr))/sr
def thud(f=80,d=.3): t=tt(d); return np.sin(2*np.pi*(f*t+30*(1-np.exp(-t*25))/25))*np.exp(-t*14)+.35*np.convolve(rs.normal(size=len(t)),np.ones(12)/12,"same")*np.exp(-t*30)
def pop(f=520): t=tt(.12); return np.sin(2*np.pi*(f*t+1500*t*t))*np.exp(-t*30)
def pl(f,d=.5): t=tt(d); return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t*8)*np.minimum(1,t/.004)
A=[0]+[q[0]-.19 for q in T[1:]]; E=A[1:]+[J["DUR"]]; D=[b-a for a,b in zip(A,E)]
bt=60/104/2; ch=[(220,261.6,329.6),(174.6,220,261.6),(196,246.9,293.7),(164.8,207.7,246.9)]
for k in range(int(N/sr/bt)):
    c=ch[(k//8)%4]; t=k*bt
    if t>N/sr-1: break
    if k%4==0: add(mu,t,pl(c[0]/2,.6),.8)
    if k%2: add(mu,t,pl(c[(k//2)%3]*2,.3),.32)
add(fx,.15,pop(),.5)
for j in range(6): add(fx,A[1]+.25+j*.38,thud(120,.1),.22)
for j in range(3): add(fx,A[1]+D[1]*.55+j*.12,pop(480+j*90),.35)
add(fx,A[2]+.15,pop(700),.4); a=D[2]*.44; j=0
while a+(j+.27)/2.1<D[2]: add(fx,A[2]+a+(j+.25)/2.1,thud(70,.35),1.); j+=1
add(fx,A[3]+.2,thud(140,.2),.8); b=D[3]*.52; t=b
while t<D[3]-.1: add(fx,A[3]+t,thud(rs.uniform(90,170),.16),.5); t+=.19
t=0
while t<D[4]*.6: n=tt(.12); add(fx,A[4]+t,np.convolve(rs.normal(size=len(n)),np.ones(6)/6,"same")*np.sin(np.pi*n/.12)**2,.18); t+=.3
add(fx,A[4]+D[4]*.62,thud(150,.2),.7); add(fx,A[5]+D[5]*.45,pop(300),.6)
add(fx,A[6]+.28,thud(180,.25),1.2); add(fx,A[6]+D[6]*.27+.8,pop(),.45); add(fx,A[7]+D[7]*.44+.1,thud(90,.4),1.1)
for j,f in enumerate((523,659,784,1047)): add(fx,A[7]+D[7]*.44+.15+j*.08,pl(f,.6),.3)
add(fx,A[8]+D[8]*.42,pop(300),.6); add(fx,A[9]+.05,pop(700),.5)
env=np.convolve(np.abs(v),np.ones(6000)/6000,"same"); duck=1-.55*np.clip(env/.05,0,1)
o=v*1.25+fx*.24*(1-.35*np.clip(env/.05,0,1))+mu*.075*duck; o[-22050:]*=np.linspace(1,0,22050); o*=.89/abs(o).max(); sf.write("a.wav",o,sr)
