#!/usr/bin/env python3
# python3 gercek.py veri.json ust.png drone.mp4 cikti.mp4 [başlangıç sn]
# Gerçek Ürkmez çekimini günün havasına göre işler: kapalı gök, soluk renk, yağmur. 10 sn, müzikli.
import sys,json,subprocess as sp,os,numpy as np,imageio_ffmpeg
from PIL import Image,ImageDraw,ImageFilter
FF=imageio_ffmpeg.get_ffmpeg_exe();v=json.load(open(sys.argv[1]));D=os.path.dirname(os.path.abspath(__file__))
W,H,FPS,N=1080,1920,25,int(os.environ.get('KARE',250));UF=640  # UF: çekimde ufuk çizgisinin yeri
d=v['durum'];hiz=v['ruzgar']['hiz'];rg=np.random.default_rng(5)
A=dict(acik=(1,1,0,0),parcali=(.9,1,.0,0),bulutlu=(.5,.9,.95,0),yagmur=(.34,.74,1,1),firtina=(.24,.56,1,1.6),sis=(.3,1.02,.9,0),kar=(.3,.95,1,0))[d] # doygunluk, parlaklık, bulut, yağmur
gok={'bulutlu':((112,130,148),(214,222,229)),'yagmur':((66,80,96),(158,170,181)),'firtina':((34,42,56),(108,120,136)),'sis':((170,180,188),(214,220,224)),'kar':((140,156,172),(222,229,235))}.get(d)
def gurultu(w,h):
    o=np.zeros((h,w),np.float32)
    for k,a in ((3,1),(6,.55),(12,.3),(24,.16),(48,.09)):
        t=rg.random((max(2,k*h*2//w)+1,k)).astype(np.float32);t=np.concatenate([t,t[:,:2]],1)
        i=Image.fromarray((t*255).astype(np.uint8)).resize((int(w*(k+2)/k),h),Image.BICUBIC);o+=a*np.asarray(i,np.float32)[:,:w]/255
    o=(o-o.min())/(o.max()-o.min());return np.clip((o-.22)/.6,0,1)
if gok:
    n=gurultu(2160,UF+60);al,us=np.array(gok[0],np.float32),np.array(gok[1],np.float32);y=np.linspace(0,1,UF+60,dtype=np.float32)[:,None]
    n=np.clip(n*.75+y*.42,0,1)[...,None];bulut=al*(1-n)+us*n;bulut=np.concatenate([bulut,bulut],1)
    m=np.clip((UF-20-np.arange(UF+60))/90,0,1).astype(np.float32)[:,None,None]*A[2];puslu=np.exp(-np.abs(np.arange(H)-UF)/170.).astype(np.float32)[:,None,None]*(.55 if A[3] else .4)*1.0
yag=[]
if A[3]:  # üç derinlikte yağmur; döşeme dikişsiz döner
    e=np.tan(np.radians(4+min(hiz,60)*.32))
    for adet,uz,kal,op,hz in ((900,34,1,.30,46),(420,62,2,.34,70),(110,120,3,.30,104)):
        i=Image.new('L',(W,H));q=ImageDraw.Draw(i)
        for _ in range(int(adet*A[3])):
            x,yy=rg.random()*W,rg.random()*H
            for dx in (-W,0,W):
                for dy in (-H,0):q.line([(x+dx,yy+dy),(x+dx-uz*e,yy+dy+uz)],fill=int(255*op*(.5+rg.random()*.5)),width=kal)
        yag.append((np.asarray(i.filter(ImageFilter.GaussianBlur(.7)),np.float32)/255,hz,e))
ust=np.asarray(Image.open(sys.argv[2]).convert('RGBA'),np.float32);ua=ust[...,3:]/255;up=ust[...,:3]*ua;ua=1-ua
R=lambda:sp.Popen([FF,'-v','error','-ss',sys.argv[5] if len(sys.argv)>5 else '0','-t','10.2','-i',sys.argv[3],'-vf',f'scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps={FPS}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE)
g=R();c=sp.Popen([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',D+'/../muzik/hava.m4a','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-t','10','-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','9M','-bufsize','18M','-c:a','copy','-movflags','+faststart',sys.argv[4]],stdin=sp.PIPE)
L=np.array([.3,.59,.11],np.float32);ton=np.array([.95,1,1.07],np.float32) if gok else 1
son=None
for k in range(N):
    b=g.stdout.read(W*H*3)
    if len(b)<W*H*3:
        if son is None:sys.exit('DURDU: çekim okunamadı')
        b=son
    son=b;f=np.frombuffer(b,np.uint8).reshape(H,W,3).astype(np.float32)
    if A[0]<1:gri=(f@L)[...,None];f=gri+(f-gri)*A[0]
    if gok:
        f=(f*.78+118*.22)*A[1]*ton;s=int(k*(1+hiz*.05))%2160;h=UF+60
        f=f*(1-puslu)+us*puslu*.92+f*0;f[:h]=f[:h]*(1-m)+bulut[:,s:s+W]*m
    if yag:
        r=np.zeros((H,W),np.float32)
        for t,hz,e in yag:r+=np.roll(t,(k*hz%H,-int(k*hz*e)%W),(0,1))
        f+=(232-f)*np.minimum(r,.75)[...,None]
    if d=='firtina' and k%125 in (30,31,34,35):f=f+(255-f)*.38
    f=f*ua+up;c.stdin.write(np.clip(f,0,255).astype(np.uint8).tobytes())
c.stdin.close();g.kill();sys.exit(c.wait())
