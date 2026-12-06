#!/usr/bin/env bash
# ---------------------------------------------------------------------------
# MS Studio — extract publish-ready thumbnails and stills from the masters.
# Thumbnails are pulled from the actual encodes, so what you see is what the
# video really looks like (no separate artwork that the video doesn't match).
# ---------------------------------------------------------------------------
set -euo pipefail
cd "$(dirname "$0")"
FF=./ffmpeg
mkdir -p thumbnails

# Broadcast/YouTube thumbnail: 1280x720, under 2 MB
thumb () {  # src  time  out
  $FF -hide_banner -y -ss "$2" -i "$1" -frames:v 1 \
      -vf "scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720" \
      -q:v 3 "thumbnails/$3" 2>/dev/null
  printf '  %-42s %s\n' "$3" "$(du -h "thumbnails/$3" | cut -f1)"
}

# Vertical cover: 1080x1920
vthumb () {  # src  time  out
  $FF -hide_banner -y -ss "$2" -i "$1" -frames:v 1 \
      -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" \
      -q:v 3 "thumbnails/$3" 2>/dev/null
  printf '  %-42s %s\n' "$3" "$(du -h "thumbnails/$3" | cut -f1)"
}

echo "==> 16:9 thumbnails (1280x720)"
[ -f daddy-cool-30s-particle-dissolve.mp4 ] && {
  thumb daddy-cool-30s-particle-dissolve.mp4 10.0 thumb-hero-hold.jpg
  thumb daddy-cool-30s-particle-dissolve.mp4 27.0 thumb-hero-mid-dissolve.jpg
  thumb daddy-cool-30s-particle-dissolve.mp4 29.0 thumb-hero-fade.jpg
}
[ -f daddy-cool-style-original-1080p.mp4 ] && thumb daddy-cool-style-original-1080p.mp4 8.0 thumb-amber-hold.jpg
[ -f widescreen-16x9-cyan.mp4 ] && thumb widescreen-16x9-cyan.mp4 8.0 thumb-cyan-hold.jpg

echo "==> 9:16 covers (1080x1920)"
[ -f shorts-9x16-amber.mp4 ] && vthumb shorts-9x16-amber.mp4 8.0 thumb-shorts-amber.jpg
[ -f shorts-9x16-cyan-dissolve.mp4 ] && {
  vthumb shorts-9x16-cyan-dissolve.mp4 10.0 thumb-shorts-cyan-hold.jpg
  vthumb shorts-9x16-cyan-dissolve.mp4 27.0 thumb-shorts-cyan-dissolve.jpg
}

echo
echo "All thumbnails are frames from the delivered masters — the thumbnail"
echo "always matches the video, which is both an honesty rule and a CTR win."
