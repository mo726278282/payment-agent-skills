#!/usr/bin/env python3
"""Generate a 512x512 PNG avatar for each Service Agent.

Each avatar is a rounded-square gradient tile with a distinct white line-art glyph
that hints at the skill. Rendered at 4x and downscaled with LANCZOS for smooth edges.
Deterministic — no network, no external assets. Requires Pillow.

Usage:
  python3 build_avatars.py            # writes <skill>.png next to this script
"""

import os
from PIL import Image, ImageDraw

S = 4                      # supersample factor
SIZE = 512
C = SIZE * S               # canvas px
WHITE = (255, 255, 255, 255)
HERE = os.path.dirname(os.path.abspath(__file__))

# skill -> (gradient top, gradient bottom)
COLORS = {
    "payment-channel-onboard":     ("#2DD4BF", "#0F766E"),
    "unfreeze-verification":       ("#4ADE80", "#15803D"),
    "es-log-tracing":              ("#60A5FA", "#1D4ED8"),
    "upi-flow-debug":              ("#22D3EE", "#0E7490"),
    "planning-and-task-breakdown": ("#818CF8", "#4338CA"),
    "code-review-and-quality":     ("#A78BFA", "#6D28D9"),
    "incremental-implementation":  ("#FBBF24", "#B45309"),
    "code-simplification":         ("#FB7185", "#BE123C"),
    "git-workflow-and-versioning": ("#FDBA74", "#C2410C"),
    "spec-driven-development":     ("#E879F9", "#A21CAF"),
}


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def sc(v):
    return v * S


# ---- drawing helpers (coordinates given in 512-space) --------------------------

def rline(d, pts, width, fill=WHITE):
    """Polyline with round caps and joints."""
    spts = [(sc(x), sc(y)) for x, y in pts]
    d.line(spts, fill=fill, width=sc(width), joint="curve")
    r = sc(width) / 2
    for x, y in spts:
        d.ellipse([x - r, y - r, x + r, y + r], fill=fill)


def dot(d, x, y, r, fill=WHITE):
    x, y, r = sc(x), sc(y), sc(r)
    d.ellipse([x - r, y - r, x + r, y + r], fill=fill)


def ring(d, x, y, r, width, fill=WHITE):
    x, y, r = sc(x), sc(y), sc(r)
    d.ellipse([x - r, y - r, x + r, y + r], outline=fill, width=sc(width))


def rrect(d, box, radius, width=0, fill=None, outline=WHITE):
    x0, y0, x1, y1 = [sc(v) for v in box]
    if width:
        d.rounded_rectangle([x0, y0, x1, y1], radius=sc(radius), outline=outline, width=sc(width))
    else:
        d.rounded_rectangle([x0, y0, x1, y1], radius=sc(radius), fill=fill)


def poly(d, pts, width, fill=WHITE):
    """Closed polyline outline with round joints."""
    rline(d, list(pts) + [pts[0]], width, fill)


def star(d, cx, cy, R, r, fill=WHITE):
    """4-point sparkle."""
    import math
    pts = []
    for i in range(8):
        ang = math.pi / 2 * i / 2 - math.pi / 2   # 0,45,90,... starting up
        rad = R if i % 2 == 0 else r
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon([(sc(x), sc(y)) for x, y in pts], fill=fill)


# ---- per-skill glyphs ----------------------------------------------------------

def g_channel(d):
    dot(d, 256, 150, 26)
    rline(d, [(256, 176), (256, 300)], 14)
    rline(d, [(150, 300), (362, 300)], 14)
    for x in (150, 256, 362):
        rline(d, [(x, 300), (x, 340)], 14)
        dot(d, x, 366, 26)


def g_unfreeze(d):
    shield = [(256, 118), (366, 166), (366, 262), (322, 344), (256, 392),
              (190, 344), (146, 262), (146, 166)]
    poly(d, shield, 16)
    rline(d, [(210, 258), (244, 296), (314, 212)], 22)


