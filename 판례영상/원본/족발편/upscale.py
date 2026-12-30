import ncnn,cv2,numpy as np,sys,time
from multiprocessing import Pool
im=cv2.imread("in.png");H,W=im.shape[:2];S=160;P=12
def run(a):
    y,x=a;global net
    if "net" not in globals():
        net=ncnn.Net();net.opt.num_threads=1;net.opt.use_vulkan_compute=False;net.load_param("models/realesrgan-x4plus.param");net.load_model("models/realesrgan-x4plus.bin")
    pad=cv2.copyMakeBorder(im,P,P+S,P,P+S,cv2.BORDER_REFLECT);t=pad[y:y+S+2*P,x:x+S+2*P,::-1].astype(np.float32)/255
    ex=net.create_extractor();ex.input("data",ncnn.Mat(np.ascontiguousarray(t.transpose(2,0,1))));_,o=ex.extract("output")
    o=np.array(o).transpose(1,2,0)[P*4:-P*4,P*4:-P*4,::-1];return a,np.clip(o*255,0,255).astype(np.uint8)
if __name__=="__main__":
    J=[(y,x) for y in range(0,H,S) for x in range(0,W,S)];out=np.zeros((H*4+S*4,W*4+S*4,3),np.uint8);t0=time.time()
    with Pool(4) as p:
        for i,((y,x),o) in enumerate(p.imap_unordered(run,J)):
            out[y*4:y*4+S*4,x*4:x*4+S*4]=o
            if i%4==0: print(i,len(J),round(time.time()-t0),flush=True)
    cv2.imwrite("big.png",out[:H*4,:W*4]);print("DONE",round(time.time()-t0))
