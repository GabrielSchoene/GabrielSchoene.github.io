#!/usr/bin/env python3
"""Local helper: the spring clamp halves as solids, ray-marched at a slight open-book angle.

The STEP or STL files are not on this Mac, so the shapes are read off the CAD screenshot in Virtus/VIBE.
Used by annotate_vibe.py."""
import numpy as np
from PIL import Image, ImageFilter
W, H, D = 1.0, 1.33, 0.37           # face width, height, block thickness (read off the CAD picture)
TR, TS, PT, TL = .172, .206, .058, .665   # thread: minor r, major r, pitch, length from top
SR, SS, PS, SL = .170, .200, .056, .285   # spring seat: inner r, groove r, pitch, length from bottom
HOLE_R = .057
HOLES = [(sx * .366, y) for sx in (-1, 1) for y in (.20, 1.133)]
KEYS = [(sx * .276, y) for sx in (-1, 1) for y in (.466, .866)]
KW, KH, KD = .032, .072, .075       # half width, half height, depth

def height(x, y, keys):
    """z of the inner face; y runs down from the top, x is zero on the bore axis."""
    h = np.zeros_like(x)
    for hx, hy in HOLES:
        h = np.where((x - hx) ** 2 + (y - hy) ** 2 < HOLE_R ** 2, -.13, h)
    for kx, ky in KEYS:
        inside = (np.abs(x - kx) < KW) & (np.abs(y - ky) < KH)
        h = np.where(inside, KD if keys else -KD - .005, h)
    turn = np.pi if keys else 0.0   # the mating half carries the other half of the same helix
    for top, length, pitch, rad in ((0, TL, PT, "t"), (H - SL, SL, PS, "s")):
        ref = TS if rad == "t" else SS
        a = np.arcsin(np.clip(x / ref, -1, 1))
        u = ((y + pitch * (a + turn) / (2 * np.pi)) / pitch) % 1.0
        if rad == "t":
            r = TR + (TS - TR) * (1 - np.abs(2 * u - 1))
        else:
            r = SR + (SS - SR) * np.sqrt(np.clip(1 - ((u - .5) / .44) ** 2, 0, 1))
        inside = (y >= top) & (y <= top + length) & (np.abs(x) < r)
        h = np.where(inside, -np.sqrt(np.clip(r * r - x * x, 0, None)), h)
    return h

def solid(p, keys, outer):
    x, y, z = p
    half = np.where((np.abs(y - .665) < .022) & (x * outer > 0), W / 2 - .034, W / 2)   # groove round the outer side
    body = (np.abs(x) <= half) & (y >= 0) & (y <= H) & (z >= -D)
    return body & (z <= height(x, y, keys))

def render(keys, outer, yaw, pitch, px):
    cy, sy, cp, sp = np.cos(yaw), np.sin(yaw), np.cos(pitch), np.sin(pitch)
    # model axes: x right, up = H/2 - y, z toward the viewer
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]); Rx = np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]])
    R = Rx @ Ry                      # model -> view
    half_w, half_h = .72, .86
    xs = np.arange(-half_w, half_w, 1 / px); ys = np.arange(half_h, -half_h, -1 / px)
    X, Y = np.meshgrid(xs, ys)
    Ri = R.T
    def model(X_, Y_, t):
        m = [Ri[i, 0] * X_ + Ri[i, 1] * Y_ + Ri[i, 2] * t for i in range(3)]
        return m[0], H / 2 - m[1], m[2]
    # where each ray meets the box under the face: tested first, so outlines and flat faces come out exact
    o = model(X, Y, 0.0)
    d = (Ri[0, 2], -Ri[1, 2], Ri[2, 2])
    enter, leave = np.full(X.shape, np.inf), np.full(X.shape, -np.inf)
    for axis, (low, high) in enumerate(((-W / 2, W / 2), (0, H), (-D, 0))):
        a_, b_ = (low - o[axis]) / d[axis], (high - o[axis]) / d[axis]
        enter = np.minimum(enter, np.maximum(a_, b_))       # t falls going away from the viewer
        leave = np.maximum(leave, np.minimum(a_, b_))
    face = np.where(enter > leave, enter - 1e-5, np.nan)
    t = np.full(X.shape, np.nan); alive = np.ones(X.shape, bool)
    step = .006

    def march(where, t_from, count):
        for k in range(count):
            idx = np.nonzero(where & alive)
            if not len(idx[0]):
                return
            tv = t_from[idx] - k * step
            hit = solid(model(X[idx], Y[idx], tv), keys, outer)
            sel = tuple(i[hit] for i in idx)
            t[sel] = tv[hit]; alive[sel] = False

    on_box = ~np.isnan(face)
    if keys:  # the keys stand above the face
        march(on_box, np.nan_to_num(face) + .12, 20)
    march(~on_box, np.full(X.shape, .6), 200)
    march(on_box, np.nan_to_num(face), 120)
    got = ~np.isnan(t)
    Xg, Yg = X[got], Y[got]
    lo, hi = t[got].copy(), t[got] + step
    for _ in range(9):
        mid = (lo + hi) / 2
        inside = solid(model(Xg, Yg, mid), keys, outer)
        lo, hi = np.where(inside, mid, lo), np.where(inside, hi, mid)
    t[got] = lo
    return X, Y, t, got

def shade(X, Y, t, got, px):
    P = np.dstack([X, Y, np.where(got, t, -2)])
    def diff(a, axis):                      # the smaller of the two one-sided differences
        f = np.roll(a, -1, axis) - a; b = a - np.roll(a, 1, axis)
        return np.where((np.abs(f[..., 2]) < np.abs(b[..., 2]))[..., None], f, b)
    n = np.cross(diff(P, 1), diff(P, 0))
    n /= np.linalg.norm(n, axis=2, keepdims=True) + 1e-12
    n *= np.sign(n[..., 2:3] + 1e-12)
    light = np.array([-.25, .35, .9]); light /= np.linalg.norm(light)
    lum = 140 + 82 * np.clip(n @ light, 0, 1)
    z = np.where(got, t, -2)
    edge = np.zeros(z.shape, bool)
    for axis in (0, 1):
        jump = np.abs(z - np.roll(z, -1, axis)) > 6.5 / px
        crease = np.sum(n * np.roll(n, -1, axis), axis=2) < .80
        edge |= jump | (crease & got) | (got ^ np.roll(got, -1, axis))
    rgba = np.zeros(z.shape + (4,), np.uint8)
    rgba[..., :3] = lum[..., None]; rgba[..., 3] = np.where(got, 255, 0)
    line = np.array(Image.fromarray((edge * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))) > 0
    rgba[line] = (25, 25, 25, 255)
    return Image.fromarray(rgba, "RGBA")

def half(keys, outer, yaw_deg, px=1900, pitch_deg=16, out_px=950):
    X, Y, t, got = render(keys, outer, np.radians(yaw_deg), np.radians(pitch_deg), px)
    im = shade(X, Y, t, got, px)
    return im.resize((round(im.width * out_px / px), round(im.height * out_px / px)), Image.LANCZOS)
