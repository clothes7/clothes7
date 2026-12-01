import zipfile,struct,io,os,re,sys
from PIL import Image
from enh import enhance
SKIP={1,2,3,4,5,7,8,9,11,13,16,54,63,137,162,163,170,180}
src=zipfile.ZipFile('v40.apk');names=set(src.namelist())
rep={}
before=[];after=[]
for n in range(1,181):
    p=f'assets/cards/{n:03d}.jpg'
    if n in SKIP or p not in names:continue
    im=Image.open(io.BytesIO(src.read(p))).convert('RGB')
    e=enhance(im)
    b=io.BytesIO();e.save(b,'JPEG',quality=93,subsampling=0);rep[p]=b.getvalue()
    tp=f'assets/thumbs/{n:03d}.jpg'
    if tp in names:
        t=e.resize((148,198),Image.LANCZOS);b=io.BytesIO();t.save(b,'JPEG',quality=90);rep[tp]=b.getvalue()
print(len(rep),'files replaced')
man=src.read('AndroidManifest.xml')
vc_old=struct.pack('<I',161130075);vc_new=struct.pack('<I',161130076)
assert man.count(vc_old)==1;man=man.replace(vc_old,vc_new)
o='1.9.40'.encode('utf-16-le');nw='1.9.41'.encode('utf-16-le')
print('vn count',man.count(o));man=man.replace(o,nw)
rep['AndroidManifest.xml']=man
out=zipfile.ZipFile('v41.apk','w')
for i in src.infolist():
    if i.filename.startswith('META-INF/'):continue
    data=rep.get(i.filename,src.read(i.filename))
    zi=zipfile.ZipInfo(i.filename,i.date_time);zi.compress_type=i.compress_type;zi.external_attr=i.external_attr
    out.writestr(zi,data)
out.close()
import pickle;pickle.dump(sorted(k for k in rep if 'cards/' in k),open('changed.pkl','wb'))
