#!/usr/bin/env python3
# python3 yilbasi.py yazi.png muzik cikti.mp4 : kaynak/yilbasi.png'nin yazı ve sabit fişeklerini siler, karadan yükselen havai fişek patlatır (10 sn). KARE=n: tek kare
import sys,os,subprocess as sp,numpy as np,cv2,imageio_ffmpeg
cv2.setNumThreads(1);F=np.float32;W,H=1080,1920;S=W/941;D=os.path.dirname(os.path.abspath(__file__))+'/';rg=np.random.default_rng(27);UF=int(1270*S);YER=UF-10
a=cv2.imread(D+'kaynak/yilbasi.png').astype(F);h,w=a.shape[:2]
l=np.median(a[:,:9],1);r=np.median(a[:,-9:],1);bl=lambda v:cv2.GaussianBlur(v[:,None],(1,0),0,sigmaY=14)[:,0]
l,r=bl(l),bl(r);x=np.linspace(0,1,w,dtype=F)[None,:,None];x=x*x*(3-2*x);g=l[:,None]*(1-x)+r[:,None]*x
k=np.clip((np.arange(h,dtype=F)-1112)/34,0,1)[:,None,None];B=cv2.resize(g*(1-k)+a*k,(W,H),interpolation=cv2.INTER_CUBIC)
B[:UF]+=cv2.GaussianBlur(rg.normal(0,1,(UF,W)).astype(F),(0,0),.8)[...,None]*1.6
B[-24:,-24:]=B[-24:,-48:-24];B[-24:,:24]=B[-24:,24:48]
yy,xx=np.mgrid[0:H,0:W].astype(F)
kt=np.zeros((H,W),F);x0,y0,x1,y1=[int(v*S) for v in(288,1412,655,1580)];z=cv2.GaussianBlur(B,(0,0),1)[y0:y1,x0:x1];kt[y0:y1,x0:x1]=np.clip((z.max(2)-105)/50,0,1);LG=cv2.GaussianBlur(cv2.dilate(kt,np.ones((5,5))),(0,0),1.2)[...,None]
dur=np.zeros((H,W),F);dur[y0-10:y1+10,x0-10:x1+10]=1;dur=1-cv2.GaussianBlur(dur,(0,0),9)
der=np.clip((yy-UF)/(H-UF),0,1);DZ=np.clip((yy-UF-4)/14,0,1);md=DZ*dur
yl=[(int(rg.random()*(W-8))+4,int(rg.random()**1.3*900)+6,rg.random()) for _ in range(120)]
AL,KI,MA,YE,MO,BE,TU=[F(c[::-1]) for c in((255,190,80),(255,78,92),(92,170,255),(120,240,150),(205,120,255),(255,238,210),(255,140,60))]
# patlama karesi, fırlatma x, patlama x, y, yarıçap, renkler, tür (0 küre, 1 altın söğüt, 2 çift halka)
PAT=[(12,430,400,430,250,AL,BE,0),(38,700,800,380,270,KI,AL,0),(62,520,560,290,310,MA,BE,2),(88,250,200,560,220,MO,BE,0),(100,860,900,640,210,YE,AL,0),(125,360,320,340,320,AL,TU,1),(138,760,800,420,270,MO,MA,2),(162,220,180,620,220,YE,BE,0),(175,900,900,600,230,MA,BE,0),(188,540,540,330,340,KI,BE,2),(200,300,260,440,270,TU,AL,0),(207,800,830,400,320,AL,BE,1)]
FI=[]
for t0,xf,xp,yp,R,c1,c2,tur in PAT:
    n=115 if tur==1 else 190;u=rg.random(n)*2-1;t=rg.random(n)*6.283;s=np.sqrt(1-u*u);q=np.stack([s*np.cos(t),u],1)*(.88+.16*rg.random((n,1)));ic=np.zeros(n,bool)
    if tur==2:ic=np.arange(n)%5<2;q[ic]*=.48
    FI.append((t0,xf,xp,yp,R,c1,c2,tur,q.astype(F),rg.random(n),ic))
