#!/usr/bin/env bash
# Pair a fitted cue with the visual it belongs to, so it can be judged in
# context. A cue auditioned on its own tells you almost nothing: what matters
# is whether the strike lands on the flash, and whether it wears well when
# you have seen it for the two-hundredth time.
#
#   tools/syncpreview.sh <cue> <fitted.wav> <out.mp4> [vertical]
#
# <cue> picks the visual: an alert name maps to alerts/alert-<cue>.webm,
# "stinger" and "bumper" to the files in transitions/. Pass a 4th argument to
# use the portrait alert from vertical/ instead.
set -euo pipefail
B="$(cd "$(dirname "$0")/.." && pwd)"
cue="$1"; wav="$2"; out="$3"; orient="${4:-}"

case "$cue" in
  stinger) vid="$B/transitions/stinger.webm"; W=960;  H=540 ;;
  bumper)  vid="$B/transitions/bumper.mp4";   W=960;  H=540 ;;
  *)
    if [ -n "$orient" ]; then vid="$B/vertical/alert-$cue.webm"
    else vid="$B/alerts/alert-$cue.webm"; fi
    W=$(ffprobe -v error -select_streams v -show_entries stream=width  -of csv=p=0 "$vid")
    H=$(ffprobe -v error -select_streams v -show_entries stream=height -of csv=p=0 "$vid")
    ;;
esac
[ -f "$vid" ] || { echo "no visual for cue '$cue' at $vid" >&2; exit 1; }

# Alert and stinger art is alpha; flatten onto a neutral grey so it reads the
# way it will over gameplay rather than over white.
#
# The cue is shorter than the visual (1.3s against a 4.4s alert), so the audio
# is padded with silence to the visual's length. Without apad, -shortest cuts
# the animation off at the end of the sound and you never see the part that
# matters -- the panel settling after the strike.
if [[ "$vid" == *.webm ]]; then
  ffmpeg -y -loglevel error -f lavfi -i "color=c=0x2E3238:s=${W}x${H}" \
    -c:v libvpx-vp9 -i "$vid" -i "$wav" \
    -filter_complex "[0:v][1:v]overlay=0:0:shortest=1[v];[2:a]apad[a]" \
    -map "[v]" -map "[a]" -c:v libx264 -pix_fmt yuv420p -crf 20 \
    -c:a aac -b:a 192k -shortest "$out"
else
  ffmpeg -y -loglevel error -i "$vid" -i "$wav" \
    -filter_complex "[1:a]apad[a]" \
    -map 0:v -map "[a]" -c:v libx264 -pix_fmt yuv420p -crf 20 \
    -c:a aac -b:a 192k -shortest "$out"
fi
printf '  %-10s %s\n' "$cue" "$out"
