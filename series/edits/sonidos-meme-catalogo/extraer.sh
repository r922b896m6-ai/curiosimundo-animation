#!/usr/bin/env bash
# Regenera la biblioteca de sonidos meme a partir de los videos que mandó el usuario.
# Salida: series/edits/sonidos-meme/{calsoski,sfx}/*.mp3 (gitignored).
# Uso: bash extraer.sh [carpeta_de_uploads]
set -e
U=${1:-/root/.claude/uploads/c2cd491f-9435-57b9-ba65-752d257436ea}
O=$(cd "$(dirname "$0")/.." && pwd)/sonidos-meme
mkdir -p "$O/calsoski" "$O/sfx"
cut(){ ffmpeg -v error -y -ss "$2" -to "$3" -i "$1" -vn -af "afade=t=in:d=0.01,areverse,afade=t=in:d=0.04,areverse" -b:a 192k "$4"; }
A=$(ls "$U"/f925892f-*.mp4)   # "Sonidos que usa Calsoski"
B=$(ls "$U"/bc013427-*.mp4)   # "Free sound effects"
n=1
for r in "0 1.88" "2.29 3.47" "3.86 5.71" "6.06 9.85" "10.17 12.04" "12.37 14.59" "15.61 16.57" "17.49 17.97" \
         "19.07 20.24" "20.96 22.40" "22.69 25.58" "26.08 32.59" "33.03 36.21" "36.54 38.03" "38.30 40.33" \
         "40.73 41.90" "42.36 43.29" "43.77 46.57" "47.02 48.80" "49.26 51.40" "51.95 55.12"; do
  set -- $r; cut "$A" "$1" "$2" "$O/calsoski/$(printf %02d $n).mp3"; n=$((n+1))
done
for r in "fahh 0 2.37" "explosion 3.13 4.32" "enrique 4.70 5.83" "unknown_sound 6.39 13.05" "undertaker 13.69 18.88"; do
  set -- $r; cut "$B" "$2" "$3" "$O/sfx/$1.mp3"
done
echo "listo: $O"
