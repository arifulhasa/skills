# MS Studio — Production Delivery Sheet
**Project:** Daddy Cool Style Original Motion Pack · **Version:** 1.0 · **Built:** 2026-12-04
**Owner:** MS Studio · **Status:** ready for review — nothing published anywhere

---

## 1. What this project is

A complete, self-contained motion-graphics production pack: original title
sequences in two aspect ratios and two colour temperatures, plus the original
music beds that go under them. Every frame and every sample is generated from
code in this folder. Nothing is licensed from anyone, because nothing is
sourced from anyone.

**What it is not:** a music video. There are no performers, no dance, no vocals,
no narrative. It is a title/motion pack — the visual language, built honestly,
from the reference you supplied.

---

## 2. Deliverable matrix

| ID | File | Dur | Aspect | Palette | Size | Use |
|---|---|---|---|---|---|---|
| D1 | `daddy-cool-style-original-1080p.mp4` | 12s | 16:9 1920×1080 | Amber | 28 MB | YouTube opener / trailer insert |
| D2 | `widescreen-16x9-cyan.mp4` | 12s | 16:9 1920×1080 | Cyan | 27 MB | Same cut, cold premium temperature |
| D3 | `shorts-9x16-amber.mp4` | 12s | 9:16 1080×1920 | Amber | 17 MB | Shorts / Reels / TikTok hook |
| D4 | `daddy-cool-30s-particle-dissolve.mp4` | 30s | 16:9 1920×1080 | Amber | 35 MB | **Hero** — full arc + particle dissolve |
| D5 | `shorts-9x16-cyan-dissolve.mp4` | 30s | 9:16 1080×1920 | Cyan | — | Vertical hero for Shorts/Reels |

All: H.264 High, yuv420p, 30 fps, AAC 192 kbps stereo, `+faststart` (streams
before full download).

## 3. Audio

| ID | File | Dur | Spec |
|---|---|---|---|
| A1 | `disco_bed.wav` | 12s | 120 bpm · 6 bars · A minor · Am–F–G · stereo 44.1 kHz 16-bit |
| A2 | `disco_bed.m4a` | 12s | AAC 192 kbps encode of A1 |
| A3 | `disco_score_30s.wav` | 30s | 120 bpm · 15 bars · intro 0–4s / groove 4–16s / lift 16–24s / breakdown 24–30s |

Instruments, all synthesised: kick (pitch-drop sine + noise click), hand-clap
(3-burst noise smear), hats (high-passed noise), octave-bounce bass (saw+square+sub,
low-passed), detuned string pad, Rhodes-style FM stabs, 16th-note pluck arpeggio.

## 4. Measured quality (from delivered encodes, not estimates)

| Cut | Near-black pixels | Saturation | Type height | Peak |
|---|---|---|---|---|
| D1 | 44.8% | 0.25 | 62% of frame | −2.1 dBFS |
| D2 | 44.1% | 0.26 | 64% | −2.1 dBFS |
| D3 | 49.1% | 0.27 | 25% (2 lines, safe band) | −2.1 dBFS |
| D4 | 41.5–50.9% | 0.25 | 64% | −1.9 dBFS |
| A3 | — | — | — | structure 27% / 100% / 113% / 9% |

Reference poster targets, for comparison: 37% near-black, 0.27 saturation,
49% type height. The pack deliberately runs slightly darker and bolder — it is
built for phone-first platforms.

## 5. Rights position

| Question a client will ask | Answer |
|---|---|
| Whose footage is in this? | Nobody's. Frames are computed with numpy/PIL. |
| Whose music is this? | Ours, generated. Oscillators and filtered noise — no samples. |
| Is the melody from Boney M.? | No. Original progression (Am–F–G), original parts. |
| Are there lyrics? | None, on screen or in audio. The one lyric that slipped into an early internal draft was removed before delivery. |
| Can YouTube Content ID flag it? | No. Content ID matches against reference recordings; no reference exists for computed frames and synthesised audio. |
| Is the title "Daddy Cool" safe? | A song title isn't protected. The Boney M./T-Series recordings, artwork and KING film branding are, and none of them appear here. |
| Can I monetise? | Yes, on this pack as delivered. |
| What's the catch? | If you later add licensed music or real footage, that material carries its own licence — this pack's clearance doesn't extend to it. |

**Keep the source scripts.** They are the authorship record: `generate_music.py`,
`generate_score.py`, `render_variant.py`, `render_dissolve.py`. Dated, versioned,
in the repo.

## 6. Reproduction

```bash
cd ms-studio
./build_all.sh            # audio + remux from existing frames (~3 min)
./build_all.sh --full     # regenerate every frame too (~30 min, 2 cores)
```

Requires `PYTHON` with numpy + pillow, and `./ffmpeg`. Frame caches are ~950 MB
per cut and are gitignored; they regenerate on demand.

Adding a cut is a single command — the renderers take aspect and palette as
arguments:

```bash
python render_variant.py   9x16 duo  frames_9x16_duo     # 12s vertical, duo-tone
python render_dissolve.py  16x9 cyan frames_dissolve_16x9_cyan
```

## 7. Publishing checklist

- [ ] Review D4 (hero) end to end with sound on
- [ ] Pick master thumbnail: frame at ~10s of D4, cropped 16:9
- [ ] Title/description: mention "original score" and "royalty-free" — it's true and it differentiates
- [ ] Upload D1 as channel trailer, D3 as a Short, D4 as the hero upload
- [ ] Do **not** upload the reference image (`reference-daddy-cool-visual.webp`) — it's third-party artwork, kept for analysis only
- [ ] Keep the four source scripts in the same repo as the videos

## 8. Known limitations, stated plainly

1. **No performers.** Type, light, motion only. Bodies require footage you own or licence.
2. **No vocals.** Instrumental beds. Singing requires a human or a licensed vocal.
3. **Audio is structure-verified, not ear-verified.** Section balance was measured and tuned numerically; final taste needs your ears. A mix change is one constant and a 15-second rebuild, then a remux without re-rendering.
4. **One palette pair per cut.** Amber/cool and cyan/warm ship; more combinations render on demand.
5. **Not a template for the actual song.** If you publish with the real Boney M. or KING audio, this visual is fine but the audio is not — that's a licensing matter, not a technical one.
