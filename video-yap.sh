#!/usr/bin/env bash
# ./video-yap.sh gorsel.jpg cikti.mp4  -> 13 saniyelik müzikli story videosu
set -euo pipefail
cd "$(dirname "$0")"
python3 -c 'import imageio_ffmpeg' 2>/dev/null || pip install -q imageio-ffmpeg
FF=$(python3 -c 'import imageio_ffmpeg as i;print(i.get_ffmpeg_exe())')
rm -f "$2"
"$FF" -v error -y -loop 1 -framerate 30 -i "$1" -i muzik/story.m4a -t 13 \
 -vf "scale=1080:1920:in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p" \
 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
 -c:v libx264 -preset medium -tune stillimage -crf 18 -c:a aac -b:a 160k -ar 48000 -movflags +faststart "$2"
"$FF" -hide_banner -i "$2" 2>&1 | grep -E 'Duration|Video:|Audio:'
