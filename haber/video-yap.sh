#!/usr/bin/env bash
# haber/video-yap.sh ust.png cekim.mp4 cikti.mp4 [baslangic sn] [dikey konum 0-1] [muzik]  -> 13 sn haber hikâyesi
# ust.png: story.js'in foto:"VIDEO" çıktısı. Çekim y 440-1750 arasına, 1080x1310 oturur.
set -euo pipefail
FF=$(python3 -c 'import imageio_ffmpeg as i;print(i.get_ffmpeg_exe())'); M=${6:-$(dirname "$0")/../muzik/story.m4a}
"$FF" -v error -y -ss "${4:-0}" -t 13 -i "$2" -loop 1 -framerate 30 -i "$1" -i "$M" -t 13 -filter_complex \
"[0:v]scale=1080:1310:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1310:(iw-1080)/2:(ih-1310)*${5:-0.5},fps=30,unsharp=5:5:0.5,pad=1080:1920:0:440:white[v];[1:v]format=rgba[u];[v][u]overlay=0:0:shortest=1,scale=out_range=tv:out_color_matrix=bt709,format=yuv420p[o]" \
 -map '[o]' -map 2:a -af "afade=t=out:st=12:d=1" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
 -c:v libx264 -preset medium -crf 19 -maxrate 12M -bufsize 20M -c:a aac -b:a 160k -ar 48000 -movflags +faststart "$3"
"$FF" -hide_banner -i "$3" 2>&1 | grep -E 'Duration|Video:|Audio:'
