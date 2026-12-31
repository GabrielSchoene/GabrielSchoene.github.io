#!/usr/bin/env python3
"""Local helper: makes the picture a link shows in Messages, LinkedIn, Slack and so on, photos/share/<page>.jpg, 1200 x 630.
Photos are cropped to fill it, except those in UNCROPPED, which keep their own height. Renders and drawings are shown whole on a plain tile, since see-through pictures get a murky background."""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent
W, H = 1200, 630
# page: (picture, center x, center y, width), as fractions of the photo
CROPS = {
    "actuator-control-box": ("photos/4.15i.jpg", .5, .5, 1), "ampeater-evo": ("photos/2.4a.jpg", .5, .5, 1),
    "barbie-scooter": ("photos/5.1a.jpg", .5, .5, 1), "board-repair": ("photos/3.5d.jpg", .5, .5, 1),
    "competition-debriefs": ("photos/2.3a.jpg", .5, .5, 1), "custom-bms": ("photos/2.5a.jpg", .5, .5, 1),
    "gps": ("photos/3.2a.jpg", .5, .5, 1), "humanoid-backpack": ("photos/3.6a.jpg", .5, .5, 1),
    "safety-board": ("photos/2.1a.jpg", .5, .5, 1),
    "resume": ("photos/1a.jpg", .5, .45, 1),  # not the resume itself, which has a phone number at the top
    "lidar-noise": ("photos/3.3a.svg", .5, .5, 1),
}
# kept uncropped: Messages shows a picture at its own shape, and this one has a robot's head at the top and legs at the bottom
UNCROPPED = {"index": "photos/1c.jpg"}
PANEL, WHITE = "#edf1f4", "#ffffff"
# page: (picture, tile color)
WHOLE = {
    "flight-controller": ("photos/4.7a.webp", PANEL), "fuse-boards": ("photos/4.3a.webp", PANEL),
    "high-voltage-board": ("photos/2.2a.webp", PANEL), "navigation-breakout": ("photos/4.9a.webp", PANEL),
    "shore-power": ("photos/3.1a.webp", PANEL), "transmitter-splitter": ("photos/4.13a.webp", PANEL),
    "trickle-charger": ("photos/4.1f.webp", PANEL), "pcb-library": ("photos/4.18a.jpg", PANEL),
    "esf": ("esf/media/2026-image1.png", WHITE), "esf-2025": ("esf/media/2025-image1.png", WHITE),
    "esf-2026": ("esf/media/2026-image1.png", WHITE),
}


def load(src):
    src = ROOT / src
    if src.suffix != ".svg":
        return ImageOps.exif_transpose(Image.open(src))
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless", f"--screenshot={d}/a.png",
                        "--window-size=1280,800", f"--user-data-dir={d}/profile", src.as_uri()], check=True, capture_output=True, timeout=60)
        return Image.open(f"{d}/a.png").convert("RGB")


def save(im, name):
    im.convert("RGB").save(ROOT / "photos" / "share" / f"{name}.jpg", quality=84, optimize=True, progressive=True)


if __name__ == "__main__":
    (ROOT / "photos" / "share").mkdir(exist_ok=True)
    for name, src in UNCROPPED.items():
        im = load(src)
        save(im.convert("RGB").resize((W, round(W * im.height / im.width)), Image.LANCZOS), name)
    for name, (src, cx, cy, width) in CROPS.items():
        im = load(src)
        w = width * im.width
        h = min(w * H / W, im.height)
        w = h * W / H
        l = min(max(cx * im.width - w / 2, 0), im.width - w)
        t = min(max(cy * im.height - h / 2, 0), im.height - h)
        save(im.convert("RGB").resize((W, H), Image.LANCZOS, box=(l, t, l + w, t + h)), name)
    for name, (src, color) in WHOLE.items():
        im = load(src).convert("RGBA")
        im = im.crop(im.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox())
        im = ImageOps.contain(im, (round(W * .92), round(H * .92)), Image.LANCZOS)
        tile = Image.new("RGBA", (W, H), color)
        tile.alpha_composite(im, ((W - im.width) // 2, (H - im.height) // 2))
        save(tile, name)
