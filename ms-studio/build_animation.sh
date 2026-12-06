#!/usr/bin/env bash
# ---------------------------------------------------------------------------
# MS Studio — ORIGINAL cinematic motion piece (v2)
#
# 100% generated. NO sampled footage, stills, vocals, melody, or lyrics from
# Boney M. / T-Series / the KING film or anyone else. Publishing this is safe.
#
# v2 fixes over v1:
#   - dropped screen-blending of complementary colours (it produced magenta);
#     glow is now an additive luminance field built with geq, so the warm key
#     light stays amber and the background stays cold navy
#   - title composited with 'lighten' instead of 'screen', so white type stays
#     white and crisp instead of being washed into the background
#   - removed the third-party lyric from the on-screen text
# ---------------------------------------------------------------------------
set -euo pipefail
cd "$(dirname "$0")"

FF=./ffmpeg
FONT=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
W=1920; H=1080; FPS=30; DUR=12
OUT="${1:-ms-studio-original-motion-1080p.mp4}"

if [ ! -f disco_bed.m4a ]; then
  "${PYTHON:-python3}" generate_music.py disco_bed.wav
  $FF -hide_banner -y -i disco_bed.wav -c:a aac -b:a 192k disco_bed.m4a
fi

$FF -hide_banner -y \
  -f lavfi -i "gradients=s=${W}x${H}:c0=#04060A:c1=#0A1220:x0=0:y0=0:x1=${W}:y1=${H}:d=${DUR}:r=${FPS}:speed=0.006" \
  -f lavfi -i "color=c=black:s=${W}x${H}:d=${DUR}:r=${FPS}" \
  -f lavfi -i "color=c=black:s=${W}x${H}:d=${DUR}:r=${FPS}" \
  -f lavfi -i "color=c=black:s=${W}x${H}:d=${DUR}:r=${FPS}" \
  -i disco_bed.m4a \
  -filter_complex "
    [0:v]format=rgb24[bg];

    [1:v]format=gray,geq=lum='255*exp(-1.5*(pow((X-960)/640,2)+pow((Y-540)/430,2)))*(0.60+0.40*abs(sin(2*PI*T*2)))'[warmmask];
    [warmmask]format=rgb24,colorchannelmixer=rr=1.00:gg=0.66:bb=0.20[warm];

    [2:v]format=gray,geq=lum='255*exp(-1.1*(pow((X-340)/700,2)+pow((Y-120)/420,2)))'[coolmask];
    [coolmask]format=rgb24,colorchannelmixer=rr=0.30:gg=0.72:bb=1.00[cool];

    [bg][warm]blend=all_mode=addition:all_opacity=0.80[b1];
    [b1][cool]blend=all_mode=addition:all_opacity=0.45[b2];
    [b2]eq=contrast=1.08:brightness=-0.02:saturation=0.50[base];

    [3:v]format=rgb24,
      drawtext=fontfile=${FONT}:text='DADDY':fontsize=372:fontcolor=0xF4F6F8:x=(w-text_w)/2:y=128,
      drawtext=fontfile=${FONT}:text='COOL':fontsize=448:fontcolor=0xF4F6F8:x=(w-text_w)/2:y=498[title];

    [title]gblur=sigma=30[halo];
    [base][halo]blend=all_mode=addition:all_opacity=0.30[b3];
    [b3][title]blend=all_mode=lighten[b4];

    [b4]drawtext=fontfile=${FONT}:text='ORIGINAL SCORE  ·  ORIGINAL FRAMES  ·  NO SAMPLES':
        fontsize=34:fontcolor=0xE9C27A:x=(w-text_w)/2:y=h-176:alpha='min(1,(t-0.6)/0.8)'[b5];
    [b5]drawtext=fontfile=${FONT}:text='MS STUDIO':
        fontsize=28:fontcolor=0x8FA6BB:x=(w-text_w)/2:y=h-96:alpha='min(1,(t-1.3)/0.8)'[b6];

    [b6]eq=contrast=1.12:saturation=0.58,vignette=angle=PI/3.1,
      chromashift=crh=2:cbh=-2,noise=alls=7:allf=t+u,format=yuv420p[vout]
  " \
  -map "[vout]" -map 4:a \
  -t ${DUR} -r ${FPS} -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -movflags +faststart "$OUT" 2>&1 | tail -4

echo "---"; ls -lh "$OUT"
