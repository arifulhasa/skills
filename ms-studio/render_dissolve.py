#!/usr/bin/env python3
"""
MS Studio — 30-second ORIGINAL title sequence with particle dissolve.

Timeline (matches disco_score_30s.wav, 15 bars @120bpm):
    0.0 -  4.0s  intro      title fades up, light breathes
    4.0 - 16.0s  groove     type holds, key light pulses on the beat
   16.0 - 24.0s  lift       type shimmers, edges start to destabilise
   24.0 - 30.0s  dissolve   type breaks into ~1400 particles that scatter/fade

Everything is computed. No footage, stills, or borrowed frames.
Usage: python3 render_dissolve.py <aspect> <palette> <outdir>
"""
import os
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_variant import ASPECTS, PALETTES, FPS, build_title_mask

DUR = 30.0        # this piece is 15 bars, unlike the 12 s variant renderer

N = int(FPS * DUR)
BASE = np.array([0.006, 0.009, 0.016], np.float32)

T_DISSOLVE = 24.0
N_PARTICLES = 1400
SPRITE_R = 16           # gaussian sprite radius


SPRITE_SIZES = (2, 3, 4, 6, 9)      # radii, crisp cores


def make_sprite_bank(tint):
    """One crisp sprite per radius. Tight gaussian + bright core = spark, not blob."""
    bank = {}
    for r in SPRITE_SIZES:
        ax = np.arange(-r, r + 1, dtype=np.float32)
        core = np.exp(-(ax[None, :] ** 2 + ax[:, None] ** 2) / (2 * (r * 0.34) ** 2))
        # add a hot centre so particles read as points of light
        hot = np.exp(-(ax[None, :] ** 2 + ax[:, None] ** 2) / (2 * (max(0.6, r * 0.13)) ** 2))
        g = np.clip(core * 0.75 + hot * 0.55, 0, 1.4)
        bank[r] = (g[..., None] * tint[None, None, :]).astype(np.float32)
    return bank


def seed_particles(mask, rng, W, H):
    """Sample particle origins from the title's ink, weighted by opacity."""
    ys, xs = np.nonzero(mask > 0.5)
    idx = rng.choice(len(xs), size=N_PARTICLES, replace=True)
    ox = xs[idx].astype(np.float32)
    oy = ys[idx].astype(np.float32)

    ang = rng.uniform(0, 2 * np.pi, N_PARTICLES).astype(np.float32)
    # bias outward from centre so the wordmark bursts apart rather than drifting
    cx, cy = W / 2.0, H / 2.0
    outward = np.arctan2(oy - cy, ox - cx)
    ang = 0.55 * ang + 0.45 * outward + rng.normal(0, 0.25, N_PARTICLES).astype(np.float32)

    speed = rng.uniform(90, 620, N_PARTICLES).astype(np.float32)
    speed *= rng.choice([0.35, 1.0], N_PARTICLES, p=[0.45, 0.55]).astype(np.float32)
    delay = rng.uniform(0, 0.85, N_PARTICLES).astype(np.float32)   # staggered release
    size = rng.uniform(0.5, 1.5, N_PARTICLES).astype(np.float32)

    return dict(ox=ox, oy=oy, ang=ang, speed=speed, delay=delay, size=size)


