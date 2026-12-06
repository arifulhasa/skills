#!/usr/bin/env python3
"""
MS Studio — ORIGINAL cinematic title sequence renderer.

Every pixel is computed from maths: no stock footage, no stills, no frames from
any existing video, no lyrics, no melody. Output is original work and safe to
publish / monetise.

Render:  numpy + PIL  ->  PNG frames  ->  ffmpeg encodes the MP4.

Design targets measured from the supplied reference poster:
    * title cap height ~49% of frame height
    * ~37% of pixels crushed near-black
    * cool desaturated grade (mean saturation ~0.27, blue channel leads)
    * rim/key light behind the subject, heavy vignette
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
FPS = 30
DUR = 12.0
N = int(FPS * DUR)
FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OUTDIR = "frames"

# brand
WARM = np.array([1.00, 0.62, 0.20], dtype=np.float32)   # amber key light
COOL = np.array([0.28, 0.55, 1.00], dtype=np.float32)   # cold rim light
BASE = np.array([0.006, 0.009, 0.016], dtype=np.float32)


def build_title_mask():
    """Render the wordmark, fitted to ~92% of frame width, on two lines."""
    pad = 40
    tmp = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(tmp)

    def fit(text, target_w):
        size = 40
        while size < 900:
            f = ImageFont.truetype(FONT_PATH, size)
            if d.textlength(text, font=f) >= target_w:
                break
            size += 4
        return ImageFont.truetype(FONT_PATH, size)

    f1 = fit("DADDY", W * 0.78)
    f2 = fit("COOL", W * 0.82)
    b1 = d.textbbox((0, 0), "DADDY", font=f1)
    b2 = d.textbbox((0, 0), "COOL", font=f2)
    h1, h2 = b1[3] - b1[1], b2[3] - b2[1]

    total = h1 + h2 + 10
    y0 = int((H - total) / 2) - 60
    d.text(((W - (b1[2] - b1[0])) / 2 - b1[0], y0 - b1[1]), "DADDY", font=f1, fill=255)
    d.text(((W - (b2[2] - b2[0])) / 2 - b2[0], y0 + h1 + 10 - b2[1]), "COOL", font=f2, fill=255)

    m = np.asarray(tmp, dtype=np.float32) / 255.0
    print("title cap height: %.0f%% of frame" % ((y0 + h1 + 10 + h2 - y0) / H * 100))
    return m


def field(cx, cy, sx, sy):
    """Normalised gaussian light field, 0..1."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    return np.exp(-(((x - cx) / sx) ** 2 + ((y - cy) / sy) ** 2))


def main():
    os.makedirs(OUTDIR, exist_ok=True)

    y, x = np.mgrid[0:H, 0:W].astype(np.float32)

    # static light fields
    key = field(W * 0.50, H * 0.46, W * 0.34, H * 0.42)[..., None]      # centre key
    rim_l = field(-W * 0.05, H * 0.30, W * 0.42, H * 0.55)[..., None]   # cold edge left
    rim_r = field(W * 1.05, H * 0.30, W * 0.42, H * 0.55)[..., None]    # cold edge right

    # radial vignette
    dx = (x - W / 2) / (W / 2)
    dy = (y - H / 2) / (H / 2)
    r = np.sqrt(dx ** 2 + dy ** 2)
    vig = np.clip(1.0 - 0.72 * r ** 2.1, 0.0, 1.0)[..., None]

    title = build_title_mask()[..., None]
    # soft halo from the title, computed once
    ti = Image.fromarray((title[..., 0] * 255).astype(np.uint8))
    from PIL import ImageFilter
    halo = np.asarray(ti.filter(ImageFilter.GaussianBlur(34)), dtype=np.float32)[..., None] / 255.0

    # animated diagonal light sweep
    sweep_phase = np.linspace(-0.4, 1.4, N)

    rng = np.random.default_rng(4)

    stats = []
    for i in range(N):
        t = i / FPS
        beat = abs(np.sin(np.pi * 2.0 * t))          # 2 Hz pulse
        bar = (t % 2.0) / 2.0                        # 2 s per bar at 120 bpm

        frame = BASE[None, None, :].repeat(H, 0).repeat(W, 1)

        # warm key light, pulsing on the beat
        frame += key * (0.42 + 0.22 * beat) * WARM
        # cold rim lights
        frame += rim_l * 0.34 * COOL
        frame += rim_r * 0.34 * COOL

        # diagonal sweep, travels once across the 12 s
        sp = sweep_phase[i]
        band = np.exp(-(((dx * 0.8 + dy * 0.5) - (sp * 2.4 - 1.2)) ** 2) / 0.05)
        frame += (band * 0.10)[..., None] * WARM

        # title: white type + amber halo, gentle scale drift
        zoom = 1.0 + 0.012 * (1 - t / DUR)
        if abs(zoom - 1.0) > 1e-4:
            tz = Image.fromarray((title[..., 0] * 255).astype(np.uint8)).resize(
                (int(W * zoom), int(H * zoom)), Image.BICUBIC)
            ox, oy = (tz.width - W) // 2, (tz.height - H) // 2
            tz = tz.crop((ox, oy, ox + W, oy + H))
            tmask = np.asarray(tz, dtype=np.float32)[..., None] / 255.0
        else:
            tmask = title

        reveal = min(1.0, max(0.0, (t - 0.15) / 0.55))
        frame += halo * 0.55 * reveal * np.array([1.0, 0.86, 0.62], np.float32)
        frame = frame * (1 - tmask * reveal) + tmask * reveal * np.array([0.96, 0.97, 0.98], np.float32)

        # vignette + crush
        frame *= vig
        frame = np.clip(frame, 0, 1)
        frame = np.power(frame, 1.06)

        # chromatic aberration: 2 px separation
        fr = frame[..., 0].copy()
        fb = frame[..., 2].copy()
        frame[..., 0] = np.roll(fr, 2, axis=1)
        frame[..., 2] = np.roll(fb, -2, axis=1)

        # film grain
        grain = rng.normal(0, 0.012, (H, W, 1)).astype(np.float32)
        frame = np.clip(frame + grain, 0, 1)

        img = (frame * 255).astype(np.uint8)
        Image.fromarray(img).save(f"{OUTDIR}/f{i:04d}.png", compress_level=1)

        if i in (0, 120, 300):
            lum = frame.mean(2)
            mx, mn = frame.max(2), frame.min(2)
            sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
            stats.append((i, frame[..., 0].mean(), frame[..., 1].mean(), frame[..., 2].mean(),
                          (lum < 0.10).mean() * 100, sat.mean()))

    print("\nframe |    R    G    B | %near-black | saturation")
    for i, rr, gg, bb, dark, sat in stats:
        lead = "cool" if bb > rr else "WARM"
        print(f"{i:5d} | {rr:.3f} {gg:.3f} {bb:.3f} | {dark:5.1f}% | {sat:.2f}  ({lead})")


if __name__ == "__main__":
    main()
