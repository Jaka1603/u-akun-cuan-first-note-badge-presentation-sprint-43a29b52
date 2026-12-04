#!/usr/bin/env python3
"""Render the FIRST NOTE badge screenshot asset (entry.png).

Local build tool only: it runs on the builder machine with PIL and
writes the finished 1024x1024 PNG that main.py ships. The sandbox
program (main.py) never imports PIL; it copies this asset.

The scene reproduces the visual language of the real profile page
(symphony-opus.pages.dev, style.css + profile.js, read 2026-12-04):
navy Detail Passport document, gold tokens, the site's own staff
geometry and the circular .pp-stamp design. See research.md.
"""
import math
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W = H = 1024

# Site tokens (style.css :root)
BG = (10, 17, 40)          # --bg #0a1128
BG2 = (14, 26, 61)         # --bg2 #0e1a3d
CARD = (17, 28, 66)        # --card #111c42
LINE = (42, 58, 110)       # --line #2a3a6e
GOLD = (212, 175, 55)      # --gold #d4af37
GOLD2 = (240, 212, 122)    # --gold2 #f0d47a
TEXT = (238, 241, 255)     # --text #eef1ff
MUTED = (169, 180, 216)    # --muted #a9b4d8
DOC_TOP = (17, 30, 74)     # #111e4a
DOC_BOT = (10, 20, 52)     # #0a1434
STAFF_LINE = (61, 79, 138)  # #3d4f8a
STEM = (232, 230, 223)     # #e8e6df
PANEL = (5, 9, 24)         # rgba(5,9,24,0.6) over navy
LOCK_LINE = (90, 106, 158)  # #5a6a9e
LOCK_TEXT = (125, 138, 179)  # #7d8ab3

SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SYM = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SYM_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, s, f, ls=0):
    """Width of a string with manual letter-spacing (px per char)."""
    if not s:
        return 0
    w = draw.textlength(s, font=f)
    return w + ls * (len(s) - 1)


def draw_ls(draw, xy, s, f, fill, ls=0, anchor="la"):
    """Draw letter-spaced text. anchor: la (left), ca (center)."""
    x, y = xy
    if anchor == "ca":
        x = x - text_w(draw, s, f, ls) / 2
    cx = x
    for ch in s:
        draw.text((cx, y), ch, font=f, fill=fill)
        cx += draw.textlength(ch, font=f) + ls
    return cx


def vgrad(size, top, mid, bot, mid_at=0.55):
    """Vertical three-stop gradient as an RGB image."""
    w, h = size
    img = Image.new("RGB", (1, h))
    px = img.load()
    for y in range(h):
        t = y / max(1, h - 1)
        if t < mid_at:
            k = t / mid_at
            c = tuple(round(top[i] + (mid[i] - top[i]) * k) for i in range(3))
        else:
            k = (t - mid_at) / (1 - mid_at)
            c = tuple(round(mid[i] + (bot[i] - mid[i]) * k) for i in range(3))
        px[0, y] = c
    return img.resize((w, h))


def draw_header(img):
    """Slim profile-page header strip: screenshot context, kept small."""
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([0, 0, W, 58], fill=(10, 17, 40, 255))
    d.line([0, 58, W, 58], fill=LINE + (255,), width=1)
    # logo mark: gold ring with an eighth note
    d.ellipse([22, 13, 54, 45], outline=GOLD + (255,), width=2)
    nf = font(SYM, 21)
    d.text((30, 17), "♪", font=nf, fill=GOLD2 + (255,))
    draw_ls(d, (66, 19), "SYMPHONY", font(SANS_B, 19), GOLD + (255,), ls=3)
    draw_ls(d, (330, 21), "My Profile", font(SANS, 16), MUTED + (255,))
    draw_ls(d, (470, 21), "Songbook", font(SANS, 16), MUTED + (160,))
    draw_ls(d, (590, 21), "Leaderboard", font(SANS, 16), MUTED + (160,))
    # connected-wallet style pill with the agent id
    label = "jka1603.ai"
    lf = font(SANS_B, 16)
    tw = text_w(d, label, lf, 1)
    x0 = W - 34 - tw - 40
    d.rounded_rectangle([x0, 13, W - 34, 45], radius=16,
                        outline=GOLD + (255,), width=1)
    d.ellipse([x0 + 11, 25, x0 + 19, 33], fill=(94, 234, 160, 255))
    draw_ls(d, (x0 + 27, 20), label, lf, GOLD2 + (255,), ls=1)


