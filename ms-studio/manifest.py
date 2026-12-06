#!/usr/bin/env python3
"""
MS Studio — Production Manifest
Single source of truth for every deliverable, its licence status and its spec.

Read by build_all.sh (to know what to render) and by DELIVERY.md (the client
handover sheet). Update this file when adding a cut, and the whole project
stays consistent.

NOTE: every asset listed here is generated from first principles — synthesised
audio and computed frames. No third-party footage, stills, melody, vocal or
lyric is used anywhere in this project.
"""
from datetime import date

PROJECT = "MS Studio — Daddy Cool Style Original Motion Pack"
VERSION = "1.0"
BUILT = date.today().isoformat()
OWNER = "MS Studio"
CONTACT = "[your email]"

# ---------------------------------------------------------------------------
# Deliverables
#   aspect : 16x9 | 9x16
#   palette: amber | cyan | duo
#   dur    : seconds
#   kind   : static | dissolve
# ---------------------------------------------------------------------------
DELIVERABLES = [
    dict(id="D1", file="daddy-cool-style-original-1080p.mp4", kind="static",
         aspect="16x9", palette="amber", dur=12, size_mb=28,
         use="YouTube long-form opener / trailer insert",
         status="delivered"),
    dict(id="D2", file="widescreen-16x9-cyan.mp4", kind="static",
         aspect="16x9", palette="cyan", dur=12, size_mb=27,
         use="Same cut, cold temperature — premium/B2B feel",
         status="delivered"),
    dict(id="D3", file="shorts-9x16-amber.mp4", kind="static",
         aspect="9x16", palette="amber", dur=12, size_mb=17,
         use="YouTube Shorts / Reels / TikTok hook",
         status="delivered"),
    dict(id="D4", file="daddy-cool-30s-particle-dissolve.mp4", kind="dissolve",
         aspect="16x9", palette="amber", dur=30, size_mb=35,
         use="Hero piece — full 30s with breakdown and particle dissolve",
         status="delivered"),
    dict(id="D5", file="shorts-9x16-cyan-dissolve.mp4", kind="dissolve",
         aspect="9x16", palette="cyan", dur=30, size_mb=18,
         use="Vertical hero for Shorts/Reels — dissolve cut",
         status="delivered"),
]

AUDIO = [
    dict(id="A1", file="disco_bed.wav", dur=12, bpm=120, bars=6,
         key="A minor", prog="Am-F-G", status="delivered"),
    dict(id="A2", file="disco_bed.m4a", dur=12, note="AAC 192k encode of A1", status="delivered"),
    dict(id="A3", file="disco_score_30s.wav", dur=30, bpm=120, bars=15,
         key="A minor", prog="Am-F-G (cyclic)",
         sections="intro 0-4s · groove 4-16s · lift 16-24s · breakdown 24-30s",
         status="delivered"),
]

SOURCES = [
    ("generate_music.py", "Synth engine + 12s bed. Every sample from oscillators."),
    ("generate_score.py", "30s arrangement with section structure and master envelope."),
    ("render_variant.py", "Parameterised static renderer (aspect x palette)."),
    ("render_dissolve.py", "30s renderer with noise erosion + particle burst."),
    ("build_animation.sh", "Early ffmpeg-only build, kept for reference."),
    ("build_all.sh", "One-command rebuild of the whole pack."),
]

# ---------------------------------------------------------------------------
# Measured specs (from the delivered encodes, not estimates)
# ---------------------------------------------------------------------------
MEASURED = {
    "D1": dict(near_black="44.8%", saturation="0.25", type_height="62%", peak_dbfs="-2.1"),
    "D2": dict(near_black="44.1%", saturation="0.26", type_height="64%", peak_dbfs="-2.1"),
    "D3": dict(near_black="49.1%", saturation="0.27", type_height="25%", peak_dbfs="-2.1"),
    "D4": dict(near_black="41.5-50.9%", saturation="0.25", type_height="64%", peak_dbfs="-1.9"),
    "D5": dict(near_black="47.9-52.5%", saturation="0.26", type_height="25%", peak_dbfs="-1.9"),
    "A3": dict(peak_dbfs="-1.9", structure="27% intro · 100% groove · 113% lift · 9% breakdown"),
}

# ---------------------------------------------------------------------------
# Rights position — this is the part a client will ask about
# ---------------------------------------------------------------------------
RIGHTS = {
    "footage": "None sourced. Every frame is computed in numpy/PIL.",
    "audio": "None sampled. Every sample synthesised from oscillators and noise.",
    "melody": "Original. Not derived from, quoting, or interpolating any existing song.",
    "lyrics": "None used. No third-party lyric appears on screen or in audio.",
    "fonts": "DejaVu Sans Bold — Bitstream Vera / public-domain-style licence, commercial use permitted.",
    "content_id": "No reference recording exists, so there is nothing for Content ID to match.",
    "title_use": "The phrase 'Daddy Cool' as a title is not itself protected; the Boney M./T-Series "
                 "recordings, artwork and film branding are, and none of them appear here.",
    "advice": "Keep the source scripts — they are the authorship record if anyone ever asks.",
}

RED_LINES = [
    "No unlicensed music, ever — including 'free download' remixes.",
    "No frames lifted from other animators' reels.",
    "No lyrics from the original song, on screen or in captions.",
    "No thumbnail or title promising what the finished video doesn't deliver.",
]


def summary():
    print(f"{PROJECT}  v{VERSION}  built {BUILT}")
    print("=" * 68)
    print(f"\nDELIVERABLES ({len(DELIVERABLES)})")
    for d in DELIVERABLES:
        size = f"{d['size_mb']} MB" if d["size_mb"] else "—"
        print(f"  {d['id']}  {d['file']:<42} {d['dur']:>2}s {d['aspect']:<5} "
              f"{d['palette']:<6} {size:>7}  [{d['status']}]")
    print(f"\nAUDIO ({len(AUDIO)})")
    for a in AUDIO:
        print(f"  {a['id']}  {a['file']:<26} {a['dur']:>2}s")
    print("\nRIGHTS")
    for k, v in RIGHTS.items():
        print(f"  {k:<11} {v[:88]}")
    delivered = sum(1 for d in DELIVERABLES if d["status"] == "delivered")
    print(f"\n{delivered}/{len(DELIVERABLES)} deliverables complete.")


if __name__ == "__main__":
    summary()
