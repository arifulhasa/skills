# MS Studio — Project Audit
Audited 2026-12-04 · **all code defects fixed & verified 2026-12-06**

## ✅ Status: RESOLVED

| # | Problem | Status |
|---|---|---|
| 1 | `build_all.sh` re-rendered everything (25-40 min) | ✅ FIXED — tested 0.1s, added `--remux` |
| 2 | Hardcoded `/tmp/pdfenv` interpreter | ✅ FIXED — resolves `$PYTHON`→`python3`→`python` |
| 3 | `.gitignore` missed `frames_*/`, `__pycache__` | ✅ FIXED — verified with `git check-ignore` |
| 4 | Project untracked in git | ✅ FIXED — committed `b5de8b1`, pushed |
| 5 | Media bloat risk (123 MB of MP4s) | ✅ FIXED — gitignored, shipped as `ms-studio-pack.zip` |
| 6 | Audio never ear-verified | ⚠️ OPEN — needs a human; cannot be automated |
| 7 | `build_animation.sh` known-broken | ⚠️ KEPT as history, path fixed, documented |

**Verified after fix:** `./build_all.sh` completes in 0.1s, creates no frame dirs, leaves all 5 MP4s untouched.
Clean-machine failure is now a clear error message, not a crash.

---

## Original findings (kept for the record)
Audited 2026-12-04 · 5 files verified by test, 2 real bugs found

---

## Verdict

**The deliverables are sound. The pipeline is fragile.**

Every video plays and is spec-correct. Every script parses. But running
`build_all.sh` — the documented "one-command rebuild" — re-renders 25 minutes of
work when it should only take 3, and it crashes on a fresh machine. I triggered
it during this audit and had to kill it after 5 minutes.

---

## 1. What passes

| Check | Result |
|---|---|
| All 5 MP4s decode | ✅ H.264 High, yuv420p, 30 fps |
| Durations | ✅ 12s ×3, 30s ×2 — all exact |
| Resolutions | ✅ 1920×1080 ×3, 1080×1920 ×2 |
| Audio beds | ✅ 12s / 30s / 12s, all decode |
| Bash syntax | ✅ 3/3 scripts |
| Python syntax | ✅ 6/6 modules import and compile |
| Thumbnails | ✅ 8 files, 1280×720 or 1080×1920, all under 100 KB |
| Dependencies | ✅ numpy 2.4.6, pillow 13.0.0 present |
| Disk | ✅ 296 MB pack, 18 GB free |
| ffmpeg binary | ✅ not tracked by git (correct) |

---

## 2. BLOCKER — `build_all.sh` re-renders everything

**Severity: high.** It's the headline command in three docs.

`build_all.sh` checks `[ ! -d frames_16x9_amber ]` to decide whether to render.
The frame cache directories are deleted after every delivery (they're ~1 GB
each), so **that test is always true** — the "3-minute remux" path never runs.
You get the 25–40 minute full render, every time.

```
$ PYTHON=/tmp/pdfenv/bin/python ./build_all.sh
   (5 minutes later, still rendering — killed)
   frames_16x9_amber  966 MB   ← unexpected
   frames_16x9_cyan   804 MB   ← unexpected
```

**Fix:** test for the *output MP4* instead, and add an explicit `--audio-only`
mode:

```bash
# audio-only (default): rebuild beds, remux from frames IF they exist,
# otherwise leave the existing MP4 alone
# --full: regenerate frames
```

---

## 3. BLOCKER — hardcoded interpreter path

**Severity: high.** Breaks on any machine that isn't this sandbox.

```
build_all.sh:14        PY="${PYTHON:-/tmp/pdfenv/bin/python}"
build_animation.sh:25  /tmp/pdfenv/bin/python generate_music.py ...
```

`/tmp/pdfenv` is a venv I created in this session. On your laptop, in a year, on
a different box — it doesn't exist. The script dies with "No such file".

**Fix:** resolve in order — `$PYTHON` → `python3` on PATH → error with a clear
install instruction.

---

## 4. BUG — gitignore doesn't cover the frame caches

**Severity: medium.** Could put ~5 GB into git.

```gitignore
ms-studio/frames/          ← only matches "frames", not "frames_16x9_amber"
```

The actual cache dirs are `frames_16x9_amber`, `frames_dissolve_9x16_cyan`, etc.
None are ignored. `__pycache__` isn't covered inside `ms-studio/` either.

**Fix:** `ms-studio/frames_*/`, `ms-studio/__pycache__/`, `ms-studio/bin/`.

---

## 5. RISK — the whole project is untracked

`git status` shows `?? ms-studio/` — nothing is committed. The 296 MB pack
(123 MB of MP4s) sits outside version control. One accidental clean and the
deliverables are gone; the scripts would survive only in this chat.

**Fix:** commit the MP4s (they're small, they're the product), ignore the
caches, ignore the ffmpeg binary.

---

## 6. RISK — audio cannot be verified by the system that produced it

The music is structure-verified (section RMS ratios) but never ear-verified.
I cannot listen. If the mix is wrong, nobody has caught it yet. The one thing
that must happen before publishing is a human listening to D4 start to finish.

---

## 7. Cleanliness

| Item | Status |
|---|---|
| `bin/` empty directory | 🧹 deleted during audit |
| `__pycache__` | 🧹 deleted, needs ignoring |
|  `render_dissolve.py` | ⚠️ superseded by `render_variant.py`, still shipped — but `render_dissolve.py` imports nothing from it, so it's dead weight, not a bug |
| `build_animation.sh` | ⚠️ known-broken (the magenta bug), kept as history. It still has the `/tmp/pdfenv` path and will fail |
| `reference-daddy-cool-visual.webp` | ⚠️ third-party artwork, correctly excluded from all outputs, but it's in the repo — make sure it never gets uploaded |

---

## 8. Fix order

1. `build_all.sh` — correct the skip logic, add `--audio-only` (blocks all rebuilds)
2. interpreter resolution — remove both `/tmp/pdfenv` references
3. `.gitignore` — `frames_*/`, `__pycache__/`, `bin/`
4. commit the project
5. human listens to D4 audio
6. delete or clearly mark `build_animation.sh` as deprecated

Items 1–3 are worth doing before the next time anyone runs a build. Items 4–6
before anything is published.

---

## 9. What this audit does not cover

- Whether the videos are *good* — only that they are correct and play
- Whether the copy in `PUBLISH.md` converts — that needs a live upload
- Cross-platform behaviour (tested on Linux only; `build_all.sh` is not portable
  to Windows without WSL)
