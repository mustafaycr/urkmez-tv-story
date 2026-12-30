#!/usr/bin/env python3
# python3 gercek.py veri.json ust.png cekim.mp4 cikti.mp4
# Gerçek Ürkmez drone çekimini günün havasına göre işler (10 sn, müzikli). ADIM=25 ile hızlı deneme yapılır.
import sys,json,subprocess as sp,os,numpy as np,imageio_ffmpeg
from PIL import Image,ImageDraw,ImageFilter
FF=imageio_ffmpeg.get_ffmpeg_exe();v=json.load(open(sys.argv[1]));K=os.path.dirname(os.path.abspath(__file__))
W,H,FPS=1080,1920,25;AD=int(os.environ.get('ADIM',1));UF,DG=777,590 # ufuk çizgisi ve dağların başladığı yer
d=v['durum'];hiz=v['ruzgar']['hiz'];sv=sum(hiz>=x for x in (12,20,29,39,62));rg=np.random.default_rng(5);F=np.float32
sat,par=dict(acik=(.92,1),parcali=(.88,.98),bulutlu=(.5,.88),yagmur=(.36,.72),firtina=(.26,.54),sis=(.3,.98),kar=(.28,.98))[d]
gok=dict(bulutlu=((112,130,148),(214,222,229)),yagmur=((66,80,96),(158,170,181)),firtina=((30,38,52),(108,120,136)),sis=((150,161,170),(205,212,217)),kar=((122,138,155),(214,222,229))).get(d)
def gurultu(w,h,kont=(.22,.6)):   # yatayda dikişsiz bulut dokusu
    o=np.zeros((h,w),F)
    for k,a in ((3,1),(6,.55),(12,.3),(24,.16),(48,.09)):
        t=rg.random((max(2,k*h*2//w)+1,k)).astype(F);t=np.concatenate([t[:,-2:],t,t[:,:2]],1);b=w//k
        i=Image.fromarray((t*255).astype(np.uint8)).resize((b*(k+4),h),Image.BICUBIC);o+=a*np.asarray(i,F)[:,2*b:2*b+w]/255
    o=(o-o.min())/(o.max()-o.min());return np.clip((o-kont[0])/kont[1],0,1)
yy=np.arange(H,dtype=F)[:,None,None];yatay=lambda a:np.concatenate([a,a[:,:W]],1)
if gok:
    al,us=np.array(gok[0],F),np.array(gok[1],F);n=gurultu(2160,UF);n=np.clip(n*.75+np.linspace(0,1,UF,dtype=F)[:,None]*.42,0,1)[...,None]
    bulut=yatay(al*(1-n)+us*n);pus=np.exp(-np.abs(yy-UF)/170)*dict(bulutlu=.35,yagmur=.5,firtina=.5,sis=0,kar=.5)[d]
if d=='parcali':
    n=gurultu(2160,UF,(.4,.3))[...,None]*np.clip(np.linspace(.35,1.6,UF,dtype=F),0,1)[:,None,None];bulut=yatay(np.concatenate([n*.93,226+29*gurultu(2160,UF)[...,None]],2))
if d=='sis':sisd=yatay(gurultu(2160,H,(.1,.8))[...,None]);sisy=np.clip(1-np.abs(yy-UF-60)/900,.25,1)
if d in('acik','parcali'):   # güneş parıltısı
    a,b=np.meshgrid(np.arange(W,dtype=F),np.arange(H,dtype=F));r=np.hypot(a-900,b-420);isik=(np.exp(-(r/310)**2)*.55+np.exp(-(r/70)**6)*.97)[...,None][:1100]*(1 if d=='acik' else .8)
eg=np.tan(np.radians(4+min(hiz,60)*.32));kat=[]
def doseme(ciz,blur):
    i=Image.new('L',(W,H));ciz(ImageDraw.Draw(i));return np.asarray(i.filter(ImageFilter.GaussianBlur(blur)),F)/255
def cizgi(ad,uz,kal,op):
    def c(q):
        for _ in range(ad):
            x,y=rg.random()*W,rg.random()*H;r=int(255*op*(.5+rg.random()*.5))
            for dx in(-W,0,W):
                for dy in(-H,0):q.line([(x+dx,y+dy),(x+dx-uz*eg,y+dy+uz)],fill=r,width=kal)
    return c
def tane(ad,y0,y1,op):
    def c(q):
        for _ in range(ad):
            x,y,r=rg.random()*W,rg.random()*H,y0+rg.random()*(y1-y0)
            for dx in(-W,0,W):
                for dy in(-H,0,H):q.ellipse([x+dx-r,y+dy-r,x+dx+r,y+dy+r],fill=int(255*op))
    return c
if d in('yagmur','firtina'):
    c=1.6 if d=='firtina' else 1;kat=[(doseme(cizgi(int(a*c),u,k,o),.7),h) for a,u,k,o,h in((900,34,1,.3,46),(420,62,2,.34,70),(110,120,3,.3,104))]
if d=='kar':eg=.12+sv*.16;kat=[(doseme(tane(a,r0,r1,o),b),h) for a,r0,r1,o,b,h in((520,1.5,3,.75,.8,4),(190,3,6,.85,1.2,7),(36,9,15,.6,4,12))]
# --- mercekteki damlalar: teker teker belirir, bazıları süzülür; yazıların üstüne düşmez
dam=[]
if d in('yagmur','firtina'):
    alan=[(670,340,1045,690)]*4+[(35,745,1045,1080)]*6+[(35,1835,1045,1885)]*2
    for i in range(34 if d=='firtina' else 26):
        x0,y0,x1,y1=alan[i%len(alan)];r=float(rg.choice([9,13,18,24,32],p=[.3,.27,.2,.15,.08]));x,y=x0+rg.random()*(x1-x0),y0+rg.random()*(y1-y0)
        kay=r>=18 and 330<y<900 and rg.random()<.6;dam.append(dict(x=x,y=y,r=r,t=4+i*(6.2 if d=='firtina' else 8),son=min(1090 if y>700 else 700,y+260) if kay else y,b=35+rg.random()*60,o=1+rg.random()*.25))
def damla(f,k,z):
    for a in dam:
        s=k-a['t']
        if s<0:continue
        y=a['y'];r=a['r']*min(1,.55+s*.12)
        if a['son']>y and s>a['b']:y=min(a['son'],y+.05*(s-a['b'])**1.75)
        ry=r*a['o']*(1.18 if a['y']<y<a['son'] else 1);n=int(max(r,ry)+4);cx,cy=int(a['x']),int(y)
        if cx-n<0 or cx+n>=W or cy-n<0 or cy+n>=H:continue
        Y,X=np.mgrid[-n:n+1,-n:n+1].astype(F);q=np.sqrt((X/r)**2+(Y/ry)**2);m=np.clip((1-q)*r/1.6,0,1)[...,None]
        sx=np.clip(cx-X*2.6,0,W-1).astype(int);sy=np.clip(cy-Y*2.6,0,H-1).astype(int)   # mercek gibi ters görüntü
        i=z[sy,sx]*(1.12-.5*np.clip(q,0,1)**4)[...,None]+18*(Y/ry)[...,None]
        i+=np.exp(-(((X+r*.35)/(r*.22))**2+((Y+ry*.42)/(ry*.17))**2))[...,None]*170
        p=f[cy-n:cy+n+1,cx-n:cx+n+1];g=np.clip(1-np.abs(q-1.02)*r/4,0,1)[...,None]*.22;p*=1-g*(1-m);p[:]=p*(1-m)+np.clip(i,0,255)*m
# --- rüzgâr: akan ışık çizgileri; kuvvetlide yaprak uçar, görüntü hafif sarsılır
S=2;ruz=[]
def egri(L0):
    t=np.linspace(0,1,60);x=t*L0;y=10*np.sin(t*5);a=np.linspace(np.pi/2,-np.pi*1.45,46);R=np.linspace(34,15,46)
    return np.concatenate([np.stack([x,y],1),np.stack([L0+R*np.cos(a),y[-1]-34+R*np.sin(a)],1)])
for i,(x,y,L0) in enumerate([(70,905,300),(420,1010,280),(120,1075,330),(610,850,230),(60,790,210),(640,1085,260)][:sv+1 if sv else 1]):ruz.append((egri(L0)+[x,y],i*21%62))
def ruzgar(f,k):
    P=62.5 if sv<3 else 41.67;im=Image.new('L',(W//1,460));q=ImageDraw.Draw(im)
    for e,o in ruz:
        t=((k+o)%P)/P*1.6;n=len(e);a,b=int(max(0,t-.6)*n),int(min(1,t)*n)
        for j in range(a,b-1):q.line([(e[j][0],e[j][1]-700),(e[j+1][0],e[j+1][1]-700)],fill=int((215 if sv else 120)*min(1,(j-a+4)/22)),width=7)
    m=np.asarray(im.filter(ImageFilter.GaussianBlur(1.3)),F)[...,None]/255;f[700:1160]+=(255-f[700:1160])*m
yap=[(rg.random()*1300,760+rg.random()*330,rg.random()*6.28,12+rg.random()*12,rg.random()) for _ in range({3:7,4:15,5:24}.get(sv,0))]
def yaprak(f,k):
    if not yap:return
    im=Image.new('RGBA',(W,1160));q=ImageDraw.Draw(im)
    for x,y,a,b,c in yap:
        X=(x+k*(10+hiz*.22+c*6))%1300-100;Y=y+38*np.sin(k*.09+a*3)+14*np.sin(k*.23+a);A=a+k*.21;h=np.cos(k*.17+a)*.55
        p=[(X+b*np.cos(A+u)*(1 if j%2==0 else h),Y+b*np.sin(A+u)*(1 if j%2==0 else h)) for j,u in enumerate((0,1.57,3.14,4.71))]
        q.polygon(p,fill=((124,92,48),(98,110,52),(150,112,58))[int(c*3)]+(235,))
    i=np.asarray(im.filter(ImageFilter.GaussianBlur(.8)),F);m=i[...,3:]/255;f[:1160]=f[:1160]*(1-m)+i[...,:3]*m
def simsek(s0,x,y1):
    r=np.random.default_rng(s0);im=Image.new('L',(W,UF));q=ImageDraw.Draw(im)
    def kol(x,y,y1,w):
        while y<y1:
            nx,ny=x+r.normal(0,24),y+14+r.random()*26;q.line([(x,y),(nx,ny)],fill=255,width=w);x,y=nx,ny
            if w>3 and r.random()<.16:kol(x,y,y+70+r.random()*150,2)
    kol(x,300,y1,6);a=np.asarray(im,F)/255;b=np.asarray(im.filter(ImageFilter.GaussianBlur(16)),F)/255;return np.clip(a+b*2.2,0,1)[...,None]
if d=='firtina':sim=[(44,simsek(11,800,UF-6)),(128,simsek(4,640,UF-20)),(205,simsek(23,900,UF-8))]
ust=np.asarray(Image.open(sys.argv[2]).convert('RGBA'),F);ua=ust[...,3:]/255;up=ust[...,:3]*ua;ua=1-ua
g=sp.Popen([FF,'-v','error','-i',sys.argv[3],'-vf',f'fps={FPS}/{AD}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE)
c=sp.Popen([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',f'{FPS}/{AD}','-i','-','-i',K+'/../muzik/hava.m4a','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-t','10','-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','9M','-bufsize','18M','-c:a','copy','-movflags','+faststart',sys.argv[4]],stdin=sp.PIPE)
Lk=np.array([.3,.59,.11],F);ton=np.array([.95,1,1.07],F) if gok else 1
for k in range(0,250,AD):
    b=g.stdout.read(W*H*3)
    if len(b)<W*H*3:c.stdin.close();sys.exit('DURDU: çekim eksik okundu')
    f=np.frombuffer(b,np.uint8).reshape(H,W,3).astype(F);gri=(f@Lk)[...,None]
    if d!='acik':   # gökyüzü maskesi: dağların üstü tamamen gök, dağ hizasında yalnız açık renkli yerler
        t=np.clip((gri[DG:UF]-104)/26,0,1)*np.clip((UF-2-yy[DG:UF])/10,0,1);s=int(k*(1+hiz*.05))%2160
    f=gri+(f-gri)*sat
    if d=='parcali':
        q=bulut[:,s:s+W];m=q[...,:1].copy();m[DG:]*=t;f[:UF]=f[:UF]*(1-m)+q[...,1:]*m
    if gok:
        f=(f*.8+116*.2)*par*ton
        if d=='kar':w=np.clip((gri[UF:]-70)/120,0,1)*.62;f[UF:]=f[UF:]*(1-w)+238*w
        f=f*(1-pus)+us*pus*.92;m=np.ones((UF,1,1),F)*np.ones((1,W,1),F);m[DG:]=t;f[:UF]=f[:UF]*(1-m)+bulut[:,s:s+W]*m
    if d=='sis':m=np.clip(sisy*(.5+.62*sisd[:,(s:=int(k*2.2)%2160):s+W]),0,.93);f=f*(1-m)+us*m
    for ti,hz in kat:
        if d=='kar':hz*=1;f+=(250-f)*np.roll(ti,(k*hz%H,int(k*hz*eg+14*np.sin(k*.05+hz))%W),(0,1))[...,None]
        else:f+=(232-f)*np.minimum(np.roll(ti,(k*hz%H,-int(k*hz*eg)%W),(0,1)),.75)[...,None]
    if d=='firtina':
        for t0,z in sim:
            p={0:1,1:.9,2:.25,3:.8,4:.7,5:.45,6:.25,7:.1}.get(k-t0,0)
            if p:f+=(255-f)*.3*p;f[:UF]+=(255-f[:UF])*z*p
    if sv:ruzgar(f,k)
    yaprak(f,k)
    if sv>=4:f=np.roll(f,(int(2.5*np.sin(k*.9)),int(3.5*np.sin(k*.63))),(0,1))
    f=np.clip(f,0,255);z=f*.82 if dam else 0;f=f*ua+up;damla(f,k,z)
    if d in('acik','parcali'):f[:1100]+=(np.array([255,240,190],F)-f[:1100])*np.clip(isik*(1+.07*np.sin(k*.1)),0,.97)
    c.stdin.write(np.clip(f,0,255).astype(np.uint8).tobytes())
c.stdin.close();g.kill();sys.exit(c.wait())
