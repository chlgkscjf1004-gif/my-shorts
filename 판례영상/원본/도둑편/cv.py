from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
W,H=1080,1920;a=np.array(Image.open("cv.png").convert("RGB")).astype(float)
y=np.linspace(0,1,H)[:,None,None];a*=1-.72*np.clip((y-.50)/.22,0,1);a*=1-.35*np.clip((.12-y)/.12,0,1)
im=Image.fromarray(a.clip(0,255).astype("uint8")).convert("RGBA")
def put(t,cy,z,fill,sw,rot=0,box=None):
    global im
    f=ImageFont.truetype("k.ttf",z);l=Image.new("RGBA",(W,H));d=ImageDraw.Draw(l);b=d.textbbox((0,0),t,font=f);w,h=b[2]-b[0],b[3]-b[1];assert w<1010,(t,w);x=(W-w)/2-b[0];yy=cy-h/2-b[1]
    if box: d.rounded_rectangle([(W-w)/2-44,cy-h/2-34,(W+w)/2+44,cy+h/2+34],22,fill=box)
    d.text((x,yy),t,font=f,fill=fill,stroke_width=sw,stroke_fill="#050505")
    if rot: l=l.rotate(rot,center=(W/2,cy),resample=Image.BICUBIC)
    s=Image.new("RGBA",(W,H));s.putalpha(l.getchannel("A").filter(ImageFilter.GaussianBlur(20)));im=Image.alpha_composite(Image.alpha_composite(im,s),l)
put("집에 든 도둑을",1010,128,"#fff",9); put("잡았는데",1160,150,"#fff",9); put("유죄?",1400,330,"#ffd42e",16,4)
im=im.convert("RGB");im.save("/home/user/판례실사/02_도둑편_커버.png");im.save("cover.png")
g=Image.new("RGB",(1000,900),"#fff");g.paste(im.resize((500,889)),(0,0));g.paste(im.resize((180,320)),(560,40));g.paste(im.crop((0,240,1080,1680)).resize((240,320)),(750,40));g.save("cvp.jpg")