def isik(k):
    O=np.zeros((H,W,3),F)
    for t0,xf,xp,yp,R,c1,c2,tur,q,f,ic in FI:
        s=k-t0;om=70 if tur==1 else 48;n_=min(t0,30)
        if -n_<=s<0:   # roket: karadan yükselir, arkasında kıvılcım izi
            L=np.zeros((H,W,3),np.uint8);yol=lambda v:(xf+(xp-xf)*v**1.3,YER+(yp-YER)*(1-(1-v)**1.7))
            on=None
            for j in range(40,-1,-1):   # kesintisiz iz + dökülen kıvılcım
                v=(s+n_-j*.3)/n_
                if v<0:continue
                X,Y=yol(v);p=(1-j/41)**1.5;P_=(int(X*8),int(Y*8))
                if on:cv2.line(L,on,P_,tuple(int(v_*p) for v_ in(120,190,250)),2 if j>8 else 4,cv2.LINE_AA,3)
                on=P_
                if j>4 and (j*7+k*3)%5<2:cv2.circle(L,(int((X+np.sin(j*9.1+k*2.3)*(1.5+j*.22))*8),int((Y+j*.7)*8)),10,tuple(int(v_*p*1.3) for v_ in(90,170,195)),-1,cv2.LINE_AA,3)
            cv2.circle(L,on,30,(205,240,255),-1,cv2.LINE_AA,3)
            O+=L
            if s<-n_+6:p=1-(s+n_)/6;O+=(np.exp(-((xx-xf)**2+(yy-YER)**2)/38**2)*190*p)[...,None]*F([.45,.75,1])   # fırlatma ışığı
        if 0<=s<om:
            L=np.zeros((H,W,3),np.uint8);dr=.062 if tur==1 else .1;gr=.075 if tur==1 else .05;iz=11 if tur==1 else 6.5
            par=np.clip((om-s)/(om*.45),0,1)*(1.15 if s<8 else 1)
            for i in range(len(q)):
                if s>om*.4 and f[i]<(s-om*.4)/(om*.75):continue
                gz=par*(1 if s<om*.45 else (1.25 if (k*5+i*11)%7>3 else .4));c=c2 if (ic[i] or (tur!=2 and i%4==0)) else c1
                if s<5:c=c*(s/5)+BE*(1-s/5)
                on=None
                for j in range(6):
                    m=max(0,s-iz*(5-j)/5);d=(1-np.exp(-m*dr))*R*1.05;P=(int((xp+q[i,0]*d)*8),int((yp+q[i,1]*d+gr*m*m)*8))
                    if on:pp=gz*(j/5)**1.4;cv2.line(L,on,P,tuple(int(min(255,v_*pp)) for v_ in c),3 if j>3 else 2,cv2.LINE_AA,3)
                    on=P
            O+=L
            if s<5:O+=(np.exp(-((xx-xp)**2+(yy-yp)**2)/(22+s*16)**2)*190*(1-s/5))[...,None]*F([.85,.95,1])
    O[UF:]=0
    q=cv2.resize(O,(W//4,H//4),interpolation=cv2.INTER_AREA);g1=cv2.resize(cv2.GaussianBlur(q,(0,0),4),(W,H));g2=cv2.resize(cv2.GaussianBlur(q,(0,0),28),(W,H))
    return cv2.GaussianBlur(O,(0,0),.7)*1.15+g1*.9+g2*1.5,g1*2.2+g2*2
Y=cv2.imread(sys.argv[1],-1).astype(F);YA=Y[...,3:]/255;YP=Y[...,:3]*YA
def kare(k):
    w_=2*np.pi*k/250;sn=np.sin;amp=(1+5*der)*md
    dx=amp*(sn(yy*.16/(1+der)+5*w_)+.6*sn(xx*.017+yy*.09-4*w_));dy=(.8+2.6*der)*md*sn(yy*.13/(1+der)+xx*.012+6*w_)
    n=cv2.remap(B,(xx+dx).astype(F),(yy+dy).astype(F),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    for x_,y_,z in yl:n[y_-1:y_+2,x_-1:x_+2]+=F([[.15,.4,.15],[.4,1,.4],[.15,.4,.15]])[...,None]*(35+120*z)*(.6+.4*sn((2+int(z*5))*w_+z*40))*(1-y_/1000)
    e,p=isik(k)
    # denizde yansıma: ters, sıkışık, dalgayla kırılan
    ry=UF-(yy-UF)*3.5;rx=xx+(4+16*der)*sn(yy*.42/(1+1.6*der)+9*w_)+5*sn(yy*.19-6*w_+xx*.02);ref=cv2.remap(p.astype(F),rx.astype(F),ry.astype(F),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    ref=cv2.GaussianBlur(ref,(0,0),sigmaX=5,sigmaY=3);dk=np.clip(.45+.55*sn(yy*.5/(1+1.8*der)+xx*.011+8*w_)+.35*sn(xx*.035+yy*.23-5*w_),.05,1.3)
    n+=e+ref*(dk*DZ*.62)[...,None]*(1-LG)
    ym=cv2.resize(cv2.GaussianBlur(cv2.resize(e,(W//8,H//8)),(0,0),3),(W,H)).mean(2)   # yazının okunması için arkadaki ışığı kıs
    n*=1-np.clip(YG*(.35+ym/420),0,.62)[...,None]
    n=np.clip(n,0,255)*(1-YA)+YP;return np.clip(n,0,255).astype(np.uint8)
YG=np.clip(cv2.resize(cv2.GaussianBlur(cv2.resize(YA[...,0],(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),5),(W,H))*2.2,0,1)
if __name__=='__main__':
    if os.environ.get('KARE'):cv2.imwrite(sys.argv[3],kare(int(os.environ['KARE'])));sys.exit()
    c=sp.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','25','-i','-','-i',sys.argv[2],'-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-t','10','-c:v','libx264','-preset','veryfast','-crf','18','-maxrate','10M','-bufsize','20M','-c:a','aac','-b:a','160k','-movflags','+faststart',sys.argv[3]],stdin=sp.PIPE)
    from multiprocessing import Pool
    with Pool(4) as hv:
        for f in hv.imap(kare,range(250)):c.stdin.write(f.tobytes())
    c.stdin.close();sys.exit(c.wait())
