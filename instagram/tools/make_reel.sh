#!/usr/bin/env bash
# Build a 9:16 Instagram Reel (1080x1920, H.264 + AAC) from a day's 8 slides plus a music track.
# Usage: make_reel.sh <slides_dir> <music.m4a> <out.mp4> ["on-screen hook text"] [seconds_per_slide]
# Faceless-reel format (see instagram/PLAYBOOK.md):
#  - an on-screen hook line in big bold type sits above the slide from frame 0 to the end
#  - fast pacing: slide 1 holds 3 s, the rest ~2.2 s (about 16 s total, so people rewatch to read)
#  - each slide slowly zooms in (motion keeps the algorithm and the eye from treating it as a still)
#  - music starts at full volume immediately (no slow fade-in) and fades out at the end
set -euo pipefail
dir="$1"; music="$2"; out="$3"; hook="${4:-}"; per="${5:-2.2}"
here="$(cd "$(dirname "$0")" && pwd)"
fade=0.3; first=3.0; n=8; fps=30
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
if [ -n "$hook" ]; then python3 "$here/hook_overlay.py" "$hook" "$tmp/hook.png" >/dev/null; fi
inputs=(); filters=""
for i in $(seq 1 $n); do
  d=$per; [ "$i" = 1 ] && d=$first
  frames=$(python3 -c "print(int(round($d*$fps))+2)")
  inputs+=(-loop 1 -framerate $fps -t "$d" -i "$dir/$i.jpg")
  k=$((i-1))
  filters+="[$k:v]split[a$k][b$k];[a$k]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:2,eq=brightness=-0.18[bg$k];"
  filters+="[b$k]scale=2000:-2,zoompan=z='1+0.035*on/$frames':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1000x1250:fps=$fps[fg$k];"
  filters+="[bg$k][fg$k]overlay=40:440:shortest=1,setsar=1,fps=$fps,format=yuv420p[s$k];"
done
prev="s0"; offset=$(python3 -c "print($first - $fade)")
for i in $(seq 1 $((n-1))); do
  filters+="[$prev][s$i]xfade=transition=fade:duration=$fade:offset=$offset[x$i];"
  prev="x$i"; offset=$(python3 -c "print($offset + $per - $fade)")
done
total=$(python3 -c "print(round($first + ($n-1)*$per - ($n-1)*$fade, 2))")
afade=$(python3 -c "print($total - 1.2)")
vin=$n; ain=$n
if [ -n "$hook" ]; then
  inputs+=(-loop 1 -i "$tmp/hook.png"); ain=$((n+1))
  filters+="[$prev][$n:v]overlay=0:0:shortest=1,format=yuv420p[vout];"
else
  filters+="[$prev]null[vout];"
fi
filters+="[$ain:a]atrim=0:$total,afade=t=in:d=0.1,afade=t=out:st=$afade:d=1.2[aout]"
ffmpeg -y -loglevel error "${inputs[@]}" -i "$music" -filter_complex "$filters" \
  -map "[vout]" -map "[aout]" -c:v libx264 -preset veryfast -crf 21 -profile:v high -pix_fmt yuv420p -r $fps \
  -c:a aac -b:a 160k -ar 44100 -movflags +faststart -t "$total" "$out"
echo "$out ($total s)"
