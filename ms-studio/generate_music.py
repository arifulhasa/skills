#!/usr/bin/env python3
"""
Generate a 100% original, royalty-free disco/funk instrumental bed.

Nothing sampled, nothing interpolated from any existing recording — every
sample is synthesised here from oscillators and noise. Output is therefore
free of third-party copyright, and no Content ID reference exists for it.

Writes: ms-studio/disco_bed.wav  (stereo, 44.1 kHz, 16-bit)
"""
import numpy as np
import wave
import struct

SR = 44100
BPM = 120.0
BEAT = 60.0 / BPM          # 0.5 s
BAR = 4 * BEAT
BARS = 6
DUR = BARS * BAR           # 12.0 s
N = int(SR * DUR)


# ---------------------------------------------------------------- utilities
def t_axis(dur):
    return np.arange(int(SR * dur)) / SR


def env(n, attack=0.005, decay=0.25, sustain=0.0, release=0.05, curve=4.0):
    """Simple AD envelope with exponential decay tail."""
    a = max(1, int(attack * SR))
    e = np.ones(n)
    if n > a:
        tail = np.exp(-np.linspace(0, curve, n - a))
        e[a:] = tail * (1 - sustain) + sustain
        e[:a] = np.linspace(0, 1, a)
    else:
        e = np.linspace(0, 1, n)
    r = max(1, int(release * SR))
    if r < n:
        e[-r:] *= np.linspace(1, 0, r)
    return e


def lowpass(x, cutoff, sr=SR):
    """One-pole low-pass."""
    a = np.exp(-2 * np.pi * cutoff / sr)
    y = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc = (1 - a) * x[i] + a * acc
        y[i] = acc
    return y


def highpass(x, cutoff, sr=SR):
    return x - lowpass(x, cutoff, sr)


def saw(freq, dur, phase=0.0):
    t = t_axis(dur)
    return 2.0 * ((freq * t + phase) % 1.0) - 1.0


def square(freq, dur, phase=0.0):
    t = t_axis(dur)
    return np.sign(np.sin(2 * np.pi * (freq * t) + phase))


def sine(freq, dur, phase=0.0):
    t = t_axis(dur)
    return np.sin(2 * np.pi * freq * t + phase)


def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12.0)


def place(buf, sig, at_sec):
    i = int(at_sec * SR)
    j = min(len(buf), i + len(sig))
    if i < len(buf):
        buf[i:j] += sig[: j - i]


# ---------------------------------------------------------------- instruments
def kick(dur=0.28, punch=1.0):
    n = int(SR * dur)
    t = np.arange(n) / SR
    f = 120 * np.exp(-26 * t) + 46           # pitch drop 120 -> 46 Hz
    body = np.sin(2 * np.pi * np.cumsum(f) / SR)
    click = highpass(np.random.default_rng(7).normal(0, 1, n), 1800) * np.exp(-90 * t) * 0.25
    e = np.exp(-9 * t)
    return (body * e * punch + click)


def clap(dur=0.22):
    n = int(SR * dur)
    t = np.arange(n) / SR
    rng = np.random.default_rng(11)
    nz = rng.normal(0, 1, n)
    body = highpass(lowpass(nz, 4200), 1100)
    # three rapid bursts = hand-clap smear
    e = (np.exp(-55 * np.maximum(0, t - 0.00)) +
         0.8 * np.exp(-55 * np.maximum(0, t - 0.012)) +
         0.6 * np.exp(-40 * np.maximum(0, t - 0.024)))
    return body * e * 0.9


def hat(dur=0.06, open_=False):
    n = int(SR * dur)
    t = np.arange(n) / SR
    rng = np.random.default_rng(23)
    nz = highpass(rng.normal(0, 1, n), 7000)
    e = np.exp(-(28 if not open_ else 9) * t)
    return nz * e * 0.35


def bass_note(freq, dur):
    """Octave-punching disco bass: saw + sub, filtered."""
    n = int(SR * dur)
    t = np.arange(n) / SR
    s = saw(freq, dur) * 0.6 + square(freq, dur) * 0.25 + sine(freq / 2, dur) * 0.5
    s = lowpass(s, 480)
    e = np.concatenate([np.linspace(0, 1, int(0.004 * SR)),
                        np.exp(-2.6 * t[: n - int(0.004 * SR)])])
    return s * e * 0.85


