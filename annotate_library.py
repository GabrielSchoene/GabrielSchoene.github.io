#!/usr/bin/env python3
"""Local helper: the pictures on the PCB library page (4.18).

    python3 annotate_library.py

Sources: pics/VM/*drawer.heic, and Virtus/library (a build guide's drawer map and screenshots of the library app).
"""
import numpy as np
from PIL import Image, ImageDraw
from annotate_hvb import S, arrow, font, layer, merge, save, stroke
from import_photos import SRC, load

LIB = SRC / "Virtus/library"
W, H = 2000, 1575  # both cabinets are 20 x 15.75 in
BLACK = dict(src="pics/VM/8x8 drawer.heic", corners=[(297, 208), (1888, 206), (1783, 1390), (362, 1362)])
RED = dict(src="pics/VM/4x6 drawer.heic", corners=[(60, 6), (1954, 3), (1924, 1482), (62, 1474)])
PAPER, INK, PICK = (252, 251, 246), (23, 55, 69), (255, 205, 50, 255)


def square_up(src, corners):
    """Straighten a cabinet so it fills the picture. corners: TL, TR, BR, BL in a 2000 px wide copy."""
    im = load(SRC / src).convert("RGB")
    k = im.width / 2000
    rows, rhs = [], []
    for (x, y), (u, v) in zip([(0, 0), (W, 0), (W, H), (0, H)], [(a * k, b * k) for a, b in corners]):
        rows += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
        rhs += [u, v]
    return im.transform((W, H), Image.PERSPECTIVE, np.linalg.solve(np.array(rows, float), np.array(rhs, float)), Image.BICUBIC)


def cabinets(red, black):
    """Both cabinets side by side, large drawers on the left like the map."""
    im = Image.new("RGB", (2400, 940))
    for i, c in enumerate((red, black)):
        im.paste(c.crop((8, 6, W - 8, H - 12)).resize((1200, 940), Image.LANCZOS), (i * 1200, 0))
    save(im, "4.18a")


def sheet():
    return Image.open(LIB / "guide fuse 1 drawer map (sharp).png").convert("RGB")


def drawer_map():
    im = sheet()
    save(im.resize((2200, round(im.height * 2200 / im.width)), Image.LANCZOS), "4.18d")


def matched(red):
    """The large drawers on the map beside the cabinet itself, with the drawers to pick from marked on both."""
    top, pad, gap, tall = 190, 40, 110, 1040
    im = sheet()
    k = im.width / 2059  # the numbers below were read off a 2059 px wide copy
    part = im.crop([round(v * k) for v in (68, 200, 649, 1054)])
    m = tall / 854
    part = part.resize((round(581 * m), tall), Image.LANCZOS)
    p = tall / H
    photo = red.resize((round(W * p), tall), Image.LANCZOS)
    x = pad + part.width + gap
    out = Image.new("RGBA", (x + photo.width + pad, top + tall + pad), PAPER + (255,))
    out.paste(part, (pad, top))
    out.paste(photo, (x, top))
    over, d = layer(out.size)
    for x0, y0, x1, y1 in ((526, 64, 991, 301), (998, 66, 1470, 302)):  # DT13-2P, then the clamp
        box = [v * S for v in (x + x0 * p, top + y0 * p, x + x1 * p, top + y1 * p)]
        d.rounded_rectangle(box, 12 * S, outline=PICK, width=9 * S)
    d.text((pad * S, 28 * S), "On the map", font=font(40), fill=INK)
    d.text((x * S, 28 * S), "In the cabinet", font=font(40), fill=INK)
    a, b, y = pad + (287 - 68) * m, x + 758 * p, 128  # the middle of the DT13-2P drawer on each side
    arrow(d, (b, y), (b, top + 60 * p), head=(34, 17))
    stroke(d, [(a, top + 2), (a, y), (b, y), (b, y + 30)], halo=0)
    merge(out, over)
    save(out, "4.18c")


def importer():
    im = Image.open(LIB / "importer DT13-2P.png").convert("RGB").crop((181, 101, 2691, 1893))
    mask = Image.new("L", im.size)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 26, fill=255)
    im = Image.composite(im, Image.new("RGB", im.size, "white"), mask)  # no blurred backdrop in the corners
    save(im.resize((1800, round(im.height * 1800 / im.width)), Image.LANCZOS), "4.18b")


def catalog():
    im = Image.open(LIB / "library manager list.png").convert("RGB")
    ImageDraw.Draw(im).rectangle((1270, 510, 2300, 585), fill="white")  # the folder path on the computer it ran on
    save(im.resize((1800, 1250), Image.LANCZOS), "4.18e")


if __name__ == "__main__":
    red, black = square_up(**RED), square_up(**BLACK)
    cabinets(red, black)
    matched(red)
    drawer_map()
    importer()
    catalog()
