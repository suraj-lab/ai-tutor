#!/usr/bin/env bash
# Transcribe every lecture video under lectures/ that has no .txt yet.
# Output: <video>.txt next to the video, timestamped lines from whisper-cli.
set -euo pipefail
cd "$(dirname "$0")/../lectures"
MODEL=${MODEL:-$HOME/.local/share/whisper/ggml-large-v3-turbo.bin}
tmp=$(mktemp --suffix=.wav); trap 'rm -f "$tmp"' EXIT

find . -name '*_default*.mp4' -print0 | sort -z | while IFS= read -r -d '' v; do
  out="${v%.mp4}.txt"
  [[ -s $out ]] && { echo "skip  $v"; continue; }
  echo "start $v"
  ffmpeg -nostdin -loglevel error -y -i "$v" -ar 16000 -ac 1 -c:a pcm_s16le "$tmp"
  whisper-cli -m "$MODEL" -l en -t 8 -np -f "$tmp" > "$out.part"
  mv "$out.part" "$out"   # only a finished transcript counts, so reruns resume cleanly
  echo "done  $v ($(wc -l < "$out") lines)"
done
