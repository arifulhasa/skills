# MS Studio — YouTube Upload Package
For the 5-cut motion pack · prepared 2026-12-04 · no rendering, copy-paste ready

---

## 0. Publishing order (this matters more than the copy)

| Order | What | File | Why this order |
|---|---|---|---|
| 1st | **Hero upload** | `daddy-cool-30s-particle-dissolve.mp4` | Long-form video first. It's the one that can rank, be embedded, and hold a thumbnail. |
| 2nd | **Short** (same day, +2h) | `shorts-9x16-amber.mp4` | Shorts funnel fresh viewers to the hero via the pinned comment. |
| 3rd | **Second Short** (next day) | `shorts-9x16-cyan-dissolve.mp4` | Don't post two Shorts back-to-back; the second one gets starved. |
| 4th | **Channel trailer** | `daddy-cool-style-original-1080p.mp4` | Set as trailer for new visitors only, not for subscribers. |
| — | Keep in reserve | `widescreen-16x9-cyan.mp4` | B-roll for a future "how I made this" video. Don't upload standalone — it's the same cut and will split your own traffic. |

**Do not upload all five as standalone videos.** Four of them are the same piece at different aspect ratios; publishing them all fragments the views and looks spammy to the algorithm. Two uploads + one trailer + one reserve is the right shape.

---

## 1. HERO VIDEO — `daddy-cool-30s-particle-dissolve.mp4`

### Title (pick one, 60 chars max before truncation)

**A — recommended, honest + specific**
```
DADDY COOL — Original Motion Design (Royalty-Free, Made From Code)
```

**B — process-led, higher curiosity**
```
I Animated "Daddy Cool" From Scratch — No Footage, No Samples
```

**C — craft-led**
```
Cinematic Title Sequence in 30 Seconds — Particle Dissolve
```

> Why not just "Daddy Cool"? Because that search is owned by Boney M. and the
> T-Series KING version with 46M views. You will never outrank them for the bare
> phrase, and the viewers who land there want the song, not your animation. The
> differentiator words ("original", "royalty-free", "from code") are what make
> your video findable *and* set the right expectation.

### Thumbnail
`thumbnails/thumb-hero-hold.jpg` — the clean hold frame.

I compared it against `thumb-hero-mid-dissolve.jpg`. The dissolve frame is more
visually interesting, but at 320 px wide the eroded letters turn to noise and
the wordmark stops being readable. The hold frame stays legible, which is what
decides the click. 1280×720, 48 KB — comfortably inside YouTube's 2 MB limit.

### Description

```
An original 30-second title sequence — every frame computed, every note synthesised.
No stock footage. No samples. No lyrics. Nothing licensed from anyone.

This is a study in cinematic motion: a single warm key light, a cold rim, huge
condensed type, and a particle dissolve that eats the wordmark away at 24 seconds.

▬ CHAPTERS
0:00  Intro — type reveals
0:04  Groove — the drop
0:16  Lift — arpeggio enters
0:24  Dissolve — 1,400 particles

▬ HOW IT'S MADE
Frames: numpy + PIL, 900 frames at 1920×1080, 30fps
Audio: synthesised from oscillators — kick, clap, hats, octave bass, string pad, Rhodes
Grade: 44% of pixels crushed near-black, saturation 0.25, cool base with one amber key

▬ RIGHTS
Everything here is generated from first principles, so there is no Content ID
reference to match and nothing to claim. Free to use with credit.

▬ USES
Channel intro · podcast opener · title card · loop for a set · motion design reference

#motiondesign #titlesequence #animation #royaltyfree #aftereffects #blender
```

### Tags (comma-separated, ~500 chars)
```
motion design, title sequence, royalty free animation, cinematic animation, particle dissolve, motion graphics tutorial, disco animation, typography animation, original animation, free stock footage alternative, blender animation, after effects template, channel intro, no copyright animation, 4k title card
```

### Pinned comment
```
Everything in this video — frames and audio — is generated from code. No samples,
no stock footage, no lyrics. If you want the source scripts or a cut in a
different aspect ratio, say so below.
```

### Settings
- **Category:** Film & Animation
- **Audience:** Not made for kids
- **Language:** English
- **End screen:** subscribe + link to the Short
- **Comments:** on, hold potentially inappropriate for review (protects a new channel)

---

## 2. SHORT #1 — `shorts-9x16-amber.mp4` (12s)

### Title (Shorts titles should be short — it renders as one line)
```
Original Motion Design — Made Without Any Footage
```

### Description
```
12 seconds. Every frame computed, every sound synthesised. No samples, no stock.
#shorts #motiondesign #animation #royaltyfree
```

> Shorts don't use thumbnails. The first frame is the thumbnail, which is why the
> type reveal starts at 0.15s instead of holding black.

---

## 3. SHORT #2 — `shorts-9x16-cyan-dissolve.mp4` (30s)

### Title
```
Particle Dissolve — Cold Palette Motion Study
```

### Description
```
The same sequence at the opposite temperature. Cyan key, warm rim, 1,400 particles.
#shorts #motiondesign #particles #animation
```

---

## 4. CHANNEL TRAILER — `daddy-cool-style-original-1080p.mp4`

Set as trailer **for new visitors only**. Trailer copy:
```
MS Studio makes motion from code. Original frames, original score, nothing licensed.
```

---

## 5. What to actually watch (not vanity metrics)

| Metric | Where | Target for a new channel | What it tells you |
|---|---|---|---|
| **CTR** | Studio → Analytics → Content | 6–10% | Whether the thumbnail + title work |
| **First 30s retention** | Engagement → Audience retention | 70%+ | Whether the hook lands |
| **Average view duration** | Content | 50%+ of 30s = 15s | Whether the dissolve rewards the wait |
| **Views per Short** | Content | — | Shorts are a discovery lottery; judge with 10+ posts, not 2 |

Ignore subscriber count for the first 10 uploads. It lags and it lies.

---

## 6. Pre-publish checklist

- [ ] Hero uploaded, thumbnail = `thumb-hero-hold.jpg`, set, and checked at 320 px
- [ ] Chapters pasted (YouTube needs a `0:00` line and 3+ stamps to activate)
- [ ] Category Film & Animation, "not made for kids"
- [ ] Description contains no third-party lyric — **do not quote the song in the description**
- [ ] Pinned comment posted
- [ ] Short #1 scheduled +2 hours, not simultaneous
- [ ] Trailer set for new visitors only
- [ ] `reference-daddy-cool-visual.webp` **never** uploaded — it's third-party artwork

---

## 7. Two honest warnings

1. **"Daddy Cool" as a title will attract the wrong viewers.** People searching that phrase want the Boney M. record or the SRK film. Most will click, hear no vocals, and leave — which *hurts* your retention signal. The title options above deliberately add "original / royalty-free / motion design" to filter for people who want craft, not the song. If you'd rather chase raw views, use the bare title; just know you're buying traffic that won't convert to subscribers.

2. **Do not paste the original lyrics into the description.** This is the single most common way an original animation gets pulled. Lyrics are protected separately from the recording, and a copyright holder can act on text alone. Everything in this package avoids that; keep it that way if you edit the copy.