def string_pad(freqs, dur):
    """Detuned saw stack with slow swell — the 'expensive' glue layer."""
    n = int(SR * dur)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for f in freqs:
        for det in (-0.006, 0.0, 0.007):
            out += saw(f * (1 + det), dur)
    out /= (len(freqs) * 3)
    out = lowpass(out, 2200)
    swell = np.minimum(1, t / 0.12) * np.minimum(1, (dur - t) / 0.18)
    return out * swell * 0.30


def rhodes(freq, dur=0.5):
    """FM-ish electric piano stab."""
    n = int(SR * dur)
    t = np.arange(n) / SR
    mod = np.sin(2 * np.pi * freq * 2 * t) * 2.2 * np.exp(-5 * t)
    s = np.sin(2 * np.pi * freq * t + mod)
    return s * np.exp(-4.2 * t) * 0.30


# ---------------------------------------------------------------- arrangement
def build():
    L = np.zeros(N)
    R = np.zeros(N)

    # A minor disco progression: Am | F | G | Am | F | G
    prog = [
        (57, [57, 60, 64]),   # Am
        (53, [53, 57, 60]),   # F
        (55, [55, 59, 62]),   # G
        (57, [57, 60, 64]),
        (53, [53, 57, 60]),
        (55, [55, 59, 62]),
    ]

    for bar in range(BARS):
        b0 = bar * BAR
        root, chord = prog[bar]

        # --- drums -------------------------------------------------
        for beat in range(4):
            place(L, kick(), b0 + beat * BEAT)
            place(R, kick(), b0 + beat * BEAT)
            if beat in (1, 3):
                c = clap()
                place(L, c * 0.9, b0 + beat * BEAT)
                place(R, c * 1.0, b0 + beat * BEAT)
            # 8th-note hats with a little stereo spread
            for eighth in range(2):
                at = b0 + beat * BEAT + eighth * BEAT / 2
                h = hat(0.05 if eighth else 0.035)
                place(L, h * (0.7 if eighth else 1.0), at)
                place(R, h * (1.0 if eighth else 0.7), at + 0.004)

        # --- bass: octave bounce on 8ths ---------------------------
        pattern = [0, 0, 0, 0, 12, 0, 0, 12]
        for k, off in enumerate(pattern):
            at = b0 + k * BEAT / 2
            f = midi(root - 12 + off)
            sig = bass_note(f, BEAT / 2 * 0.92)
            place(L, sig, at)
            place(R, sig, at)

        # --- strings pad (whole bar) -------------------------------
        pad = string_pad([midi(c) for c in chord], BAR * 1.02)
        place(L, pad, b0)
        place(R, np.roll(pad, 90), b0)     # tiny delay = width

        # --- rhodes stabs on the off-beats -------------------------
        for beat in range(4):
            at = b0 + beat * BEAT + BEAT * 0.75
            for c in chord:
                st = rhodes(midi(c + 12))
                place(L, st * 0.8, at)
                place(R, st, at + 0.006)

    # --- master EQ: tame the sub, lift the presence ---------------
    def master_eq(ch):
        low = lowpass(ch, 150)             # kick/bass body
        high = highpass(ch, 2200)          # hats/presence
        mid = ch - low - high
        return low * 0.34 + mid * 1.18 + high * 3.60

    L = master_eq(L)
    R = master_eq(R)

    # --- master ---------------------------------------------------
    for ch in (L, R):
        ch *= 1.0 / max(1e-9, np.abs(ch).max())
    L = np.tanh(L * 1.35) * 0.90
    R = np.tanh(R * 1.35) * 0.90

    fade = int(0.25 * SR)
    for ch in (L, R):
        ch[:fade] *= np.linspace(0, 1, fade)
        ch[-int(0.9 * SR):] *= np.linspace(1, 0, int(0.9 * SR))

    return np.stack([L, R], 1)


def write_wav(path, stereo):
    pcm = np.clip(stereo, -1, 1)
    pcm = (pcm * 32767).astype('<i2')
    with wave.open(path, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


if __name__ == '__main__':
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else 'disco_bed.wav'
    audio = build()
    write_wav(out, audio)
    peak = float(np.abs(audio).max())
    print(f'{out}: {DUR:.1f}s stereo 44.1k · peak {peak:.3f}')
    print('100% synthesised — no third-party recordings, no Content ID reference.')
