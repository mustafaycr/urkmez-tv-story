#!/usr/bin/env bash
# ./paylas.sh            bugünün hava hikâyesini hazırlar, 08.30'da urkmez.tv'de yayınlar
# ./paylas.sh --deneme YYYY-AA-GG   her şeyi yapar ama YAYINLAMAZ
set -euo pipefail; export TZ=Europe/Istanbul
cd "$(dirname "$0")/.."; G=https://graph.facebook.com/v27.0; IG=17841411509011668
dur(){ echo "DURDU: $*"; exit 1; }; al(){ python3 -I -c 'import json,sys;print(json.load(sys.stdin).get(sys.argv[1],""))' "$1"; }
DENEME=0; GUN=$(date +%F); [ "${1:-}" = --deneme ] && { DENEME=1; GUN=$2; }
J=gorseller/hava-$GUN.jpg; M=gorseller/hava-$GUN.mp4; Y=gorseller/hava-$GUN.yayin; T=$(mktemp -d)
git pull -q --ff-only origin main || dur "depo güncellenemedi"
[ $DENEME = 1 ] || { [ ! -e "$Y" ] || dur "bugünkü hava hikâyesi zaten yayınlandı"; [ "$(date +%H%M)" -lt 1100 ] || dur "saat 11.00'i geçti"; }
[ "$(curl -sS -m 30 "$G/$IG?fields=username" | al username)" = urkmez.tv ] || dur "hesap urkmez.tv olarak doğrulanamadı"
node hava/veri.js "$GUN" "$T/v.json"; node hava/story.js "$T/v.json" "$T/s.png"
python3 -c 'import sys;from PIL import Image;Image.open(sys.argv[1]).convert("RGB").save(sys.argv[2],quality=93)' "$T/s.png" "$J"
rm -f "$M"; python3 -c 'import numpy,PIL,imageio_ffmpeg' 2>/dev/null || pip install -q numpy pillow imageio-ffmpeg || true
if node hava/story.js "$T/v.json" "$T/u.ust.png" && timeout 200 python3 hava/gercek.py "$T/v.json" "$T/u.ust.png" hava/cekim/urkmez-1.mp4 "$M"; then echo "video: gerçek drone çekimi"
else echo "UYARI: gerçek çekimli video yapılamadı, çizim deneniyor"; rm -f "$M"; node hava/story.js "$T/v.json" "$M" || { rm -f "$M"; echo "UYARI: çizim de yapılamadı, sabit resim kullanılacak"; }; fi
kaydet(){ git add gorseller; git diff --cached --quiet || git commit -q -m "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Pw4QpRbJTYSkxhcnH7yUJy"; git push -q origin HEAD:main; }
kaydet "Hava hikayesi $GUN"
taslak(){ # dosya, alan, bekleme turu (5 sn) -> K
  local U=https://raw.githubusercontent.com/mustafaycr/urkmez-tv-story/$(git rev-parse HEAD)/$1 i D=
  for i in 1 2 3 4 5; do curl -sSf -m 40 -o "$T/k" "$U" && cmp -s "$T/k" "$1" && break; [ $i = 5 ] && { echo "adres doğrulanamadı: $1"; return 1; }; sleep 4; done
  K=$(curl -sS -m 60 -X POST "$G/$IG/media" --data-urlencode media_type=STORIES --data-urlencode "$2=$U" | tee "$T/m" | al id); [ -n "$K" ] || { echo "taslak kabul edilmedi: $(cat "$T/m")"; return 1; }
  for i in $(seq 1 "$3"); do D=$(curl -sS -m 30 "$G/$K?fields=status_code" | al status_code); [ "$D" = FINISHED ] && return 0; [ "$D" = ERROR ] && break; sleep 5; done
  echo "taslak hazır olmadı: $1 $D"; return 1; }
echo "görsel: $PWD/$J"
if [ -e "$M" ] && taslak "$M" video_url 84; then echo "taslak: hareketli video"
elif taslak "$J" image_url 24; then echo "taslak: sabit resim (yedek)"; else dur "Instagram taslağı hazırlanamadı"; fi
[ $DENEME = 0 ] || { echo "DENEME tamam, yayınlanmadı"; exit 0; }
B=$(( $(date -d 08:30 +%s) - $(date +%s) )); [ $B -gt 0 ] && [ $B -le 540 ] && sleep $B
P=$(curl -sS -m 60 -X POST "$G/$IG/media_publish" --data-urlencode "creation_id=$K" | tee "$T/p" | al id)
[ -n "$P" ] || dur "yayın cevabı belirsiz, tekrar denemeden /stories listesine bak: $(cat "$T/p")"
echo "$P" > "$Y"; kaydet "Hava hikayesi yayınlandı $GUN"; echo "YAYINLANDI $(curl -sS -m 30 "$G/$P?fields=permalink" | al permalink)"
if [ -e "$M" ]; then facebook/hikaye.sh "$M" || echo "Facebook'a gidemedi, Instagram yayını tamam"; else echo "Facebook: video yok, atlandı"; fi
