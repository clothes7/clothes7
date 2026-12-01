import json,zipfile,io,urllib.request,numpy as np
from PIL import Image,ImageFilter,ImageDraw,ImageFont
z=zipfile.ZipFile('/tmp/w/v40.apk');c=json.load(open('/tmp/w/cand.json'))
T=Image.open(io.BytesIO(z.read('assets/cards/170.jpg'))).convert('RGB')
X0,Y0,X1,Y1=35,35,415,564;W,H=X1-X0,Y1-Y0
def mask_round(w,h,r):
    m=Image.new('L',(w*4,h*4),0);ImageDraw.Draw(m).rounded_rectangle([0,0,w*4-1,h*4-1],r*4,fill=255);return m.resize((w,h),Image.LANCZOS)
def fetch(nm):
    u=c[nm][0].split('/revision/')[0]
    return Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})).read())).convert('RGBA')
def make(n,nm,hfrac=0.78,flip=False,yoff=0):
    old=Image.open(io.BytesIO(z.read(f'assets/cards/{n:03d}.jpg'))).convert('RGB')
    art=old.crop((35,110,415,490))
    s=max(W/art.width,H/art.height);bg=art.resize((int(art.width*s)+1,int(art.height*s)+1),Image.LANCZOS)
    bg=bg.crop(((bg.width-W)//2,(bg.height-H)//2,(bg.width-W)//2+W,(bg.height-H)//2+H))
    a_=np.array(bg).astype(np.float32);top=np.median(a_[:int(H*.2)].reshape(-1,3),0);bot=np.median(a_[int(H*.8):].reshape(-1,3),0);mid=np.median(a_[int(H*.35):int(H*.65)].reshape(-1,3),0)
    g=np.zeros((H,W,3),np.float32);yy=np.linspace(0,1,H)[:,None,None]
    g=np.where(yy<0.5,top+(mid-top)*(yy/0.5),mid+(bot-mid)*((yy-0.5)/0.5))*np.ones((H,W,1),np.float32)
    xx=np.linspace(-1,1,W)[None,:,None];g=g*(1-0.12*xx**2)+255*0.10*(1-xx**2)
    bg=Image.fromarray(np.clip(g,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))
    r=fetch(nm);r=r.crop(r.getbbox())
    if flip:r=r.transpose(Image.FLIP_LEFT_RIGHT)
    sc=min(H*hfrac/r.height,W*0.9/r.width);r=r.resize((int(r.width*sc),int(r.height*sc)),Image.LANCZOS)
    A=bg.convert('RGBA');x=(W-r.width)//2;y=H-r.height-40+yoff
    sh=Image.new('RGBA',A.size,(0,0,0,0));sh.paste((0,0,0,110),(x,y+10),r.getchannel('A'));sh=sh.filter(ImageFilter.GaussianBlur(10))
    A.alpha_composite(sh);A.alpha_composite(r,(x,y));A=A.convert('RGB')
    out=T.copy();out.paste(A,(X0,Y0),mask_round(W,H,12))
    out.paste(T.crop((8,6,141,63)),(8,6))
    # restore logo from template
    t=np.array(T).astype(int);reg=t[455:590,262:440]
    red=(reg[...,0]>150)&(reg[...,1]<95)&(reg[...,2]<95);white=reg.min(2)>228
    lm=Image.fromarray(((red|white)*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))
    out.paste(T.crop((262,455,440,590)),(262,455),lm)
    # number box: blank template digits, draw new
    nb=np.array(T.crop((300,22,423,75))).astype(int)
    txt=((nb[...,2]-nb[...,0])>40)
    tm=Image.fromarray((txt*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))
    box=T.crop((300,22,423,75));box.paste((255,255,255),(0,0),tm)
    out.paste(box,(300,22),Image.fromarray(((nb.min(2)>235)|txt)*255).astype('uint8') if False else None) if False else None
    d=ImageDraw.Draw(box);f=ImageFont.truetype('/tmp/w/PM.ttf',34)
    s_='%03d'%n;bb=d.textbbox((0,0),s_,font=f);d.text((61-(bb[2]-bb[0])//2-bb[0],27-(bb[3]-bb[1])//2-bb[1]),s_,font=f,fill=(70,150,210))
    # paste only the white rounded box area (white pixels of template box) 
    wm=Image.fromarray(((nb.min(2)>235)|txt).astype(np.uint8)*255).filter(ImageFilter.MaxFilter(3))
    out.paste(box,(300,22),wm)
    return old,out
if __name__=='__main__':
    spec=[(51,'Tom_008.png'),(76,'Ben.png'),(57,'Tom2.png'),(14,'Gingera.png')]
    S=Image.new('RGB',(450*4,1200))
    for i,(n,nm) in enumerate(spec):
        o,e=make(n,nm);S.paste(o,(i*450,0));S.paste(e,(i*450,600));e.save(f'/tmp/w/new_{n:03d}.jpg',quality=93)
    S.save('/downloads/remaster_ba.jpg',quality=88)
