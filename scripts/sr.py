import cv2,numpy as np
sr=cv2.dnn_superres.DnnSuperResImpl_create();sr.readModel('/tmp/w/EDSR_x2.pb');sr.setModel('edsr',2)
def up2(img,T=96,P=8):
    h,w=img.shape[:2];out=np.zeros((h*2,w*2,3),np.uint8)
    for y in range(0,h,T):
        for x in range(0,w,T):
            y0,x0=max(y-P,0),max(x-P,0);y1,x1=min(y+T+P,h),min(x+T+P,w)
            u=sr.upsample(img[y0:y1,x0:x1])
            ys,xs=(y-y0)*2,(x-x0)*2;th,tw=min(T,h-y)*2,min(T,w-x)*2
            out[y*2:y*2+th,x*2:x*2+tw]=u[ys:ys+th,xs:xs+tw]
    return out
if __name__=='__main__':
    import time
    for n in ('061','121'):
        im=cv2.imread(f'cards/assets/cards/{n}.jpg');t=time.time()
        art=im[105:495,28:422];up=up2(art);print(n,time.time()-t)
        base=cv2.resize(art,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
        cv2.imwrite(f'cmp_{n}.jpg',np.hstack([base[100:500,100:500],up[100:500,100:500]]))
