#!/usr/bin/env python3
"""Local helper: the labeled pictures on the actuator control box page.   Run:  python3 annotate_vibe.py"""
import numpy as np
from PIL import Image, ImageDraw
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
                  ((1560, 790), (1602, 506)), ((1640, 790), (1752, 480)), ((200, 800), (200, 648))],
          tags=[((200, 805), "Throttle"), ((1370, 105), "Splices"), ((1600, 805), "Splices")])


def boards_in_box():
    """CAD of the breakout board beside the CAN node, inside the box."""
    im = load(SRC / "pics/VM/vibe and arkcan in VIBE.png")
    im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    label(im, "4.6b", arrows=[((625, 135), (628, 246)), ((1000, 60), (1000, 143))],
          tags=[((625, 120), "CAN node"), ((1000, 50), "My breakout board")])


def coupler():
    """The clamp opened like a book: each half's inner face, turned flat to the viewer.

    The CAD picture is isometric. An affine map turns the near half's inner face square on, which leaves its depth
    drawn obliquely. The other half is that view mirrored, with the four keys drawn where the sockets are."""
    im = load(SRC / "Virtus/VIBE/Stainless spring 4992N538 separated.png").crop((1150, 150, 2000, 1189))
    im = im.resize((1700, 2078), Image.LANCZOS).convert("RGBA")
    mask = Image.new("L", (im.width * 2, 2200 * 2), 0)
    ImageDraw.Draw(mask).polygon([(x * 2, y * 2) for x, y in HALF], fill=255)
    padded = Image.new("RGBA", (im.width, 2200), (0, 0, 0, 0))
    padded.paste(im, (0, 0))
    padded.putalpha(mask.resize(padded.size, Image.LANCZOS))
    x0, y0, size = -334, -336, (1244, 1556)  # the flat picture, in units along the face from its top left corner
    near = padded.transform(size, Image.AFFINE, (.866, 0, 738 + .866 * x0, -.5, 1, 885 + y0 - .5 * x0), Image.BICUBIC)

    far = near.transpose(Image.FLIP_LEFT_RIGHT)
    over, d = layer(far.size)
    for sx, sy in ((176, 357), (674, 357), (176, 720), (674, 720)):
        l, t = size[0] - (sx + 55 - x0), sy - y0
        base = [(l + 4, t + 4), (l + 51, t + 4), (l + 51, t + 123), (l + 4, t + 123)]
        top = [(x - 30, y + 30) for x, y in base]
        for face, shade in (([base[0], base[1], top[1], top[0]], 191), ([base[1], base[2], top[2], top[1]], 180),
                            (top, 214)):
            pts = [(x * S, y * S) for x, y in face]
            d.polygon(pts, fill=(shade, shade, shade, 255))
            d.line(pts + pts[:1], fill=(20, 20, 20, 255), width=3 * S, joint="curve")
    merge(far, over)

    gap = 70
    out = Image.new("RGBA", (size[0] * 2 + gap, size[1] + 250), (0, 0, 0, 0))
    out.alpha_composite(near, (0, 120))
    out.alpha_composite(far, (size[0] + gap, 120))
    bore = 453 - x0  # the middle of the bores on the near half
    label(out, "4.15c", ext="webp", big=1.7,
          arrows=[((bore, 90), (bore, 355)), ((bore, out.height - 110), (bore, 1600))],
          tags=[((bore, 70), "Actuator threads in"), ((bore, out.height - 75), "Spring coils seat here")])


HALF = [(453, 720), (453, 1285), (478, 1300), (453, 1322), (453, 1923), (719, 2076), (757, 2076), (975, 1953), (975, 1785), (1060, 1746),
        (1130, 1737), (1200, 1746), (1285, 1773), (1521, 1640), (1521, 433), (1234, 268)]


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
          arrows=[((at(640, 480)[0], at(640, 480)[1]), at(618, 578)), (at(725, 480), at(750, 562))],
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
