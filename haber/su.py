#!/usr/bin/env python3
# İZSU'nun sayfasındaki anlık arıza kesintileri. Seferihisar ve Menderes ayrıntılı, diğerleri yalnız ilçe adı.
import json, re, subprocess, sys
URL = 'https://izsu.gov.tr/bilgi-merkezi/ariza-ve-bakim-bilgisi-sorgulama'
t = subprocess.run(['curl', '-sSfL', '-m', '25', '--retry', '2', URL], capture_output=True, text=True, check=True).stdout
m = re.search(r'ageData\\":', t)
if not m:
    sys.exit('OKUNAMADI: sayfanın yapısı değişmiş, "kesinti yok" deme')
ham = t[m.end():]
ham = ham[:ham.index('</script>')] if '</script>' in ham else ham
ham = ham.replace('\\"', '"').replace('\\\\', '\\')
liste, _ = json.JSONDecoder().raw_decode(ham)
print(len(liste), 'kesinti:', ', '.join(sorted({x['ilceAdi'] for x in liste})))
for x in liste:
    if x['ilceAdi'] in ('SEFERİHİSAR', 'MENDERES'):
        print('-', x['ilceAdi'], '|', x['mahalleler'], '|', x['kesintiTarihi'][:16], '->', x['arizaGiderilmeTarihi'][:16], '|', x['tip'], '|', x['aciklama'])
