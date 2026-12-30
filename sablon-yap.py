# Örnek tasarımdan değişen yazıları silip boş şablon üretir
import sys,numpy as np
from PIL import Image
im=np.array(Image.open(sys.argv[1]).convert('RGB')).astype(float)
def sil(x0,x1,y0,y1):
    L=np.median(im[y0:y1,x0-6:x0],axis=1);R=np.median(im[y0:y1,x1:x1+6],axis=1)
    k=np.ones(9)/9
    f=lambda a:np.stack([np.convolve(np.pad(a[:,c],4,mode='edge'),k,'valid') for c in range(3)],1)
    L,R=f(L),f(R);t=np.linspace(0,1,x1-x0)[None,:,None]
    n=np.random.default_rng(1).normal(0,.8,(y1-y0,x1-x0,1))
    im[y0:y1,x0:x1]=L[:,None]*(1-t)+R[:,None]*t+n
sil(380,848,616,868); sil(248,700,1168,1265); sil(248,700,1335,1385); sil(218,620,1568,1640); sil(133,184,1574,1636)
Image.fromarray(im.clip(0,255).astype('uint8')).resize((1080,1920),Image.LANCZOS).save(sys.argv[2])
