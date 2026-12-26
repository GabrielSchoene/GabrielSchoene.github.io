#!/usr/bin/env python3
"""Local helper: the labeled pictures on the actuator control box page.   Run:  python3 annotate_vibe.py"""
from PIL import Image, ImageDraw
from annotate_hvb import arrow, layer, merge, save
from annotate_fc import tag
from import_photos import SRC, load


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
    """The two printed halves, with the backdrop cut away and both threads labeled."""
    im = load(SRC / "Virtus/VIBE/Stainless spring 4992N538 separated.png")
    left, top = CORNER
    outline = [(x + left, y + top) for x, y in OUTLINE]
    mask = Image.new("L", (im.width * 4, im.height * 4), 0)
    ImageDraw.Draw(mask).polygon([(x * 4, y * 4) for x, y in outline], fill=255)
    im = im.convert("RGBA")
    im.putalpha(mask.resize(im.size, Image.LANCZOS))
    im = im.crop((left + 140, top + 15, left + 890, im.height))
    out = Image.new("RGBA", (im.width + 180, im.height + 185), (0, 0, 0, 0))
    out.paste(im, (90, 100))
    # positions in OUTLINE: the threaded bore is at (670, 262), the spring grooves at (677, 876)
    label(out, "4.15c", ext="webp", arrows=[((620, 45), (620, 340)), ((640, 1130), (629, 975))],
          tags=[((620, 45), "Actuator threads in"), ((735, 1135), "Spring coils seat here")])


CORNER = (1038, 149)  # where OUTLINE starts in the CAD picture
OUTLINE = [(155, 257), (282, 183), (310, 194), (350, 199), (395, 195), (419, 182), (419, 118), (432, 97), (546, 30), (690, 113), (690, 158),
           (729, 136), (872, 219), (872, 821), (755, 888), (720, 877), (677, 871), (640, 875), (597, 893), (600, 978), (481, 1046), (338, 963),
           (338, 919), (299, 941), (155, 859)]


def installed():
    im = load(SRC / "Virtus/VIBE/VIBE Box installed - top, lid off (checklist image116).jpeg")
    save(im.crop((120, 215, 1010, 600)), "4.15f")


if __name__ == "__main__":
    installed()
    old_box()
    boards_in_box()
    coupler()
