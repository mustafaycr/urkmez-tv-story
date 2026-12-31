#!/usr/bin/env bash
# facebook/reels.sh video.mp4 aciklama.txt   videoyu urkmez.tv Facebook sayfasında Reels olarak yayınlar
# facebook/reels.sh video.mp4 aciklama.txt --deneme   yükler ama YAYINLAMAZ
# Aynı video ikinci kez yayınlanmaz (video.fb dosyası kilittir). Anahtarı proxy ekler.
set -euo pipefail; G=https://graph.facebook.com/v27.0; P=747329942329398; F=$1; A=$2; Y=${F%.*}.fb
dur(){ echo "FB DURDU: $*"; exit 1; }; al(){ python3 -I -c 'import json,sys
try: print(json.load(sys.stdin).get(sys.argv[1],""))
except Exception: print("")' "$1"; }
[ -f "$F" ] && [ -f "$A" ] || dur "dosya yok"; [ ! -e "$Y" ] || dur "bu video Facebook'ta zaten yayınlandı"
[ "$(curl -sS -m 20 "$G/me?fields=id" | al id)" = $P ] || dur "sayfa urkmez.tv olarak doğrulanamadı"
R=$(curl -sS -m 30 -X POST "$G/$P/video_reels" -d upload_phase=start); V=$(echo "$R" | al video_id); [ -n "$V" ] || dur "başlatılamadı: $R"
R=$(curl -sS -m 100 -X POST "https://rupload.facebook.com/video-upload/v27.0/$V" -H "offset: 0" -H "file_size: $(stat -c %s "$F")" -H "Content-Type: application/octet-stream" --data-binary "@$F") || true
[ "$(echo "$R" | al success)" = True ] || dur "yüklenemedi: ${R:0:400}"
echo "yüklendi: $V"; [ "${3:-}" != --deneme ] || { echo "DENEME tamam, yayınlanmadı"; exit 0; }
R=$(curl -sS -m 60 -X POST "$G/$P/video_reels" -d upload_phase=finish -d "video_id=$V" -d video_state=PUBLISHED --data-urlencode "description@$A") || true
[ "$(echo "$R" | al success)" = True ] || dur "yayın cevabı belirsiz, tekrar denemeden /$P/video_reels listesine bak: ${R:0:400}"
echo "$R" >/dev/null; echo "$V" > "$Y"; echo "FB YAYINLANDI $(cat "$Y")"
( cd "$(dirname "$Y")"; git add "$(basename "$Y")"; git commit -q -m "Facebook: $(basename "$F")

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Pw4QpRbJTYSkxhcnH7yUJy"; git pull -q --rebase origin main; git push -q origin HEAD:main ) || echo "UYARI: kayıt depoya gönderilemedi"
