# Haber hikâyesi kuralları (sayfa sahibinin kararları)

Görev metniyle çelişirse bu dosya geçerlidir.

- Haber, kısa ve gerçek bir haber dili taşır. En önemli bilgi (gün, tarih, saat, yer) `story.js` içindeki `bilgi` kutusunda KOCAMAN yazılır. "Yarın" deme, tarihi yaz: hikâye 24 saat kalır.
- Görsel haberi anlatmalı. Her sabahki hava durumu drone çekimi (`hava/cekim/urkmez-1.mp4`) haberde kullanılmaz. Belli bir yerin haberinde o yerin gerçek fotoğrafı ya da sahibinin kendi çekimi gerekir. Genel bir uyarıda (yağmur gibi) gerçekçi üretilmiş görsel olabilir; okey isterken yapay zekâ görseli olduğu söylenir. Çizim ve harita yok.
- Hikâyeye kaynak yazısı gerekmez, kaynak okey istenirken söylenir. Çekim tarihi yazılabilir; "arşiv", "efekt", "temsilî" gibi bir not gerekiyorsa önce sorulur.
- Kesinti haberi yalnız gerçekten kesinti varsa yapılır.
- Müzik türe göre seçilir (`muzik/`): `haber-uyari` fırtına, sel, kesinti; `haber-haber` günlük haber; `haber-guzel` iyi haber; `haber-aci` kayıp, vefat, üzücü haber; `haber-davet` etkinlik, şenlik. Beşi de 1.1.2027'de okeylendi.
- Yayın her zaman açık okey ister.

## Araçlar
- Kalıp: `node haber/story.js girdi.json ust.png` (`foto:"VIDEO"` saydam zemin verir).
- Fotoğraftan video: `python3 haber/foto-yagmur.py foto.png ust.png cikti.mp4 [muzik]`, yağmursuz olacaksa `--yagmursuz`.
- Çekimden video: `haber/video-yap.sh ust.png cekim.mp4 cikti.mp4 [sn] [kaydırma] [muzik]`.
- Okeyden sonra yayın: videoyu `ozelgun/hazir/haber-YYYY-AA-GG-konu.mp4` yap, commit ve push et, `ozelgun/paylas.sh haber-YYYY-AA-GG-konu "YYYY-AA-GG SS:DD"`. Instagram ve Facebook'ta birlikte çıkar.
- Meteoroloji uyarısı: `https://servis.mgm.gov.tr/web/meteoalarm/today` ve `/tomorrow`, `Origin: https://www.mgm.gov.tr` başlığıyla. Seferihisar 93524, Menderes 93502. Saatler UTC.
- Su kesintisi: `python3 haber/su.py` İZSU'nun anlık arıza listesini okur (Seferihisar ve Menderes). Yalnız Ürkmez, Doğanbey, Payamlı, Mersinalanı, Gümüldür, Özdere ilgilendirir; Akarca, Kavakdere, merkez haber değil. "OKUNAMADI" derse "kesinti yok" deme. Arıza kesintisi birkaç saat sürer: okey gelince yayından hemen önce tekrar bak, bittiyse paylaşma.
- Kapsam (1.1.2027): önce Ürkmez ve mahalleleri; sonra Seferihisar ve Menderes'ten önemli olanlar; İzmir genelinden yalnız bizimkilerin cebine ya da yoluna dokunanlar (yakıt, otoyol, otobüs, hastane, hava). Siyaset, başka şehirler, magazin yok. Günde toplam 1-3. `izmirhaber` ve `menderesbel` sayfalarına da bak, fotoğraflarını kullanma.
- Bildirim: uygulama kendiliğinden haber vermiyor. Uzun iş bitince, okey ya da izin gerekince, reklam soran ya da sorun olunca PushNotification at. Sıradan "bir şey yok" sonucunda atma.
- SAĞLAMLIK (1.1.2027, "varsayım yok"): okey istemeden önce her sayı, tarih, saat ve yeri kaynağın kendi sayfasını açarak doğrula; arama özeti ya da başka sayfanın gönderisi yetmez. Açılamayan site varsa ağ izni iste ya da "teyit edemedim" de. Yayından hemen önce bir daha bak, değiştiyse yayınlama ve sor.
  Kaynaklar: otoyol https://www.kgm.gov.tr/Sayfalar/KGM/SiteTr/Otoyollar/UcretlerYeni.aspx (İzmir-Çeşme PDF'i); akaryakıt https://www.aytemiz.com.tr/akaryakit-fiyatlari/motorin-fiyatlari/izmir-motorin-fiyati (Seferihisar satırı) ve haberturk.com.
- Haberleri gün içine yay: aralarında en az 1,5 saat olsun, hava durumu 08:30 ve eczane 18:30 ile çakışmasın, günde en çok 3.

