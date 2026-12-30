#!/usr/bin/env python3
# python3 canlandir.py AD muzik cikti.mp4 : kaynak/AD.png görselindeki uydurma logoyu gerçek logoyla değiştirir, görseli canlandırır (10 sn). KARE=n: tek kare png
import sys,os,subprocess as sp,numpy as np,cv2,imageio_ffmpeg
D=os.path.dirname(os.path.abspath(__file__))+'/';ad,muz,cik=sys.argv[1:4];W,H=1080,1920;F=np.float32;rg=np.random.default_rng(8);cv2.setNumThreads(1)
# koordinatlar kaynak görselde. deniz: çokgenler; haric: denizin önündekiler; fener: x,y,r; dal: sallanan çiçek (x,y,rx,ry); yaprak: düşen yaprak sayısı
A={'gazeteciler':dict(logo=(325,1412,620,1572),esik=135,kay=[(100,0),(60,0),(150,0),(200,0),(250,0),(130,8)],deniz=[[(-10,1097),(660,1097),(941,1135),(941,1172),(740,1172),(705,1205),(610,1216),(560,1214),(340,1240),(300,1140),(200,1100)]],haric=[[(0,1060),(215,1095),(335,1180),(335,1300),(0,1300)],[(480,1210),(640,1210),(640,1300),(480,1300)]],fener=[],isik=(1055,1090,420),gunes=(597,1045,40),dal=[(200,120,190,190)],yaprak=6,yildiz=0,flas=(560,215)),
'berat':dict(logo=(325,1412,620,1572),esik=120,kay=[(95,-14),(-90,14),(150,-24),(190,-30),(60,-60)],deniz=[[(228,1298),(600,1302),(760,1330),(941,1352),(860,1385),(700,1420),(560,1470),(335,1490),(320,1450),(240,1440)]],haric=[],fener=[(162,185,62),(84,420,72),(131,1340,120)],isik=(1262,1300,440),gunes=(575,1243,34),dal=[(70,760,150,260),(260,1105,90,80)],yaprak=5,yildiz=1,flas=None),
'sarilma':dict(logo=(325,1408,620,1572),esik=125,kay=[(110,6),(-115,-6),(160,8),(-165,-9),(215,11),(-215,-11)],deniz=[[(42,1032),(470,1032),(430,1090),(360,1150),(330,1230),(240,1262),(42,1300)],[(748,1050),(900,1072),(930,1098),(820,1140),(780,1100)]],haric=[],fener=[],isik=(990,1025,740),gunes=(243,984,46),dal=[(130,230,190,330)],yaprak=7,yildiz=0,flas=None),
'sevgililer':dict(logo=None,deniz=[[(-10,1214),(640,1214),(860,1238),(700,1268),(540,1302),(380,1338),(250,1368),(185,1405),(195,1450),(110,1490),(-10,1535)]],haric=[],fener=[],isik=(1165,1212,450),gunes=(340,1169,46),dal=[(110,250,190,270),(330,90,130,110)],yaprak=8,yildiz=0,flas=None),
'ramazan':dict(logo=None,deniz=[[(-90,-90),(-60,-90),(-60,-60)]],haric=[],fener=[(245,835,70),(72,1040,62)],isik=(0,1,940),gunes=(760,1117,30),dal=[(180,180,250,220),(360,880,100,200),(885,1000,85,180),(540,1190,120,80)],yaprak=7,yer=(75,262),cocuk=1,yildiz=0,flas=None),
'kadinlar':dict(logo=None,deniz=[[(-90,-90),(-60,-90),(-60,-60)]],haric=[],fener=[],isik=(0,1,940),gunes=(520,1150,70),dal=[(170,160,190,175),(60,650,100,160),(280,1075,190,105),(880,1130,100,120)],yaprak=7,yer=(62,158),yildiz=0,flas=None),
'canakkale':dict(logo=None,deniz=[[(-10,954),(170,954),(290,985),(346,1030),(344,1070),(296,1130),(196,1212),(80,1292),(-10,1332)]],haric=[],fener=[],isik=(0,1,940),gunes=(83,882,34),dal=[(-300,-300,1,1)],bayrak=1,yaprak=0,yildiz=0,flas=None),
'bayram':dict(logo=None,deniz=[[(-90,-90),(-60,-90),(-60,-60)]],haric=[],fener=[(290,662,68)],isik=(0,1,940),gunes=(568,960,30),dal=[(150,190,190,220),(400,730,75,120),(60,1220,120,220),(890,900,75,130),(165,980,70,60),(578,1255,75,60),(452,1255,38,65)],yaprak=7,yer=(75,215),yildiz=0,flas=None),
'tip':dict(logo=None,deniz=[[(362,1093),(500,1098),(575,1116),(597,1140),(560,1178),(490,1200),(402,1222)]],haric=[[(300,1000),(362,1040),(405,1225),(300,1225)]],fener=[],isik=(0,1,940),gunes=(744,1010,34),dal=[(110,140,230,180),(150,430,60,75)],yaprak=6,yer=(62,190),kalp=(149,1318,92),buhar=(742,1268),yildiz=0,flas=None),
'arife':dict(logo=None,deniz=[[(166,1070),(530,1070),(530,1108),(488,1122),(496,1150),(562,1152),(585,1192),(845,1202),(870,1222),(850,1246),(430,1220),(160,1212)]],haric=[[(238,1138),(300,1138),(300,1230),(238,1230)],[(272,1138),(428,1138),(420,1230),(285,1230)]],fener=[(48,1195,80)],isik=(0,1,940),gunes=(454,985,32),dal=[(110,170,190,230),(100,620,105,140),(420,40,110,60),(210,430,85,60)],yaprak=0,buhar=(350,1150),yildiz=0,flas=None),
'kadir':dict(logo=None,deniz=[[(-90,-90),(-60,-90),(-60,-60)]],haric=[],fener=[(262,692,78)],isik=(0,1,940),gunes=(857,1097,22),dal=[(180,150,220,210),(540,40,100,55),(215,975,100,110),(860,1330,75,80)],yaprak=5,yer=(58,84),yildiz=1,flas=None)}[ad]   # logo=None: görselde gerçek logo zaten var
a=cv2.imread(f'{D}kaynak/{ad}.png')
if A.get('cocuk'):import cocuk;a=cocuk.hazirla()
if ad=='berat':   # 'Rahmetin' kelimesinde silik çıkan a harfi
    z=a[814:842,325:345].astype(F);zb=np.median(z.reshape(-1,3),0);kz=np.clip((z-zb).mean(2,keepdims=True)-6,0,None);a[814:842,325:345]=np.clip(z+(F([246,238,244])-z)*np.clip(kz/kz.max()*1.35,0,1),0,255).astype(np.uint8)
