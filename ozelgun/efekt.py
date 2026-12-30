#!/usr/bin/env python3
# python3 efekt.py AD yazi.png cekim.mp4 muzik cikti.mp4 : drone çekimini özel güne göre renklendirir, canlandırır (10 sn). ADIM=n hızlı deneme
import sys,os,subprocess as sp,numpy as np,imageio_ffmpeg
from PIL import Image,ImageFilter,ImageDraw
ad,yz,cek,muz,cik=sys.argv[1:6];FF=imageio_ffmpeg.get_ffmpeg_exe();W,H,UF,DG=1080,1920,777,590;AD=int(os.environ.get('ADIM',1));F=np.float32;rg=np.random.default_rng(7);A=lambda *v:np.array(v,F)
GECE=ad in('mirac','berat','ramazan','kadir')
def gecis(*d):   # dikey gök geçişi: (yer,renk)...
    y=np.linspace(0,1,UF);return np.repeat(np.stack([np.interp(y,[a for a,_ in d],[c[i] for _,c in d]) for i in range(3)],1)[:,None].astype(F),W,1)
GOK={'mirac':gecis((0,(16,8,46)),(.6,(52,30,108)),(1,(118,74,140))),'berat':gecis((0,(5,12,40)),(.6,(20,42,96)),(1,(66,92,150))),'ramazan':gecis((0,(4,18,44)),(.55,(14,58,92)),(.85,(96,86,104)),(1,(214,128,74))),
 'kadir':gecis((0,(2,22,34)),(.6,(6,66,76)),(1,(60,122,116))),'sevgililer':gecis((0,(70,40,112)),(.45,(196,82,132)),(.8,(255,146,120)),(1,(255,206,140))),'kadinlar':gecis((0,(98,62,158)),(.5,(170,122,206)),(1,(250,206,214))),
 'canakkale':gecis((0,(16,18,28)),(.6,(48,42,54)),(1,(132,66,58)))}.get(ad)
yy,xx=np.mgrid[0:UF,0:W].astype(F)
def gur(n,kat=6):
    o=0
    for i in range(kat):
        q=2**i;o=o+np.asarray(Image.fromarray(rg.random((3*q,4*q)).astype(F)).resize((W,UF),Image.BICUBIC),F)/2**i*(1 if i else .6)
    return (o-o.min())/(o.max()-o.min())
if GOK is not None and not GECE:
    b=gur(1);b=np.clip((b-.5)*2.6,0,1)[...,None]*np.clip(yy/UF,.2,1)[...,None];GOK=GOK*(1-b*.4)+b*.4*(A(70,58,66) if ad=='canakkale' else A(255,214,206))
# hafif parlamalar (gök)
isik=np.zeros((UF,W,3),F);tamay=None
if ad=='berat':
    x,y,R=845,420,118;r=np.hypot(xx-x,yy-y);dk=np.clip((R-r)/2.5,0,1);leke=gur(2);tamay=(dk[...,None],A(250,246,228)*(.72+.3*(1-np.clip((leke-.45)*2.2,0,1)*.62))[...,None]*(.86+.14*np.sqrt(np.clip(1-(r/R)**2,0,1)))[...,None])
    isik+=(np.exp(-(r/230)**2)*70+np.exp(-(r/520)**2)*46)[...,None]*A(.8,.9,1.1)
if ad=='ramazan':
    x,y,R=880,300,92;r=np.hypot(xx-x,yy-y);r2=np.hypot(xx-x+38,yy-y+14);dk=np.clip((R-r)/2,0,1)*np.clip((r2-R*.93)/2.5,0,1);tamay=(dk[...,None],np.ones((UF,W,3),F)*A(255,240,200));isik+=(np.exp(-(r/210)**2)*52)[...,None]*A(1.1,.95,.7)
