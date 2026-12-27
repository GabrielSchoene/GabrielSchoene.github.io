#!/usr/bin/env python3
"""Local helper: the two pictures on the PDB repair page. 3.5a is the board with the IC markings
covered; 3.5b is the same picture with the repaired parts circled."""
import numpy as np
from PIL import Image, ImageFilter
from annotate_hvb import S, WHITE, box, font, layer, merge, rounded, save, stroke
from import_photos import SRC, load

PHOTO = "pics/FAI/PDB.HEIC"
# printed markings on the ICs (MCU, U1, U2), in photo pixels
MARKINGS = [(985, 1875, 1158, 2055), (2124, 2055, 2213, 2172), (1496, 1562, 1558, 1665)]
CLEAN = (30, 500, 4032, 2420)   # crop of 3.5a: the board
MARKED = (30, 270, 4032, 2600)  # crop of 3.5b: the board, with desk above and below for labels
WIDTH = 2000

# loops around the parts, label centers, and the leader from each label to its loop, in photo pixels
LOOPS = {
    "mcu": [(895, 1785), (1265, 1785), (1265, 2150), (895, 2150)],
    "u1": [(2050, 2018), (2285, 2018), (2285, 2205), (2050, 2205)],
    "q7": [(2200, 1335), (2305, 1335), (2305, 1535), (2200, 1535)],
    "connectors": [(2730, 945), (3125, 945), (3125, 1222), (3745, 1222), (3745, 1510), (2990, 1510), (2990, 1222), (2730, 1222)],
}
LABELS = [("MCU", (1080, 2500), [(1080, 2500), (1080, 2150)]),
          ("Power supply IC (U1)", (2165, 2500), [(2165, 2500), (2165, 2205)]),
          ("Q7 ICs", (1830, 1700), [(1830, 1700), (2200, 1535)]),
          ("SMD connectors", (2930, 380), [(2930, 380), (2930, 945)])]


def cover(im):
    """Paint each marking over with the bare package beside it, row by row, with matching grain."""
    a = np.asarray(im).astype(np.float32)
    rng = np.random.default_rng(1)
    for l, t, r, b in MARKINGS:
        left, right = np.median(a[t:b, l - 8:l], axis=1), np.median(a[t:b, r:r + 8], axis=1)
        k = np.ones(15) / 15  # even out the rows
        left, right = (np.stack([np.convolve(np.pad(s[:, c], 7, "edge"), k, "valid") for c in range(3)], 1) for s in (left, right))
        mix = np.linspace(0, 1, r - l)[None, :, None]
        fill = left[:, None] * (1 - mix) + right[:, None] * mix + rng.normal(0, 2.5, (b - t, r - l, 1))
        patch = Image.fromarray(fill.clip(0, 255).astype(np.uint8))
        mask = Image.new("L", patch.size, 0)
        mask.paste(255, (3, 3, patch.width - 3, patch.height - 3))
        im.paste(patch, (l, t), mask.filter(ImageFilter.GaussianBlur(1.5)))
    return im


def cropped(im, crop):
    im = im.crop(crop)
    return im.resize((WIDTH, round(im.height * WIDTH / im.width)), Image.LANCZOS)


if __name__ == "__main__":
    im = cover(load(SRC / PHOTO))
    save(cropped(im, CLEAN), "3.5a")

    out = cropped(im, MARKED).convert("RGBA")
    scale = WIDTH / (MARKED[2] - MARKED[0])
    at = lambda p: ((p[0] - MARKED[0]) * scale, (p[1] - MARKED[1]) * scale)
    over, d = layer(out.size)
    for _, _, leader in LABELS:
        stroke(d, [at(p) for p in leader], width=6, halo=3)
    for loop in LOOPS.values():
        stroke(d, rounded([at(p) for p in loop]), width=6, halo=3, closed=True)
    f = font(36)
    for text, center, _ in LABELS:
        (x, y), w = at(center), d.textlength(text, font=f) / S + 34
        box(d, (x - w / 2, y - 31, x + w / 2, y + 31))
        d.text((x * S, y * S), text, font=f, fill=WHITE, anchor="mm")
    merge(out, over)
    save(out.convert("RGB"), "3.5b")