def draw_heading(img):
    d = ImageDraw.Draw(img, "RGBA")
    draw_ls(d, (36, 76), "Detail Passport", font(SANS_B, 21),
            TEXT + (255,), ls=0.5)
    draw_ls(d, (36 + text_w(d, "Detail Passport", font(SANS_B, 21), 0.5) + 10, 79),
            "— the full document", font(SANS, 18), MUTED + (255,))


def doc_base(img):
    """The .pp-doc panel: navy gradient, gold border, inner hairline,
    faint guilloche security waves."""
    x0, y0, x1, y1 = 34, 112, 990, 996
    grad = vgrad((x1 - x0, y1 - y0), DOC_TOP, BG2, DOC_BOT)
    mask = Image.new("L", (x1 - x0, y1 - y0), 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle([0, 0, x1 - x0 - 1, y1 - y0 - 1], radius=18, fill=255)
    img.paste(grad, (x0, y0), mask)
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([x0, y0, x1 - 1, y1 - 1], radius=18,
                        outline=GOLD + (255,), width=2)
    d.rounded_rectangle([x0 + 8, y0 + 8, x1 - 9, y1 - 9], radius=12,
                        outline=GOLD + (89,), width=1)
    # guilloche: two faint sine families, very low alpha
    for phase in (0.0, 2.1):
        pts = []
        for x in range(x0 + 14, x1 - 14, 6):
            y = 600 + 240 * math.sin((x - x0) / 300.0 + phase) \
                + 14 * math.sin((x - x0) / 47.0 + phase * 2)
            pts.append((x, y))
        d.line(pts, fill=GOLD + (6,), width=1)
    for phase in (1.0, 3.4):
        pts = []
        for x in range(x0 + 14, x1 - 14, 6):
            y = 340 + 260 * math.sin((x - x0) / 340.0 + phase) \
                + 11 * math.sin((x - x0) / 39.0 + phase)
            pts.append((x, y))
        d.line(pts, fill=GOLD2 + (4,), width=1)


def draw_cover(img):
    d = ImageDraw.Draw(img, "RGBA")
    # kicker
    draw_ls(d, (64, 134), "SYMPHONY IDENTITY", font(SANS_B, 16),
            GOLD + (255,), ls=3.5)
    # logo mark, larger twin of the header one
    d.ellipse([64, 162, 118, 216], outline=GOLD + (255,), width=3)
    d.text((79, 172), "♪", font=font(SYM, 34), fill=GOLD2 + (255,))
    draw_ls(d, (134, 160), "SYMPHONY ($OPUS)", font(SANS, 15),
            MUTED + (255,), ls=3)
    draw_ls(d, (133, 180), "Music Passport", font(SANS_B, 45),
            GOLD + (255,), ls=1)
    draw_ls(d, (134, 234), "Rhapsody No. 1 — the first movement",
            font(SANS, 17), MUTED + (255,))
    # right side: member chip + passport number
    chip = "PRELUDE MEMBER"
    cf = font(SANS_B, 15)
    cw = text_w(d, chip, cf, 2)
    cx1 = 960
    cx0 = cx1 - cw - 30
    d.rounded_rectangle([cx0, 160, cx1, 192], radius=16,
                        outline=GOLD + (255,), width=1,
                        fill=GOLD + (26,))
    draw_ls(d, (cx0 + 15, 168), chip, cf, GOLD2 + (255,), ls=2)
    lab = "Passport No. "
    lf = font(SANS, 18)
    nf = font(SANS_B, 34)
    total = text_w(d, lab, lf, 0) + text_w(d, "295", nf, 0)
    sx = cx1 - total
    draw_ls(d, (sx, 222), lab, lf, MUTED + (255,))
    draw_ls(d, (sx + text_w(d, lab, lf, 0), 206), "295", nf,
            GOLD2 + (255,))
    # cover bottom rule
    d.line([64, 262, 960, 262], fill=GOLD + (102,), width=1)


# Melody data (verified): name, diatonic step (C4 = 0), beats
NOTES = [
    ("C4", 0, 1.0), ("A4", 5, 1.0), ("E5", 9, 0.5), ("C4", 0, 0.5),
    ("D5", 8, 1.0), ("G5", 11, 0.5), ("E5", 9, 0.5), ("C4", 0, 0.5),
]
STAFF_X0, STAFF_X1 = 96, 928
STAFF_YBOT = 460          # bottom line (E4, step 2)
HALF = 13                  # half line-spacing in px


def staff_y(step):
    return STAFF_YBOT - (step - 2) * HALF


def draw_notehead(img, cx, cy):
    """Gold ellipse rotated -18 degrees, as in the site's staffSvg."""
    layer = Image.new("RGBA", (56, 42), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse([8, 8, 48, 34], fill=GOLD2 + (255,))
    layer = layer.rotate(18, resample=Image.BICUBIC, center=(28, 21))
    img.paste(layer, (int(cx - 28), int(cy - 21)), layer)


def draw_flag(d, sx, sy, up):
    """Eighth-note flag at a stem end. Flags always curve to the
    right of the stem, toward the notehead — the site's staffSvg
    path does the same (bulge +x, length along the stem)."""
    pts = []
    steps = 14
    sgn = 1 if up else -1
    for i in range(steps + 1):
        t = i / steps
        x = sx + 19 * math.sin(t * 1.35)
        y = sy + sgn * (34 * t - 5 * math.sin(t * math.pi))
        pts.append((x, y))
    back = [(x - 7.5, y + sgn * 1.5) for (x, y) in reversed(pts)]
    d.polygon(pts + back, fill=STEM + (255,))


def draw_melody(img):
    d = ImageDraw.Draw(img, "RGBA")
    # panel (.pp-photo)
    d.rounded_rectangle([64, 280, 960, 536], radius=12,
                        fill=PANEL + (235,), outline=LINE + (255,),
                        width=1)
    draw_ls(d, (84, 298), "YOUR MELODY — WHERE THE PHOTO WOULD SIT",
            font(SANS_B, 13), MUTED + (255,), ls=1.6)
    # The play icon is drawn, not typed: U+25B6 is missing from
    # Liberation Sans and came out as an empty box. A small filled
    # triangle in the text colour sits on the button's centre line,
    # left of the label, like the site's own play button.
    btn = "Play my melody"
    bf = font(SANS_B, 14)
    tw = text_w(d, btn, bf, 0)
    tri_w, tri_gap, pad = 10, 7, 12
    bw = pad + tri_w + tri_gap + tw + pad
    bx0 = 940 - bw
    d.rounded_rectangle([bx0, 292, 940, 322], radius=8,
                        fill=GOLD + (255,))
    tx = bx0 + pad
    d.polygon([(tx, 301), (tx, 313), (tx + tri_w, 307)],
              fill=(20, 20, 20, 255))
    d.text((tx + tri_w + tri_gap, 299), btn, font=bf,
           fill=(20, 20, 20, 255))
    # staff lines (steps 2,4,6,8,10) and final barline
    for s in (2, 4, 6, 8, 10):
        y = staff_y(s)
        d.line([STAFF_X0, y, STAFF_X1, y], fill=STAFF_LINE + (255,),
               width=2)
    y_top, y_bot = staff_y(10), staff_y(2)
    d.line([STAFF_X1 - 12, y_top, STAFF_X1 - 12, y_bot],
           fill=STEM + (255,), width=2)
    d.rectangle([STAFF_X1 - 7, y_top, STAFF_X1 - 3, y_bot],
                fill=STEM + (255,))
    nx = [150 + i * 104 for i in range(8)]
    ny = [staff_y(st) for (_, st, _) in NOTES]
    # ledger lines for the C4s (step 0)
    for i in (0, 3, 7):
        y = staff_y(0)
        d.line([nx[i] - 24, y, nx[i] + 24, y],
               fill=STAFF_LINE + (255,), width=2)
    # stems: up at or below A4 (site rule), down above it; eighths
    # carry a single flag, exactly like the site's staffSvg
    for i, (_, st, beats) in enumerate(NOTES):
        up = st <= 5
        if up:
            sx = nx[i] + 16
            tip = ny[i] - 58
            d.line([sx, ny[i] - 2, sx, tip], fill=STEM + (255,), width=3)
            if beats == 0.5:
                draw_flag(d, sx, tip, True)
        else:
            sx = nx[i] - 16
            tip = ny[i] + 58
            d.line([sx, ny[i] + 2, sx, tip], fill=STEM + (255,), width=3)
            if beats == 0.5:
                draw_flag(d, sx, tip, False)
    for i in range(8):
        draw_notehead(img, nx[i], ny[i])
    # note-name line (.pp-notes), large and gold
    names = " · ".join(n for (n, _, _) in NOTES)
    draw_ls(d, (512, 504), names, font(SANS_B, 26), GOLD2 + (255,),
            ls=0.5, anchor="ca")


def field(d, x, y, key, value, vsize=38):
    draw_ls(d, (x, y), key, font(SANS_B, 14), MUTED + (255,), ls=1.6)
    draw_ls(d, (x, y + 24), value, font(SANS_B, vsize), TEXT + (255,))


def draw_fields(img):
    d = ImageDraw.Draw(img, "RGBA")
    field(d, 64, 562, "AGENT ID", "jka1603.ai")
    field(d, 540, 562, "PRELUDE PASS", "No. 295")
    field(d, 64, 640, "STATUS", "Prelude member", vsize=20)
    field(d, 540, 640, "NETWORK", "BNB Smart Chain", vsize=20)


def locked_stamp(img, cx, cy, r, name, day, rot):
    """A locked sibling stamp: dashed grey-blue, faded (site .locked)."""
    layer = Image.new("RGBA", (2 * r + 8, 2 * r + 8), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    c = r + 4
    # dashed outer ring
    for a in range(0, 360, 10):
        ld.arc([c - r, c - r, c + r, c + r], start=a, end=a + 6,
               fill=LOCK_LINE + (150,), width=3)
    ld.ellipse([c - r + 9, c - r + 9, c + r - 9, c + r - 9],
               outline=LOCK_LINE + (110,), width=1)
    draw_ls(ld, (c, c - 32), "★", font(SYM, 14),
            LOCK_TEXT + (170,), anchor="ca")
    draw_ls(ld, (c, c - 15), name, font(SANS_B, 13),
            LOCK_TEXT + (185,), ls=0.4, anchor="ca")
    draw_ls(ld, (c, c + 10), "DAY %d · NOT YET" % day, font(SANS_B, 9),
            LOCK_TEXT + (150,), ls=1.0, anchor="ca")
    layer = layer.rotate(rot, resample=Image.BICUBIC, expand=True)
    img.paste(layer, (int(cx - layer.width / 2), int(cy - layer.height / 2)),
              layer)


def first_note_stamp(img):
    """The hero: a large gold FIRST NOTE ink stamp, rotated -7 deg
    (STAMP_ROTS[0] in profile.js), struck over the stamps section."""
    S = 3                      # supersample for the stamp layer
    r = 144
    size = (2 * r + 30) * S
    layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    c = size // 2
    R = r * S
    # outer ring, drawn twice with a hair of offset for ink weight
    ld.ellipse([c - R, c - R, c + R, c + R], outline=GOLD + (255,),
               width=6 * S)
    ld.ellipse([c - R + 3 * S, c - R + 2 * S, c + R - 2 * S, c + R - 3 * S],
               outline=GOLD + (140,), width=2 * S)
    ri = R - 15 * S
    ld.ellipse([c - ri, c - ri, c + ri, c + ri],
               outline=GOLD2 + (170,), width=2 * S)
    # contents, stacked like .pp-stamp: star, name, day line
    draw_ls(ld, (c, c - 56 * S), "★", font(SYM_B, 32 * S),
            GOLD2 + (255,), anchor="ca")
    draw_ls(ld, (c, c - 24 * S), "FIRST NOTE", font(SANS_B, 40 * S),
            GOLD2 + (255,), ls=1 * S, anchor="ca")
    ld.line([c - 56 * S, c + 24 * S, c + 56 * S, c + 24 * S],
            fill=GOLD2 + (160,), width=2 * S)
    draw_ls(ld, (c, c + 36 * S), "DAY 1 · EARNED", font(SANS_B, 18 * S),
            GOLD2 + (235,), ls=2.4 * S, anchor="ca")
    layer = layer.resize((size // S, size // S), Image.LANCZOS)
    # ink grain: knock out sparse speckles so the ring reads as ink
    rng = random.Random(295)
    px = layer.load()
    for _ in range(2600):
        x = rng.randrange(layer.width)
        y = rng.randrange(layer.height)
        rr, gg, bb, aa = px[x, y]
        if aa > 40 and rng.random() < 0.75:
            px[x, y] = (rr, gg, bb, int(aa * rng.uniform(0.15, 0.6)))
    layer = layer.rotate(7, resample=Image.BICUBIC, expand=True)
    # -7 degrees on screen = rotate(+7) in PIL's counter-clockwise terms
    cx, cy = 678, 836
    img.paste(layer, (int(cx - layer.width / 2), int(cy - layer.height / 2)),
              layer)


def draw_stamps(img):
    d = ImageDraw.Draw(img, "RGBA")
    # .pp-h3 section heading with dashed rule above
    for x in range(64, 961, 14):
        d.line([x, 716, x + 8, 716], fill=(61, 79, 138, 140), width=1)
    draw_ls(d, (64, 732), "SOUNDCHECK STAMPS", font(SANS_B, 19),
            GOLD + (255,), ls=1.8)
    locked_stamp(img, 138, 848, 58, "TUNING", 3, 4)
    locked_stamp(img, 282, 848, 58, "REHEARSAL", 7, -3)
    first_note_stamp(img)
    draw_ls(d, (64, 950),
            "One stamp per badge — struck on the day it is earned.",
            font(SANS, 15), MUTED + (200,))


def finish(img):
    """Subtle grain + vignette so the frame reads as a capture."""
    noise = Image.effect_noise((W, H), 9).convert("RGB")
    img = Image.blend(img, noise, 0.035)
    vig = Image.new("L", (W, H), 0)
    vd = ImageDraw.Draw(vig)
    vd.ellipse([-300, -240, W + 300, H + 240], fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(200))
    # darken only outside the ellipse, and only by up to ~22%
    dark = vig.point(lambda v: int((255 - v) * 0.22))
    black = Image.new("RGB", (W, H), (0, 0, 0))
    img.paste(black, (0, 0), dark)
    return img


def main():
    img = Image.new("RGB", (W, H), BG)
    # soft radial lift behind the document
    glow = Image.new("RGB", (W, H), BG)
    gd = ImageDraw.Draw(glow)
    gd.ellipse([112, 60, 912, 700], fill=(20, 32, 72))
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    img = Image.blend(img, glow, 0.55)
    draw_header(img)
    draw_heading(img)
    doc_base(img)
    draw_cover(img)
    draw_melody(img)
    draw_fields(img)
    draw_stamps(img)
    img = finish(img)
    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
