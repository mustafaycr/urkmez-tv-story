#!/usr/bin/env bash
# muzik: muzik/haber-uyari.m4a, haber-haber.m4a, haber-guzel.m4a, haber-aci.m4a, haber-davet.m4a
# haber/video-yap.sh ust.png cekim.mp4 cikti.mp4 [baslangic sn] [kaydırma pikseli, çift sayı] [muzik]  -> 13 sn haber hikâyesi
# Çekim K piksel aşağı kaydırılır, üstte açılan yer gökyüzünün yansımasıyla dolar (başlık sisinin altında kalır).
# ust.png: story.js'in foto:"VIDEO" çıktısı. Çekim tam ekran oynar.
set -euo pipefail
FF=$(python3 -c 'import imageio_ffmpeg as i;print(i.get_ffmpeg_exe())'); K=${5:-160}; M=${6:-$(dirname "$0")/../muzik/haber-haber.m4a}
"$FF" -v error -y -ss "${4:-0}" -t 13 -i "$2" -loop 1 -framerate 30 -i "$1" -i "$M" -t 13 -filter_complex \
"[0:v]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,unsharp=5:5:0.5,split[a][b];[b]crop=1080:$K:0:0,vflip[t];[t][a]vstack,crop=1080:1920:0:0[v];[1:v]format=rgba[u];[v][u]overlay=0:0:shortest=1,scale=out_range=tv:out_color_matrix=bt709,format=yuv420p[o]" \
 -map '[o]' -map 2:a -af "afade=t=out:st=12:d=1" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
 -c:v libx264 -preset medium -crf 19 -maxrate 12M -bufsize 20M -c:a aac -b:a 160k -ar 48000 -movflags +faststart "$3"
"$FF" -hide_banner -i "$3" 2>&1 | grep -E 'Duration|Video:|Audio:'
