#!/usr/bin/env python3
"""Local helper: tints the Barbie V2 busbar photo by current density and numbers it, saved as photos/5.1v.jpg."""
import numpy as np
from PIL import Image, ImageDraw
from annotate_hvb import S, WHITE, arrow, box, font, layer, merge, save
from import_photos import SRC, load

# positions are in pixels of a 1500-wide view of the photo
CROP = (170, 860, 1500, 1700)
STRIP = [(367, 1285), (1335, 1012), (1397, 1108), (395, 1413)]  # top left, top right, bottom right, bottom left
JOINT = (928, 1274)
MIDDLE = .555  # where the joint sits along the strip; perspective makes the near half look longer
OUT = 1600


def main():
    im = load(SRC / "pics/PEV/bussbar.heic")
    k = im.width / 1500
    k2 = OUT / (CROP[2] - CROP[0])
    base = im.crop(tuple(round(v * k) for v in CROP)).resize((OUT, round((CROP[3] - CROP[1]) * k2)), Image.LANCZOS)
    at = lambda x, y: ((x - CROP[0]) * k2, (y - CROP[1]) * k2)

    # current density: rises from both ends to the middle, where four cells' worth arrives from each side
    mask = Image.new("L", base.size)
    ImageDraw.Draw(mask).polygon([at(*p) for p in STRIP], fill=255)
    m = np.asarray(mask.resize(base.size)).astype(np.float32) / 255
    yy, xx = np.mgrid[0:base.height, 0:base.width].astype(np.float32)
    a = np.array(at(*((np.add(STRIP[0], STRIP[3])) / 2)))
    b = np.array(at(*((np.add(STRIP[1], STRIP[2])) / 2)))
    t = np.clip(((xx - a[0]) * (b - a)[0] + (yy - a[1]) * (b - a)[1]) / ((b - a) ** 2).sum(), 0, 1)
    density = np.where(t < MIDDLE, t / MIDDLE, (1 - t) / (1 - MIDDLE))
    colour = np.float32([255, 214, 40]) + density[..., None] * (np.float32([214, 0, 40]) - np.float32([255, 214, 40]))
    alpha = (m * (.18 + .62 * density))[..., None]
    px = np.asarray(base).astype(np.float32)
    jx, jy = at(*JOINT)
    glow = np.exp(-(((xx - jx) / 46) ** 2 + ((yy - jy) / 30) ** 2))[..., None] * .9
    px = px * (1 - alpha) + colour * alpha
    px = px * (1 - glow) + np.float32([255, 30, 40]) * glow
    out = Image.fromarray(px.round().astype(np.uint8)).convert("RGBA")

    over, d = layer(out.size)
    f = font(42)

    def label(text, centre):
        w = d.textlength(text, font=f) / S + 30
        x, y = centre
        box(d, (x - w / 2, y - 32, x + w / 2, y + 32))
        d.text((x * S, y * S), text, font=f, fill=WHITE, anchor="mm")

    eight = at(1105, 1345)
    arrow(d, eight, (jx + 34, jy + 14), width=7, halo=4, head=(34, 15))
    label("8× at the joint", eight)
    for n, along in ((1, .07), (2, .21), (3, .345), (4, .475), (4, .645), (3, .75), (2, .845), (1, .945)):
        label(f"{n}×", tuple(a + (b - a) * along))
    merge(out, over)
    save(out, "5.1v")


if __name__ == "__main__":
    main()
