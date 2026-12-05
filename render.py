#!/usr/bin/env python3
"""Render the 5 December 2026 world-news front page to entry.png.

Local build tool only: it uses Pillow and runs on this machine.
The graded entrypoint (main.py) is stdlib-only and ships the finished
entry.png bytes, so the grader never needs Pillow.

The page is a 1024x1024 newspaper front page, drawn entirely in code:
cream paper, dark-red kickers, black serif headlines, small flat
pictogram panels. No photographs or external artwork.

Deterministic: fixed layout, fixed fonts, fixed text, no timestamps,
so repeated runs produce byte-identical PNG output.
"""

import hashlib
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 241, 227)      # cream
INK = (26, 26, 26)           # near-black
RED = (139, 26, 26)          # dark red kickers
GREY = (90, 84, 72)          # muted grey-brown
RULE = (60, 52, 44)          # rule lines
PANEL_BG = (232, 222, 200)   # pictogram panel background
PANEL_ALT = (222, 210, 184)
ACCENT_BLUE = (38, 70, 110)
ACCENT_GREEN = (46, 94, 58)
ACCENT_GOLD = (176, 124, 32)

FONT_DIR = "/usr/share/fonts/truetype"
SERIF = os.path.join(FONT_DIR, "dejavu", "DejaVuSerif.ttf")
SERIF_BOLD = os.path.join(FONT_DIR, "dejavu", "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "dejavu", "DejaVuSans.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "dejavu", "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to fit a pixel width, returning a list of lines."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            lines.append("")
            continue
        line = words[0]
        for word in words[1:]:
            trial = line + " " + word
            if draw.textlength(trial, font=fnt) <= width:
                line = trial
            else:
                lines.append(line)
                line = word
        lines.append(line)
    return lines


def draw_centered(draw, y, text, fnt, fill, x0=0, x1=W):
    w = draw.textlength(text, font=fnt)
    draw.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=fill)


def hline(draw, y, x0, x1, width=1, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- pictograms
def picto_lebanon(draw, x, y, w, h):
    """Flat skyline with a blast burst above it."""
    draw.rectangle([x, y, x + w, y + h], fill=PANEL_BG)
    # sky
    draw.rectangle([x, y, x + w, y + int(h * 0.62)], fill=(214, 196, 164))
    # sun
    cx, cy, r = x + int(w * 0.78), y + int(h * 0.20), 16
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=ACCENT_GOLD)
    # buildings
    base = y + h
    heights = [0.42, 0.58, 0.34, 0.62, 0.46, 0.55, 0.38]
    bw = w / len(heights)
    for i, frac in enumerate(heights):
        bx = x + i * bw + 3
        bh = h * frac
        draw.rectangle([bx, base - bh, bx + bw - 6, base], fill=(74, 66, 56))
        for wy in range(3):
            wyy = base - bh + 8 + wy * 14
            if wyy < base - 6:
                draw.rectangle([bx + 5, wyy, bx + bw - 11, wyy + 6],
                               fill=ACCENT_GOLD)
    # blast burst over the middle building
    bx, by = x + int(w * 0.42), y + int(h * 0.30)
    for k in range(8):
        ang = k * 3.14159 / 4
        import math
        dx, dy = math.cos(ang), math.sin(ang)
        draw.line([(bx, by), (bx + dx * 34, by + dy * 34)],
                  fill=RED, width=5)
    draw.ellipse([bx - 12, by - 12, bx + 12, by + 12], fill=RED)
    draw.ellipse([bx - 5, by - 5, bx + 5, by + 5], fill=ACCENT_GOLD)


def picto_bitcoin(draw, x, y, w, h):
    """Falling chart line over a coin."""
    draw.rectangle([x, y, x + w, y + h], fill=PANEL_BG)
    # coin
    cx, cy, r = x + int(w * 0.24), y + int(h * 0.52), 26
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=ACCENT_GOLD)
    draw.ellipse([cx - r + 5, cy - r + 5, cx + r - 5, cy + r - 5],
                 outline=(255, 255, 255), width=2)
    draw.text((cx - 9, cy - 15), "B", font=font(SANS_BOLD, 28),
              fill=(255, 255, 255))
    # falling line
    pts = [(x + int(w * 0.42), y + int(h * 0.28)),
           (x + int(w * 0.58), y + int(h * 0.42)),
           (x + int(w * 0.70), y + int(h * 0.36)),
           (x + int(w * 0.86), y + int(h * 0.66))]
    draw.line(pts, fill=RED, width=5, joint="curve")
    ax, ay = pts[-1]
    draw.polygon([(ax - 12, ay - 2), (ax + 2, ay - 12), (ax + 2, ay + 10)],
                 fill=RED)
    for px, py in pts:
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=INK)


