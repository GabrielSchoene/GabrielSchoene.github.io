"""The LiDAR noise page: one path through the investigation, drawn as a thought diagram.

Every point cloud here is an illustration made from a fixed random seed, not recorded data.
Pale blue points are walls, orange points are phantoms, on every drawing.
"""
import math
import random

W = "#9cc4f2"   # wall points
P = "#ff8a4c"   # phantom points
L = "#eef2f5"   # labels on the dark panels


def dots(pts, color, size=2.6):
    d = "".join(f"M{x:.1f} {y:.1f}h0" for x, y in pts)
    return f'<path d="{d}" stroke="{color}" stroke-width="{size}" stroke-linecap="round" fill="none"/>'


def vwall(r, x, y0, y1, n, sd):
    """A wall seen from above, standing vertically in the drawing."""
    return [(x + max(-2.4 * sd, min(2.4 * sd, r.gauss(0, sd))), r.uniform(y0, y1)) for _ in range(n)]


def hwall(r, y, x0, x1, n, sd):
    return [(b, a) for a, b in vwall(r, y, x0, x1, n, sd)]


def svg(w, h, inner, label, cls="scan"):
    return f'<svg class="{cls}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">{inner}</svg>'


def text(x, y, s, anchor="middle", color=L, size=16):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-size="{size}">{s}</text>'


def pointer(x1, y1, x2, y2, color=L):
    """A straight arrow with its tip at x2, y2."""
    n = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 10 * ux, y2 - 10 * uy
    return (f'<path d="M{x1} {y1}L{bx:.1f} {by:.1f}" stroke="{color}" stroke-width="2"/>'
            f'<path d="M{x2} {y2}L{bx - 5 * uy:.1f} {by + 5 * ux:.1f}L{bx + 5 * uy:.1f} {by - 5 * ux:.1f}z" fill="{color}"/>')


CAGE = (38, 142, 218, 322)  # degrees: the four roll cage posts, seen from above
CABLE = (180,)              # the cable leaves the test pole to the left


def rays(r, cx, cy, towards, n, near, far, spread=11):
    """Phantom points: scattered at any range, roughly in the direction of whatever is close to the sensor."""
    out = []
    for deg in towards:
        for _ in range(n):
            a, d = math.radians(r.gauss(deg, spread)), r.uniform(near, far)
            out.append((cx + d * math.cos(a), cy + d * math.sin(a)))
    return out


def rig(cx, cy, k, mount):
    """The sensor from above, on the test pole with its cable or on the payload inside its roll cage."""
    out = ""
    if mount == "pole":
        out = f'<path d="M{cx} {cy}c{-14 * k:.1f} {10 * k:.1f} {-24 * k:.1f} {-8 * k:.1f} {-42 * k:.1f} 0" fill="none" stroke="#95a3b0" stroke-width="{4 * k:.1f}" stroke-linecap="round"/>'
    if mount in ("payload", "bare"):
        w, h = 72 * k, 60 * k
        out = f'<rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{6 * k:.1f}" fill="#33414f"/>'
        if mount == "payload":  # the roll cage is a ring around the sensor, held up by posts
            ring = 23 * k
            out += f'<circle cx="{cx}" cy="{cy}" r="{ring:.1f}" fill="none" stroke="#95a3b0" stroke-width="{3.5 * k:.1f}"/>'
            out += "".join(f'<circle cx="{cx + ring * math.cos(math.radians(a)):.1f}" cy="{cy + ring * math.sin(math.radians(a)):.1f}" r="{4.5 * k:.1f}" fill="#dfe6ec"/>' for a in CAGE)
    return out + (f'<circle cx="{cx}" cy="{cy}" r="{11 * k:.1f}" fill="#10161d" stroke="{L}" stroke-width="{2.5 * k:.1f}"/>'
                  f'<circle cx="{cx}" cy="{cy}" r="{3.5 * k:.1f}" fill="{L}"/>')


