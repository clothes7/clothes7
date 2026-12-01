import cv2,numpy as np,pickle,zipfile,time,os,json
idx=pickle.load(open('orbidx.pkl','rb'));idx.pop('_fail',None)
names=list(idx);D=[idx[n][1] for n in names]
orb=cv2.ORB_create(800);bf=cv2.BFMatcher(cv2.NORM_HAMMING)
z=zipfile.ZipFile('v40.apk')
res=json.load(open('match.json')) if os.path.exists('match.json') else {}
SKIP={1,2,3,4,5,7,8,9,11,13,16,54,63,137,162,163,170,180}
t0=time.time()
for n in range(1,181):
    if str(n) in res or n in SKIP:continue
    if time.time()-t0>100:break
    im=cv2.imdecode(np.frombuffer(z.read(f'assets/cards/{n:03d}.jpg'),np.uint8),cv2.IMREAD_GRAYSCALE)[110:490,32:418]
    im=cv2.resize(im,(400,int(400*im.shape[0]/im.shape[1])))
    k,d=orb.detectAndCompute(im,None)
    best=(0,None)
    if d is not None and len(k)>20:
        pts=np.array([p.pt for p in k],np.float32)
        for nm,dd in zip(names,D):
            m=[a for a,b in bf.knnMatch(d,dd,k=2) if a.distance<0.75*b.distance] if len(dd)>2 else []
            if len(m)<best[0] or len(m)<8:continue
            src=pts[[a.queryIdx for a in m]];dst=idx[nm][0][[a.trainIdx for a in m]]
            H,mask=cv2.findHomography(src,dst,cv2.RANSAC,4.0)
            if H is None:continue
            inl=int(mask.sum())
            if inl>best[0]:best=(inl,nm)
    res[str(n)]=best;print(n,best,flush=True)
json.dump(res,open('match.json','w'))
