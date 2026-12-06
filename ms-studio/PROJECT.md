# MS Studio — Production Project

A self-contained motion-graphics production pack. **Everything is generated
from code in this folder** — no stock footage, no sampled audio, no third-party
artwork, no lyrics. That is the whole point of the project: you can publish and
monetise it without a licence from anyone.

## Start here

| If you want to… | Read / run |
|---|---|
| See what's delivered | `python3 manifest.py` |
| Read the handover sheet | `DELIVERY.md` |
| Rebuild everything | `./build_all.sh --full` |
| Rebuild just the audio | `./build_all.sh` |
| Pull thumbnails from the masters | `./make_thumbnails.sh` |
| Understand the design analysis | `README.md` |

## Deliverables

| ID | File | Dur | Aspect | Palette |
|---|---|---|---|---|
| D1 | `daddy-cool-style-original-1080p.mp4` | 12s | 16:9 | Amber |
| D2 | `widescreen-16x9-cyan.mp4` | 12s | 16:9 | Cyan |
| D3 | `shorts-9x16-amber.mp4` | 12s | 9:16 | Amber |
| D4 | `daddy-cool-30s-particle-dissolve.mp4` | 30s | 16:9 | Amber |
| D5 | `shorts-9x16-cyan-dissolve.mp4` | 30s | 9:16 | Cyan |

Audio: `disco_bed.wav` (12s), `disco_bed.m4a`, `disco_score_30s.wav` (30s, 15 bars with breakdown).

## Source

```
manifest.py          single source of truth for deliverables + rights
DELIVERY.md          client-facing handover sheet
README.md            the video analysis + design system + asset research
generate_music.py    synth engine, 12s bed
generate_score.py    30s arrangement (intro/groove/lift/breakdown)
render_variant.py    static renderer — aspect x palette
render_dissolve.py   30s renderer — noise erosion + particle burst
build_all.sh         one-command rebuild
make_thumbnails.sh   thumbnails pulled from the masters
build_animation.sh   early ffmpeg-only build, kept for reference
```

## Rules this project holds itself to

1. **Nothing sourced.** If it isn't computed here, it isn't in the pack.
2. **No borrowed lyrics.** On screen or in captions.
3. **Thumbnails come from the masters.** The thumbnail always matches the video.
4. **Keep the scripts.** They're the authorship record.

## Requirements

`python3` with `numpy` and `pillow`, plus an `ffmpeg` binary at `./ffmpeg`.
Frame caches are ~1 GB per cut and are gitignored — they regenerate on demand.
