#!/usr/bin/env bash
# ---------------------------------------------------------------------------
# MS Studio — rebuild the pack.
#
#   ./build_all.sh              audio beds only, then remux if frames exist
#   ./build_all.sh --remux      remux existing frames -> MP4s (fastest)
#   ./build_all.sh --full       regenerate every frame too (~30 min)
#
# Interpreter resolution: $PYTHON -> python3 -> python (must have numpy+pillow).
# Fixed 2026-12-04: previously this script always triggered a full render,
# because it tested for frame dirs that are deleted after delivery.
# ---------------------------------------------------------------------------
set -euo pipefail
cd "$(dirname "$0")"

FF=./ffmpeg
MODE=audio
case "${1:-}" in
  --full)  MODE=full ;;
  --remux) MODE=remux ;;
  "")      MODE=audio ;;
  *) echo "ERROR: unknown option '$1' (use --remux or --full)"; exit 2 ;;
esac

# ---- interpreter resolution (portable) ------------------------------------
if [ -n "${PYTHON:-}" ]; then
  PY="$PYTHON"
else
  PY=""
  for cand in python3 python; do
    if command -v "$cand" >/dev/null 2>&1; then PY="$cand"; break; fi
  done
fi
[ -n "$PY" ] || { echo "ERROR: no python found. Set PYTHON=/path/to/python"; exit 1; }
"$PY" -c "import numpy, PIL" 2>/dev/null || {
  echo "ERROR: $PY is missing numpy and/or pillow."
  echo "       pip install numpy pillow    (or set PYTHON=/path/to/venv/bin/python)"
  exit 1
}

# ---- ffmpeg resolution (local binary, else PATH) --------------------------
if [ ! -x "$FF" ]; then
  if command -v ffmpeg >/dev/null 2>&1; then
    FF=ffmpeg
  else
    echo "ERROR: no ffmpeg. Place a binary at ./ffmpeg or install ffmpeg on PATH."
    exit 1
  fi
fi

echo "interpreter: $PY"
echo "ffmpeg     : $FF"
echo "mode       : $MODE"

encode () {  # frames_dir  audio  out  crf
  local d="$1" a="$2" o="$3" crf="${4:-20}"
  if [ ! -d "$d" ]; then
    echo "    skip  $o  (no frames — cannot remux)"
    return 1
  fi
  local n; n=$(ls "$d" | wc -l)
  echo "    build $o  <- $n frames"
  $FF -hide_banner -y -framerate 30 -i "$d/f%04d.png" -i "$a" \
      -c:v libx264 -preset medium -crf "$crf" -pix_fmt yuv420p \
      -c:a aac -b:a 192k -shortest -movflags +faststart "$o" 2>&1 | tail -1
  return 0
}

# ---- 1. audio -------------------------------------------------------------
if [ "$MODE" != "remux" ]; then
  echo "==> audio beds"
  if [ "$MODE" = "full" ] || [ ! -f disco_bed.wav ]; then
    "$PY" generate_music.py disco_bed.wav
  else
    echo "    keep  disco_bed.wav"
  fi
  [ -f disco_bed.m4a ] || $FF -hide_banner -y -i disco_bed.wav -c:a aac -b:a 192k disco_bed.m4a
  if [ "$MODE" = "full" ] || [ ! -f disco_score_30s.wav ]; then
    "$PY" generate_score.py disco_score_30s.wav
  else
    echo "    keep  disco_score_30s.wav"
  fi
fi

# ---- 2. frames ------------------------------------------------------------
if [ "$MODE" = "full" ]; then
  echo "==> rendering frames (this takes ~30 min on 2 cores)"
  "$PY" render_variant.py  16x9 amber frames_16x9_amber
  "$PY" render_variant.py  16x9 cyan  frames_16x9_cyan
  "$PY" render_variant.py  9x16 amber frames_9x16_amber
  "$PY" render_dissolve.py 16x9 amber frames_dissolve_16x9_amber
  "$PY" render_dissolve.py 9x16 cyan  frames_dissolve_9x16_cyan
else
  echo "==> frames: not rendering (mode=$MODE)"
fi

# ---- 3. encode ------------------------------------------------------------
echo "==> encode"
MISSING=0
encode frames_16x9_amber          disco_bed.m4a        daddy-cool-style-original-1080p.mp4  19 || MISSING=1
encode frames_16x9_cyan           disco_bed.m4a        widescreen-16x9-cyan.mp4             19 || MISSING=1
encode frames_9x16_amber          disco_bed.m4a        shorts-9x16-amber.mp4                20 || MISSING=1
encode frames_dissolve_16x9_amber disco_score_30s.wav  daddy-cool-30s-particle-dissolve.mp4 20 || MISSING=1
encode frames_dissolve_9x16_cyan  disco_score_30s.wav  shorts-9x16-cyan-dissolve.mp4        21 || MISSING=1

echo
if [ "$MISSING" = 1 ]; then
  echo "NOTE: some encodes were skipped because their frames are gone."
  echo "      Existing MP4s were left untouched. To rebuild frames:  ./build_all.sh --full"
fi
"$PY" manifest.py
