import json,cv2,numpy as np,urllib.request,pickle,time,os
from concurrent.futures import ThreadPoolExecutor
c=json.load(open('cand.json'));orb=cv2.ORB_create(800)
idx=pickle.load(open('orbidx.pkl','rb')) if os.path.exists('orbidx.pkl') else {}
todo=[n for n in c if n not in idx and n not in idx.get('_fail',set())]
t0=time.time()
def get(n):
    u=c[n][0];tu=u.split('/revision/')[0]+'/revision/latest/scale-to-width-down/400'
    try:return n,urllib.request.urlopen(urllib.request.Request(tu,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read()
    except Exception:return n,None
fail=idx.setdefault('_fail',set())
with ThreadPoolExecutor(8) as ex:
    for n,d in ex.map(get,todo[:700]):
        if time.time()-t0>95:break
        if d is None:fail.add(n);continue
        im=cv2.imdecode(np.frombuffer(d,np.uint8),cv2.IMREAD_GRAYSCALE)
        if im is None:fail.add(n);continue
        k,de=orb.detectAndCompute(im,None)
        if de is None:fail.add(n);continue
        idx[n]=(np.array([p.pt for p in k],np.float32),de,im.shape)
pickle.dump(idx,open('orbidx.pkl','wb'));print(len(idx)-1,len(fail),len(todo),time.time()-t0)
