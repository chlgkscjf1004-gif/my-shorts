import json,numpy as np,soundfile as sf
J=json.load(open("t2.json"));T=J["T"];v,sr=sf.read("v2.wav");n=len(v);bg=np.zeros(n);fx=np.zeros(n);rs=np.random.default_rng(1)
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
R0=e(1)+.25;SKY=e(9)-.55;mag=e(5)-.1;put=i(8)+(e(8)-i(8))*.72
q=.1+i(1)
while q<i(1)+1.9:add(fx,q,gl(300,480,.09,8),.16);q+=.23
def water(a,b):
    m=int((b-a)*sr);y=np.diff(rs.normal(size=m+1));y=np.convolve(y,np.ones(5)/5,"same")*.5;w=np.arange(m)/sr;y*=np.minimum(1,np.minimum(w*5,(b-a-w)*5));add(fx,a,y,.3)
    z=a
    while z<b-.1:add(fx,z,gl(700+rs.random()*700,1500,.06,10),.14);z+=.09+rs.random()*.08
water(i(3),e(3)+.4);water(i(9)+.1,i(9)+2.0)
add(fx,i(3)+.7,gl(220,820,1.9,.6),.18);spark(e(3)+.2)
add(fx,mag,gl(500,2200,.5,2),.18);add(fx,mag+.5,gl(1800,500,.35,5),.3)
add(fx,i(8)+.05,pl(88,.6),.25);add(fx,i(8)+.17,pl(95,.7),.25);add(fx,put,gl(400,1100,.5,3),.2);add(fx,put+.8,gl(900,500,.1,9),.4)
add(fx,i(9)+.9,gl(180,1100,SKY-i(9)-.9,.3),.2);spark(SKY-.1,.28);spark(SKY+.25,.2)
q=SKY+.4
while q<J["DUR"]-1.2:add(fx,q,gl(210,430,.16,8),.16);q+=.4
spark(i(12)-.2)
en=np.convolve(abs(v),np.ones(4410)/4410,"same");du=1-.6*np.clip(en/.04,0,1);o=v*1.35+bg*.42*du+fx*.42;o[-sr:]*=np.linspace(1,0,sr);o*=.89/abs(o).max();sf.write("a2.wav",o,sr)
