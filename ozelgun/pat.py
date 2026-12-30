# python3 pat.py muzik.m4a cikti.m4a : yılbaşı müziğine uzaktan gelen havai fişek patlaması ekler (kareler yilbasi.py PAT ile aynı)
import sys,subprocess as sp,numpy as np,imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe();R=48000;N=R*10;rg=np.random.default_rng(5)
m=np.frombuffer(sp.run([FF,'-v','error','-i',sys.argv[1],'-f','f32le','-ac','2','-ar',str(R),'-'],stdout=sp.PIPE,check=True).stdout,np.float32).reshape(-1,2)[:N];m=np.pad(m,((0,N-len(m)),(0,0)))
def suz(x,lo,hi):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/R);return np.fft.irfft(X/np.sqrt(1+(f/hi)**6)*np.sqrt((f/lo)**4/(1+(f/lo)**4)),len(x))
P=[(12,400,250),(38,800,270),(62,560,310),(88,200,220),(100,900,210),(125,320,320),(138,800,270),(162,180,220),(175,900,230),(188,540,340),(200,260,270),(207,830,320)]
o=np.zeros((N+R*3,2))
for k,x,r in P:
    n=int(R*1.6);t=np.arange(n)/R;g=rg.normal(0,1,n)
    pat=suz(g*np.exp(-t/.03),160,2200)*5                       # 'pat'
    bum=np.sin(2*np.pi*(62*t+26*(1-np.exp(-t*16))/16*4))*np.exp(-t/.13)*1.1+suz(g*np.exp(-t/.16),45,320)*2.2
    cit=np.zeros(n)
    for _ in range(26):
        i=int(R*rg.uniform(.45,1.35));e=int(R*.006);cit[i:i+e]+=rg.normal(0,1,e)*np.exp(-np.arange(e)/R/.0015)*rg.uniform(.2,1)
    s=pat+bum+suz(cit,1200,5200)*.35;s*=(r/300)*.5;pan=.5+(x/1080-.5)*.55;b=int(R*(k/25+.1))   # ses ışıktan az sonra gelir
    for de,ka,hi in((0,1,None),(.19,.34,900),(.37,.22,700),(.62,.13,500),(.9,.07,420)):   # karşı tepelerden yankı
        q=s if hi is None else suz(s,60,hi);i=b+int(R*de)
        if i+n<len(o):o[i:i+n,0]+=q*ka*np.sqrt(1-pan);o[i:i+n,1]+=q*ka*np.sqrt(pan)
o=o[:N];o/=np.abs(o).max();y=m/np.abs(m).max()*.24+o*.95;y=np.tanh(y*1.15)/1.05;f=int(R*.5);y[-f:]*=np.linspace(1,0,f)[:,None];y*=.93/np.abs(y).max()
for k,_,_ in P:i=int(R*(k/25+.1));print(k,round(float(np.sqrt((y[i:i+2400]**2).mean())/np.sqrt((y[max(0,i-4800):i-240]**2).mean()+1e-9)),1),end=' | ')
sp.run([FF,'-v','error','-y','-f','f32le','-ac','2','-ar',str(R),'-i','-','-c:a','aac','-b:a','192k',sys.argv[2]],input=y.astype(np.float32).tobytes(),check=True)