## Kaynak listesi (16:23'te hepsine; 08:23 ve 20:23'te yalnız ana 5 sayfa, MGM, su.py, siteler.py)
- Instagram (business_discovery): seferihisarbel, olusumhaber, menderesanlik, urkmez_bengiler_mah_muhtarligi, payamli_mahallesi_muhtarligi; 1.1.2027'de eklenenler: izmirhaber, menderesbel, mendereskaymakamligi, menderesgundem, egetelgraf, izmirbuyuksehirbelediyesi, eshotgm, izmirobm (orman), izmiritfaiyesi, izmirtarim, seferikeci. Yeni eklenenlerde yalnız bölge adı geçen ya da herkesi etkileyen paylaşıma bak; ziyaret, kutlama, siyaset alma.
- Siteler: `python3 -I haber/siteler.py` Seferihisar Belediyesi, Medya Ege (Ürkmez), Egede Son Söz (Seferihisar, Menderes), Ege Telgraf, Yeni Bakış, Haber Ekspres başlıklarını verir. Sonra haberin sayfasını aç, tarihini oku.
- Belediye resmî: https://www.seferihisar.bel.tr/kararlar (meclis gündemi ve kararları; PDF taranmış, `pdftoppm` ile resme çevirip oku), /duyurular, /ihaleler. Meclis gündemindeki konu "görüşülecek" diye yazılır, karar çıkmadan "yapılacak" denmez.
- Kesinti: `haber/su.py`. Elektrik: GDZ'nin listesini her gün Haber Ekspres yayınlıyor.
- Güçlü ve sağlam haber akışa gönderi (post) olarak da hazırlanır (kullanıcı 1.1.2027): `node haber/post.js girdi.json cikti.jpg`. Ücretsiz arşiv fotoğrafında `foto_ad` alanına çekenin adı yazılır.
- Ağ erişimi 1.1.2027'de tamamen açıldı, site için izin kartı çıkarma.
- Hikâye tasarımı haberin türüne göre değişir (kullanıcı 1.1.2027 okeyledi): girdide `tur`: uyari, haber, guzel, aci, davet. Müzik de aynı tür.
- Gönderide ve yeni haberde, "hemen çıkalım" dense bile önce görsel ve açıklama yazısı kullanıcıya gösterilir; okuyup okey verince yayınlanır (1.1.2027).
- Yerleşimi farklı kalıplar: `node haber/kalip.js girdi.json cikti.png|cikti.mp4 [muzik.m4a]`, örnek girdiler `haber/ornek/`. gazete: satış/ihale, tv: uyarı/son dakika, rakam: zam/fiyat, foto: güzel haber, kart: toplantı/duyuru, takvim: etkinlik/son gün, liste: günün özeti, dergi: video duyurusu, kesinti: su/elektrik. `gonderi:true` tv ve gazetede 1080x1350 gönderi yapar. Acı haber hep story.js tur:aci. Logonun arkasına beyaz kutu koyma.
- Mesajla haber/video gönderene "isminizi yazalım mı?" diye SORMA, isim konusunu hiç açma; kendisi isterse konuş (kullanıcı, 1.1.2027). Yalnız teşekkür et, yer ve saat sor. Yayında "takipçimiz" yeter.

## Düzenli tanıtım hikâyeleri (kullanıcı 1.1.2027 okeyledi)
- 21:00: ihbar (kırmızı) Salı-Perşembe-Cumartesi, reklam (mavi) Çarşamba-Pazar. `tanitim/paylas.sh ihbar|reklam "TARİH 21:00"`. Görseller `tanitim/`. Haberleri 21:00'e koyma.
- FACEBOOK GÖRÜNÜRLÜĞÜ (1.1.2027): uygulama 23:45'e kadar yayınlanmamış moddaydı, API'den atılanları yabancılar göremiyordu. Uygulama "Yayınla"ndı, düzeldi. Facebook'a reels ya da gönderi attıktan sonra yalnız API cevabına güvenme: adresi girişsiz tarayıcı gibi aç, sayfada `og:title` var mı bak; yoksa kullanıcıya bildir.
- Meclis haberlerinde neyin kesin, neyin bekleyen olduğu ilk bakışta anlaşılsın (kullanıcı 1.1.2027: "onaylandı mı, görüşülecek mi anlayamıyorum"). Karar çıkmadıysa başlıkta da belli olsun.
- Adobe bağlı (önce adobe_mandatory_init). Yapabildikleri: image_generative_expand ile yatay fotoğrafı hikâye boyuna uzatma, ücretsiz Adobe Stock (asset_search, pricing free), arka plan silme, renk, font, ses temizleme. Sıfırdan görsel ÜRETEMEZ. Uzatırken yalnız gökyüzü, deniz gibi boş yerleri uzat; uydurma ev, yol çıkarsa haberde kullanma. Görselde önce kullanıcının fotoğrafı, sonra Adobe, en son ElevenLabs.
- İhbar ve şikâyet mesajları (2 Ocak): kibar, tarafsız, halkın yanında; emir kipi ve tuhaf laf yok. Bilinmeyen konu kullanıcıya sorulur. İçerik hemen hazırlanmaz, önce kullanıcıyla fikirleşilir.