def picto_court(draw, x, y, w, h):
    """Courthouse pediment and columns."""
    draw.rectangle([x, y, x + w, y + h], fill=PANEL_BG)
    cx = x + w // 2
    # pediment
    draw.polygon([(x + 18, y + 34), (cx, y + 8), (x + w - 18, y + 34)],
                 fill=ACCENT_BLUE)
    # columns
    base = y + h - 14
    for i in range(4):
        colx = x + 34 + i * ((w - 68) // 3)
        draw.rectangle([colx, y + 40, colx + 14, base], fill=(74, 66, 56))
        draw.rectangle([colx - 3, y + 36, colx + 17, y + 40], fill=INK)
        draw.rectangle([colx - 3, base, colx + 17, base + 4], fill=INK)
    draw.rectangle([x + 14, base + 4, x + w - 14, base + 10], fill=INK)


def picto_bank(draw, x, y, w, h):
    """Bank building with a rising rate arrow."""
    draw.rectangle([x, y, x + w, y + h], fill=PANEL_BG)
    cx = x + w // 2
    draw.polygon([(x + 24, y + 30), (cx, y + 10), (x + w - 24, y + 30)],
                 fill=ACCENT_GREEN)
    base = y + h - 14
    for i in range(4):
        colx = x + 40 + i * ((w - 80) // 3)
        draw.rectangle([colx, y + 36, colx + 12, base], fill=(74, 66, 56))
    draw.rectangle([x + 18, base, x + w - 18, base + 8], fill=INK)


def picto_train(draw, x, y, w, h):
    """Front of a train crossing a bridge line."""
    draw.rectangle([x, y, x + w, y + h], fill=PANEL_BG)
    # hills
    draw.polygon([(x, y + h), (x + int(w * 0.35), y + int(h * 0.45)),
                  (x + int(w * 0.7), y + h)], fill=(196, 178, 140))
    draw.polygon([(x + int(w * 0.4), y + h),
                  (x + int(w * 0.75), y + int(h * 0.5)),
                  (x + w, y + h)], fill=(178, 158, 118))
    # train body
    tx, ty, tw, th = x + int(w * 0.18), y + int(h * 0.18), int(w * 0.64), int(h * 0.58)
    draw.rectangle([tx, ty, tx + tw, ty + th], fill=ACCENT_BLUE)
    draw.rectangle([tx, ty, tx + tw, ty + 12], fill=RED)
    # windows
    for i in range(3):
        wx = tx + 12 + i * ((tw - 24) // 3)
        draw.rectangle([wx, ty + 22, wx + (tw - 24) // 3 - 10, ty + 44],
                       fill=(247, 241, 227))
    # headlights
    draw.ellipse([tx + 12, ty + th - 18, tx + 26, ty + th - 4],
                 fill=ACCENT_GOLD)
    draw.ellipse([tx + tw - 26, ty + th - 18, tx + tw - 12, ty + th - 4],
                 fill=ACCENT_GOLD)
    # rails
    draw.line([(x, y + h - 8), (x + w, y + h - 8)], fill=INK, width=3)
    for i in range(7):
        rx = x + 10 + i * ((w - 20) // 6)
        draw.line([(rx, y + h - 14), (rx, y + h - 2)], fill=INK, width=2)


def picto_chess(draw, x, y, w, h):
    """Checkerboard at left, large king piece at right."""
    draw.rectangle([x, y, x + w, y + h], fill=PANEL_BG)
    n = 6
    cs = (h - 12) // n
    ox = x + 12
    oy = y + 6
    for r in range(n):
        for c in range(n):
            if (r + c) % 2 == 0:
                draw.rectangle([ox + c * cs, oy + r * cs,
                                ox + (c + 1) * cs, oy + (r + 1) * cs],
                               fill=INK)
    # small pieces on the board
    kx, ky = ox + int(1.5 * cs), oy + int(1.5 * cs)
    draw.ellipse([kx - 8, ky - 8, kx + 8, ky + 8], fill=(255, 255, 255),
                 outline=INK, width=2)
    draw.text((kx - 3, ky - 6), "+", font=font(SANS_BOLD, 11), fill=INK)
    px, py = ox + int(4.5 * cs), oy + int(4.5 * cs)
    draw.ellipse([px - 7, py - 7, px + 7, py + 7], fill=INK)
    # large king piece on the right
    bx, by = x + w - 62, y + h // 2
    draw.ellipse([bx - 28, by - 28, bx + 28, by + 28],
                 fill=(255, 255, 255), outline=INK, width=3)
    draw.text((bx - 10, by - 20), "+", font=font(SANS_BOLD, 30), fill=INK)
    draw.rectangle([bx - 22, by + 12, bx + 22, by + 18], fill=INK)


def picto_cheetah(draw, x, y, w, h):
    """Savanna panel with paw print and spots."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 214, 160))
    # sun
    draw.ellipse([x + w - 46, y + 10, x + w - 14, y + 42], fill=ACCENT_GOLD)
    # grass tufts
    for gx in (x + 16, x + 44, x + w - 70, x + w - 40):
        draw.line([(gx, y + h), (gx + 4, y + h - 22)], fill=ACCENT_GREEN,
                  width=3)
        draw.line([(gx + 8, y + h), (gx + 4, y + h - 22)], fill=ACCENT_GREEN,
                  width=3)
    # paw print: one large pad + four toes
    cx, cy = x + int(w * 0.42), y + int(h * 0.56)
    draw.ellipse([cx - 20, cy - 6, cx + 20, cy + 20], fill=INK)
    for dx, dy in [(-22, -18), (-8, -26), (8, -26), (22, -18)]:
        draw.ellipse([cx + dx - 7, cy + dy - 7, cx + dx + 7, cy + dy + 7],
                     fill=INK)
    # spots
    import random
    rng = random.Random(20261205)
    for _ in range(14):
        sx = x + 10 + rng.random() * (w - 20)
        sy = y + 8 + rng.random() * (h * 0.4)
        r = 3 + rng.random() * 3
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(120, 84, 40))


# ------------------------------------------------------------------- stories
LEAD = {
    "kicker": "MIDDLE EAST",
    "headline": "Grenade Blast Wounds Three Soldiers Amid Hezbollah Protests",
    "standfirst": ("Troops are hurt in an attack as street protests spread and the "
                   "prime minister calls off a trip to Qatar."),
    "picto": picto_lebanon,
}

CARDS = [
    {
        "kicker": "MARKETS",
        "headline": "Bitcoin Slips Below $50,000 on Encryption Fears",
        "standfirst": ("The token falls as worries over encryption security "
                       "rattle crypto markets."),
        "picto": picto_bitcoin,
    },
    {
        "kicker": "UNITED STATES",
        "headline": "Bolton Jailed for Six Months over Classified Notes",
        "standfirst": ("The ex-Trump adviser is sentenced in Maryland and "
                       "fined $2.25 million."),
        "picto": picto_court,
    },
    {
        "kicker": "ECONOMY",
        "headline": "India's Central Bank Lifts Key Rate to 6%",
        "standfirst": ("The Reserve Bank raises the repo rate by half a point "
                       "to tame inflation."),
        "picto": picto_bank,
    },
    {
        "kicker": "ASIA",
        "headline": "Kim Returns Home After State Visit to China",
        "standfirst": ("North Korea's leader ends talks with Xi Jinping and "
                       "heads back to Pyongyang."),
        "picto": picto_train,
    },
    {
        "kicker": "SPORT",
        "headline": "Chess Title: Gukesh and Sindarov Draw Game 9",
        "standfirst": ("The Uzbek challenger keeps a two-point lead in the "
                       "World Championship match."),
        "picto": picto_chess,
    },
    {
        "kicker": "WILDLIFE",
        "headline": "Four Cheetah Cubs Born at Kuno; India Total Hits 66",
        "standfirst": ("A Botswana-born cheetah gives birth to four cubs in "
                       "Madhya Pradesh."),
        "picto": picto_cheetah,
    },
]

TICKER = ("FORT HOOD EXECUTION TO PROCEED, US COURT RULES  •  VANCE MEETS "
          "QATARI AND EMIRATI OFFICIALS ON IRAN  •  TRUMP BACKS NVIDIA CHIEF "
          "HUANG  •  ANDHRA FACE BARODA IN T20 FINAL  •  RAJYA SABHA PASSES "
          "WOMEN'S QUOTA BILL  •  WORLD SOIL DAY  •  ")


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 34  # side margin
    rx = W - mx

    # ---- top strip ------------------------------------------------------
    hline(d, 22, mx, rx, 1)
    draw_centered(d, 26, "No. 1  •  ONE DAY, ONE PAGE  •  PRICE: FREE",
                  font(SANS, 13), GREY)
    # ---- masthead -------------------------------------------------------
    draw_centered(d, 46, "THE WORLD IN ONE PAGE",
                  font(SERIF_BOLD, 56), INK)
    draw_centered(d, 122, "SATURDAY, 5 DECEMBER 2026",
                  font(SANS_BOLD, 20), RED)
    draw_centered(d, 146, "WORLD SOIL DAY  •  INTERNATIONAL VOLUNTEER DAY",
                  font(SANS, 12), GREY)
    hline(d, 168, mx, rx, 3)
    hline(d, 173, mx, rx, 1)

    # ---- lead story -----------------------------------------------------
    ly = 186
    pic_x, pic_y, pic_w, pic_h = 656, ly + 4, rx - 656, 216
    d.rectangle([pic_x - 1, pic_y - 1, pic_x + pic_w + 1, pic_y + pic_h + 1],
                outline=RULE, width=1)
    LEAD["picto"](d, pic_x, pic_y, pic_w, pic_h)

    tx = mx
    tw = 600
    d.text((tx, ly), "LEAD STORY  —  " + LEAD["kicker"],
           font=font(SANS_BOLD, 14), fill=RED)
    head_lines = wrap(d, LEAD["headline"], font(SERIF_BOLD, 34), tw)
    hy = ly + 24
    for line in head_lines:
        d.text((tx, hy), line, font=font(SERIF_BOLD, 34), fill=INK)
        hy += 42
    stand_lines = wrap(d, LEAD["standfirst"], font(SANS, 17), tw)
    sy = hy + 6
    for line in stand_lines:
        d.text((tx, sy), line, font=font(SANS, 17), fill=(52, 48, 40))
        sy += 23
    # lead dateline, below the standfirst
    d.text((tx, sy + 4), "BEIRUT  —  Reported today",
           font=font(SANS_BOLD, 12), fill=GREY)

    hline(d, 416, mx, rx, 2)

    # ---- story grid -----------------------------------------------------
    cols = 3
    gap = 16
    cw = (W - 2 * mx - (cols - 1) * gap) // cols
    rows_y = [430, 684]
    card_h = 250
    pic_h = 96
    for i, card in enumerate(CARDS):
        row, col = divmod(i, cols)
        cx = mx + col * (cw + gap)
        cy = rows_y[row]
        # pictogram
        d.rectangle([cx, cy, cx + cw, cy + pic_h], outline=RULE, width=1)
        card["picto"](d, cx + 1, cy + 1, cw - 2, pic_h - 2)
        ty = cy + pic_h + 10
        d.text((cx, ty), card["kicker"], font=font(SANS_BOLD, 13), fill=RED)
        head = wrap(d, card["headline"], font(SERIF_BOLD, 21), cw)
        hy = ty + 20
        for line in head[:3]:
            d.text((cx, hy), line, font=font(SERIF_BOLD, 21), fill=INK)
            hy += 26
        stand = wrap(d, card["standfirst"], font(SANS, 14), cw)
        sy = hy + 4
        for line in stand[:2]:
            d.text((cx, sy), line, font=font(SANS, 14), fill=(52, 48, 40))
            sy += 19
        if col < cols - 1:
            d.line([(cx + cw + gap // 2, cy), (cx + cw + gap // 2, cy + card_h)],
                   fill=(200, 190, 168), width=1)

    # ---- bottom ticker --------------------------------------------------
    ty0 = 948
    d.rectangle([0, ty0, W, ty0 + 44], fill=INK)
    ticker_font = font(SANS_BOLD, 15)
    text_w = d.textlength(TICKER, font=ticker_font)
    reps = int(W / text_w) + 2
    full = TICKER * reps
    d.text((8, ty0 + 13), full, font=ticker_font, fill=(247, 241, 227))
    draw_centered(d, 998, "All stories as reported on Saturday, 5 December 2026",
                  font(SANS, 11), GREY)

    img.save(OUT, format="PNG", optimize=True)
    data = open(OUT, "rb").read()
    print("wrote %s (%d bytes, sha256 %s)"
          % (OUT, len(data), hashlib.sha256(data).hexdigest()))
    return data


if __name__ == "__main__":
    render()
