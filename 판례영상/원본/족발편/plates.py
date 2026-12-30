import cv2,numpy as np,sys
B=cv2.imread("../up/big.png");S=cv2.imread("../up/in.png")
def clean(bx,sig=9,grow=4):
    global B
    x0,y0,x1,y1=bx;m=np.zeros(S.shape[:2],np.uint8);m[y0:y1,x0:x1]=255
    p=S.copy();X0,Y0,X1,Y1=max(0,x0-60),max(0,y0-60),x1+60,y1+60
    q=cv2.inpaint(p[Y0:Y1,X0:X1],m[Y0:Y1,X0:X1],5,cv2.INPAINT_TELEA);q=cv2.GaussianBlur(q,(0,0),sig)
    q=cv2.resize(q,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC);a=cv2.GaussianBlur(cv2.dilate(m[Y0:Y1,X0:X1],np.ones((grow*2+1,)*2)),(0,0),2.2).astype(np.float32)/255
    a=cv2.resize(a,(q.shape[1],q.shape[0]))[...,None];r=B[Y0*4:Y0*4+q.shape[0],X0*4:X0*4+q.shape[1]]
    h,w=r.shape[:2];r[:]=(r*(1-a[:h,:w])+q[:h,:w]*a[:h,:w]).astype(np.uint8)