if ad in('mirac','kadir'):   # yukarıdan inen ışık huzmesi + samanyolu
    cx=850;g=60+yy*.16;isik+=(np.exp(-((xx-cx)/g)**2)*(1-.45*yy/UF)*(105 if ad=='mirac' else 90))[...,None]*(A(1,.86,.62) if ad=='mirac' else A(.9,1,.72))
    g=60+yy*.5;isik+=(np.exp(-((xx-cx)/g)**2)*46)[...,None]*A(1,.9,.75)
    m=np.exp(-((xx-1080+yy*1.1-120)/190)**2)*gur(3);isik+=(m*70)[...,None]*A(.9,.8,1.1)
if ad=='sevgililer':r=np.hypot(xx-790,(yy-700)*1.05);isik+=(np.exp(-(r/60)**6)*130+np.exp(-(r/240)**2)*80)[...,None]*A(1,.85,.5)
if ad=='kadinlar':r=np.hypot(xx-880,yy-560);isik+=(np.exp(-(r/330)**2)*70)[...,None]*A(1,.85,.7)
yl=[(int(rg.random()*W),int(rg.random()**1.3*690),rg.random(),rg.random()<.12) for _ in range(330 if ad in('mirac','kadir') else 190)] if GECE else []
# --- parçacık resimleri (24 dönüş) ---
def resim(cz,w,h):
    im=Image.new('RGBA',(w*4,h*4));cz(ImageDraw.Draw(im),w*4,h*4);o=[]
    for i in range(24):
        a=i/24*2*np.pi;k=max(.22,abs(np.cos(a)));o.append(im.resize((max(3,int(w*k)),h),Image.LANCZOS).rotate(i*15,Image.BICUBIC,expand=True))
    return o
def kalp(renk,b):
    t=np.linspace(0,6.283,80);X=16*np.sin(t)**3;Y=-(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t));im=Image.new('RGBA',(b*4,b*4));d=ImageDraw.Draw(im);d.polygon([(b*2+x*b*.118,b*1.9+y*b*.118) for x,y in zip(X,Y)],fill=renk+(235,));d.ellipse([b*1.05,b*.95,b*1.6,b*1.4],fill=(255,255,255,110));return im.resize((b,b),Image.LANCZOS)
SP=[];P=[]
if ad=='bayram':
    for c in((255,92,92),(255,200,60),(70,190,255),(110,214,120),(255,140,200),(255,255,255)):
        SP.append(resim(lambda d,w,h:d.rounded_rectangle([0,0,w-1,h-1],8,fill=c+(245,)),15,26));SP.append(resim(lambda d,w,h:d.ellipse([0,0,w-1,h-1],fill=c+(245,)),17,17))
        def sek(d,w,h):   # kâğıtlı şeker
            m=h//2;d.polygon([(0,m-34),(0,m+34),(w*.3,m)],fill=c+(255,));d.polygon([(w-1,m-34),(w-1,m+34),(w*.7,m)],fill=c+(255,));d.ellipse([w*.2,m-h*.42,w*.8,m+h*.42],fill=c+(255,));d.arc([w*.3,m-h*.3,w*.7,m+h*.3],200,290,fill=(255,255,255,230),width=9)
        SP.append(resim(sek,62,36))
    for i in range(120):
        j=int(rg.integers(6))*3+(2 if i%9==0 else int(rg.integers(2)));P.append((j,rg.random()*W,rg.random()*2100,4+rg.random()*4.5,rg.random()*6.28,10+rg.random()*34,rg.random()*.7+.35,1))
if ad=='kadinlar':
    for c in((255,214,64),(255,190,220),(214,160,246),(255,255,255)):
        SP.append(resim(lambda d,w,h:(d.ellipse([w*.12,0,w*.88,h*.72],fill=c+(238,)),d.polygon([(w*.16,h*.5),(w*.84,h*.5),(w*.5,h-1)],fill=c+(238,))),22,32))
    for i in range(64):P.append((int(rg.integers(4)),rg.random()*W,rg.random()*2100,2.6+rg.random()*2.8,rg.random()*6.28,24+rg.random()*46,.15+rg.random()*.22,1))
if ad=='canakkale':
    SP=[resim(lambda d,w,h:d.ellipse([w*.05,0,w*.95,h-1],fill=(178,20,30,230)),20,28)]
    for i in range(22):P.append((0,rg.random()*W,rg.random()*2100,2+rg.random()*1.8,rg.random()*6.28,24+rg.random()*36,.12+rg.random()*.12,1))