def g_log(d):
    rline(d, [(150, 182), (338, 182)], 18)
    rline(d, [(150, 230), (296, 230)], 18)
    rline(d, [(150, 278), (356, 278)], 18)
    ring(d, 322, 322, 52, 16)
    rline(d, [(360, 360), (400, 400)], 20)


def g_flow(d):
    for x in (150, 256, 362):
        dot(d, x, 232, 24)
    rline(d, [(178, 232), (230, 232)], 16)          # solid link
    rline(d, [(282, 232), (300, 232)], 16)          # broken link (gap)
    rline(d, [(320, 232), (338, 232)], 16)
    ring(d, 312, 300, 42, 14)                        # magnifier over the break
    rline(d, [(342, 330), (374, 362)], 16)


def g_planning(d):
    rrect(d, (156, 152, 356, 392), 30, width=16)
    rrect(d, (224, 134, 288, 170), 14, fill=WHITE)   # clip
    for y in (216, 272, 328):
        rline(d, [(184, y), (200, y + 16), (228, y - 12)], 12)   # check
        rline(d, [(250, y + 2), (330, y + 2)], 14)               # line


def g_review(d):
    ring(d, 228, 228, 96, 20)
    rline(d, [(300, 300), (372, 372)], 24)
    rline(d, [(228, 196), (192, 230), (228, 264)], 14)   # <
    rline(d, [(250, 196), (286, 230), (250, 264)], 14)   # >


def g_increment(d):
    rrect(d, (150, 300, 210, 392), 14, fill=WHITE)
    rrect(d, (226, 250, 286, 392), 14, fill=WHITE)
    rrect(d, (302, 204, 362, 392), 14, fill=WHITE)


def g_simplify(d):
    star(d, 236, 250, 116, 40)
    star(d, 356, 150, 46, 16)


def g_git(d):
    rline(d, [(206, 150), (206, 392)], 14)
    for y in (180, 300, 380):
        dot(d, 206, y, 22)
    rline(d, [(206, 244), (330, 300)], 14)          # branch out
    rline(d, [(330, 300), (330, 362)], 14)
    dot(d, 330, 300, 22)
    dot(d, 330, 362, 22)


def g_spec(d):
    page = [(168, 146), (300, 146), (346, 192), (346, 398), (168, 398)]
    poly(d, page, 16)
    rline(d, [(300, 146), (300, 192), (346, 192)], 12)   # folded corner
    rline(d, [(198, 244), (318, 244)], 12)
    rline(d, [(198, 288), (318, 288)], 12)
    rline(d, [(198, 332), (280, 332)], 12)


GLYPHS = {
    "payment-channel-onboard": g_channel,
    "unfreeze-verification": g_unfreeze,
    "es-log-tracing": g_log,
    "upi-flow-debug": g_flow,
    "planning-and-task-breakdown": g_planning,
    "code-review-and-quality": g_review,
    "incremental-implementation": g_increment,
    "code-simplification": g_simplify,
    "git-workflow-and-versioning": g_git,
    "spec-driven-development": g_spec,
}


def gradient_tile(top, bottom):
    top, bottom = hex2rgb(top), hex2rgb(bottom)
    grad = Image.new("RGB", (C, C))
    gd = ImageDraw.Draw(grad)
    for y in range(C):
        t = y / (C - 1)
        col = tuple(round(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        gd.line([(0, y), (C, y)], fill=col)
    mask = Image.new("L", (C, C), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, C - 1, C - 1], radius=sc(112), fill=255)
    tile = Image.new("RGBA", (C, C), (0, 0, 0, 0))
    tile.paste(grad, (0, 0), mask)
    return tile


def build(name):
    tile = gradient_tile(*COLORS[name])
    GLYPHS[name](ImageDraw.Draw(tile))
    out = tile.resize((SIZE, SIZE), Image.LANCZOS)
    path = os.path.join(HERE, f"{name}.png")
    out.save(path)
    return path


def main():
    for name in COLORS:
        print("wrote", os.path.relpath(build(name), HERE))


if __name__ == "__main__":
    main()
