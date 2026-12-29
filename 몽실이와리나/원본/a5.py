import json,numpy as np,soundfile as sf
J=json.load(open("t5.json"));T=J["T"];v,sr=sf.read("v5.wav");n=len(v);bg=np.zeros(n);fx=np.zeros(n);rs=np.random.default_rng(1)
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
B0=i(3)-.2;R0=e(3)+.2;SKY=i(7)+(e(7)-i(7))*.62;mag=e(6)-.1;HG=e(2)-.75
def boing(q,g=.3,f0=220):
    m=np.arange(int(.35*sr))/sr;add(fx,q,np.sin(2*np.pi*(f0*m+14*np.sin(2*np.pi*11*m)/11))*np.exp(-m*9),g)
boing(i(1)-.1,.35,420)
def steps(a,b):
    while a<b:add(fx,a,gl(300,480,.09,8),.13);a+=.21
steps(i(1)+1.1,i(1)+2.6);steps(B0+.2,R0-.3)
add(fx,HG,gl(400,1100,.5,3),.2);spark(HG+.55,.2);boing(i(4)+.4,.2,380);spark(e(4)-.4,.2)
water(i(5)+.4,i(6)-.25);add(fx,mag,gl(500,2200,.5,2),.18);spark(mag+.45,.24)
add(fx,mag+.4,gl(110,520,SKY-mag-.4,.3),.24);add(fx,SKY-.05,gl(160,45,.8,4),.55);boing(SKY+.05,.4,130);add(fx,SKY+1.0,pl(91,.8,5),.3);spark(SKY+1.0,.26)
boing(i(9)+.1,.25,260);q=np.ceil((i(10)+.2)*1.35)/1.35
while q<J["DUR"]-1.2:boing(q,.17,230);boing(q+.37,.14,290);q+=1/1.35
spark(i(11)-.2)
en=np.convolve(abs(v),np.ones(4410)/4410,"same");du=1-.6*np.clip(en/.04,0,1);o=v*1.35+bg*.42*du+fx*.42;o[-sr:]*=np.linspace(1,0,sr);o*=.89/abs(o).max();sf.write("a5.wav",o,sr)
