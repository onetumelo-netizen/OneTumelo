#!/usr/bin/env bash
# Build a 9:16 Instagram Reel (1080x1920, H.264 + AAC) from a day's 8 slides plus a music track.
# Usage: make_reel.sh <slides_dir> <music.m4a> <out.mp4> [seconds_per_slide]
# Slide 1 is held a little longer (hook), each slide sits on a blurred copy of itself,
# slides cross-fade, and the music fades in and out.
set -euo pipefail
dir="$1"; music="$2"; out="$3"; per="${4:-3}"
fade=0.4
first=$(python3 -c "print($per + 1)")
inputs=(); filters=""; n=8
for i in $(seq 1 $n); do
  d=$per; [ "$i" = 1 ] && d=$first
  inputs+=(-loop 1 -t "$d" -i "$dir/$i.jpg")
  k=$((i-1))
  filters+="[$k:v]split[a$k][b$k];[a$k]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:2,eq=brightness=-0.08[bg$k];"
  filters+="[b$k]scale=1080:-2[fg$k];[bg$k][fg$k]overlay=(W-w)/2:(H-h)/2,setsar=1,fps=30,format=yuv420p[s$k];"
done
prev="s0"; offset=$(python3 -c "print($first - $fade)")
for i in $(seq 1 $((n-1))); do
  filters+="[$prev][s$i]xfade=transition=fade:duration=$fade:offset=$offset[x$i];"
  prev="x$i"; offset=$(python3 -c "print($offset + $per - $fade)")
done
total=$(python3 -c "print($first + ($n-1)*$per - ($n-1)*$fade)")
afade=$(python3 -c "print($total - 1.5)")
filters+="[$n:a]atrim=0:$total,afade=t=in:d=0.8,afade=t=out:st=$afade:d=1.5[aout]"
ffmpeg -y -loglevel error "${inputs[@]}" -i "$music" -filter_complex "$filters" \
  -map "[$prev]" -map "[aout]" -c:v libx264 -preset veryfast -crf 22 -profile:v high -pix_fmt yuv420p \
  -c:a aac -b:a 160k -ar 44100 -movflags +faststart -t "$total" "$out"
echo "$out ($total s)"
