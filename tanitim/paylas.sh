#!/usr/bin/env bash
# tanitim/paylas.sh ihbar|reklam "YYYY-AA-GG SS:DD"   düzenli tanıtım hikâyesini o saatte Instagram + Facebook'ta yayınlar
# tanitim/paylas.sh --deneme ihbar|reklam             hazırlatır ama YAYINLAMAZ
# Kilit: tanitim/kayit/AD-TARİH.yayin (aynı afiş aynı gün iki kere çıkmaz)
set -euo pipefail; export TZ=Europe/Istanbul
cd "$(dirname "$0")/.."; G=https://graph.facebook.com/v27.0; IG=17841411509011668; T=$(mktemp -d)
dur(){ echo "DURDU: $*"; exit 1; }; al(){ python3 -I -c 'import json,sys;print(json.load(sys.stdin).get(sys.argv[1],""))' "$1"; }
DENEME=0; [ "$1" = --deneme ] && { DENEME=1; shift; }; AD=$1; M=tanitim/$AD.mp4; GUN=${2:-}; GUN=${GUN:0:10}; Y=tanitim/kayit/$AD-$GUN.yayin
git pull -q --ff-only origin main || dur "depo güncellenemedi"
case "$AD" in ihbar|reklam|ycr|masa) ;; *) dur "ad ihbar, reklam, ycr ya da masa olmalı";; esac; [ -e "$M" ] || dur "video yok: $M"
if [ $DENEME = 0 ]; then S=$(date -d "$2" +%s); [ ! -e "$Y" ] || dur "zaten yayınlandı"; F=$((S-$(date +%s))); [ $F -le 1500 ] || dur "saate daha çok var"; [ $F -ge -7200 ] || dur "saat 2 saatten fazla geçti"; fi
[ "$(curl -sS -m 30 "$G/$IG?fields=username" | al username)" = urkmez.tv ] || dur "hesap doğrulanamadı"
U=https://raw.githubusercontent.com/mustafaycr/urkmez-tv-story/$(git log -1 --format=%H -- "$M")/$M
curl -sSf -m 60 --retry 4 --retry-all-errors -o "$T/k" "$U" && cmp -s "$T/k" "$M" || dur "adres doğrulanamadı"
# tanitim/AD.etiket varsa içindeki hesap hikâyede etiketlenir
ET=(); E="tanitim/$AD.etiket"; [ ! -s "$E" ] || ET=(--data-urlencode "user_tags=[{\"username\":\"$(tr -d '@ \n' < "$E")\",\"x\":0.5,\"y\":0.85}]")
for d in 1 2 3; do D=; K=$(curl -sS -m 60 -X POST "$G/$IG/media" --data-urlencode media_type=STORIES --data-urlencode "video_url=$U" ${ET[@]+"${ET[@]}"} | tee "$T/m" | al id)
  [ -n "$K" ] && for i in $(seq 1 48); do D=$(curl -sS -m 30 "$G/$K?fields=status_code" | al status_code); case "$D" in FINISHED|ERROR) break;; esac; sleep 5; done
  [ "$D" = FINISHED ] && break; echo "deneme $d olmadı: $D $(cat "$T/m")"; done
[ "$D" = FINISHED ] || dur "Instagram taslağı hazırlanamadı"; echo "taslak hazır"
[ $DENEME = 0 ] || { echo "DENEME tamam, yayınlanmadı"; exit 0; }
B=$((S-$(date +%s))); [ $B -le 0 ] || sleep $B
P=$(curl -sS -m 60 -X POST "$G/$IG/media_publish" --data-urlencode "creation_id=$K" | tee "$T/p" | al id)
[ -n "$P" ] || dur "yayın cevabı belirsiz, tekrar denemeden /stories listesine bak: $(cat "$T/p")"
echo "$P" > "$Y"; echo "YAYINLANDI $(date +%T) $(curl -sS -m 30 "$G/$P?fields=permalink" | al permalink)"
git add "$Y"; git commit -qm "Tanıtım hikâyesi yayınlandı: $AD $GUN

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Pw4QpRbJTYSkxhcnH7yUJy"; git push -q origin HEAD:main
cp "$M" "${Y%.yayin}.mp4"; facebook/hikaye.sh "${Y%.yayin}.mp4" || echo "Facebook'a gidemedi, Instagram yayını tamam"
