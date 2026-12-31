#!/usr/bin/env bash
# reels/paylas.sh AD "YYYY-AA-GG SS:DD"   reels/AD içindeki videoyu o saatte Reels olarak yayınlar
# reels/paylas.sh AD --deneme             taslağı hazırlar ama YAYINLAMAZ
set -euo pipefail; export TZ=Europe/Istanbul
cd "$(dirname "$0")/.."; G=https://graph.facebook.com/v27.0; IG=17841411509011668; K=reels/$1; T=$(mktemp -d)
dur(){ echo "DURDU: $*"; exit 1; }; al(){ python3 -I -c 'import json,sys;print(json.load(sys.stdin).get(sys.argv[1],""))' "$1"; }
git pull -q --ff-only origin main || dur "depo güncellenemedi"
[ ! -e "$K/yayin" ] || dur "bu Reels zaten yayınlandı"
if [ "$2" != --deneme ]; then H=$(date -d "$2" +%s); F=$((H-$(date +%s))); [ $F -le 1500 ] || dur "daha erken"; [ $F -ge -7200 ] || dur "saat çok geçti"; fi
[ "$(curl -sS -m 30 "$G/$IG?fields=username" | al username)" = urkmez.tv ] || dur "hesap urkmez.tv olarak doğrulanamadı"
U=https://raw.githubusercontent.com/mustafaycr/urkmez-tv-story/$(git rev-parse HEAD)/$K
for f in video.mp4 kapak.jpg; do for i in 1 2 3 4 5; do curl -sSf -m 90 -o "$T/k" "$U/$f" && cmp -s "$T/k" "$K/$f" && break; [ $i = 5 ] && dur "adres doğrulanamadı: $f"; sleep 5; done; done
C=$(curl -sS -m 60 -X POST "$G/$IG/media" --data-urlencode media_type=REELS --data-urlencode "video_url=$U/video.mp4" --data-urlencode "cover_url=$U/kapak.jpg" --data-urlencode "caption@$K/aciklama.txt" --data-urlencode share_to_feed=true | tee "$T/m" | al id)
[ -n "$C" ] || dur "taslak kabul edilmedi: $(cat "$T/m")"
D=; for i in $(seq 1 120); do D=$(curl -sS -m 30 "$G/$C?fields=status_code" | al status_code); [ "$D" = FINISHED ] && break; [ "$D" = ERROR ] && dur "taslak hatası: $(curl -sS -m 30 "$G/$C?fields=status")"; sleep 5; done
[ "$D" = FINISHED ] || dur "taslak hazır olmadı: $D"; echo "taslak hazır"
[ "$2" != --deneme ] || { echo "DENEME tamam, yayınlanmadı"; exit 0; }
B=$((H-$(date +%s))); [ $B -le 0 ] || sleep $B
P=$(curl -sS -m 60 -X POST "$G/$IG/media_publish" --data-urlencode "creation_id=$C" | tee "$T/p" | al id)
[ -n "$P" ] || dur "yayın cevabı belirsiz, tekrar denemeden /media listesine bak: $(cat "$T/p")"
echo "$P" > "$K/yayin"; echo "YAYINLANDI $(curl -sS -m 30 "$G/$P?fields=permalink" | al permalink)"
git add "$K/yayin"; git commit -q -m "Reels yayınlandı: $1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Pw4QpRbJTYSkxhcnH7yUJy"; git push -q origin HEAD:main
facebook/reels.sh "$K/video.mp4" "$K/aciklama.txt" || echo "Facebook'a gidemedi, Instagram yayını tamam"
