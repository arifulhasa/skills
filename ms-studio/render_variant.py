#!/usr/bin/env python3
"""
MS Studio — parameterised ORIGINAL title-sequence renderer.

Every pixel is computed from maths. No stock footage, no stills, no frames or
audio from any existing recording. Output is original work, safe to publish.

Usage:
    python3 render_variant.py <aspect> <palette> <outdir> [line1] [line2]

    aspect  : 16x9 | 9x16
    palette : amber | cyan | duo
"""
import os
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FPS = 30
DUR = 12.0
N = int(FPS * DUR)

ASPECTS = {"16x9": (1920, 1080), "9x16": (1080, 1920)}

PALETTES = {
    # key light colour, rim colour, title tint
    "amber": (np.array([1.00, 0.62, 0.20], np.float32),
              np.array([0.28, 0.55, 1.00], np.float32),
              np.array([0.96, 0.97, 0.98], np.float32)),
    "cyan":  (np.array([0.16, 0.72, 1.00], np.float32),
              np.array([1.00, 0.45, 0.18], np.float32),
              np.array([0.94, 0.98, 1.00], np.float32)),
    "duo":   (np.array([1.00, 0.55, 0.15], np.float32),
              np.array([0.20, 0.65, 1.00], np.float32),
              np.array([0.97, 0.97, 0.97], np.float32)),
}

BASE = np.array([0.006, 0.009, 0.016], np.float32)


def build_title_mask(W, H, l1, l2, width_frac):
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

    f1 = fit(l1, W * width_frac)
    f2 = fit(l2, W * width_frac * 1.05)
    b1 = d.textbbox((0, 0), l1, font=f1)
    b2 = d.textbbox((0, 0), l2, font=f2)
    h1, h2 = b1[3] - b1[1], b2[3] - b2[1]

    gap = int(H * 0.012)
    total = h1 + h2 + gap
    # 9:16 keeps the block above the bottom UI band; 16:9 sits optically centred
    cy = H * 0.44 if H > W else H * 0.47
    y0 = int(cy - total / 2)

    d.text(((W - (b1[2] - b1[0])) / 2 - b1[0], y0 - b1[1]), l1, font=f1, fill=255)
    d.text(((W - (b2[2] - b2[0])) / 2 - b2[0], y0 + h1 + gap - b2[1]), l2, font=f2, fill=255)

    m = np.asarray(tmp, np.float32) / 255.0
    print("  title block: %.0f%% of frame height" % (total / H * 100))
    return m


def render(aspect="16x9", palette="amber", outdir="frames",
           line1="DADDY", line2="COOL", width_frac=0.80):
    W, H = ASPECTS[aspect]
    key_c, rim_c, title_c = PALETTES[palette]
    os.makedirs(outdir, exist_ok=True)

    y, x = np.mgrid[0:H, 0:W].astype(np.float32)

    def field(cx, cy, sx, sy):
        return np.exp(-(((x - cx) / sx) ** 2 + ((y - cy) / sy) ** 2))

    key = field(W * 0.50, H * 0.44, W * 0.36, H * 0.40)[..., None]
    rim_l = field(-W * 0.05, H * 0.30, W * 0.44, H * 0.55)[..., None]
    rim_r = field(W * 1.05, H * 0.30, W * 0.44, H * 0.55)[..., None]

    dx = (x - W / 2) / (W / 2)
    dy = (y - H / 2) / (H / 2)
    r = np.sqrt(dx ** 2 + dy ** 2)
    vig = np.clip(1.0 - 0.72 * r ** 2.1, 0.0, 1.0)[..., None]

    title = build_title_mask(W, H, line1, line2, width_frac)[..., None]
    ti = Image.fromarray((title[..., 0] * 255).astype(np.uint8))
    halo = np.asarray(ti.filter(ImageFilter.GaussianBlur(int(W * 0.018))),
                      np.float32)[..., None] / 255.0

    rng = np.random.default_rng(4)
    sweep_phase = np.linspace(-0.4, 1.4, N)
    stats = []

    for i in range(N):
        t = i / FPS
        beat = abs(np.sin(np.pi * 2.0 * t))

        frame = BASE[None, None, :].repeat(H, 0).repeat(W, 1)
        frame += key * (0.42 + 0.22 * beat) * key_c
        frame += rim_l * 0.34 * rim_c
        frame += rim_r * 0.34 * rim_c

        sp = sweep_phase[i]
        band = np.exp(-(((dx * 0.8 + dy * 0.5) - (sp * 2.4 - 1.2)) ** 2) / 0.05)
        frame += (band * 0.10)[..., None] * key_c

        tmask = title
        zoom = 1.0 + 0.012 * (1 - t / DUR)
        if abs(zoom - 1.0) > 1e-4:
            tz = Image.fromarray((title[..., 0] * 255).astype(np.uint8)).resize(
                (int(W * zoom), int(H * zoom)), Image.BICUBIC)
            ox, oy = (tz.width - W) // 2, (tz.height - H) // 2
            tz = tz.crop((ox, oy, ox + W, oy + H))
            tmask = np.asarray(tz, np.float32)[..., None] / 255.0

        reveal = min(1.0, max(0.0, (t - 0.15) / 0.55))
        frame += halo * 0.55 * reveal * (key_c * 0.55 + 0.45)
        frame = frame * (1 - tmask * reveal) + tmask * reveal * title_c

        frame *= vig
        frame = np.power(np.clip(frame, 0, 1), 1.06)

        fr = frame[..., 0].copy()
        fb = frame[..., 2].copy()
        frame[..., 0] = np.roll(fr, 2, axis=1)
        frame[..., 2] = np.roll(fb, -2, axis=1)

        frame = np.clip(frame + rng.normal(0, 0.012, (H, W, 1)).astype(np.float32), 0, 1)
        Image.fromarray((frame * 255).astype(np.uint8)).save(
            f"{outdir}/f{i:04d}.png", compress_level=1)

        if i in (120, 300):
            lum = frame.mean(2)
            mx, mn = frame.max(2), frame.min(2)
            sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
            stats.append((i, frame[..., 0].mean(), frame[..., 1].mean(), frame[..., 2].mean(),
                          (lum < 0.10).mean() * 100, sat.mean()))

    print("  frame |    R    G    B | near-black | sat")
    for i, rr, gg, bb, dark, sat in stats:
        print(f"  {i:5d} | {rr:.3f} {gg:.3f} {bb:.3f} | {dark:5.1f}% | {sat:.2f}")


if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "16x9"
    p = sys.argv[2] if len(sys.argv) > 2 else "amber"
    o = sys.argv[3] if len(sys.argv) > 3 else f"frames_{a}_{p}"
    l1 = sys.argv[4] if len(sys.argv) > 4 else "DADDY"
    l2 = sys.argv[5] if len(sys.argv) > 5 else "COOL"
    print(f"rendering {a} / {p} -> {o}")
    render(a, p, o, l1, l2, 0.94 if a == "9x16" else 0.80)