h,w=a.shape[:2];S=W/w
# --- uydurma logoyu sil: beyaz çizgileri yandaki gerçek dokuyla doldur
t=a.astype(F)
if A['logo']:
    x0,y0,x1,y1=A['logo'];r=a[y0:y1,x0:x1].astype(int);m=np.zeros((h,w),np.uint8);bk=cv2.GaussianBlur(a[y0:y1,x0:x1],(0,0),22).astype(int).min(2);mn=r.min(2)
    m[y0:y1,x0:x1]=((mn>A['esik'])|((mn>bk+38)&(r.max(2)-mn<60)&(mn>70)))*255
    m[:1450,:466]=0;m[:1450,548:]=0
    nl,lb,st,_=cv2.connectedComponentsWithStats(m);[m.__setitem__(lb==i,0) for i in range(1,nl) if st[i,4]<12]
    m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)));t=cv2.inpaint(a,m,4,cv2.INPAINT_TELEA).astype(F);lo=cv2.GaussianBlur(t,(0,0),9);dol=np.zeros((h,w),bool);y=t.copy()
    for dx,dy in A['kay']:
        M=F([[1,0,-dx],[0,1,-dy]]);sr=cv2.warpAffine(a.astype(F),M,(w,h),borderMode=cv2.BORDER_REFLECT);sm=cv2.warpAffine(m,M,(w,h),borderValue=255);u=(m>0)&(sm==0)&~dol;e=sr-cv2.GaussianBlur(sr,(0,0),9);y[u]=(lo+e)[u];dol|=u
    al=cv2.GaussianBlur(m,(0,0),1.3).astype(F)[...,None]/255;t=a*(1-al)+y*al
