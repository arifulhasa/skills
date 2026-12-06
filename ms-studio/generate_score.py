#!/usr/bin/env python3
"""
MS Studio — 30-second ORIGINAL score with a section structure.

Sections (120 bpm, 15 bars):
    bars  1-2  (0-4s)   intro      pad + hats + sparse kick
    bars  3-9  (4-16s)  groove     full drums, bass, rhodes
    bars 10-13 (16-24s) lift       + lead arpeggio, open hats
    bar  14    (24-26s) breakdown  drums out, pad + sub  (visual dissolves here)
    bar  15    (26-28s) tail       sparse ticks, fade
    28-30s              silence

Every sample is synthesised from oscillators. Nothing is sampled, quoted or
derived from any existing recording. Safe to publish and monetise.
"""
import numpy as np
import generate_music as gm

SR = gm.SR
BEAT = gm.BEAT
BAR = 4 * BEAT
BARS = 15
DUR = BARS * BAR          # 30.0 s
N = int(SR * DUR)


def pluck(freq, dur=0.22):
    """Bright 16th-note arpeggio voice."""
    n = int(SR * dur)
    t = np.arange(n) / SR
    s = gm.saw(freq, dur) * 0.5 + gm.square(freq * 2, dur) * 0.15
    s = gm.lowpass(s, 5200)
    e = np.exp(-16 * t)
    return s * e * 0.55


def sub_hit(freq, dur=0.9):
    n = int(SR * dur)
    t = np.arange(n) / SR
    return gm.sine(freq, dur) * np.exp(-3.2 * t) * 0.45


def build():
    L = np.zeros(N)
    R = np.zeros(N)

    prog = [
        (57, [57, 60, 64]), (53, [53, 57, 60]), (55, [55, 59, 62]),
        (57, [57, 60, 64]), (53, [53, 57, 60]), (55, [55, 59, 62]),
        (57, [57, 60, 64]), (53, [53, 57, 60]), (55, [55, 59, 62]),
        (57, [57, 60, 64]), (53, [53, 57, 60]), (55, [55, 59, 62]),
        (57, [57, 60, 64]), (57, [57, 60, 64]), (57, [57, 60, 64]),
    ]

    for bar in range(BARS):
        b0 = bar * BAR
        root, chord = prog[bar]

        intro = bar < 2
        groove = 2 <= bar <= 9
        lift = 10 <= bar <= 12
        breakdown = bar >= 13

        # ---- pad always present ----------------------------------
        pad = gm.string_pad([gm.midi(c) for c in chord], BAR * 1.02)
        gain = 1.0
        gm.place(L, pad * gain, b0)
        gm.place(R, np.roll(pad, 110) * gain, b0)

        # ---- drums ----------------------------------------------
        if intro:
            for beat in (0, 2):
                k = gm.kick(punch=1.0)
                gm.place(L, k, b0 + beat * BEAT)
                gm.place(R, k, b0 + beat * BEAT)
            for k in range(8):
                h = gm.hat(0.04) * 1.0
                gm.place(L, h, b0 + k * BEAT / 2)
                gm.place(R, h, b0 + k * BEAT / 2 + 0.004)
            # half-time bass keeps the intro from feeling empty
            for k in range(4):
                sig = gm.bass_note(gm.midi(root - 12), BEAT * 0.9)
                gm.place(L, sig * 0.9, b0 + k * BEAT)
                gm.place(R, sig * 0.9, b0 + k * BEAT)

        if groove or lift:
            for beat in range(4):
                gm.place(L, gm.kick(), b0 + beat * BEAT)
                gm.place(R, gm.kick(), b0 + beat * BEAT)
                if beat in (1, 3):
                    c = gm.clap()
                    gm.place(L, c * 0.9, b0 + beat * BEAT)
                    gm.place(R, c, b0 + beat * BEAT)
                for eighth in range(2):
                    at = b0 + beat * BEAT + eighth * BEAT / 2
                    if lift and eighth == 1:
                        h = gm.hat(0.16, open_=True) * 0.55
                    else:
                        h = gm.hat(0.05 if eighth else 0.035)
                    gm.place(L, h * (0.7 if eighth else 1.0), at)
                    gm.place(R, h * (1.0 if eighth else 0.7), at + 0.004)

        # ---- bass -----------------------------------------------
        if groove or lift:
            pattern = [0, 0, 0, 0, 12, 0, 0, 12]
            for k, off in enumerate(pattern):
                at = b0 + k * BEAT / 2
                sig = gm.bass_note(gm.midi(root - 12 + off), BEAT / 2 * 0.92)
                gm.place(L, sig, at)
                gm.place(R, sig, at)

        if breakdown:
            gm.place(L, sub_hit(gm.midi(root - 24), 1.8), b0)
            gm.place(R, sub_hit(gm.midi(root - 24), 1.8), b0)
            # sparse descending ticks to carry the dissolve
            for k in range(4):
                p_t = pluck(gm.midi(chord[k % 3] + 24), 0.4) * 0.55
                at = b0 + k * BEAT
                gm.place(L, p_t * 0.6, at)
                gm.place(R, p_t * 0.9, at + 0.01)

        # ---- rhodes stabs ---------------------------------------
        if groove or lift:
            for beat in range(4):
                at = b0 + beat * BEAT + BEAT * 0.75
                for c in chord:
                    st = gm.rhodes(gm.midi(c + 12))
                    gm.place(L, st * 0.8, at)
                    gm.place(R, st, at + 0.006)

        # ---- lead arpeggio in the lift --------------------------
        if lift:
            for step in range(16):
                at = b0 + step * BEAT / 4
                note = chord[step % len(chord)] + (24 if step % 8 >= 4 else 12)
                p = pluck(gm.midi(note))
                pan = 0.5 + 0.35 * np.sin(step * 0.7)
                gm.place(L, p * (1 - pan) * 1.6, at)
                gm.place(R, p * pan * 1.6, at + 0.003)

    # ---- master -------------------------------------------------
    def master_eq(ch):
        low = gm.lowpass(ch, 150)
        high = gm.highpass(ch, 2200)
        mid = ch - low - high
        return low * 0.34 + mid * 1.18 + high * 3.20

    L = master_eq(L)
    R = master_eq(R)

    # ---- section envelope: shape the 30 s arc on the master bus ----
    sec = np.ones(N, dtype=np.float32)
    b = int(BAR * SR)
    sec[0:b] = 0.72            # bar 1  intro
    sec[b:2 * b] = 0.82        # bar 2
    sec[2 * b:10 * b] = 1.00   # bars 3-10  groove (reference level)
    sec[10 * b:13 * b] = 1.12  # bars 11-13 lift
    sec[13 * b:14 * b] = 0.42  # bar 14  breakdown
    sec[14 * b:] = 0.30        # bar 15  tail
    L *= sec
    R *= sec
    for ch in (L, R):
        ch *= 1.0 / max(1e-9, np.abs(ch).max())
    L = np.tanh(L * 1.35) * 0.92
    R = np.tanh(R * 1.35) * 0.92

    fade = int(0.2 * SR)
    out_fade = int(1.4 * SR)          # keeps bar 14 audible before the tail
    for ch in (L, R):
        ch[:fade] *= np.linspace(0, 1, fade)
        ch[-out_fade:] *= np.linspace(1, 0, out_fade)

    return np.stack([L, R], 1)


if __name__ == '__main__':
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else 'disco_score_30s.wav'
    audio = build()
    gm.write_wav(out, audio)
    print(f'{out}: {DUR:.1f}s stereo 44.1k · 15 bars · peak {np.abs(audio).max():.3f}')
