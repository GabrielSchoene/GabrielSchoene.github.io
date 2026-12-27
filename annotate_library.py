#!/usr/bin/env python3
"""Local helper: the pictures on the PCB library page (4.18).

    python3 annotate_library.py

Sources: pics/VM/*drawer.heic, and Virtus/library (the VIBE board guide's drawer map, screenshots of the library app and the
3 November photo of the small cabinet, which is the one that matches the map).
"""
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps
from annotate_hvb import S, layer, merge, save
from import_photos import SRC, load

LIB = SRC / "Virtus/library"
W, H = 2000, 1575  # both cabinets are 20 x 15.75 in
BLACK = dict(src="pics/VM/8x8 drawer.heic", corners=[(297, 208), (1888, 206), (1783, 1390), (362, 1362)])
RED = dict(src="pics/VM/4x6 drawer.heic", corners=[(60, 6), (1954, 3), (1924, 1482), (62, 1474)])
PICK = (255, 205, 50, 255)
# the 3 November photo, fitted onto the straightened older one (drawer labels as reference points)
NEWER = [0.9729469, -0.13958046, 149.22583, 0.04967219, 0.77411863, -127.29923, 6.3906393e-05, -0.00015652094]
ROW_2 = 242  # its top row is out of frame, so above this line comes from the older photo (nothing there had moved)


def square_up(src, corners):
    """Straighten a cabinet so it fills the picture. corners: TL, TR, BR, BL in a 2000 px wide copy."""
    im = load(SRC / src).convert("RGB")
    k = im.width / 2000
    rows, rhs = [], []
    for (x, y), (u, v) in zip([(0, 0), (W, 0), (W, H), (0, H)], [(a * k, b * k) for a, b in corners]):
        rows += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
        rhs += [u, v]
    return im.transform((W, H), Image.PERSPECTIVE, np.linalg.solve(np.array(rows, float), np.array(rhs, float)), Image.BICUBIC)


def small_cabinet():
    old = square_up(**BLACK)
    new = ImageOps.exif_transpose(Image.open(LIB / "small cabinet 2026-11-03.jpg")).convert("RGB")
    k = new.width / 2000
    a, b, c, d, e, f, g, h = NEWER
    coeffs = [a * k, b * k, c * k, d * k, e * k, f * k, g, h]
    warp = lambda im: im.transform((W, H), Image.PERSPECTIVE, coeffs, Image.BICUBIC)
    new, inside = warp(new), warp(Image.new("L", new.size, 255))
    inside = inside.filter(ImageFilter.MinFilter(5))
    ImageDraw.Draw(inside).rectangle((0, 0, W, ROW_2), fill=0)
    inside = inside.filter(ImageFilter.GaussianBlur(3))
    both = (slice(ROW_2, 600), slice(100, 1900))  # match the older photo's color to the newer one
    gain = np.median(np.asarray(new)[both], (0, 1)) / np.median(np.asarray(old)[both], (0, 1))
    old = Image.fromarray((np.asarray(old) * gain).clip(0, 255).astype("uint8"))
    return Image.composite(new, old, inside)


def cabinets(red, black):
    """Both cabinets side by side, large drawers on the left like the map."""
    im = Image.new("RGB", (2400, 940))
    for i, c in enumerate((red, black)):
        im.paste(c.crop((8, 6, W - 8, H - 12)).resize((1200, 940), Image.LANCZOS), (i * 1200, 0))
    save(im, "4.18a")


def card(red):
    """The large-drawer cabinet alone, on a clear 16:10 card so none of it is cropped."""
    im = Image.new("RGBA", (1600, 1000), (0, 0, 0, 0))
    cab = red.crop((8, 6, W - 8, H - 12))
    cab = cab.resize((round(cab.width * 1000 / cab.height), 1000), Image.LANCZOS).convert("RGBA")
    im.paste(cab, ((1600 - cab.width) // 2, 0))
    save(im, "4.18f", "webp")


def picked(cab, drawers):
    """Yellow outlines around the drawers that are yellow on the map."""
    cab = cab.convert("RGBA")
    over, d = layer(cab.size)
    for box in drawers:
        d.rounded_rectangle([v * S for v in box], 14 * S, outline=PICK, width=11 * S)
    merge(cab, over)
    return cab.convert("RGB")


def in_the_cabinets(red, black):
    large = picked(red, [(62, 308, 522, 532), (527, 311, 988, 535), (1000, 314, 1462, 537), (60, 1030, 522, 1250)])
    save(large.crop((8, 6, W - 8, H - 12)).resize((1400, 1099), Image.LANCZOS), "4.18h")
    small = picked(black, [(528, 612, 756, 776), (292, 793, 524, 955),
                           (1002, 1158, 1228, 1312), (1708, 1152, 1944, 1310), (1472, 1334, 1708, 1500)])
    save(small.crop((8, 6, 1000, H - 12)), "4.18i")
    save(small.crop((1000, 6, W - 8, H - 12)), "4.18j")


def on_the_map():
    """The same three pieces cut from the guide's drawer map."""
    im = Image.open(LIB / "guide vibe drawer map.png").convert("RGB")
    k = im.width / 2200  # the numbers below were read off a 2200 px wide copy
    for code, box in (("4.18c", (76, 450, 862, 1518)), ("4.18d", (904, 450, 1513, 1518)),
                      ("4.18g", (1513, 450, 2122, 1518))):
        save(im.crop([round(v * k) for v in box]), code)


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
    red, black = square_up(**RED), small_cabinet()
    cabinets(red, black)
    card(red)
    in_the_cabinets(red, black)
    on_the_map()
    importer()
    catalog()