B=cv2.resize(np.clip(t,0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_LANCZOS4);B=np.clip(B*1.35-cv2.GaussianBlur(B,(0,0),1.2).astype(F)*.35,0,255).astype(F)
# --- gerçek logo
lg=cv2.imread(D+'../hava/logo-beyaz.png',-1);q=np.argwhere(lg[...,3]>8);lg=lg[q[:,0].min():q[:,0].max()+1,q[:,1].min():q[:,1].max()+1];LW=370;lh=int(lg.shape[0]*LW/lg.shape[1]);lg=lg.astype(F);lg[...,:3]*=lg[...,3:]/255;lg=cv2.resize(lg,(LW,lh),interpolation=cv2.INTER_AREA)
LK=np.zeros((H,W,4),F);ly=int(1572*S)-lh;LK[ly:ly+lh,(W-LW)//2:(W-LW)//2+LW]=lg;LA=LK[...,3:]/255;GA=cv2.GaussianBlur(LK[...,3],(0,0),9)[...,None]/255*.6
if not A['logo']:LK[:]=0;LA=LA*0;GA=GA*0
yy,xx=np.mgrid[0:H,0:W].astype(F);P=lambda p:(np.array(p)*S).astype(np.int32)
# --- deniz
md=np.zeros((H,W),np.uint8);[cv2.fillPoly(md,[P(p)],255) for p in A['deniz']];[cv2.fillPoly(md,[P(p)],0) for p in A['haric']]
md=cv2.GaussianBlur(cv2.erode(md,np.ones((13,13),np.uint8)),(0,0),6).astype(F)/255;ys=[p[1]*S for q in A['deniz'] for p in q];d0,d1=min(ys),max(ys);der=((yy-d0)/(d1-d0)).clip(0,1);par0=np.clip(B.mean(2)/115,0,1.5)
# --- çiçek dalları
dal=sum(np.exp(-(((xx-x*S)/(rx*S))**2+((yy-y_*S)/(ry*S))**2)*1.6) for x,y_,rx,ry in A['dal']);dal=np.clip(dal,0,1)
renk=np.clip((B[...,2]-B[...,1]-60)/60,0,1)*0+1
HL=[(np.exp(-((xx-x*S)**2+((yy-y_*S)*.85)**2)/(r*S*1.5)**2)[...,None],np.exp(-((xx-x*S)**2+((yy-y_*S)*.75)**2)/(r*S*.7)**2)[...,None]*np.clip((B.mean(2,keepdims=True)-95)/110,0,1)) for x,y_,r in A['fener']]
i0,i1,ix=A['isik'];SI=(np.clip((B[...,2]-205)/40,0,1)*(yy>i0*S)*(yy<i1*S)*(xx>ix*S))[...,None]
gx,gy,gr=A['gunes'];GU=np.exp(-((xx-gx*S)**2+(yy-gy*S)**2)/(gr*S*2.6)**2)[...,None]
yl=[(int(x),int(y_),z) for x,y_,z in zip(rg.uniform(150,W-60,300),rg.uniform(70,560*S,300),rg.random(300)) if B[int(y_)-14:int(y_)+15,int(x)-14:int(x)+15].std(axis=(0,1)).max()<4][:30] if A['yildiz'] else []
g=np.mgrid[-4:5,-4:5];cp=(np.exp(-(g**2).sum(0)/1.1)+.18*np.exp(-(g**2).sum(0)/7))[...,None].astype(F)
YP=[(A.get('yer',(985,70))[i%2]+rg.uniform(-25,25),(i+rg.random()*.6)*2100/A['yaprak'],1,rg.random()*6.28,rg.uniform(10,18),rg.integers(1,3),rg.uniform(12,30)) for i in range(A['yaprak'])]
def yaprak(n,k):   # düşen begonvil yaprağı
    for x,y_,v,f,b,dn,sl in YP:
        Y=(y_+k*2100/250)%2100-90;X=x+sl*np.sin(2*np.pi*k/250*2+f);an=np.degrees(np.sin(2*np.pi*k/250*dn+f)*1.2+f);en=.35+.5*abs(np.cos(2*np.pi*k/250*dn*1.5+f))
        if not(-40<Y<H+40):continue
        th=np.linspace(0,2*np.pi,28);px=b*np.cos(th)*(1-.25*np.cos(th));py=b*en*np.sin(th)*(.55+.45*np.cos(th/2)**2+.2);c,s=np.cos(np.radians(an)),np.sin(np.radians(an));pt=np.stack([X+px*c-py*s,Y+px*s+py*c],1)
        X0,Y0=int(X)-34,int(Y)-34
        if X0<0 or Y0<0 or X0+68>=W or Y0+68>=H:continue
        o=np.zeros((68*4,68*4),np.uint8);cv2.fillPoly(o,[((pt-(X0,Y0))*4).astype(np.int32)],255);o=cv2.GaussianBlur(cv2.resize(o,(68,68),interpolation=cv2.INTER_AREA),(0,0),.7).astype(F)[...,None]/255*.93
        gr_=np.linspace(.78,1.12,68)[:,None,None];n[Y0:Y0+68,X0:X0+68]=n[Y0:Y0+68,X0:X0+68]*(1-o)+F([140,40,222])*gr_*o
BY=None
if A.get('bayrak'):   # büyük bayrak + direkteki küçük bayrak; portre (x>600) tamamen sabit
    b1=np.exp(-(((xx-190*S)/(290*S))**2+((yy-150*S)/(165*S))**2)*1.5)*np.clip((590*S-xx)/(120*S),0,1);b2=np.clip((xx-594*S)/(26*S),0,1)*np.exp(-(((xx-618*S)/(34*S))**4+((yy-1306*S)/(34*S))**4));BY=(b1,b2)
KB=None
if A.get('kalp'):   # kırmızı kalp atar: merkezden hafif büyüme
    kx,ky,kr=[q*S for q in A['kalp']];KR=np.sqrt((xx-kx)**2+(yy-ky)**2)/kr;KB=np.clip((1.5-KR)/.55,0,1);KB=KB*KB*(3-2*KB)
def atis(k):   # 25 karede bir çift atım
    t=(k%25)/25;return np.exp(-((t-.18)/.07)**2)+.6*np.exp(-((t-.42)/.08)**2)
def buhar(n,k):
    X,Y=[q*S for q in A['buhar']];x0,x1,y0,y1=int(X-95),int(X+95),int(Y-235),int(Y+6);yk=(Y-yy[y0:y1,x0:x1])/235;xk=xx[y0:y1,x0:x1]-X;w=2*np.pi*k/250;o=0
    for i in(-1,0,1):
        c=i*26+18*yk*np.sin(yk*7-6*w+i*1.9)+9*np.sin(yk*4+3*w+i);s_=7+20*yk;o=o+np.exp(-((xk-c)/s_)**2)*(.55+.45*np.sin(yk*9-10*w+i*2.3))
    o=o*np.clip(yk/.1,0,1)*np.clip(1-yk,0,1)**1.4*.55;o=np.clip(o,0,.6)[...,None];n[y0:y1,x0:x1]=n[y0:y1,x0:x1]*(1-o)+F([238,243,250])*o
def kare(k):
    w_=2*np.pi*k/250;sn=np.sin;amp=(1.1+5.5*der)*md
    dx=amp*(sn(yy*.16/(1+der)+5*w_)+.6*sn(xx*.017+yy*.09-4*w_));dy=(.8+2.8*der)*md*sn(yy*.13/(1+der)+xx*.012+6*w_)
    dx=dx+dal*(5*sn(2*w_+yy*.004)+2*sn(5*w_+xx*.012));dy=dy+dal*(3*sn(2*w_+1+xx*.006)+1.4*sn(3*w_+yy*.01))
    if BY:
        b1,b2=BY;f1=xx*.0125+yy*.006-3*w_;f2=xx*.11-9*w_;dx=dx+b1*7*sn(f1+.8)+b2*1.2*sn(f2);dy=dy+b1*13*sn(f1)+b2*4.2*sn(f2)
    if KB is not None:q=F(.075*atis(k))*KB;dx=(dx-(xx-F(kx))*q).astype(F);dy=(dy-(yy-F(ky))*q).astype(F)
    n=cv2.remap(B,xx+dx,yy+dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if BY:n*=(1+b1*.17*np.cos(f1)+b2*.2*np.cos(f2))[...,None]
    pr=sn(yy*.27/(1+der*1.1)+sn(xx*.03+3*w_)*2+7*w_)*sn(xx*.06+yy*.2-4*w_);n+=(np.clip(pr,0,1)*md*par0)[...,None]*F([16,24,40])
    for i,(h1,ic) in enumerate(HL):f=i*2.1;q=.55*sn(3*w_+f)+.3*sn(7*w_+f*2)+.15*sn(13*w_+f);n+=h1*(11+12*q)*F([.32,.72,1.15])+ic*(20*q)*F([.45,.85,1.1])
    n+=SI*(20*sn(6*w_+xx[...,None]*.05))+GU*(14+12*sn(2*w_))*F([.35,.75,1.1])
    for x,y_,z in yl:n[y_-4:y_+5,x-4:x+5]+=cp*(25+130*z)*(.5+.5*sn((2+int(z*5))*w_+z*40))
    if A.get('cocuk'):cocuk.ciz(n,k)
    if A.get('buhar'):buhar(n,k)
    yaprak(n,k)
    if A['flas']:   # kamera simgesinden flaş
        X,Y=A['flas'][0]*S,A['flas'][1]*S
        for z in(55,180):
            s=k-z
            if 0<=s<14:p=(1-s/14)**2;r2=(xx-X)**2+(yy-Y)**2;n+=((np.exp(-r2/90**2)*190+np.exp(-r2/420**2)*60)*p)[...,None]+(255-n)*.16*p
    n=np.maximum(n,0)*(1-GA);n=n*(1-LA)+LK[...,:3];return np.clip(n,0,255).astype(np.uint8)
if os.environ.get('KARE'):cv2.imwrite(cik,kare(int(os.environ['KARE'])));sys.exit()
c=sp.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','25','-i','-','-i',muz,'-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-t','10','-c:v','libx264','-preset','veryfast','-crf','17','-maxrate','10M','-bufsize','20M','-c:a','aac','-b:a','160k','-movflags','+faststart',cik],stdin=sp.PIPE)
from multiprocessing import Pool
with Pool(4) as hv:
    for f in hv.imap(kare,range(250)):c.stdin.write(f.tobytes())
c.stdin.close();sys.exit(c.wait())