def room(seed, w, h, sd, mount, n=16):
    """A room scanned from the middle: four walls and a doorway, with phantom points towards the close obstructions."""
    r = random.Random(seed)
    m, cx, cy = 30, w / 2, h / 2
    k = w / 480
    pts = (hwall(r, m, m, w - m, int(420 * k), sd) + hwall(r, h - m, m, w * .55, int(210 * k), sd) + hwall(r, h - m, w * .72, w - m, int(110 * k), sd)
           + vwall(r, m, m, h - m, int(240 * k), sd) + vwall(r, w - m, m, h - m, int(240 * k), sd))
    ghost = rays(r, cx, cy, CAGE if mount == "payload" else CABLE, n if mount == "payload" else 2 * n, 54 * k, 128 * k)
    ghost = [(x, y) for x, y in ghost if m + 18 < y < h - m - 18]
    return dots(pts, W) + dots(ghost, P, 4) + rig(cx, cy, k, mount)


def cover():
    """The page's header picture and its card on the opening page."""
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 400" width="1280" height="800"><rect width="640" height="400" fill="#10161d"/>'
            + room(4, 640, 400, 5.5, "payload", 22) + "</svg>")


def bad_scan():
    inner = (room(7, 480, 300, 6, "payload")
             + text(128, 158, "phantom points", size=18) + pointer(126, 140, 150, 116)
             + text(364, 156, "thick walls", size=18) + pointer(412, 150, 436, 150))
    return svg(480, 300, inner, "Drawing of a room scanned from above. Orange phantom points spread out from the sensor in four diagonal directions, and the walls are smeared into thick bands.")


def scope():
    r = random.Random(2)
    grid = "".join(f'<path d="M{x} 0V150" />' for x in range(40, 320, 40)) + "".join(f'<path d="M0 {y}H320"/>' for y in range(30, 150, 30))
    line = "M" + "L".join(f"{x} {75 - 13 * (1 - (x % 32) / 32) + 6 + r.uniform(-5, 5):.1f}" for x in range(0, 321, 2))
    return svg(320, 150, f'<g stroke="#2d3a47">{grid}</g><path d="{line}" fill="none" stroke="#f3dc4b" stroke-width="1.8"/>',
               "Drawing of an oscilloscope trace: a steady DC level with some ripple on it")


def hole():
    """The tunnel starts at the top edge, right under the arrow that drops into it."""
    tunnel = "M160 -30C160 40 160 60 128 92S66 150 108 186 232 212 230 268 150 300 150 334"
    marks = "".join(f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="middle" fill="#fff" opacity="{o}" transform="rotate({a} {x} {y})">?</text>'
                    for x, y, s, a, o in ((158, 44, 42, 8, 1), (122, 108, 35, -16, .88), (98, 168, 29, 14, .76), (166, 210, 24, -20, .64), (227, 250, 19, 12, .54), (196, 304, 15, -10, .46), (150, 339, 12, 8, .4)))
    return svg(320, 384, f'<path class="soil" d="M0 14H320V384H0z"/><path class="grass" d="M0 14H320"/>'
               f'<path d="{tunnel}" fill="none" stroke="#10161d" stroke-width="58" stroke-linecap="round"/>{marks}<text class="sign" x="304" y="56" text-anchor="end">The rabbit<tspan x="304" dy="25">hole</tspan></text>',
               "The rabbit hole: a tunnel winding down into the ground, with question marks getting smaller as they fall", "burrow")


def test_panel(seed, mount, power, swapped=""):
    where, seen = (("LiDAR on payload", "in all four diagonal directions, towards the roll cage") if mount == "payload"
                   else ("LiDAR on test pole", "on one side, towards the cable"))
    scan = svg(480, 270, room(seed, 480, 270, 5, mount), f"Drawing of the scan from above. Phantom points appear {seen}. The walls are about as thick as in the other tests.")
    return (f'<figure>{scan}<figcaption><span class="chip {mount}">{where}</span><span class="chip power {swapped}">{power}</span></figcaption></figure>')


def puck(x, y):
    """The sensor on its mount, from the side. x is its center, y the top of the deck."""
    return (f'<rect x="{x - 22}" y="{y - 40}" width="44" height="40" rx="5" fill="#5b6b7a"/>'
            f'<rect x="{x - 22}" y="{y - 30}" width="44" height="15" fill="#c3cdd6"/>')


