# Haber hikâyesi kuralları (sayfa sahibinin kararları)

Görev metniyle çelişirse bu dosya geçerlidir.

- Haber, kısa ve gerçek bir haber dili taşır. En önemli bilgi (gün, tarih, saat, yer) `story.js` içindeki `bilgi` kutusunda KOCAMAN yazılır. "Yarın" deme, tarihi yaz: hikâye 24 saat kalır.
- Görsel haberi anlatmalı. Her sabahki hava durumu drone çekimi (`hava/cekim/urkmez-1.mp4`) haberde kullanılmaz. Belli bir yerin haberinde o yerin gerçek fotoğrafı ya da sahibinin kendi çekimi gerekir. Genel bir uyarıda (yağmur gibi) gerçekçi üretilmiş görsel olabilir; okey isterken yapay zekâ görseli olduğu söylenir. Çizim ve harita yok.
- Hikâyeye kaynak yazısı gerekmez, kaynak okey istenirken söylenir. Çekim tarihi yazılabilir; "arşiv", "efekt", "temsilî" gibi bir not gerekiyorsa önce sorulur.
- Kesinti haberi yalnız gerçekten kesinti varsa yapılır.
- Müzik türe göre seçilir (`muzik/`): `haber-uyari` fırtına, sel, kesinti; `haber-haber` günlük haber; `haber-guzel` iyi haber; `haber-aci` kayıp, vefat, üzücü haber; `haber-davet` etkinlik, şenlik. Son ikisi okeylenmeden kullanılmaz; dosya depoda yoksa henüz okeylenmemiştir.
- Yayın her zaman açık okey ister.

## Araçlar
- Kalıp: `node haber/story.js girdi.json ust.png` (`foto:"VIDEO"` saydam zemin verir).
- Fotoğraftan video: `python3 haber/foto-yagmur.py foto.png ust.png cikti.mp4 [muzik]`, yağmursuz olacaksa `--yagmursuz`.
- Çekimden video: `haber/video-yap.sh ust.png cekim.mp4 cikti.mp4 [sn] [kaydırma] [muzik]`.
- Okeyden sonra yayın: videoyu `ozelgun/hazir/haber-YYYY-AA-GG-konu.mp4` yap, commit ve push et, `ozelgun/paylas.sh haber-YYYY-AA-GG-konu "YYYY-AA-GG SS:DD"`. Instagram ve Facebook'ta birlikte çıkar.
- Meteoroloji uyarısı: `https://servis.mgm.gov.tr/web/meteoalarm/today` ve `/tomorrow`, `Origin: https://www.mgm.gov.tr` başlığıyla. Seferihisar 93524, Menderes 93502. Saatler UTC.
