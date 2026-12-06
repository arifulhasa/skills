# MS Studio — Video Analysis & Original Royalty-Free Animation Build
Built 2026-12-03 · Branch `arena/8ee52aeb-skills` · Nothing uploaded to YouTube.

## 1. What was analysed

**Reference video:** "Daddy Cool (KING Version)" — T-Series, uploaded 2026-11-27, 1:45, 46.4M views, 295K likes.
43–51M views in under a week = an outlier. That is a trailer-scale launch, not organic growth; it is driven by a film release, a superstar cast, and the original 1976 Boney M. song underneath.

**Reference poster measured (1024×572):**

| Metric | Measured | What it tells you |
|---|---|---|
| Title cap height | **49% of frame height** | The type *is* the image. Not a caption — the subject. |
| Pixels under 25/255 luminance | **37%** | A third of the frame is crushed to black. Every bright thing wins. |
| Pixels above 200/255 | **23%** | The type occupies nearly a quarter of the image as light. |
| Mean saturation | **0.27** | Deliberately desaturated. Colour is a choice here, not a default. |
| Channel balance | B (93.3) > G (92.8) > R (90.3) | Cool blue-grey grade. Warm skin is the only warmth in frame. |
| Contrast p05 / p95 | 11 / 245 | Near-maximum dynamic range. No mid-grey mud. |

**The formula, extracted:** black stage + huge weathered condensed type + central rim-lit couple + ghosted faces dissolving at the edges + cold grade with one warm accent. That is the whole poster. Simple, repeatable, expensive-looking.

## 2. The copyright problem (and the answer)

The original *and* the KING version are fully protected:
- **Composition** — Frank Farian & George Reyam, published by Sony Music Publishing.
- **Master recording (1976)** — Sony Music Entertainment India.
- **KING version** — newly recorded for T-Series; separate master, separate claim.
- "Free download" remixes on SoundCloud do not transfer rights. "For entertainment purposes only" is not a licence.

**So nothing from that record is used here.** What was built instead is original work in the same *visual genre*.

## 3. What was delivered

| File | What it is |
|---|---|
| `ms-studio-original-motion-1080p.mp4` | 12 s, 1920×1080, 30 fps, H.264 + AAC stereo. Original title sequence with original score. |
| `disco_bed.wav` / `disco_bed.m4a` | The original 120 bpm disco-funk bed: synthesised kick, clap, hats, octave bass, string pad, Rhodes stabs. |
| `generate_music.py` | Rebuilds the audio. Every sample synthesised from oscillators — nothing sampled. |
| `render_frames.py` | Rebuilds the visual. Every pixel computed. |
| `build_animation.sh` | Alternate ffmpeg-only build (v2), kept for reference. |
| `reference-daddy-cool-visual.webp` | Your supplied poster, kept for analysis only — **not used in the output**. |

**Music spec:** A minor · Am–F–G · 120 bpm · 6 bars · sub 265 / bass 122 / mid 71 / high 39 (6.9× spread, bright disco tilt rather than club mud) · peak −2.1 dB · no DC offset.

**Visual spec:** measured against the reference targets above — 44.8% near-black (ref 37%), saturation 0.25 (ref 0.27), cool base with amber key light, 62% type height (ref 49% — deliberately larger for Shorts legibility).

## 4. Honest limitations

- This is a **title sequence**, not a full music video. There are no human figures, no dance, no narrative. It is type + light + motion, which is exactly what is achievable without licensed footage or footage of real people.
- I cannot generate singing. The audio is an instrumental bed. If you want vocals, you must either record them yourself or licence them.
- The "DADDY COOL" wordmark is rendered from a system font. If this is for commercial release under that title, treat the *song title* as fine (titles aren't copyrightable) but do not use Boney M. artwork, logos, or the film's branding.

## 5. What is safe to publish

Everything shipped here is generated from first principles: text drawn by code, light computed by equations, audio synthesised from oscillators. There is no Content ID reference file to match against. Upload, monetise, and expect no claim.

Keep the source scripts — they are your proof of authorship if anyone ever questions it.

## 6. To make a real music video next

1. **Shoot or licence footage.** Original dance footage of you/your team is the only way to get bodies on screen.
2. **Or go fully abstract.** Particle systems, 3D renders, procedural geometry — all safe, all original, all expensive-looking.
3. **Licence the music properly** if you want the actual Daddy Cool feel — a mechanical licence for a cover, or a licensed library track with the same octave-bass groove.
4. **Batch the template.** The renderer here is parameterised: change the wordmark, the accent colour, and the tempo, and you have a series.

## 7. Variants (2026-12-04)

Three cuts, all from the same original source, all claim-free:

| File | Aspect | Palette | Size | Use |
|---|---|---|---|---|
| `daddy-cool-style-original-1080p.mp4` | 16:9 1920×1080 | Amber key / cool rim | 28 MB | YouTube long-form or trailer insert |
| `widescreen-16x9-cyan.mp4` | 16:9 1920×1080 | Cyan key / warm rim | 27 MB | Same cut, opposite temperature — cold/premium |
| `shorts-9x16-amber.mp4` | 9:16 1080×1920 | Amber key | 17 MB | YouTube Shorts / Reels / TikTok |

`render_variant.py <aspect> <palette> <outdir>` rebuilds any combination.
Aspects: `16x9` `9x16`. Palettes: `amber` `cyan` `duo`.

Measured on the delivered encodes:
- 16:9 amber — 44.8% near-black, saturation 0.25, type 62% of frame height
- 16:9 cyan — 44.1% near-black, saturation 0.26, type 64% of frame height
- 9:16 amber — 49.1% near-black, saturation 0.27, type 25% of height (wider box, 2 lines)

The 9:16 cut keeps the title inside the middle band so YouTube Shorts' bottom
UI overlay and the top-right upload button never cover the wordmark.

## 8. Storage note

The PNG frame caches are ~950 MB per variant and are gitignored; they are
regenerated by the render scripts in about 3 minutes. The bundled `ffmpeg`
binary (165 MB) is also gitignored. Only the MP4s, the audio bed, and the
source scripts are tracked.
