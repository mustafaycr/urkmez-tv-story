#!/usr/bin/env bash
# gonderi/paylas.sh AD "YYYY-AA-GG SS:DD"   gonderi/AD.jpg + AD.txt'yi o saatte Instagram akışında ve Facebook sayfasında paylaşır (yalnız kullanıcının okeylediği)
# gonderi/paylas.sh --deneme AD             Instagram'a hazırlatır, YAYINLAMAZ
# AD.ig / AD.fb dosyaları kilittir: aynı gönderi ikinci kez çıkmaz.
set -euo pipefail; export TZ=Europe/Istanbul; cd "$(dirname "$0")/.."
G=https://graph.facebook.com/v27.0; IG=17841411509011668; P=747329942329398; T=$(mktemp -d)
dur(){ echo "DURDU: $*"; exit 1; }; al(){ python3 -I -c 'import json,sys
try: print(json.load(sys.stdin).get(sys.argv[1],""))
except Exception: print("")' "$1"; }
DENEME=0; [ "$1" != --deneme ] || { DENEME=1; shift; }; A=gonderi/$1
git pull -q --ff-only origin main || dur "depo güncellenemedi"; [ -f "$A.jpg" ] && [ -s "$A.txt" ] || dur "dosya eksik"
if [ $DENEME = 0 ]; then S=$(date -d "$2" +%s); F=$((S-$(date +%s))); [ $F -le 1500 ] || dur "saate daha çok var"; [ $F -ge -7200 ] || dur "saat 2 saatten fazla geçti"; fi
[ "$(curl -sS -m 30 "$G/$IG?fields=username" | al username)" = urkmez.tv ] || dur "Instagram hesabı doğrulanamadı"
[ "$(curl -sS -m 30 "$G/me?fields=id" | al id)" = $P ] || dur "Facebook sayfası doğrulanamadı"
U=https://raw.githubusercontent.com/mustafaycr/urkmez-tv-story/$(git log -1 --format=%H -- "$A.jpg")/$A.jpg
curl -sSf -m 60 --retry 4 --retry-all-errors -o "$T/k" "$U" && cmp -s "$T/k" "$A.jpg" || dur "adres doğrulanamadı"
if [ ! -e "$A.ig" ]; then
  K=$(curl -sS -m 60 -X POST "$G/$IG/media" --data-urlencode "image_url=$U" --data-urlencode "caption@$A.txt" | tee "$T/m" | al id); [ -n "$K" ] || dur "taslak olmadı: $(cat "$T/m")"
  D=; for i in $(seq 1 20); do D=$(curl -sS -m 30 "$G/$K?fields=status_code" | al status_code); case "$D" in FINISHED|ERROR) break;; esac; sleep 3; done
  [ "$D" = FINISHED ] || dur "Instagram taslağı hazır olmadı: $D"; echo "taslak hazır"
fi
[ $DENEME = 0 ] || { echo "DENEME tamam, yayınlanmadı"; exit 0; }
B=$((S-$(date +%s))); [ $B -le 0 ] || sleep $B
if [ ! -e "$A.ig" ]; then
  M=$(curl -sS -m 60 -X POST "$G/$IG/media_publish" -d "creation_id=$K" | tee "$T/p" | al id) || true
  [ -n "$M" ] || dur "yayın cevabı belirsiz, tekrar denemeden /$IG/media listesine bak: $(cat "$T/p")"
  echo "$M" > "$A.ig"; echo "IG YAYINLANDI $(curl -sS -m 30 "$G/$M?fields=permalink" | al permalink)"
fi
if [ ! -e "$A.fb" ]; then
  R=$(curl -sS -m 90 -X POST "$G/$P/photos" --data-urlencode "url=$U" --data-urlencode "message@$A.txt") || true; M=$(echo "$R" | al post_id)
  if [ -n "$M" ]; then echo "$M" > "$A.fb"; echo "FB YAYINLANDI $M"; else echo "FB cevabı belirsiz, tekrar denemeden /$P/feed listesine bak: ${R:0:300}"; fi
fi
git add gonderi; git commit -qm "Gönderi yayınlandı: $1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Pw4QpRbJTYSkxhcnH7yUJy"; git push -q origin HEAD:main || echo "UYARI: kayıt gönderilemedi"
