#!/usr/bin/env python3
"""Local helper: the labeled pictures on the actuator control box page.   Run:  python3 annotate_vibe.py"""
import numpy as np
from PIL import Image, ImageDraw

import clamp_render
from annotate_hvb import S, arrow, layer, merge, save
from annotate_fc import tag
from import_photos import SRC, cutout, load


def label(im, code, arrows, tags, big=1.0, ext="jpg"):
    """Positions are pixels in the finished picture. Arrows go under the labels."""
    im = im.convert("RGBA")
    over, d = layer(im.size)
    for start, tip in arrows:
        arrow(d, start, tip, width=round(7 * big), halo=round(4 * big), head=(34 * big, 16 * big))
    for center, text in tags:
        tag(d, center, text, round(34 * big))
    merge(im, over)
    save(im, code, ext)


def old_box():
    """The throttle-only box, turned on its side so it fits the width of the page."""
    im = load(SRC / "pics/VM/old VIBE.HEIC").crop((1150, 350, 3450, 5500)).rotate(90, expand=True)
    im = im.resize((2000, round(im.height * 2000 / im.width)), Image.LANCZOS)
    label(im, "4.15e", big=1.15,
          arrows=[((1290, 120), (1022, 352)), ((1330, 120), (1092, 352)), ((1400, 120), (1597, 284)), ((1450, 120), (1842, 270)),
                  ((1560, 790), (1602, 506)), ((1640, 790), (1752, 480))],
          tags=[((1370, 105), "Splices"), ((1600, 805), "Splices")])


def boards_in_box():
    """CAD of the breakout board beside the CAN node, inside the box."""
    im = load(SRC / "pics/VM/vibe and arkcan in VIBE.png")
    im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    label(im, "4.6b", arrows=[((625, 135), (628, 246)), ((1000, 60), (1000, 143))],
          tags=[((625, 120), "CAN node"), ((1000, 50), "My breakout board")])


def coupler():
    """The clamp opened like a book: keyed sockets on the left half, keys on the right."""
    left, right = clamp_render.half(False, -1, 14), clamp_render.half(True, 1, -14)
    gap, top, bottom = 40, 110, 110
    out = Image.new("RGBA", (left.width + right.width + gap, left.height + top + bottom), (0, 0, 0, 0))
    out.alpha_composite(left, (0, top))
    out.alpha_composite(right, (left.width + gap, top))
    l, t, r, b = out.getbbox()
    out = out.crop((l - 20, t - top, r + 20, b + bottom))
    bore = left.width // 2 - l + 20  # the middle of the bores on the left half
    label(out, "4.15c", ext="webp", big=1.5,
          arrows=[((bore, 70), (bore, top + 190)), ((bore, out.height - 65), (bore, out.height - 245))],
          tags=[((bore, 50), "Actuator threads in"), ((bore, out.height - 45), "Spring coils seat here")])


def relay():
    """The generic relay module the breakout board replaced, with its white backdrop removed."""
    im = load(SRC / "pics/VM/generic relay.png")
    ImageDraw.Draw(im).rectangle((0, 0, 3, im.height), fill=im.getpixel((20, 20)))  # a dark line down the left edge
    ImageDraw.Draw(im).rectangle((1200, 0, im.width, 45), fill=im.getpixel((1180, 20)))  # a button caught in the screenshot
    im = cutout(im, tol=5)
    for hole in HOLES:  # the backdrop seen through the mounting holes
        ImageDraw.floodfill(im, hole, (255, 255, 255, 0), thresh=40)
    im.thumbnail((1200, 1200), Image.LANCZOS)
    save(im, "4.15g", "webp")


def old_hatch():
    """My first hatch enclosure, with its lever connectors."""
    im = load(SRC / "pics/VM/old hatch top.tiff").crop((269, 471, 1290, 1251))
    im = im.resize((1400, round(im.height * 1400 / im.width)), Image.LANCZOS)
    k = 1400 / 1021
    at = lambda x, y: (round((x * 1.1217 - 269) * k), round((y * 1.1217 - 471) * k))  # x, y read off a 1200 px wide copy
    label(im, "4.15h", big=1.2,
          arrows=[(at(640, 480), at(618, 578)), (at(725, 480), at(750, 562)), ((668, 104), (768, 460))],  # the third goes through the gap to the wire bundle
          tags=[(at(683, 470), "Splices")])


def on_bench():
    """One finished box, squared up from an angled photo. Corners are the screw holes of the rim."""
    im = load(SRC / "pics/VM/vibe image pls reorient.png")
    width, height, margin = 2100, 800, 110
    corners = [(113, 726), (864, 194), (460, 1172), (995, 424)]  # near left, far left, near right, far right
    flat = [(margin, margin), (margin + width, margin), (margin, margin + height), (margin + width, margin + height)]
    rows, rhs = [], []
    for (x, y), (u, v) in zip(flat, corners):
        rows += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
        rhs += [u, v]
    im = im.transform((width + 2 * margin, height + 2 * margin), Image.PERSPECTIVE,
                      tuple(np.linalg.solve(np.array(rows, float), np.array(rhs, float))), Image.BICUBIC)
    save(im.crop((30, 72, 1640, 985)).convert("RGBA"), "4.15i")  # stops short of the monitor over the far end


HOLES = [(75, 708), (412, 1012), (1325, 447)]


if __name__ == "__main__":
    relay()
    old_hatch()
    on_bench()
    old_box()
    boards_in_box()
    coupler()
