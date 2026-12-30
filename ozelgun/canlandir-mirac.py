import sys,os,subprocess as sp,numpy as np,imageio_ffmpeg
from PIL import Image,ImageFilter,ImageDraw
W,H=1080,1920;F=np.float32;S=1080/941;rg=np.random.default_rng(4);A=lambda *v:np.array(v,F)
im=Image.open('kaynak/mirac.png').convert('RGB');print(im.size);B=np.asarray(im.resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,45,2)),F)
lg=Image.open('/home/user/urkmez-tv-story/hava/logo-beyaz.png').convert('RGBA');lg=lg.crop(lg.getbbox());LW=370;lg=lg.resize((LW,int(lg.height*LW/lg.width)),Image.LANCZOS);LK=Image.new('RGBA',(W,H));LK.paste(lg,((W-LW)//2,int(1572*S)-lg.height));LK=np.asarray(LK,F);GA=np.asarray(Image.fromarray(LK[...,3].astype(np.uint8)).filter(ImageFilter.GaussianBlur(9)),F)[...,None]/255*.55;LA=LK[...,3:]/255;LP=LK[...,:3]*LA
yy,xx=np.mgrid[0:H,0:W].astype(F)
# deniz maskesi (logo hariç)
m=Image.new('L',(W,H));d=ImageDraw.Draw(m);d.polygon([(x*S,y*S) for x,y in((-20,1350),(560,1350),(700,1372),(860,1388),(700,1408),(420,1452),(180,1500),(-20,1528))],fill=255)
m=m.filter(ImageFilter.GaussianBlur(9));q=Image.new('L',(W,H),255);MD=np.asarray(m,F)/255*np.asarray(q.filter(ImageFilter.GaussianBlur(10)),F)/255
y0,y1=int(1340*S),int(1540*S);D=B[y0:y1];Yb,Xb=yy[y0:y1],xx[y0:y1];MM=MD[y0:y1];der=(Yb-y0)/(y1-y0)
FN=[(219*S,185*S,75*S,0),(116*S,385*S,88*S,2.1)]
HL=[np.exp(-((xx-x)**2+((yy-y)*.85)**2)/(r*1.5)**2)[...,None] for x,y,r,_ in FN];IC=[np.exp(-((xx-x)**2+((yy-y)*.75)**2)/(r*.62)**2)[...,None]*np.clip((B.mean(2,keepdims=True)-95)/110,0,1) for x,y,r,_ in FN]
sic=np.clip((B[...,0]-215)/40,0,1)*(yy>1295*S)*(yy<1350*S)*(xx>560*S);sic=sic[...,None]
yl=[(int(x),int(y),z) for x,y,z in zip(rg.uniform(250*S,900*S,400),rg.uniform(60*S,720*S,400),rg.random(400))]
yl=[(x,y,z) for x,y,z in yl if B[y-14:y+15,max(0,x-14):x+15].std(axis=(0,1)).max()<3.2 and 9<x<W-9][:46]
g=np.mgrid[-4:5,-4:5];cp=(np.exp(-(g**2).sum(0)/1.1)+.18*np.exp(-(g**2).sum(0)/7))[...,None]
TZ=rg.random((46,4))
def ornek(X,Y):
    x0=np.clip(X.astype(int),0,W-2);y_=np.clip(Y.astype(int),0,D.shape[0]-2);a=(X-x0).clip(0,1)[...,None];b=(Y-y_).clip(0,1)[...,None]
    return (D[y_,x0]*(1-a)+D[y_,x0+1]*a)*(1-b)+(D[y_+1,x0]*(1-a)+D[y_+1,x0+1]*a)*b
def kare(k):
    w=2*np.pi*k/250;n=B.copy()
    amp=(1.2+7*der)*MM;dx=amp*(np.sin(Yb*.16/(1+der)+5*w)+.6*np.sin(Xb*.017+Yb*.09-4*w));dy=(.8+3.4*der)*MM*np.sin(Yb*.13/(1+der)+Xb*.012+6*w)
    s=ornek(Xb+dx,Yb-y0+dy);par=np.sin(Yb*.27/(1+der*1.1)+np.sin(Xb*.03+3*w)*2+7*w)*np.sin(Xb*.06+Yb*.2-4*w)
    s=s+(np.clip(par,0,1)*MM*np.clip(s.mean(2)/110,0,1))[...,None]*A(34,19,13);n[y0:y1]=s
    for (x,y,r,f),h,i in zip(FN,HL,IC):
        t=.55*np.sin(3*w+f)+.3*np.sin(7*w+f*2)+.15*np.sin(13*w+f);n+=h*(13+13*t)*A(1.15,.72,.32)+i*(20*t)*A(1.1,.85,.45)
    n+=sic*(18*np.sin(6*w+xx[...,None]*.05))
    for x,y,z in yl:n[y-4:y+5,x-4:x+5]+=cp*(25+120*z)*(.5+.5*np.sin((2+int(z*5))*w+z*40))*A(1,.96,.88)
    for a,b,c,e in TZ:   # fenerlerden süzülen ışık tozu
        u=(b+k/250)%1;x=int((70+230*a+18*np.sin(2*w+e*6))*S);y=int((520-430*u)*S);v=np.sin(np.pi*u)*(.4+.6*c)*(.6+.4*np.sin(5*w+e*9))
        if 5<x<W-5 and 5<y:n[y-4:y+5,x-4:x+5]+=cp*85*v*A(1.1,.8,.4)
    n=n*(1-GA);n=n*(1-LA)+LP
    return np.clip(n,0,255).astype(np.uint8)
c=sp.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','25','-i','-','-i','../muzik/kandil.m4a','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-t','10','-c:v','libx264','-preset','veryfast','-crf','17','-maxrate','10M','-bufsize','20M','-c:a','aac','-b:a','160k','-movflags','+faststart','hazir/mirac-2027.mp4'],stdin=sp.PIPE)
from multiprocessing import Pool
with Pool(4) as h:
    for f in h.imap(kare,range(250)):c.stdin.write(f.tobytes())
c.stdin.close();sys.exit(c.wait())
