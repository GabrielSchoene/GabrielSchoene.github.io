#!/usr/bin/env python3
"""Local helper: the pictures on the PCB library page (4.18). Labels are blurred here, before anything is published.

    python3 annotate_library.py

Sources: pics/VM/*drawer.heic, and Virtus/library (pages of the printed guides and a screenshot of the library app).
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter
from annotate_hvb import save
from import_photos import SRC, load

W, H = 2000, 1575  # both cabinets are 20 x 15.75 in


def square_up(src, corners):
    """Straighten a cabinet so it fills the picture. corners: TL, TR, BR, BL in a 2000 px wide copy."""
    im = load(SRC / src).convert("RGB")
    k = im.width / 2000
    rows, rhs = [], []
    for (x, y), (u, v) in zip([(0, 0), (W, 0), (W, H), (0, H)], [(a * k, b * k) for a, b in corners]):
        rows += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
        rhs += [u, v]
    return im.transform((W, H), Image.PERSPECTIVE, np.linalg.solve(np.array(rows, float), np.array(rhs, float)), Image.BICUBIC)


def smear(im, mask, radius, feather=1.2):
    """Blur inside the mask, averaging only masked pixels so nothing bleeds in from around it."""
    a, m = np.asarray(im).astype(float), np.asarray(mask).astype(float) / 255
    k = np.exp(-0.5 * (np.arange(-3 * radius, 3 * radius + 1) / radius) ** 2)

    def soft(x):
        for axis in (0, 1):
            pad = np.pad(x, [(len(k) // 2,) * 2 if i == axis else (0, 0) for i in (0, 1)])
            x = sum(w * np.take(pad, range(i, i + x.shape[axis]), axis) for i, w in enumerate(k / k.sum()))
        return x

    weight = np.maximum(soft(m), 1e-3)
    blurred = np.stack([soft(a[..., i] * m) / weight for i in range(3)], 2)
    edge = np.asarray(mask.filter(ImageFilter.GaussianBlur(feather))).astype(float)[..., None] / 255
    return Image.fromarray((blurred * edge + a * (1 - edge)).clip(0, 255).astype("uint8"))


def quads(im, shapes):
    mask = Image.new("L", im.size)
    for q in shapes:
        ImageDraw.Draw(mask).polygon(q, fill=255)
    return mask


def black_print(im):
    mask = Image.new("L", im.size)
    for row, ((top, bottom), labeled) in enumerate(zip(ROWS, BLACK_LABELS), 1):
        for c in map(int, labeled):
            left, right = COLUMNS[c - 1]
            right = WIDER.get((row, c), right)
            ImageDraw.Draw(mask).rounded_rectangle((left, top, right, bottom), 12, fill=255)
    return mask


def print_in(im, area):
    """The lettering inside an area of a printed page, with a little room around it."""
    a = np.asarray(im).astype(float)
    ink = (a.mean(2) < 168) & (a[..., 0] - a[..., 2] < 100)  # not the gold outline of a picked drawer
    ink = Image.fromarray(ink.astype("uint8") * 255).filter(ImageFilter.MaxFilter(11))
    return ImageChops.multiply(ink, quads(im, [[(area[0], area[1]), (area[2], area[1]), (area[2], area[3]), (area[0], area[3])]]))


BLACK = dict(src="pics/VM/8x8 drawer.heic", corners=[(297, 208), (1888, 206), (1783, 1390), (362, 1362)])
# where the print sits in each column and row, and which columns have a label in each row
COLUMNS = [(94, 274), (320, 512), (562, 746), (798, 976), (1030, 1211), (1257, 1434), (1494, 1684), (1732, 1910)]
ROWS = [(98, 213), (256, 394), (448, 577), (624, 753), (806, 936), (990, 1125), (1168, 1296), (1352, 1485)]
BLACK_LABELS = ["1234", "1234", "12345678", "1234567", "1234567", "125678", "13678", "1234"]
WIDER = {(3, 2): 517, (4, 2): 517, (5, 2): 518, (3, 6): 1444, (5, 6): 1444, (6, 6): 1444, (7, 6): 1444, (3, 8): 1921}  # (row, column): right edge
RED = dict(src="pics/VM/4x6 drawer.heic", corners=[(60, 6), (1954, 3), (1924, 1482), (62, 1474)])
RED_LABELS = [[(648, 112), (863, 111), (863, 258), (648, 260)], [(1113, 124), (1333, 121), (1333, 268), (1113, 273)],
              [(181, 366), (394, 357), (400, 501), (186, 510)], [(644, 353), (861, 356), (861, 501), (644, 500)],
              [(1119, 359), (1339, 358), (1336, 505), (1116, 506)], [(1575, 626), (1794, 622), (1793, 767), (1573, 771)],
              [(1111, 857), (1328, 861), (1327, 1003), (1109, 1000)], [(182, 1078), (395, 1076), (397, 1219), (184, 1223)],
              [(648, 1107), (866, 1110), (863, 1254), (645, 1250)], [(191, 1322), (407, 1319), (412, 1463), (200, 1468)],
              [(654, 1354), (872, 1358), (867, 1496), (651, 1489)]]


def page(name, code, area=None):
    """One printed guide page. area: the drawer map, whose labels are blurred."""
    im = Image.open(SRC / "Virtus/library" / f"{name}.png").convert("RGB")
    if area:
        im = smear(im, print_in(im, area), 9)
    save(im.resize((1700, round(im.height * 1700 / im.width)), Image.LANCZOS), code)


def black():
    im = square_up(**BLACK)
    cabinet(smear(im, black_print(im), 14, 3), "4.18a")


def red():
    im = square_up(**RED)
    cabinet(smear(im, quads(im, RED_LABELS), 14), "4.18c")


def cabinet(im, code):
    save(im.crop((8, 6, W - 8, H - 12)).resize((1800, 1416), Image.LANCZOS), code)


def app():
    im = Image.open(SRC / "Virtus/library/library manager record.png").convert("RGB")
    save(im.crop((380, 462, 2500, 1346)).resize((1700, 709), Image.LANCZOS), "4.18b")


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as pool:
        jobs = [pool.submit(f, *a) for f, *a in (
            (black,), (red,), (page, "guide fuse 1 drawer map", "4.18d", (66, 200, 1994, 1488)), (app,),
            (page, "guide vibe steps 1-3", "4.18e"), (page, "guide fuse 3 alignment", "4.18f"),
            (page, "guide navigation 1 alignment", "4.18g"))]
        for job in jobs:
            job.result()