def cage(fixed):
    r = random.Random(11)
    if fixed:
        pts = [(62, 40), (243, 58), (222, 158)]
        return svg(300, 190, dots(pts, P, 4.6) + rig(150, 95, 1.25, "bare"), "Drawing of the payload from above with the roll cage gone. Only a few phantom points remain.")
    pts = [(x, y) for x, y in rays(r, 150, 95, CAGE, 20, 66, 142) if 8 < y < 182]
    return svg(300, 190, dots(pts, P, 4.6) + rig(150, 95, 1.25, "payload"),
               "Drawing of the payload from above, with the sensor inside its roll cage. Phantom points spread out in the direction of each of the four roll cage posts.")


def in_spec():
    r = random.Random(21)
    pts = hwall(r, 95, 24, 588, 1100, 13)
    return svg(612, 190, f'<path d="M12 46H600M12 144H600" stroke="{L}" stroke-width="2.5" stroke-dasharray="9 7"/>' + dots(pts, W, 3.4)
               + pointer(306, 8, 306, 43) + pointer(306, 182, 306, 147),
               "Drawing of a wall in the scan. All its points fall between two dashed lines marking the sensor's specification.")


def robot(walking):
    r = random.Random(31)
    legs = (((104, 128), (84, 150), (72, 176)), ((112, 128), (128, 150), (124, 170)), ((204, 128), (188, 150), (170, 172)), ((212, 128), (232, 148), (238, 176))) if walking else \
           (((104, 128), (92, 152), (104, 176)), ((118, 128), (106, 152), (118, 176)), ((200, 128), (188, 152), (200, 176)), ((214, 128), (202, 152), (214, 176)))
    limbs = "".join('<path d="M' + "L".join(f"{x} {y}" for x, y in leg) + '" fill="none" stroke="#95a3b0" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>' for leg in legs)
    body = '<rect x="88" y="104" width="142" height="30" rx="10" fill="#5b6b7a"/><rect x="128" y="90" width="64" height="16" rx="3" fill="#3b4957"/>' + puck(160, 90)
    tilt = "rotate(-4 160 118)" if walking else ""
    beams = "".join(f'<path d="M186 67L{348 if walking else 362} {y}"/>' for y in (28, 67, 106, 145))
    shake = '<path d="M68 82q-9 10 0 20M56 76q-14 16 0 32M136 40q-8 9 0 18M126 36q-11 13 0 26" fill="none" stroke="#ff8a4c" stroke-width="3" stroke-linecap="round"/>' if walking else ""
    wall = dots(vwall(r, 376, 14, 178, 620 if walking else 460, 16 if walking else 6), W)
    return svg(430, 194, f'<path d="M20 181H330" stroke="#3b4957" stroke-width="3"/><g stroke="#9cc4f2" stroke-opacity=".35" stroke-width="1.5">{beams}</g>'
               f'<g transform="{tilt}">{body}</g>{limbs}{shake}{wall}',
               "Drawing of the robot walking. The wall it scans is smeared much thicker." if walking else "Drawing of the robot standing still. The wall it scans is a thin band.")


ARROW = '<svg viewBox="0 0 48 16" aria-hidden="true"><path d="M2 8H38" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"/><path d="M46 8L34 1.5v13z" fill="currentColor"/></svg>'
arrow = lambda cls="": f'<i class="ar {cls}">{ARROW}</i>'
fork = lambda cls="": f'<div class="fork {cls}" aria-hidden="true"><i></i><i></i><i></i></div>'


def node(who, title, body="", art="", cls=""):
    tag = {"me": "Me", "sw": "Software"}[who]
    return f'<div class="node {who} {cls}"><span class="tag">{tag}</span><h2>{title}</h2>{f"<p>{body}</p>" if body else ""}{art}</div>'


