#!/usr/bin/env python3
"""Local helper: the two pictures on the PDB repair page, the tray of boards on the cover (3.5d) and
the circled board (3.5b). Serial stickers, handwriting and IC markings are painted out first."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from annotate_hvb import S, WHITE, box, font, layer, merge, rounded, save, stroke
from import_photos import SRC, load

PHOTO = "pics/FAI/PDB.HEIC"
# all positions are photo pixels
MARKINGS = [(985, 1875, 1158, 2055), (2124, 2055, 2213, 2172), (1496, 1562, 1558, 1665)]  # MCU, U1, U2
STICKERS = [[(587, 730), (917, 760), (898, 910), (567, 879)], [(2552, 1953), (2893, 1980), (2882, 2137), (2545, 2112)]]
# handwriting: (area, direction to borrow clean board from). The middle one crosses 45 degree traces.
MARKS = [([(305, 730), (480, 730), (480, 890), (305, 890)], (1, 0)),
         ([(1780, 1724), (1868, 1656), (1962, 1738), (1910, 1826), (1852, 1822), (1800, 1768)], (1, -1))]
CROP = (40, 505, 4032, 2420)  # the board and its capacitor
WIDTH = 2000

# loops around the parts, then each label's center and the leader from it to its loop
LOOPS = [[(895, 1785), (1265, 1785), (1265, 2150), (895, 2150)],      # MCU
         [(2050, 2018), (2285, 2018), (2285, 2205), (2050, 2205)],    # U1
         [(2198, 1335), (2282, 1335), (2282, 1535), (2198, 1535)],    # MOSFETs
         [(2282, 1062), (2482, 1062), (2482, 1505), (2282, 1505)]]    # J16, J17
LABELS = [("MCU", (1085, 1650), [(1085, 1650), (1085, 1785)]),
          ("Power supply IC (U1)", (1950, 1860), [(2150, 1860), (2150, 2018)]),
          ("MOSFETs", (1830, 1565), [(1830, 1565), (2198, 1500)]),
          ("J16 and J17 connectors", (2860, 600), [(2468, 600), (2860, 600), (2468, 600), (2468, 1062)])]


def mask_of(size, shape, soft=1.5):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).polygon(shape, fill=255)
    return m.filter(ImageFilter.GaussianBlur(soft))


def blend(im, shape, way, rng):
    """Fill a shape: each pixel is mixed from the first clean ones on either side, along the line `way`."""
    dx, dy = way
    l, t = (min(v) - 60 for v in zip(*shape))
    r, b = (max(v) + 60 for v in zip(*shape))
    local = [(x - l, y - t) for x, y in shape]
    part = im.crop((l, t, r, b))
    hole = np.asarray(mask_of(part.size, local, 0)) > 0
    src = np.asarray(part).astype(np.float32)
    out = src.copy()
    for y, x in zip(*np.nonzero(hole)):
        ends = []
        for side in (1, -1):
            n = 1
            while hole[y + side * n * dy, x + side * n * dx]:
                n += 1
            n += 2
            ends.append((n, src[y + side * n * dy, x + side * n * dx]))
        (n1, c1), (n2, c2) = ends
        out[y, x] = (c1 * n2 + c2 * n1) / (n1 + n2)
    out[hole] += rng.normal(0, 2, (hole.sum(), 1))
    im.paste(Image.fromarray(out.clip(0, 255).astype(np.uint8)), (l, t))
    return im


def cover(im):
    """Paint each marking over with the bare surface beside it, with matching grain."""
    rng = np.random.default_rng(1)
    a = np.asarray(im).astype(np.float32)
    for l, t, r, b in MARKINGS:  # chip tops, row by row
        left, right = np.median(a[t:b, l - 8:l], axis=1), np.median(a[t:b, r:r + 8], axis=1)
        k = np.ones(15) / 15  # even out the rows
        left, right = (np.stack([np.convolve(np.pad(s[:, c], 7, "edge"), k, "valid") for c in range(3)], 1) for s in (left, right))
        mix = np.linspace(0, 1, r - l)[None, :, None]
        fill = left[:, None] * (1 - mix) + right[:, None] * mix + rng.normal(0, 2.5, (b - t, r - l, 1))
        patch = Image.fromarray(fill.clip(0, 255).astype(np.uint8))
        im.paste(patch, (l, t), mask_of(patch.size, [(3, 3), (r - l - 4, 3), (r - l - 4, b - t - 4), (3, b - t - 4)]))

    for quad in STICKERS:  # keep the label, lose what is printed on it
        xs, ys = zip(*quad)
        mid = (sum(xs) / 4, sum(ys) / 4)
        inset = [(x + (6 if x < mid[0] else -6), y + (6 if y < mid[1] else -6)) for x, y in quad]
        area = a[min(ys):max(ys), min(xs):max(xs)]
        white = np.median(area[area.min(axis=2) > 190], axis=0)
        grain = rng.normal(0, 1.5, (im.height, im.width, 1))[min(ys):max(ys), min(xs):max(xs)]
        patch = Image.fromarray((white + grain).clip(0, 255).astype(np.uint8))
        im.paste(patch, (min(xs), min(ys)), mask_of(patch.size, [(x - min(xs), y - min(ys)) for x, y in inset], 1))

    for shape, way in MARKS:
        im = blend(im, shape, way, rng)
    return im


# the cover: a tray of boards. Sticker and x-ray stamp centers, in pixels of a 2000 px wide copy
TRAY = "Field/PDB/IMG_3594.HEIC"
TRAY_STICKERS = [(165, 77), (786, 70), (1418, 62), (141, 344), (759, 342), (1418, 336), (122, 614), (771, 620), (1418, 618),
                 (106, 896), (765, 897), (1421, 890), (100, 1187), (752, 1181), (1406, 1177),
                 (465, 270), (1103, 272), (1740, 271), (458, 549), (1104, 546), (1756, 546), (443, 828), (1094, 826), (1764, 829),
                 (433, 1110), (1085, 1104), (1746, 1111), (428, 1403), (1086, 1404), (1741, 1396)]
TRAY_STAMPS = [(92, 68), (718, 68), (1352, 62), (75, 333), (712, 338), (1355, 330), (69, 614), (712, 622), (1363, 608),
               (45, 893), (1355, 888), (40, 1183), (686, 1181), (1347, 1174)]
TRAY_CROP = (0, 8, 1975, 1462)


def tray():
    im = load(SRC / TRAY)
    k = im.width / 2000
    a = np.asarray(im).astype(np.float32)
    rng = np.random.default_rng(2)

    for x, y in TRAY_STICKERS:  # a blank label: the sticker's own white over the print
        l, t, r, b = (int(v * k) for v in (x - 26.5, y - 12.5, x + 26.5, y + 12.5))
        white = np.percentile(a[t:b, l:r].reshape(-1, 3), 75, axis=0)
        fill = white + rng.normal(0, 2, (b - t, r - l, 1))
        im.paste(Image.fromarray(fill.clip(0, 255).astype(np.uint8)), (l, t),
                 mask_of((r - l, b - t), [(3, 3), (r - l - 4, 3), (r - l - 4, b - t - 4), (3, b - t - 4)], 2))
    for x, y in TRAY_STAMPS:  # the handwriting, filled from the bare board on either side
        l, t, r, b = (int(v * k) for v in (x - 14, y - 14, x + 14, y + 14))
        im = blend(im, [(l, t), (r, t), (r, b), (l, b)], (1, 0), rng)
    save(cropped(im, [v * k for v in TRAY_CROP], 1600).convert("RGB"), "3.5d")


def cropped(im, crop, width):
    im = im.crop(tuple(round(v) for v in crop))
    return im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)


if __name__ == "__main__":
    tray()
    im = cover(load(SRC / PHOTO)).crop(CROP)
    scale = WIDTH / im.width
    out = im.resize((WIDTH, round(im.height * scale)), Image.LANCZOS).convert("RGBA")
    at = lambda p: ((p[0] - CROP[0]) * scale, (p[1] - CROP[1]) * scale)
    over, d = layer(out.size)
    for _, _, leader in LABELS:
        stroke(d, [at(p) for p in leader], width=5, halo=3)
    for loop in LOOPS:
        stroke(d, rounded([at(p) for p in loop]), width=5, halo=3, closed=True)
    f = font(36)
    for text, center, _ in LABELS:
        (x, y), w = at(center), d.textlength(text, font=f) / S + 34
        box(d, (x - w / 2, y - 31, x + w / 2, y + 31))
        d.text((x * S, y * S), text, font=f, fill=WHITE, anchor="mm")
    merge(out, over)
    save(out.convert("RGB"), "3.5b")
