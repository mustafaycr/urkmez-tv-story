# python3 -I haber/siteler.py  -> yerel haber sitelerinin son başlıkları (bölge adları geçenler)
import re,html,subprocess
from concurrent.futures import ThreadPoolExecutor as T
S=['https://www.seferihisar.bel.tr/','https://www.medyaege.com.tr/urkmez-haberleri.htm','https://www.egedesonsoz.com/seferihisar-haberleri','https://www.egedesonsoz.com/menderes-haberleri','https://www.egetelgraf.com/','https://www.yenibakishaber.com/','https://www.haberekspres.com.tr/']
K=re.compile(r'(?i)ürkmez|doğanbey|payamlı|mersinalan|bengiler|gümüldür|özdere|seferihisar|menderes|sığacık|izsu|kesinti|otoyol|eshot|meclis gündemi|meclis kararları|mahallesi')
def g(u):
    p=subprocess.run(['curl','-sSL','-m','25','--retry','1','-A','Mozilla/5.0','-w','\n%{http_code}',u],capture_output=True);t=p.stdout.decode('utf8','ignore');return u,t[-3:],t
for u,c,t in T(6).map(g,S):
    print('##',c,u);n=set()
    for h,x in re.findall(r'(?is)<a\b[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>',t):
        x=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x))).strip()
        if len(x)>25 and x not in n and K.search(x+h) and 'haberleri' not in h[-12:]:n.add(x);print('  ',x[:130],'|',h[:130])
        if len(n)>14:break