def lidar_path(css):
    pair = lambda a, at, b, bt: f'<div class="duo"><figure>{a}<figcaption>{at}</figcaption></figure><figure>{b}<figcaption>{bt}</figcaption></figure></div>'
    return f"""<link rel="stylesheet" href="../{css}">
<div class="lidar">
<div class="grid open3">
{node("sw", "“It’s a power noise issue.”", cls="a1 say")}
{arrow("b1")}
{node("me", "Check the DC power bus", "Some noise is present.", scope(), "c1")}
{arrow("d1")}
{node("me", "How much noise is acceptable?", cls="e1 think")}
{arrow("down e2")}
<div class="node pit e3">{hole()}</div>
{arrow("back d3")}
{node("me", "“Okay, back to first principles. Show me bad LiDAR noise.”", cls="c3 say")}
{arrow("back b3")}
{node("sw", "“Look at these.”", '<b class="ph-key">Phantom points</b> are a problem in themselves. <b class="wall-key">Thick walls</b> show the depth noise.', bad_scan(), "a3")}
{arrow("down a4")}
</div>

<div class="node me tests"><span class="tag">Me</span><h2>Start from both ends</h2><p>The simplest setup on one side, the full system on the other.</p>
<div class="duo">{test_panel(1, "pole", "OEM PSU")}{test_panel(2, "payload", "Payload power")}</div></div>
<div class="feeds">{arrow("down")}{arrow("down")}</div>
<div class="node me tests"><span class="tag">Me</span><h2>Swap the power supplies, keep the mounts</h2>
<div class="duo">{test_panel(1, "pole", "Payload power", "swapped")}{test_panel(2, "payload", "OEM PSU", "swapped")}</div>
<p class="verdict">Same phantom points, similar wall thickness. The power supply is not the cause.</p></div>

{fork("two")}
<div class="tracks">
<div class="node me"><span class="tag">Me</span><h2>Phantom points</h2><p>They appear in the direction of close obstructions: the cable on the test pole, the roll cage on the payload. I removed the roll cage and cleaned the lens.</p>
{pair(cage(False), "Before", cage(True), "After")}<p class="verdict">Phantom points significantly reduced.</p></div>
<div class="node me"><span class="tag">Me</span><h2>Thick walls</h2><p>I measured the wall thickness in the scan and compared the point variation with the LiDAR’s spec.</p>
<figure class="solo">{in_spec()}<figcaption>Dashed lines: the spec</figcaption></figure><p class="verdict">Point variation is within spec.</p></div>
</div>
{fork("join")}

<div class="grid mid3">
{node("me", "Report my findings", "Power is not the cause. The phantom points come from close obstructions and a dirty lens. Depth noise is within spec.")}
{arrow()}
{node("sw", "“Here are the bad points in our data.”", cls="say")}
{arrow()}
{node("me", "Back to experimenting", "I had explained every difference between my two ends, and noise was still left over.")}
</div>
{arrow("down last")}

<div class="node me found"><span class="tag">Me</span><h2>I stumble across it: walking adds noise</h2>
{pair(robot(False), "Standing still", robot(True), "Walking")}</div>
{arrow("down mid")}

<div class="node ends"><h2>My worst case was not the worst case</h2>
<p>I bifurcated the problem: the LiDAR on a test pole on one end, the full system on the other. I worked inward until I had explained every difference between them. But the full system I tested was standing still, so walking was never on the list.</p>
<div class="axis">
<div class="zone"><h3>What I split: every difference explained</h3><div class="line">
<div class="end"><b>LiDAR on test pole</b><span>Simplest case</span></div>
<div class="factor"><b>Power supply</b><span>No effect</span></div>
<div class="factor"><b>Obstructions</b><span>Phantom points</span></div>
<div class="factor"><b>Dirty lens</b><span>Phantom points</span></div>
<div class="end"><b>Full system, standing</b><span>My worst case</span></div>
</div></div>
<div class="zone missed"><h3>What I left out</h3><div class="line">
<div class="factor"><b>Walking</b><span>Extra noise</span></div>
<div class="end"><b>Full system, walking</b><span>True worst case</span></div>
</div></div>
</div></div>
<p class="key">The scans and traces on this page are drawings, not recorded data.</p>
</div>"""