def crop(x0,y0,x1,y1): return B[y0*4:y1*4,x0*4:x1*4].copy()
clean((714,14,986,91),12);clean((497,248,534,280),3,1);clean((508,427,548,443),3,1)
clean((668,662,972,729),7);clean((1130,664,1380,732),10)
P={"meat":crop(702,0,1402,316),"store":crop(2,160,284,290),"hands":crop(288,188,640,312),"clock":crop(342,400,662,646),"rice":crop(686,434,1050,644),"pos":crop(1074,412,1400,646),"appeal":crop(728,714,1116,842)}
# court: judge fully out of focus so no face is recognisable
clean((345,662,655,910),14);clean((6,662,318,758),14)
c=crop(2,662,654,1116);s=cv2.resize(c,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);gm=np.full(s.shape[:2],cv2.GC_BGD,np.uint8)
gm[125:,:300]=cv2.GC_PR_BGD;cv2.ellipse(gm,(78,210),(74,78),0,0,360,int(cv2.GC_PR_FGD),-1);cv2.ellipse(gm,(78,215),(50,55),0,0,360,int(cv2.GC_FGD),-1);cv2.rectangle(gm,(0,370),(230,453),int(cv2.GC_FGD),-1);cv2.rectangle(gm,(30,290),(130,370),int(cv2.GC_FGD),-1)
cv2.grabCut(s,gm,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);m=((gm==1)|(gm==3)).astype(np.uint8)*255;m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5)))
al=np.zeros_like(m);cv2.ellipse(al,(92,232),(100,104),0,0,360,255,-1);al[:,181:]=0;al[345:]=0;cv2.rectangle(al,(20,290),(158,360),255,-1);cv2.fillPoly(al,[np.int32([[0,335],[165,335],[222,368],[262,400],[292,454],[0,454]])],255);m&=al
m=cv2.GaussianBlur(cv2.resize(m,(c.shape[1],c.shape[0]),interpolation=cv2.INTER_CUBIC),(0,0),5).astype(np.float32)/255
bg=cv2.inpaint(s,cv2.dilate((cv2.resize(m,(s.shape[1],s.shape[0]))>.05).astype(np.uint8)*255,np.ones((9,9))),5,cv2.INPAINT_TELEA)
P["court_bg"]=cv2.resize(cv2.GaussianBlur(bg,(0,0),11),(c.shape[1],c.shape[0]),interpolation=cv2.INTER_CUBIC);P["court_fg"]=np.dstack([c,(m*255).astype(np.uint8)])
# stamp cut out as its own layer
e0=crop(1130,664,1400,1116).astype(np.float32);clean((1136,770,1400,928),9);e1=crop(1130,664,1400,1116);r=np.clip((e0[...,2]-e0[...,1])/255*2.2-.72,0,1)*2.2;r=np.clip(r,0,1);z=np.zeros_like(r);z[106*4:264*4]=1
P["end"]=e1;P["stamp"]=np.dstack([np.full_like(r,30),np.full_like(r,26),np.full_like(r,205),r*z*255]).astype(np.uint8)
# lifted bite: cut out with chopsticks
M=P["meat"];s=cv2.resize(M,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);gm=np.full(s.shape[:2],cv2.GC_BGD,np.uint8)
pg=np.int32([[232,190],[255,130],[250,92],[300,78],[400,85],[470,110],[512,160],[508,300],[440,298],[400,270],[340,280],[300,262]]);cv2.fillPoly(gm,[cv2.convexHull(pg)],int(cv2.GC_PR_FGD))
cv2.fillPoly(gm,[np.int32([[290,120],[400,110],[480,170],[480,255],[400,245],[320,235],[270,190]])],int(cv2.GC_FGD))
cv2.fillPoly(gm,[np.int32([[230,178],[262,172],[300,205],[338,262],[325,276],[298,280],[262,262],[236,222]])],int(cv2.GC_FGD))
for a,b in(((375,172),(700,20)),((480,160),(700,72))): cv2.line(gm,a,b,int(cv2.GC_PR_FGD),20);cv2.line(gm,a,b,int(cv2.GC_FGD),7)
cv2.grabCut(s,gm,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);m=((gm==1)|(gm==3)).astype(np.uint8)*255;m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7))),cv2.MORPH_OPEN,np.ones((3,3)))
bg=cv2.inpaint(s,cv2.dilate(m,np.ones((13,13))),7,cv2.INPAINT_TELEA);bl=cv2.GaussianBlur(bg,(0,0),6);mm=cv2.GaussianBlur(cv2.dilate(m,np.ones((13,13))),(0,0),3).astype(np.float32)[...,None]/255
b4=cv2.resize((bg*(1-mm)+bl*mm).astype(np.uint8),(M.shape[1],M.shape[0]),interpolation=cv2.INTER_CUBIC);mb=cv2.resize(mm,(M.shape[1],M.shape[0]))[...,None]
P["meat_bg"]=(M*(1-mb)+b4*mb).astype(np.uint8);a=cv2.GaussianBlur(cv2.resize(m,(M.shape[1],M.shape[0]),interpolation=cv2.INTER_CUBIC),(0,0),3);P["meat_fg"]=np.dstack([M,a])
h=cv2.cvtColor(P["hands"],cv2.COLOR_BGR2HSV).astype(np.float32);b=((h[...,0]>95)&(h[...,0]<130)&(h[...,1]>90)).astype(np.float32);b=cv2.GaussianBlur(b,(0,0),3);h[...,1]*=1-.82*b;P["hands"]=cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR)
for k,v in P.items(): cv2.imwrite(f"P_{k}.png",v)
def sh(v,h=300):
    if v.shape[2]==4: g=np.full(v.shape[:2]+(3,),(0,160,0),np.float32);a=v[...,3:]/255.;v=(v[...,:3]*a+g*(1-a)).astype(np.uint8)
    return cv2.resize(v,(int(v.shape[1]*h/v.shape[0]),h),interpolation=cv2.INTER_AREA)
L=[sh(v) for v in P.values()];rows=[];r=[];w=0
for v in L:
    if w+v.shape[1]>1700: rows.append(r);r=[];w=0
    r.append(v);w+=v.shape[1]
rows.append(r);cv2.imwrite("plates.jpg",np.vstack([cv2.copyMakeBorder(np.hstack(r),0,6,0,1720-sum(v.shape[1] for v in r),cv2.BORDER_CONSTANT) for r in rows]))
