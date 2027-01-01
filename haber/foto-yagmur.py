# python3 haber/foto-yagmur.py foto.png ust.png cikti.mp4 [muzik.m4a]  fotoğrafın üstüne hareketli yağmur koyar, 13 sn. --yagmursuz eklenirse yağmur yerine yavaş yaklaşma
import numpy as np,subprocess as sp,imageio_ffmpeg,sys
from PIL import Image,ImageDraw,ImageFilter
Y='--yagmursuz' not in sys.argv;sys.argv=[x for x in sys.argv if x!='--yagmursuz'];MZ=sys.argv[4] if len(sys.argv)>4 else __file__.rsplit('/',1)[0]+'/../muzik/haber-'+('uyari' if Y else 'haber')+'.m4a'
FF=imageio_ffmpeg.get_ffmpeg_exe();W,H,N=1080,1920,390;F=np.float32;r=np.random.default_rng(3)
f=Image.open(sys.argv[1]).convert('RGB');s=max(W/f.width,H/f.height);f=f.resize((round(f.width*s),round(f.height*s)),Image.LANCZOS).crop((0,0,W,H));b=np.asarray(f,F)
u=np.asarray(Image.open(sys.argv[2]).convert('RGBA'),F);a=u[...,3:]/255;up=u[...,:3]*a;a=1-a;K=[]
for n,L,w,o,h in((500,40,1,.22,64),(220,80,2,.26,96),(50,150,3,.22,160)):
    i=Image.new('L',(W,H));q=ImageDraw.Draw(i)
    for _ in range(n):
        x,y=r.random()*W,r.random()*H
        for dx in(-W,0,W):
            for dy in(-H,0):q.line([(x+dx,y+dy),(x+dx-L*.12,y+dy+L)],fill=int(255*o*(.5+r.random()*.5)),width=w)
    K.append((np.asarray(i.filter(ImageFilter.GaussianBlur(.8)),F)/255,h))
c=sp.Popen([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',MZ,'-t','13','-af','afade=t=out:st=12:d=1','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','10M','-bufsize','18M','-c:a','aac','-b:a','160k','-ar','48000','-movflags','+faststart',sys.argv[3]],stdin=sp.PIPE)
for k in range(N):
    if Y:z=b.copy()
    else:
        m=.03*k/N;z=np.asarray(f.resize((W,H),Image.BICUBIC,box=(W*m,H*m,W*(1-m),H*(1-m))),F)
    for t,h in(K if Y else ()):z+=(225-z)*np.roll(t,(k*h%H,-int(k*h*.12)%W),(0,1))[...,None]
    c.stdin.write(np.clip(z*a+up,0,255).astype(np.uint8).tobytes())
c.stdin.close();sys.exit(c.wait())
