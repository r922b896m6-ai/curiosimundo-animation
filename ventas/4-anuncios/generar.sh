#!/usr/bin/env bash
# Monta un anuncio vertical 1080x1920: clip + voz + subtítulos (.srt)
# Uso: ./generar.sh clip.mp4 voz.mp3 subs.srt salida.mp4
set -euo pipefail
clip="$1"; voz="$2"; subs="$3"; out="$4"
ffmpeg -y -i "$clip" -i "$voz" \
  -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,subtitles=${subs}:force_style='Fontsize=14,Bold=1,Alignment=2,MarginV=120,Outline=2'" \
  -map 0:v -map 1:a -c:v libx264 -preset medium -crf 20 -c:a aac -shortest -t 15 "$out"