def render(aspect="16x9", palette="amber", outdir="frames_dissolve"):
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
    vig = np.clip(1.0 - 0.72 * (dx ** 2 + dy ** 2) ** 1.05, 0.0, 1.0)[..., None]

    width_frac = 0.94 if H > W else 0.80
    title = build_title_mask(W, H, "DADDY", "COOL", width_frac)[..., None]
    ti = Image.fromarray((title[..., 0] * 255).astype(np.uint8))
    halo = np.asarray(ti.filter(ImageFilter.GaussianBlur(int(W * 0.018))),
                      np.float32)[..., None] / 255.0

    rng = np.random.default_rng(11)
    parts = seed_particles(title[..., 0], rng, W, H)

    # multi-octave noise used to eat the letters away during the dissolve
    n1 = rng.normal(0.5, 0.18, (H // 8, W // 8)).astype(np.float32)
    n2 = rng.normal(0.5, 0.22, (H // 3, W // 3)).astype(np.float32)
    up1 = np.asarray(Image.fromarray(np.clip(n1 * 255, 0, 255).astype(np.uint8)).resize(
        (W, H), Image.BICUBIC), np.float32) / 255.0
    up2 = np.asarray(Image.fromarray(np.clip(n2 * 255, 0, 255).astype(np.uint8)).resize(
        (W, H), Image.BICUBIC), np.float32) / 255.0
    erosion_noise = np.clip(up1 * 0.62 + up2 * 0.38, 0, 1)
    bank = make_sprite_bank(key_c * 0.80 + 0.20)
    bank_hi = make_sprite_bank(np.array([1.0, 0.97, 0.92], np.float32))

    sweep = np.linspace(-0.4, 1.4, N)

    for i in range(N):
        t = i / FPS
        beat = abs(np.sin(np.pi * 2.0 * t))
        bar = (t % 2.0) / 2.0

        frame = BASE[None, None, :].repeat(H, 0).repeat(W, 1)
        frame += key * (0.42 + 0.22 * beat) * key_c
        frame += rim_l * 0.34 * rim_c
        frame += rim_r * 0.34 * rim_c

        sp = sweep[i]
        band = np.exp(-(((dx * 0.8 + dy * 0.5) - (sp * 2.4 - 1.2)) ** 2) / 0.05)
        frame += (band * 0.10)[..., None] * key_c

        # ---------- dissolve maths ----------
        dissolve = max(0.0, (t - T_DISSOLVE) / (DUR - T_DISSOLVE))   # 0..1
        ease = dissolve ** 1.9

        # ---------- the wordmark ----------
        if dissolve < 1.0:
            # shimmer: tiny rotation wobble once the lift section starts
            lift = max(0.0, (t - 16.0) / 8.0)
            zoom = 1.0 + 0.012 * (1 - t / DUR)
            tmask = title
            if abs(zoom - 1.0) > 1e-4:
                tz = Image.fromarray((title[..., 0] * 255).astype(np.uint8)).resize(
                    (int(W * zoom), int(H * zoom)), Image.BICUBIC)
                ox, oy = (tz.width - W) // 2, (tz.height - H) // 2
                tmask = np.asarray(tz.crop((ox, oy, ox + W, oy + H)),
                                   np.float32)[..., None] / 255.0

            reveal = min(1.0, max(0.0, (t - 0.15) / 0.55))
            # noise erosion: letters break into chunks rather than ghosting out
            if dissolve > 0.02:
                thr = 0.15 + 0.85 * (ease ** 0.55)
                keep = (erosion_noise > thr).astype(np.float32)
                # soften the erode edge so it isn't a hard pixel cut
                keep = np.asarray(
                    Image.fromarray((keep * 255).astype(np.uint8)).filter(
                        ImageFilter.GaussianBlur(1.2)), np.float32)[..., None] / 255.0
                tmask = tmask * keep
            erode = 1.0 - ease ** 0.7
            strength = reveal * erode * (1.0 + 0.06 * np.sin(2 * np.pi * 7 * lift))

            frame += halo * 0.55 * min(1.0, reveal) * (1 - ease) * (key_c * 0.55 + 0.45)
            frame = frame * (1 - tmask * strength) + tmask * strength * title_c

        # ---------- particles ----------
        if dissolve > 0:
            p_alpha = np.clip((dissolve - parts["delay"] * 0.35) / 0.5, 0, 1)
            live = p_alpha > 0.02
            if live.any():
                travel = (ease ** 1.35) * parts["speed"]
                px = parts["ox"] + np.cos(parts["ang"]) * travel
                py = parts["oy"] + np.sin(parts["ang"]) * travel
                # gravity-free float + slight upward drift
                py = py - travel * 0.18

                fade = (1.0 - dissolve) ** 1.3
                for j in np.nonzero(live)[0]:
                    cx = int(px[j])
                    cy = int(py[j])
                    # smaller sprites as the burst expands -> reads as dispersion
                    sr = SPRITE_SIZES[min(len(SPRITE_SIZES) - 1,
                                          max(0, int(parts["size"][j] * (1.0 - 0.55 * dissolve) * 3)))]
                    span = 2 * sr + 1
                    x0, y0 = cx - sr, cy - sr
                    x1, y1 = x0 + span, y0 + span
                    if x1 <= 0 or y1 <= 0 or x0 >= W or y0 >= H:
                        continue
                    sx0, sy0 = max(0, -x0), max(0, -y0)
                    dx0, dy0 = max(0, x0), max(0, y0)
                    dx1, dy1 = min(W, x1), min(H, y1)
                    sw, sh = dx1 - dx0, dy1 - dy0
                    if sw <= 0 or sh <= 0:
                        continue
                    a = p_alpha[j] * fade * 1.25
                    spr = (bank_hi if (j % 9 == 0) else bank)[sr]
                    sub = spr[sy0:sy0 + sh, sx0:sx0 + sw]
                    if sub.shape[0] != sh or sub.shape[1] != sw:
                        continue
                    frame[dy0:dy1, dx0:dx1] += sub * a

        # ---------- grade ----------
        frame *= vig
        frame = np.power(np.clip(frame, 0, 1), 1.06)
        fr = frame[..., 0].copy()
        fb = frame[..., 2].copy()
        frame[..., 0] = np.roll(fr, 2, axis=1)
        frame[..., 2] = np.roll(fb, -2, axis=1)
        frame = np.clip(frame + rng.normal(0, 0.012, (H, W, 1)).astype(np.float32), 0, 1)

        Image.fromarray((frame * 255).astype(np.uint8)).save(
            f"{outdir}/f{i:04d}.png", compress_level=1)

        if i % 150 == 0:
            lum = frame.mean(2)
            print(f"  frame {i:4d} t={t:5.1f}s dissolve={dissolve:.2f} "
                  f"near-black={(lum < 0.10).mean() * 100:4.1f}%")


if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "16x9"
    p = sys.argv[2] if len(sys.argv) > 2 else "amber"
    o = sys.argv[3] if len(sys.argv) > 3 else f"frames_dissolve_{a}_{p}"
    print(f"rendering {a}/{p} -> {o}  ({N} frames)")
    render(a, p, o)