KP=[(kalp(c,b),rg.random()*W,rg.random()*2100,2.2+rg.random()*3.2,rg.random()*6.28,14+rg.random()*30) for _ in range(7) for c,b in(((255,70,104),int(26+rg.random()*52)),((255,150,178),int(20+rg.random()*36)),((255,236,240),int(16+rg.random()*28)),((226,30,72),int(24+rg.random()*44)))] if ad=='sevgililer' else []
def fener(b,renk):   # ramazan feneri
    w,h=b*4,int(b*1.75)*4;im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);al=(222,170,70,255);ko=(150,98,30,255);m=w/2
    d.ellipse([m-w*.07,0,m+w*.07,h*.075],outline=al,width=w//40);d.polygon([(m,h*.06),(m-w*.3,h*.24),(m+w*.3,h*.24)],fill=al);d.rectangle([m-w*.36,h*.24,m+w*.36,h*.275],fill=ko)
    d.polygon([(m-w*.32,h*.275),(m+w*.32,h*.275),(m+w*.43,h*.5),(m+w*.3,h*.78),(m-w*.3,h*.78),(m-w*.43,h*.5)],fill=renk+(255,))
    g=Image.new('RGBA',(w,h));ImageDraw.Draw(g).ellipse([m-w*.24,h*.34,m+w*.24,h*.74],fill=(255,250,205,255));im.alpha_composite(g.filter(ImageFilter.GaussianBlur(w*.07)));d=ImageDraw.Draw(im)
    for u in(-1,-.33,.33,1):d.line([(m+u*w*.32,h*.275),(m+u*w*.43,h*.5),(m+u*w*.3,h*.78)],fill=al,width=w//36)
    d.line([(m-w*.43,h*.5),(m+w*.43,h*.5)],fill=al,width=w//40);d.rectangle([m-w*.34,h*.78,m+w*.34,h*.815],fill=ko);d.polygon([(m-w*.28,h*.815),(m+w*.28,h*.815),(m+w*.1,h*.9),(m-w*.1,h*.9)],fill=al);d.ellipse([m-w*.05,h*.9,m+w*.05,h*.97],fill=al)
    return im.resize((w//4,h//4),Image.LANCZOS)
FN=[(fener(104,(255,176,62)),985,560,0),(fener(80,(255,120,74)),760,470,1.7),(fener(66,(120,210,190)),655,150,3.1)] if ad=='ramazan' else []
def bayrak(G=300):   # Türk Bayrağı Kanunu ölçüleri
    s=4;g=G*s;im=Image.new('RGB',(int(1.5*g),g),(227,10,23));d=ImageDraw.Draw(im);c=lambda x,r,f:d.ellipse([(x-r)*g,(.5-r)*g,(x+r)*g,(.5+r)*g],fill=f)
    c(.5,.25,'white');c(.5625,.2,(227,10,23));X=.3625+1/3+.125;q=[]
    for i in range(10):
        r=.125*(1 if i%2==0 else .381966);a=np.pi+i*np.pi/5;q.append(((X+r*np.cos(a))*g,(.5+r*np.sin(a))*g))
    d.polygon(q,fill='white');return np.asarray(im.resize((int(1.5*G),G),Image.LANCZOS),F)
BY=bayrak(330) if ad=='canakkale' else None
def bayrak_ciz(n,k,x0=292,y0=816):
    h,w=BY.shape[:2];X=np.arange(w);u=X/w;ph=X*.021-k*.16;dy=u*17*np.sin(ph);dg=u*17*.021*np.cos(ph);Hh=h+44;Y=np.arange(Hh)[:,None]-22-dy[None];a=np.clip(Y+1,0,1)*np.clip(h-Y,0,1);yi=np.clip(Y,0,h-1.01);i0=yi.astype(int);fr=(yi-i0)[...,None];c=BY[i0,X[None]]*(1-fr)+BY[i0+1,X[None]]*fr
    c=c*(1+dg[None,:,None]*1.25);d=n[y0-22:y0-22+Hh,x0:x0+w];d[:]=d*(1-a[...,None])+np.clip(c,0,255)*a[...,None]
    d=n[y0-34:y0+h+150,x0-13:x0-3];d[:]=A(198,200,208)*(1-np.abs(np.linspace(-1,.8,10))[None,:,None]*.45);yyy,xxx=np.mgrid[-12:13,-12:13];a=np.clip(11.5-np.hypot(yyy,xxx),0,1)[...,None];d=n[y0-54:y0-29,x0-20:x0+5];d[:]=d*(1-a)+A(226,190,96)*a
def huz(k):   # ışık tanecikleri
    im=Image.new('RGB',(W//2,UF//2));q=ImageDraw.Draw(im);s=-1 if ad=='mirac' else 1
    for i in range(70):
        a,b,c=TZ[i];y=((b*UF+s*k*(1+c*1.7))%UF);x=850+(a-.5)*(170+y*.5)+8*np.sin(k*.05+i);p=(.5+.5*np.sin(k*.17+i*2))*min(1,y/80,(UF-y)/80);r=.8+c*1.5
        q.ellipse([x/2-r,y/2-r,x/2+r,y/2+r],fill=tuple(int(v*max(0,p)) for v in((255,226,160) if ad=='mirac' else (236,255,206))))
    return np.asarray(im.resize((W,UF),Image.BILINEAR),F)+np.asarray(im.filter(ImageFilter.GaussianBlur(4)).resize((W,UF),Image.BILINEAR),F)*1.6
TZ=rg.random((70,3))
u=np.asarray(Image.open(yz).convert('RGBA'),F);ua=u[...,3:]/255;up=u[...,:3]*ua;ua=1-ua
g=sp.Popen([FF,'-v','error','-i',cek,'-vf',f'fps=25/{AD}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE)
c=sp.Popen([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',f'25/{AD}','-i','-','-i',muz,'-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-t','10','-c:v','libx264','-preset','veryfast','-crf','19','-maxrate','9M','-bufsize','18M','-c:a','aac','-b:a','160k','-movflags','+faststart',cik],stdin=sp.PIPE)
for k in range(0,250,AD):
    b=g.stdout.read(W*H*3)
    if len(b)<W*H*3:
        if AD>1:break
        sys.exit('DURDU: çekim eksik')
    f=np.frombuffer(b,np.uint8).reshape(H,W,3).astype(F);L=(f@A(.3,.59,.11))[...,None]
    t=np.ones((UF,W,1),F);t[DG:]=np.clip((L[DG:UF]-104)/26,0,1)*np.clip((UF-2-np.arange(DG,UF,dtype=F))/10,0,1)[:,None,None]
    deniz=np.clip((f[...,2:]-f[...,:1]-95)/50,0,1);deniz[:UF]=0
    if GECE:
        is_=np.clip((L-186)/60,0,1)*(1-deniz);is_[:UF]=0;gl=np.asarray(Image.fromarray((is_[...,0]*255).astype(np.uint8)).resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),2),F)[...,None]/255
        tn={'mirac':(.21,.18,.38),'berat':(.17,.23,.41),'ramazan':(.19,.23,.35),'kadir':(.13,.25,.32)}[ad]
        n=(L*.55+f*.45)*A(*tn)+A(5,8,20)+is_*A(150,100,42)*.95+gl*A(255,160,70)*.8
        s=GOK+isik*(1+.05*np.sin(k*.08))
        for x,y,z,p in yl:
            v=(80+120*z)*(.6+.4*np.sin(k*.15+z*40));s[y,x]+=v
            if p and 1<y and 1<x<W-2:s[y-1:y+2,x-1:x+2]+=v*.6
        if tamay:s=s*(1-tamay[0])+tamay[1]*tamay[0]
        if ad in('mirac','kadir'):s+=huz(k)
        if ad=='berat':   # denizde ay ışığı
            Y=np.arange(UF,H);w_=26+(Y-UF)*.2;X=np.arange(W);pr=np.exp(-((X[None]-845)/w_[:,None])**2);kp=np.sin(Y[:,None]*.5+np.sin(X[None]*.05+Y[:,None]*.3)*2+k*.3)*.5+.5;n[UF:]+=(pr*(.25+.75*kp**2)*150)[...,None]*A(.9,.97,1.05)*deniz[UF:]
    elif ad in('bayram','gazeteciler'):
        s=None;n=np.clip(L+(f-L)*(1.14 if ad=='bayram' else .82),0,255)*(1.03 if ad=='bayram' else .8)
        if ad=='gazeteciler':n[:900]*=np.interp(np.arange(900),[0,650,900],[.62,.72,1])[:,None,None]
    else:
        m={'sevgililer':(A(1.0,.7,.72),A(26,8,22),.6),'kadinlar':(A(.94,.82,1.0),A(22,12,26),.72),'canakkale':(A(.46,.42,.45),A(6,4,8),.22)}[ad];n=(L+(f-L)*m[2])*m[0]+m[1];s=GOK+isik
        if ad=='sevgililer':n=n*(1-deniz*.45)+deniz*.45*A(236,130,128)*(.55+L/255)
        if ad=='kadinlar':n=n*(1-deniz*.4)+deniz*.4*A(170,130,214)*(.6+L/255)
    if s is not None:n[:UF]=n[:UF]*(1-t)+s*t
    if BY is not None:bayrak_ciz(n,k)
    n=np.clip(n,0,255)
    if P or KP or FN:
        im=Image.fromarray(n.astype(np.uint8))
        for j,x,y,v,fz,sl,hz,o in P:
            q=SP[j][int(fz*4+k*hz)%24];Y=int((y+k*v)%2100)-90;X=int(x+sl*np.sin(k*.05+fz));im.paste(q,(X-q.width//2,Y),q)
        for q,x,y,v,fz,sl in KP:
            Y=int((y-k*v)%2100)-90;q2=q.rotate(12*np.sin(k*.06+fz),Image.BICUBIC);im.paste(q2,(int(x+sl*np.sin(k*.05+fz)),Y),q2)
        for q,x,y,fz in FN:
            a=3.2*np.sin(k*.07+fz);uz=y;X=x+np.sin(np.radians(a))*uz;ImageDraw.Draw(im).line([(x,-5),(X,y)],fill=(196,150,70),width=3);q2=q.rotate(a,Image.BICUBIC,expand=True)
            R=q.width*3;hl=Image.new('L',(R,R));ImageDraw.Draw(hl).ellipse([R*.24,R*.24,R*.76,R*.76],fill=int(108+16*np.sin(k*.31+fz*3)));hl=hl.filter(ImageFilter.GaussianBlur(R*.1));im.paste(Image.new('RGB',(R,R),(255,190,90)),(int(X-R/2),int(y+q.height*.52-R/2)),hl);im.paste(q2,(int(X-q2.width/2),int(y)),q2)
        n=np.asarray(im,F)
    if ad=='gazeteciler':   # kamera vizörü + flaş
        im=Image.fromarray(n.astype(np.uint8));d=ImageDraw.Draw(im)
        for x,y,a,b in((44,80,1,1),(W-44,80,-1,1),(44,H-70,1,-1),(W-44,H-70,-1,-1)):
            for p in((x,y,x+a*92,y),(x,y,x,y+b*92)):d.line(p,fill=(255,255,255),width=6)
        x,y=780+int(6*np.sin(k*.05)),930
        for a,b in((-1,-1),(1,-1),(-1,1),(1,1)):d.line((x+a*90,y+b*66,x+a*54,y+b*66),fill=(255,214,70),width=5);d.line((x+a*90,y+b*66,x+a*90,y+b*36),fill=(255,214,70),width=5)
        if k%25<15:d.ellipse([918,150,946,178],fill=(255,48,48))
        n=np.asarray(im,F)
        for z in(38,113,188):
            if 0<=k-z<9:n=n+(255-n)*.62*(1-(k-z)/9)**2
    n=n*ua+up;c.stdin.write(np.clip(n,0,255).astype(np.uint8).tobytes())
c.stdin.close();g.kill();sys.exit(c.wait())
