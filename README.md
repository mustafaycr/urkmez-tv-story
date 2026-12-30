# Ürkmez.tv nöbetçi eczane story'si

Her gün için nöbetçi eczane story görseli üretir.

- `node eczane-story.js cikti.png`: bugünün görselini İzmir Büyükşehir Belediyesi açık verisinden üretir (Playwright gerekir).
- `gorseller/`: paylaşılacak görseller, `YYYY-AA-GG.jpg`.
- `video-yap.sh`: görselden 13 saniyelik müzikli video yapar. `muzik/story.m4a` bu sayfa için üretilmiş özgün müziktir.
- `sablon.png`: boş şablon. `sablon-yap.py`, `ornek-tasarim.png` dosyasından üretir.

Story her gün 18:30 civarı paylaşılır, görselde ertesi sabah 08:30 bitişi yazar.

Kurallar: Betik `DURDU` derse o gün paylaşım yapılmaz. Yalnızca `ONAYLI` listesindeki eczaneler yayınlanır.
Telefonlarda esas kaynak İzmir Eczacı Odası'dır; belediye verisi bazı cep numaralarının başına 0232 koyuyor.
