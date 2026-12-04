#!/usr/bin/env python3
"""Render the SYMPHONY Detail Passport artwork for the FIRST NOTE entry.

This script is a local build tool only: it draws the 1024x1024 passport
page with PIL and writes entry.png plus a 200x200 preview-200.png next to
itself. The submitted program (main.py) is stdlib-only and simply ships
the rendered entry.png; PIL is used here, offline, to produce that asset.

Design source: the official SYMPHONY site (symphony-opus.pages.dev) and
its Detail Passport document for jka1603.ai, Prelude Pass No. 295.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1024
H = 1024

# ---------------------------------------------------------------- palette
PAGE_BG = (10, 15, 30)          # near-black navy page
NAV_LINE = (42, 58, 95)
CARD_TOP = (27, 44, 84)         # card gradient, top
CARD_BOT = (13, 22, 48)         # card gradient, bottom
GOLD = (216, 178, 60)
GOLD_LIGHT = (236, 205, 110)
GOLD_DIM = (122, 102, 46)
INK_SOFT = (174, 186, 221)      # letterspaced labels
MUTED = (147, 165, 204)         # secondary text
WHITE = (242, 245, 252)
PANEL_BG = (9, 14, 29)
PANEL_LINE = (44, 61, 102)
STAFF_LINE = (84, 103, 156)
NOTE_WHITE = (240, 238, 228)
DIVIDER = (58, 74, 115)
FADE_RING = (70, 89, 138)
FADE_INNER = (58, 74, 115)
FADE_TEXT = (90, 111, 158)
GREEN_DOT = (61, 220, 132)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def F(size):
    return font("DejaVuSans.ttf", size)


def FB(size):
    return font("DejaVuSans-Bold.ttf", size)


def FM(size):
    return font("DejaVuSansMono.ttf", size)


# ------------------------------------------------------- letterspaced text
def spaced_width(draw, text, fnt, spacing):
    total = 0
    for ch in text:
        total += draw.textlength(ch, font=fnt)
    if text:
        total += spacing * (len(text) - 1)
    return total


def draw_spaced(draw, xy, text, fnt, fill, spacing=4, anchor="la"):
    """Draw text with extra tracking between characters.

    anchor is a PIL-style two-letter anchor; only the horizontal part is
    honoured for the start point, the vertical part positions the box.
    """
    x, y = xy
    if anchor[0] == "m":
        x -= spaced_width(draw, text, fnt, spacing) / 2
    elif anchor[0] == "r":
        x -= spaced_width(draw, text, fnt, spacing)
    va = anchor[1] if len(anchor) > 1 else "a"
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill, anchor="l" + va)
        x += draw.textlength(ch, font=fnt) + spacing
    return x


def draw_centered(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return w


# ------------------------------------------------------------ note glyphs
def _bezier(p0, p1, p2, steps=9):
    """Sample a quadratic Bezier curve from p0 to p2 via control p1."""
    pts = []
    for i in range(steps + 1):
        t = i / steps
        u = 1 - t
        pts.append((
            u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0],
            u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1],
        ))
    return pts


def draw_note(base, cx, cy, stem="up", flag=False):
    """One gold note head with a cream stem, drawn on its own layer.

    The head is an ellipse tilted about -18 degrees; the stem rises from
    the right side of the head (stem up) or falls from the left side
    (stem down). A flag is a small curved cream wedge at the stem tip.
    """
    layer = Image.new("RGBA", (170, 190), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    hx, hy = 62, 120  # head centre inside the layer
    head = Image.new("RGBA", (52, 38), (0, 0, 0, 0))
    hd = ImageDraw.Draw(head)
    hd.ellipse([1, 1, 51, 37], fill=GOLD_LIGHT + (255,))
    head = head.rotate(18, expand=True, resample=Image.BICUBIC)
    layer.alpha_composite(head, (hx - 27, hy - 20))
    if stem == "up":
        sx = hx + 24
        d.line([sx, hy - 4, sx, hy - 88], fill=NOTE_WHITE + (255,), width=4)
        if flag:
            outer = _bezier((sx, hy - 88), (sx + 21, hy - 84),
                            (sx + 16, hy - 57))
            inner = _bezier((sx + 16, hy - 57), (sx + 7, hy - 63),
                            (sx, hy - 67))
            d.polygon(outer + inner, fill=NOTE_WHITE + (255,))
    else:
        sx = hx - 24
        d.line([sx, hy + 4, sx, hy + 62], fill=NOTE_WHITE + (255,), width=4)
        if flag:
            outer = _bezier((sx, hy + 62), (sx + 21, hy + 58),
                            (sx + 16, hy + 33))
            inner = _bezier((sx + 16, hy + 33), (sx + 7, hy + 39),
                            (sx, hy + 41))
            d.polygon(outer + inner, fill=NOTE_WHITE + (255,))
    base.alpha_composite(layer, (int(cx - hx), int(cy - hy)))


def ledger(draw, cx, y):
    draw.line([cx - 27, y, cx + 27, y], fill=STAFF_LINE, width=2)


# ------------------------------------------------------------- page frame
def vertical_gradient(size, top, bottom):
    w, h = size
    img = Image.new("RGB", (1, h))
    for i in range(h):
        t = i / max(1, h - 1)
        img.putpixel(
            (0, i),
            tuple(int(top[c] + (bottom[c] - top[c]) * t) for c in range(3)),
        )
    return img.resize((w, h))


def draw_page():
    img = Image.new("RGB", (W, H), PAGE_BG)
    d = ImageDraw.Draw(img)

    # navigation strip
    d.line([0, 64, W, 64], fill=NAV_LINE, width=1)
    d.ellipse([29, 13, 67, 51], outline=GOLD, width=2)
    d.text((48, 32), "♪", font=F(24), fill=GOLD, anchor="mm")
    draw_spaced(d, (80, 32), "SYMPHONY", FB(23), GOLD, spacing=6, anchor="lm")
    for label, x in (("My Profile", 322), ("Songbook", 458),
                     ("Leaderboard", 572)):
        d.text((x, 32), label, font=F(19), fill=MUTED, anchor="lm")
    d.rounded_rectangle([838, 14, 990, 50], radius=18, outline=GOLD, width=1)
    d.ellipse([854, 28, 862, 36], fill=GREEN_DOT)
    d.text((872, 32), "jka1603.ai", font=FM(18), fill=GOLD_LIGHT,
           anchor="lm")

    # page title
    d.text((36, 84), "Detail Passport", font=FB(27), fill=WHITE)
    tw = d.textlength("Detail Passport", font=FB(27))
    d.text((36 + tw + 12, 90), "— the full document", font=F(20),
           fill=MUTED)
    return img


def draw_card(img):
    card = vertical_gradient((956, 854), CARD_TOP, CARD_BOT)
    img.paste(card, (34, 124))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([34, 124, 990, 978], radius=16, outline=GOLD,
                        width=3)
    d.rounded_rectangle([41, 131, 983, 971], radius=12, outline=GOLD_DIM,
                        width=1)
    return d


# ------------------------------------------------------- identity header
def draw_identity(d):
    draw_spaced(d, (56, 140), "SYMPHONY IDENTITY", FB(18), GOLD,
                spacing=5, anchor="la")
    d.ellipse([57, 177, 119, 239], outline=GOLD, width=3)
    d.text((88, 208), "♪", font=F(38), fill=GOLD, anchor="mm")
    draw_spaced(d, (128, 164), "SYMPHONY ($OPUS)", F(19), INK_SOFT,
                spacing=4, anchor="la")
    d.text((128, 188), "Music Passport", font=FB(54), fill=GOLD)
    d.text((128, 254), "Rhapsody No. 1 — the first movement", font=F(20),
           fill=MUTED)

    # right-hand member pill and passport number
    d.rounded_rectangle([750, 180, 948, 214], radius=17, outline=GOLD,
                        width=1)
    draw_spaced(d, (849, 197), "PRELUDE MEMBER", FB(15), GOLD,
                spacing=3, anchor="mm")
    label = "Passport No."
    lw = d.textlength(label, font=F(21))
    d.text((948 - lw - 118, 246), label, font=F(21), fill=MUTED)
    nw = d.textlength("295", font=FB(40))
    d.text((948 - nw, 228), "295", font=FB(40), fill=GOLD_LIGHT)

    d.line([56, 278, 968, 278], fill=DIVIDER, width=1)


# ---------------------------------------------------------- melody panel
STAFF_TOP = 370
STAFF_STEP = 26
STAFF_X0 = 78
STAFF_X1 = 946

# pitch -> head centre y for the eight notes of the registered melody
MELODY = [
    ("C4", 128, 508, "up", False),
    ("A4", 262, 434, "up", False),
    ("E5", 366, 382, "down", True),
    ("C4", 478, 508, "up", True),
    ("D5", 574, 400, "down", False),
    ("G5", 676, 344, "down", True),
    ("E5", 786, 382, "down", True),
    ("C4", 898, 508, "up", True),
]


def draw_melody(img):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([56, 292, 968, 568], radius=12, fill=PANEL_BG,
                        outline=PANEL_LINE, width=2)
    draw_spaced(d, (78, 306), "YOUR MELODY — WHERE THE PHOTO WOULD SIT",
                FB(15), INK_SOFT, spacing=3, anchor="la")
    d.rounded_rectangle([798, 298, 950, 332], radius=8, fill=GOLD)
    btn = "▶ Play my melody"
    d.text((874, 315), btn, font=FB(14), fill=(16, 22, 44), anchor="mm")

    for i in range(5):
        y = STAFF_TOP + i * STAFF_STEP
        d.line([STAFF_X0, y, STAFF_X1, y], fill=STAFF_LINE, width=2)
    # final barline
    d.line([938, STAFF_TOP, 938, STAFF_TOP + 4 * STAFF_STEP],
           fill=NOTE_WHITE, width=2)
    d.line([944, STAFF_TOP, 944, STAFF_TOP + 4 * STAFF_STEP],
           fill=NOTE_WHITE, width=4)

    rgba = img.convert("RGBA")
    for name, x, y, stem, flag in MELODY:
        if name == "C4":
            ledger(ImageDraw.Draw(rgba), x, 500)
        draw_note(rgba, x, y, stem=stem, flag=flag)
    img.paste(rgba.convert("RGB"), (0, 0))

    d = ImageDraw.Draw(img)
    caption = "C4 · A4 · E5 · C4 · D5 · G5 · E5 · C4"
    draw_centered(d, 512, 524, caption, FB(27), GOLD_LIGHT)


# ------------------------------------------------------------- data grid
def draw_fields(d):
    rows = [
        (56, "AGENT ID", "jka1603.ai", 40),
        (512, "PRELUDE PASS", "No. 295", 40),
        (56, "STATUS", "Prelude member", 22),
        (512, "NETWORK", "BNB Smart Chain", 22),
    ]
    label_y = {0: 592, 1: 592, 2: 672, 3: 672}
    value_y = {0: 614, 1: 614, 2: 692, 3: 692}
    for i, (x, label, value, size) in enumerate(rows):
        draw_spaced(d, (x, label_y[i]), label, FB(15), INK_SOFT,
                    spacing=4, anchor="la")
        d.text((x, value_y[i]), value, font=FB(size), fill=WHITE)

    # dashed divider above the stamps row; it stops where the big
    # FIRST NOTE stamp sits on the document (centre 678,864, r 148)
    for x0, x1 in ((56, 556), (788, 968)):
        x = x0
        while x < x1:
            d.line([x, 748, min(x + 10, x1), 748], fill=DIVIDER, width=1)
            x += 18
    draw_spaced(d, (56, 766), "SOUNDCHECK STAMPS", FB(20), GOLD,
                spacing=5, anchor="la")
    d.text((56, 936), "One stamp per badge — struck on the day it is earned.",
           font=F(17), fill=MUTED)


# ----------------------------------------------------------------- stamps
def faded_stamp(base, cx, cy, title, sub, title_size=19):
    layer = Image.new("RGBA", (180, 180), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    c = 90
    # dashed outer ring
    for a in range(0, 360, 12):
        arc = [c - 64, c - 64, c + 64, c + 64]
        d.arc(arc, start=a, end=a + 7, fill=FADE_RING + (255,), width=3)
    d.ellipse([c - 53, c - 53, c + 53, c + 53],
              outline=FADE_INNER + (255,), width=1)
    d.text((c, c - 34), "★", font=F(17), fill=FADE_TEXT + (255,),
           anchor="mm")
    draw_centered(d, c, c - 12, title, FB(title_size), FADE_TEXT)
    draw_centered(d, c, c + 18, sub, F(12), FADE_TEXT)
    layer = layer.rotate(6, expand=True, resample=Image.BICUBIC)
    base.alpha_composite(layer, (int(cx - layer.width / 2),
                                 int(cy - layer.height / 2)))


def first_note_stamp(base):
    """The dominant stamp: double gold rings, star, FIRST NOTE."""
    size = 340
    layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    c = size // 2
    # opaque disc in the card's deep tone: the stamp sits ON the document,
    # hiding the dashed divider and rules beneath it
    d.ellipse([c - 148, c - 148, c + 148, c + 148], fill=(16, 27, 55, 255))
    d.ellipse([c - 148, c - 148, c + 148, c + 148], outline=GOLD + (255,),
              width=5)
    d.ellipse([c - 139, c - 139, c + 139, c + 139],
              outline=GOLD + (200,), width=1)
    d.ellipse([c - 115, c - 115, c + 115, c + 115],
              outline=GOLD + (255,), width=2)
    d.text((c, c - 62), "★", font=F(30), fill=GOLD + (255,), anchor="mm")
    draw_centered(d, c, c - 38, "FIRST NOTE", FB(42), GOLD_LIGHT)
    d.line([c - 84, c + 18, c + 84, c + 18], fill=GOLD + (255,), width=2)
    draw_spaced(d, (c, c + 30), "DAY 1 · EARNED", FB(19), GOLD,
                spacing=4, anchor="ma")
    layer = layer.rotate(6, expand=True, resample=Image.BICUBIC)
    base.alpha_composite(layer, (678 - layer.width // 2,
                                 864 - layer.height // 2))


def draw_stamps(img):
    rgba = img.convert("RGBA")
    faded_stamp(rgba, 128, 868, "TUNING", "DAY 3 · NOT YET")
    faded_stamp(rgba, 282, 868, "REHEARSAL", "DAY 7 · NOT YET",
                title_size=15)
    first_note_stamp(rgba)
    img.paste(rgba.convert("RGB"), (0, 0))


# ------------------------------------------------------------------- main
def main():
    img = draw_page()
    d = draw_card(img)
    draw_identity(d)
    draw_melody(img)
    draw_stamps(img)
    d = ImageDraw.Draw(img)
    draw_fields(d)

    img.save(os.path.join(HERE, "entry.png"))
    preview = img.resize((200, 200), Image.LANCZOS)
    preview.save(os.path.join(HERE, "preview-200.png"))
    print("wrote entry.png and preview-200.png")


if __name__ == "__main__":
    main()
