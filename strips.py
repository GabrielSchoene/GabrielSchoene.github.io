#!/usr/bin/env python3
"""Local helper: cuts the three small photos under each flagship card, photos/strip/<code>.webp, 4:3.
Each crop is chosen by eye. A photo with labels on its page is cut from the unlabeled original, since labels are unreadable this small.
Also saves 4.15j, the VIBE Box card picture."""
from PIL import Image
from import_photos import SRC, load

P = "portfolio-site/photos/"
# code on the project page: (source, center x, center y, width), as fractions of the photo
CROPS = {
    "2.4c": (P + "2.4c.jpg", .5, .56, .84), "2.4g": (P + "2.4g.jpg", .5, .5, 1), "2.4j": (P + "2.4j.jpg", .5, .54, .78),
    "2.1f": (P + "2.1f.jpg", .5, .52, .96), "2.1c": (P + "2.1c.webp", .3, .4, .52), "2.1g": (P + "2.1g.jpg", .5, .5, .66),
    "2.2b": ("pics/AER/KZ:MZ/HVB/KZ HVE.HEIC", .5, .56, 1), "2.2e": ("pics/AER/KZ:MZ/HVB/MZ HVB MODS. PLS CIRCLE MODS.HEIC", .45, .44, .84),
    "2.2f": ("pics/AER/KZ:MZ/HVB/MZ HVE.heic", .5, .5, .86),
    "3.2c": (P + "3.2c.jpg", .55, .48, .86), "3.2d": (P + "3.2d.jpg", .5, .52, .76), "3.2e": (P + "3.2e.jpg", .5, .42, .84),
    "4.12c": ("Virtus/FC/IMG_7528.HEIC", .5, .43, 1), "4.7e": (P + "4.7e.jpg", .66, .5, .58), "4.8b": (P + "4.8b.jpg", .52, .42, .76),
    "4.1d": (P + "4.1d.jpg", .5, .35, 1), "4.2b": (P + "4.2b.jpg", .5, .42, 1), "4.2c": (P + "4.2c.jpg", .5, .4, 1),
    "5.1b": (P + "5.1b.jpg", .5, .49, .96), "5.1g": (P + "5.1g.jpg", .45, .45, .84), "5.1j": (P + "5.1j.jpg", .56, .38, .88),
}
# renders: the whole part, centered on a transparent tile
RENDERS = {"3.1c": "Field/shore/03 Shore Power board.png", "3.1d": "Field/shore/04 Shore Power board - rear.png",
           "3.1b": "Field/shore/02 Shore Power exploded view.png"}
W, H = 480, 360

if __name__ == "__main__":
    out = SRC / P / "strip"
    out.mkdir(exist_ok=True)
    for code, (src, cx, cy, width) in CROPS.items():
        im = load(SRC / src)
        w = width * im.width
        h = min(w * H / W, im.height)
        w = h * W / H
        l = min(max(cx * im.width - w / 2, 0), im.width - w)
        t = min(max(cy * im.height - h / 2, 0), im.height - h)
        im.resize((W, H), Image.LANCZOS, box=(l, t, l + w, t + h)).save(out / f"{code}.webp", quality=80, method=6)
    for code, src in RENDERS.items():
        im = Image.open(SRC / src).convert("RGBA")
        im = im.crop(im.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox())
        im.thumbnail((W * .92, H * .92), Image.LANCZOS)
        tile = Image.new("RGBA", (W, H), (255, 255, 255, 0))
        tile.paste(im, ((W - im.width) // 2, (H - im.height) // 2))
        tile.save(out / f"{code}.webp", quality=84, method=6)

    # the VIBE Box, turned on its side like the page's own photo and leveled
    im = load(SRC / "pics/VM/VIBE relit.jpeg").rotate(-90, expand=True).rotate(2.6, resample=Image.BICUBIC)
    w, h = im.size
    x, y, cw = .014, .085, .955
    box = (x * w, y * h, (x + cw) * w, y * h + cw * w / 1.6)
    im.crop(tuple(map(round, box))).resize((1600, 1000), Image.LANCZOS).save(SRC / P / "4.15j.jpg", quality=84, optimize=True, progressive=True)
