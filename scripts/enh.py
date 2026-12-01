import numpy as np
from PIL import Image,ImageFilter,ImageEnhance
def enhance(im):
    a=im.crop((28,105,422,495))
    arr=np.array(a).astype(np.float32)
    lo=np.percentile(arr,1.0);hi=np.percentile(arr,99.0)
    arr=np.clip((arr-lo)/(hi-lo+1e-3),0,1)
    arr=arr*0.85+0.15*(arr*arr*(3-2*arr))   # gentle S curve
    a=Image.fromarray((arr*255).astype(np.uint8))
    a=ImageEnhance.Color(a).enhance(1.3)
    a=a.filter(ImageFilter.UnsharpMask(radius=1.6,percent=90,threshold=2))
    out=im.copy();out.paste(a,(28,105));return out
if __name__=='__main__':
    ids=['031','061','091','121','151','010']
    S=Image.new('RGB',(450*6,1200))
    for i,n in enumerate(ids):
        o=Image.open(f'cards/assets/cards/{n}.jpg').convert('RGB')
        S.paste(o,(i*450,0));S.paste(enhance(o),(i*450,600))
    S.resize((1800,800)).save('/tmp/w/enh_test.jpg')
