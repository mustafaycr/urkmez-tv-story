# Ramazan görselindeki çocukları ayırır, sokağın sonuna doğru koşturur. hazirla() temiz sokağı, ciz() her kareyi verir
import cv2,numpy as np,os
F=np.float32;D=os.path.dirname(os.path.abspath(__file__))+'/kaynak/';X0,Y0,X1,Y1=660,1250,941,1480;S=1080/941;Q=3
n=cv2.imread(D+'ramazan-cocuklu.png');e=cv2.imread(D+'ramazan-bos.png');A=cv2.resize(n[Y0:Y1,X0:X1],None,fx=Q,fy=Q,interpolation=cv2.INTER_CUBIC)
P=lambda *p:np.array(p,np.int32)
# gövde+baş, bacak, poşet (3 kat büyütülmüş kesitte), kalça y, poşet askısı, ayak noktası
K=[dict(b=[P((218,152),(238,150),(249,168),(246,188),(264,200),(276,225),(293,252),(284,262),(262,242),(262,292),(204,290),(201,236),(184,253),(172,240),(190,200),(214,190),(211,168))],l=[P((204,284),(260,284),(256,300),(243,322),(238,345),(244,372),(243,404),(224,404),(218,372),(217,345),(208,315))],p=[P((262,284),(272,305),(290,318),(300,340),(298,365),(262,369),(238,362),(240,336),(256,310))],kal=288,as_=(264,284),ay=(232,403)),
 dict(b=[P((326,172),(340,163),(358,170),(361,190),(356,204),(380,212),(394,236),(408,258),(402,272),(382,250),(383,303),(326,302),(324,252),(306,268),(293,262),(300,238),(316,212),(332,203),(325,188))],l=[P((326,296),(383,296),(380,340),(379,374),(366,376),(364,395),(363,418),(345,418),(345,380),(333,372),(328,330))],p=None,kal=300,as_=None,ay=(354,417)),
 dict(b=[P((506,180),(524,172),(541,180),(545,200),(539,216),(558,222),(574,248),(592,272),(604,296),(594,302),(572,272),(561,262),(561,312),(500,311),(499,262),(484,276),(468,290),(456,298),(452,286),(470,264),(488,234),(500,221),(514,216),(504,198))],l=[P((502,305),(558,305),(555,350),(553,394),(541,398),(543,425),(520,425),(518,388),(508,350))],p=[P((597,292),(606,308),(622,328),(638,350),(637,384),(608,389),(583,380),(582,352),(592,322))],kal=309,as_=(600,294),ay=(532,424))]
def maske(ps):
    m=np.zeros(A.shape[:2],np.uint8);[cv2.fillPoly(m,[p],255) for p in ps];return m
tum=maske([p for k in K for t in('b','l','p') if k[t] for p in k[t]])
g=np.full(tum.shape,cv2.GC_BGD,np.uint8);g[cv2.dilate(tum,np.ones((7,7),np.uint8))>0]=cv2.GC_PR_BGD;g[tum>0]=cv2.GC_PR_FGD;g[cv2.erode(tum,np.ones((11,11),np.uint8))>0]=cv2.GC_FGD
cv2.grabCut(A,g,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK);fg=((g==1)|(g==3)).astype(np.uint8)*255
fg=cv2.bitwise_or(fg,cv2.erode(maske([p for k in K if k['p'] for p in k['p']]),np.ones((5,5),np.uint8)))
def kat(ps,cik=None):
    m=cv2.dilate(maske(ps),np.ones((5,5),np.uint8));m=cv2.bitwise_and(m,fg)
    if cik is not None:m[cik>0]=0
    a=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),np.uint8)),(0,0),1.3).astype(F)[...,None]/255;return np.concatenate([A.astype(F)*a,a],2)
for k in K:
    pm=cv2.dilate(maske(k['p']),np.ones((3,3),np.uint8)) if k['p'] else None
    k['G']=kat(k['b'],pm);k['L']=kat(k['l'],pm);k['P']=kat(k['p']) if k['p'] else None
def hazirla():
    a=n.copy().astype(F);m=cv2.resize(cv2.dilate(tum,np.ones((25,25),np.uint8)),(X1-X0,Y1-Y0),interpolation=cv2.INTER_AREA);cv2.ellipse(m,(int(405/3),int(410/3)),(92,16),0,0,360,255,-1);cv2.rectangle(m,(126,88),(150,124),255,-1)
    z=a[Y0:Y1,X0:X1];ds=m<8;en=min(((np.abs(np.roll(e,(dy,dx),(0,1))[Y0:Y1,X0:X1].astype(F)-z)[ds].mean(),dy,dx) for dy in range(-3,4) for dx in range(-3,4)))
    y=np.roll(e,en[1:],(0,1))[Y0:Y1,X0:X1].astype(F);w=ds.astype(F);f=cv2.GaussianBlur((z-y)*w[...,None],(0,0),14)/np.maximum(cv2.GaussianBlur(w,(0,0),14),.02)[...,None];y+=f*.9
    al=cv2.GaussianBlur(m,(0,0),2.5).astype(F)[...,None]/255;a[Y0:Y1,X0:X1]=z*(1-al)+y*al;return np.clip(a,0,255).astype(np.uint8)
HOR,VX=1278,768
def ciz(N,k):   # N: 1080x1920 kare (float)
    x0,y0,x1,y1=int(690*S),int(1255*S),1080,int(1500*S);w,h=x1-x0,y1-y0
    for i in(0,1,2):
        c=K[i];ax,ay=c['ay'];gx,gy=X0+ax/Q,Y0+ay/Q;d=.70+.53*(k/250)*(1+(.05,-.03,.02)[i])+(0,.02,-.02)[i];s=1/d
        fx=(VX+(gx-VX)*s)*S;fy=(HOR+(gy-HOR)*s)*S;r=s*S/Q
        ph=np.pi*k/(6.1+(0,.5,-.35)[i])+i*1.3;t=np.sin(ph);ac=abs(t);bob=-9*(1-ac)*1.0;yan=1 if t>=0 else -1
        def bas(L,M):
            M=M.copy().astype(np.float64);M=np.array([[r,0,fx-ax*r-x0],[0,r,fy-ay*r-y0],[0,0,1]])@np.vstack([M,[0,0,1]]);q=cv2.warpAffine(L,M[:2],(w,h),flags=cv2.INTER_AREA if r<1 else cv2.INTER_LINEAR);z=N[y0:y1,x0:x1];z*=1-q[...,3:];z+=q[...,:3]
        # yerdeki gölge
        yy,xx=np.mgrid[y0:y1,x0:x1].astype(F);N[y0:y1,x0:x1]*=1-(.34*(.7+.3*ac)*np.exp(-(((xx-fx)/(30*r))**2+((yy-fy+5*r)/(8*r))**2)))[...,None]
        kal=c['kal'];us=.80+.20*ac   # bacak boyu: adım arasında kısalır, sonra diğer bacak
        bas(c['L'],np.array([[yan,0,ax*(1-yan)+0],[0,us,kal*(1-us)+bob]]))
        a=np.radians(2.6*np.sin(ph));co,si=np.cos(a),np.sin(a);bas(c['G'],np.array([[co,-si,ax-co*ax+si*kal],[si,co,kal-si*ax-co*kal+bob]]))
        if c['P'] is not None:
            px,py=c['as_'];a=np.radians(11*np.sin(ph-.9));co,si=np.cos(a),np.sin(a);bas(c['P'],np.array([[co,-si,px-co*px+si*py],[si,co,py-si*px-co*py+bob*1.3]]))
