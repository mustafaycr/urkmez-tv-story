# python3 yilbasi-yazi.py : kaynak/yilbasi.png içindeki yazıyı arkasından ayırır, küçültür -> kaynak/yilbasi-yazi.png
import cv2,numpy as np
F=np.float32;a=cv2.imread('kaynak/yilbasi.png').astype(F);h,w=a.shape[:2]
l=np.median(a[:,:9],1);r=np.median(a[:,-9:],1);b=lambda v:cv2.GaussianBlur(v[:,None],(1,0),0,sigmaY=14)[:,0];l,r=b(l),b(r)
x=np.linspace(0,1,w,dtype=F)[None,:,None];x=x*x*(3-2*x);g=l[:,None]*(1-x)+r[:,None]*x
d=(a-g)[...,1:].mean(2);al=np.clip((d-22)/88,0,1)
al[:522]=np.clip(((a-g)[:522,:,1]-78)/70,0,1)   # 2027: parıltı ve pembe kıvılcım dışarıda
m=np.zeros((h,w),np.uint8)
cv2.fillPoly(m,[np.array([(196,522),(196,440),(224,325),(500,325),(764,328),(764,345),(676,522)],np.int32)],1);m[522:832,105:845]=1;m[838:988,200:740]=1
# yazıya değmeyen kıvılcımları at: yalnız büyük parçalarla onların yakınındakiler kalsın
n,lab,st,_=cv2.connectedComponentsWithStats(((al>.35)&(m>0)).astype(np.uint8),connectivity=8)
k=np.isin(lab,[i for i in range(1,n) if st[i,4]>(400 if st[i,1]<522 else 10)]).astype(np.uint8);k=cv2.dilate(k,np.ones((5,5),np.uint8))
al=(al*k*m)[...,None];s=1.1477*.72;pre=np.clip(a-g*(1-al),0,255)*(al>0);y0,y1=318,990
q=cv2.resize(np.concatenate([pre,al*255],2)[y0:y1],None,fx=s,fy=s,interpolation=cv2.INTER_AREA);A=q[...,3:]/255
o=np.zeros((1920,1080,4),F);X=(1080-q.shape[1])//2;Y=768;o[Y:Y+q.shape[0],X:X+q.shape[1],:3]=np.where(A>.004,q[...,:3]/np.maximum(A,.004),0);o[Y:Y+q.shape[0],X:X+q.shape[1],3]=q[...,3]
cv2.imwrite('kaynak/yilbasi-yazi.png',np.clip(o,0,255).astype(np.uint8));print('alt',Y+q.shape[0])
