"""The tags that set what a link shows in Messages, LinkedIn, Slack and so on. Without them each app picks a picture itself.
Pictures come from share.py."""
import hashlib
from html import escape
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
SITE = "https://gabrielschoene.github.io/"  # these tags need full addresses


def preview(path, title, desc, name=""):
    img = f"photos/share/{name or Path(path).stem}.jpg"
    if not (ROOT / img).exists():
        raise SystemExit(f"{path} has no link preview picture: add it to share.py and run that first")
    v = hashlib.md5((ROOT / img).read_bytes()).hexdigest()[:8]
    with Image.open(ROOT / img) as im:
        w, h = im.size
    tags = {"og:type": "website", "og:url": SITE + ("" if path == "index.html" else path), "og:title": title, "og:description": desc,
            "og:image": f"{SITE}{img}?v={v}", "og:image:width": str(w), "og:image:height": str(h)}
    return "\n".join(f'<meta property="{k}" content="{escape(x)}">' for k, x in tags.items()) + '\n<meta name="twitter:card" content="summary_large_image">'
