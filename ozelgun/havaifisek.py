#!/usr/bin/env python3
# python3 havaifisek.py yazi.png cekim.mp4 muzik cikti.mp4 : drone çekimini geceye çevirir, havai fişek patlatır (10 sn)
import sys,os,subprocess as sp,numpy as np,imageio_ffmpeg
from PIL import Image,ImageFilter,ImageDraw
FF=imageio_ffmpeg.get_ffmpeg_exe();W,H,UF,DG=1080,1920,777,590;AD=int(os.environ.get('ADIM',1));F=np.float32;rg=np.random.default_rng(12)
ALTIN,KIR,MAV,YES,MOR,BEY=(255,196,84),(255,84,84),(96,176,255),(120,240,150),(214,130,255),(255,240,214)
# (patlama karesi, x, y, yarıçap, renk, ikinci renk) — müzikteki patlamalarla aynı anda
PAT=[(12,250,330,250,ALTIN,BEY),(38,840,300,270,KIR,ALTIN),(62,540,240,300,MAV,BEY),(88,190,640,190,MOR,BEY),(100,900,610,210,YES,ALTIN),(125,330,290,280,ALTIN,KIR),(138,800,330,290,MOR,MAV),(162,130,480,230,YES,BEY),(175,940,470,240,ALTIN,BEY),(188,540,230,330,KIR,BEY),(200,260,360,260,MAV,ALTIN),(207,830,340,270,ALTIN,MOR)]
fis=[]
for t0,x,y,R,a,b in PAT:
    n=150;u=rg.random(n)*2-1;t=rg.random(n)*6.283;s=np.sqrt(1-u*u);h=np.stack([s*np.cos(t),u],1)*(.86+.2*rg.random((n,1)));fis.append((t0,x,y,R,np.array(a,F),np.array(b,F),h,rg.random(n)))
yol=lambda s:1-np.exp(-s*.13)
def ciz(k):   # yarım çözünürlükte ışık katmanı (gök + denizdeki yansıma)
    im=Image.new('RGB',(W,UF+20));q=ImageDraw.Draw(im)
    for t0,x,y,R,a,b,h,f in fis:
        s=k-t0
        if -14<=s<0:
            for j in range(5):
                p=(s-j*.7+14)/14
                if p>0:Y=UF-20+(y-UF+20)*(1-(1-p)**2);X=x+(1-p)*24;c=tuple(int(v*(1-j*.18)) for v in(255,214,150));q.ellipse([X-3,Y-3,X+3,Y+3],fill=c)
        if 0<=s<46:
            par=min(1,1.35*np.exp(-s*.03))*np.clip((46-s)/14,0,1)
            for i in range(len(h)):
                if s>16 and f[i]<(s-16)/42:continue
                kir=par*(1 if s<18 else .45+.55*((k*7+i*13)%5>1));c=a if i%3 else b;P=[]
                for z in(0,3.5):
                    m=max(0,s-z);d=yol(m)*R;P.append((x+h[i,0]*d,y+h[i,1]*d+.055*m*m))
                q.line([P[1],P[0]],fill=tuple(int(v*kir) for v in c),width=4)
            if s<4:r=30+s*26;q.ellipse([x-r,y-r,x+r,y+r],fill=tuple(int(v*(1-s/4)) for v in(255,250,235)))
    tam=Image.new('RGB',(W,H));tam.paste(im,(0,0));t=tam.resize((W//4,H//4));g=np.asarray(t.filter(ImageFilter.GaussianBlur(5)).resize((W,H),2),F)*1.5+np.asarray(t.filter(ImageFilter.GaussianBlur(26)).resize((W,H),2),F)*2.2
    return np.asarray(tam.filter(ImageFilter.GaussianBlur(.8)),F)*1.4+g,g
yy=np.linspace(0,1,UF,dtype=F)[:,None,None];gok=np.array((7,12,38),F)*(1-yy)+np.array((38,48,96),F)*yy+np.array((46,26,30),F)*yy**5;gok=np.repeat(gok,W,1)
yl=[(int(rg.random()*W),int(rg.random()**1.4*640),rg.random()) for _ in range(150)]
u=np.asarray(Image.open(sys.argv[1]).convert('RGBA'),F);ua=u[...,3:]/255;up=u[...,:3]*ua;ua=1-ua
g=sp.Popen([FF,'-v','error','-i',sys.argv[2],'-vf',f'fps=25/{AD}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE)
c=sp.Popen([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',f'25/{AD}','-i','-','-i',sys.argv[3],'-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-t','10','-c:v','libx264','-preset','veryfast','-crf','19','-maxrate','9M','-bufsize','18M','-c:a','aac','-b:a','160k','-movflags','+faststart',sys.argv[4]],stdin=sp.PIPE)
for k in range(0,250,AD):
    b=g.stdout.read(W*H*3)
    if len(b)<W*H*3:sys.exit('DURDU: çekim eksik')
    f=np.frombuffer(b,np.uint8).reshape(H,W,3).astype(F);L=(f@np.array([.3,.59,.11],F))[...,None]
    t=np.ones((UF,W,1),F);t[DG:]=np.clip((L[DG:UF]-104)/26,0,1)*np.clip((UF-2-np.arange(DG,UF,dtype=F))/10,0,1)[:,None,None]
    deniz=np.clip((f[...,2:]-f[...,:1]-95)/50,0,1);deniz[:UF]=0
    is_=np.clip((L-186)/60,0,1)*(1-deniz);is_[:UF]=0   # açık renk evler gece ışığı olur
    gl=np.asarray(Image.fromarray((is_[...,0]*255).astype(np.uint8)).resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),2),F)[...,None]/255
    n=(L*.55+f*.45)*np.array([.13,.18,.34],F)+np.array([4,7,20],F)
    n+=is_*np.array([150,100,42],F)*.95+gl*np.array([255,160,70],F)*.8
    s=gok.copy()
    for x,y,z in yl:s[y,x]+=90+120*z*(.6+.4*np.sin(k*.15+z*40))
    n[:UF]=n[:UF]*(1-t)+s*t;e,h=ciz(k)
    e[UF:]=0;yan=h[UF-1::-1][:H-UF];m=min(len(yan),H-UF);dk=(np.sin(np.arange(m)*.55+k*.35)*3).astype(int)
    n[UF:UF+m]+=yan[np.arange(m)[:,None],(np.arange(W)[None]+dk[:,None])%W]*deniz[UF:UF+m]*.5
    e[DG:UF]*=.25+.75*t[DG:];n+=e;n+=h.mean((0,1))*.35*np.clip(L/160,0,1)   # patlama ışığı evlere vurur
    n=np.clip(n,0,255)*ua+up;c.stdin.write(np.clip(n,0,255).astype(np.uint8).tobytes())
c.stdin.close();g.kill();sys.exit(c.wait())
