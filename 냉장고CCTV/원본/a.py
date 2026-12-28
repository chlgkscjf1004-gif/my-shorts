import numpy as np,wave
sr=44100;D=19;x=np.zeros(sr*D);rg=np.random.default_rng(3)
def add(t,s):
    i=int(t*sr);s=s[:len(x)-i];x[i:i+len(s)]+=s
def T(d):return np.arange(int(d*sr))/sr
def voice(t,n,f,v=.16,r=.105):   # 음절마다 삑삑대는 말소리
    for k in range(n):
        q=T(r*.85);p=f*rg.uniform(.88,1.16);w=np.sin(2*np.pi*p*q+1.2*np.sin(2*np.pi*p*2*q))+.35*np.sign(np.sin(2*np.pi*p*q));add(t+k*r,v*w*np.clip(np.sin(np.pi*q/q[-1]),0,1)**.6)
def thud(t,v,f=70):q=T(.22);add(t,v*np.sin(2*np.pi*(f*q+18*np.exp(-q*30)/30))*np.exp(-q*20))
def noise(t,d,v,k=8):
    q=T(d);add(t,v*np.diff(rg.normal(size=len(q)+1))*np.exp(-q*k))
q=T(D);env=np.ones_like(q);env[(q>9.75)&(q<11)]=.45
x+=env*(.022*np.sin(2*np.pi*60*q)+.014*np.sin(2*np.pi*120*q)+.006*rg.normal(size=len(q)))
voice(.6,2,430);voice(1.25,2,170,.22,.14)
for k in range(5):add(1.95+k*.08,.12*np.sin(2*np.pi*(700+k*130)*T(.07))*np.exp(-T(.07)*45))
voice(2.5,4,175,.22,.12);voice(3.4,6,175,.22,.12)
for f in(520,640,780,300):voice(5.08,2,f,.12,.13)
voice(6.35,7,400,.15,.15);voice(8.85,1,105,.26,.3);voice(9.35,5,105,.26,.16);voice(10.25,2,100,.26,.2)
for f in(560,650,740,420,180):voice(11.08,2,f,.13,.2)
for k in range(4):thud(12.05+k*.42,.35+.12*k)
for f in(600,190):voice(12.4,2,f,.14,.1)
q=T(.5);add(12.95,.16*np.sin(2*np.pi*(1100*q-900*q*q))*np.exp(-q*2)) # 떨어지는 소리
thud(13.45,.6,130);noise(13.45,.12,.25,35)
for k in range(9):add(13.5+k*.05+rg.uniform(0,.03),.1*np.sin(2*np.pi*rg.uniform(1400,2300)*T(.04))*np.exp(-T(.04)*90))
noise(13.95,.3,.12,12);thud(13.97,.4,90)
voice(14.8,1,150,.2,.17);voice(14.98,1,140,.2,.17);voice(15.2,1,150,.2,.17);voice(15.42,2,125,.2,.2)
thud(16.85,.75,75);noise(16.85,.1,.2,40);voice(17.5,6,170,.22,.14)
x[-(sr//8):]*=np.linspace(1,.3,sr//8);x=np.tanh(x*1.3)*.85
w=wave.open("a.wav","wb");w.setparams((1,2,sr,0,"NONE",""));w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
