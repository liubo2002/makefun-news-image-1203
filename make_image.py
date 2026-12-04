#!/usr/bin/env python3
"""Render the 3 December 2026 news poster for news-image-20261203.

Draws a broadsheet-style front page on a 1024x1024 canvas with PIL:
masthead, a lead story with a strait map, a right-hand war column,
four short stories along the bottom and a black ticker strip.
All copy comes from research.md; every figure on the page is a
reported 3 December number.
"""

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- canvas
W = H = 1024
MARGIN = 36
RIGHT = W - MARGIN

PAPER = (243, 238, 227)
INK = (24, 22, 20)
GREY = (92, 88, 82)
RED = (190, 30, 38)
NAVY = (26, 42, 74)
SAND = (226, 216, 192)
GOLD = (232, 176, 44)
WHITE = (250, 248, 243)

FONT_DIR = "/usr/share/fonts/truetype"


def font(name, size):
    return ImageFont.truetype(f"{FONT_DIR}/{name}", size)


SERIF_BLACK = "noto/NotoSerifDisplay-Black.ttf"
SERIF_BOLD = "liberation/LiberationSerif-Bold.ttf"
SERIF = "liberation/LiberationSerif-Regular.ttf"
SANS_BOLD = "liberation/LiberationSans-Bold.ttf"
SANS = "liberation/LiberationSans-Regular.ttf"

img = Image.new("RGB", (W, H), PAPER)
pen = ImageDraw.Draw(img)


# ------------------------------------------------------------- text tools
def text_width(s, fnt):
    return pen.textbbox((0, 0), s, font=fnt)[2]


def wrap(s, fnt, max_w):
    """Greedy word wrap; returns a list of lines."""
    lines, cur = [], ""
    for word in s.split():
        trial = word if not cur else cur + " " + word
        if text_width(trial, fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_block(s, x, y, fnt, max_w, leading, fill=INK):
    """Draw wrapped text starting at (x, y); return the y below it."""
    for line in wrap(s, fnt, max_w):
        pen.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(x, y, label):
    """Red square bullet + section label, e.g. 'CLIMATE · GENEVA'."""
    pen.rectangle([x, y + 3, x + 16, y + 13], fill=RED)
    pen.text((x + 23, y), label, font=font(SANS_BOLD, 15), fill=RED)
    return y + 24


def headline(lines, x, y, size, leading, fill=INK, max_w=None):
    """Draw headline lines, shrinking the size until they fit max_w."""
    if max_w:
        while size > 12 and max(text_width(s, font(SERIF_BOLD, size))
                                for s in lines) > max_w:
            size -= 1
            leading = int(size * 1.13)
    fnt = font(SERIF_BOLD, size)
    for line in lines:
        pen.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def hrule(y, x0=MARGIN, x1=RIGHT, weight=2, fill=INK):
    pen.rectangle([x0, y, x1, y + weight], fill=fill)


# -------------------------------------------------------------- masthead
mast = font(SERIF_BLACK, 104)
title = "THE WORLD"
pen.text(((W - text_width(title, mast)) / 2, 14), title, font=mast, fill=INK)
hrule(128, weight=3)
hrule(135, weight=1)

date_f = font(SANS_BOLD, 17)
pen.text((MARGIN, 146), "THURSDAY 3 DECEMBER 2026", font=date_f, fill=INK)
mid = "ONE DAY'S NEWS IN ONE PICTURE"
pen.text(((W - text_width(mid, font(SANS, 15))) / 2, 148), mid,
         font=font(SANS, 15), fill=GREY)
ed = "WORLD EDITION"
pen.text((RIGHT - text_width(ed, date_f), 146), ed, font=date_f, fill=INK)
hrule(172, weight=1)

# ------------------------------------------------------------ lead story
LEAD_X, LEAD_W = MARGIN, 596
SIDE_X, SIDE_W = 668, RIGHT - 668

y = kicker(LEAD_X, 188, "ENERGY · STRAIT OF HORMUZ")
y = headline(["TANKER BURNS IN", "THE OIL CHOKEPOINT"], LEAD_X, y + 4, 56, 62,
             max_w=LEAD_W)

# --- strait map ---------------------------------------------------------
map_top, map_bot = y + 10, y + 150
pen.rectangle([LEAD_X, map_top, LEAD_X + LEAD_W, map_bot], fill=SAND)
pen.rectangle([LEAD_X, map_top, LEAD_X + LEAD_W, map_bot], outline=INK, width=2)

# water: a band that narrows at the strait then opens into the gulf
water = [
    (LEAD_X, map_top + 84), (LEAD_X + 150, map_top + 76),
    (LEAD_X + 300, map_top + 70), (LEAD_X + 430, map_top + 60),
    (LEAD_X + LEAD_W, map_top + 52),
    (LEAD_X + LEAD_W, map_top + 106), (LEAD_X + 440, map_top + 112),
    (LEAD_X + 300, map_top + 114), (LEAD_X + 150, map_top + 114),
    (LEAD_X, map_top + 114),
]
pen.polygon(water, fill=NAVY)

lab_b = font(SANS_BOLD, 16)
lab_w = font(SANS_BOLD, 15)
pen.text((LEAD_X + 14, map_top + 8), "IRAN", font=lab_b, fill=NAVY)
pen.text((LEAD_X + 210, map_top + 10), "PERSIAN GULF",
         font=font(SANS, 14), fill=GREY)
pen.text((LEAD_X + 96, map_top + 88), "STRAIT OF HORMUZ", font=lab_w, fill=WHITE)
pen.text((LEAD_X + 14, map_bot - 22), "OMAN · UAE", font=lab_b, fill=NAVY)
pen.text((LEAD_X + 330, map_bot - 22), "GULF OF OMAN",
         font=font(SANS, 14), fill=GREY)


def burst(cx, cy, r, fill):
    """Twelve-spoke starburst used for explosions and impacts."""
    import math
    for k in range(12):
        a = k * math.pi / 6
        r2 = r if k % 2 == 0 else r * 0.55
        pen.line([cx, cy, cx + r2 * math.cos(a), cy + r2 * math.sin(a)],
                 fill=fill, width=3)
    pen.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=fill)


# mines along the channel and the stricken tanker
for mx, my in [(60, 100), (285, 102), (548, 94)]:
    burst(LEAD_X + mx, map_top + my, 11, GOLD)
tx, ty = LEAD_X + 390, map_top + 86
pen.polygon([(tx - 46, ty + 10), (tx + 40, ty + 10), (tx + 30, ty + 20),
             (tx - 36, ty + 20)], fill=WHITE)          # hull
pen.rectangle([tx + 18, ty - 4, tx + 32, ty + 10], fill=WHITE)  # bridge
burst(tx - 6, ty + 2, 22, (225, 90, 30))
pen.ellipse([tx - 14, ty - 30, tx + 4, ty - 14], fill=(70, 66, 62))  # smoke
pen.text((tx + 44, ty - 16), "TANKER HIT", font=font(SANS_BOLD, 14), fill=GOLD)

y = map_bot + 16
body = font(SANS, 19)
y = draw_block(
    "Iran's Revolutionary Guards said an oil tanker exploded and caught "
    "fire after hitting a sea mine while leaving the strait by the "
    "southern route, under US air cover. Tehran also said its army "
    "downed a US drone west of the strait.",
    LEAD_X, y, body, LEAD_W, 25)

# pill badges under the lead
y += 8
px = LEAD_X
for label in ["IRAN: MINE STRIKE", "US DRONE DOWNED", "1/5 OF WORLD OIL"]:
    fnt = font(SANS_BOLD, 15)
    pw = text_width(label, fnt) + 28
    pen.rounded_rectangle([px, y, px + pw, y + 30], radius=15, fill=INK)
    pen.text((px + 14, y + 7), label, font=fnt, fill=WHITE)
    px += pw + 12
lead_bottom = y + 30

# ---------------------------------------------------------- right column
pen.line([652, 188, 652, 640], fill=INK, width=1)
y = kicker(SIDE_X, 188, "UKRAINE WAR · KYIV")
y = headline(["KYIV HIT FOR THIRD", "DAY; MALL STRIKE", "KILLS 5"],
             SIDE_X, y + 4, 37, 42, max_w=SIDE_W)

# skyline bars with an impact burst
bx = SIDE_X
for bw, bh in [(26, 52), (20, 74), (24, 62), (18, 40), (22, 56)]:
    pen.rectangle([bx, y + 82 - bh, bx + bw, y + 82], fill=INK)
    bx += bw + 7
burst(bx + 26, y + 30, 24, RED)
y += 96

y = draw_block(
    "A Russian strike set the Oasis shopping centre in Obolon ablaze "
    "on Thursday, killing five and sending 20 to hospital. At least "
    "20 people have died in the capital in three days of daytime "
    "attacks. Wednesday's strikes damaged the National Opera and the "
    "German embassy; Berlin summoned Russia's ambassador on Thursday.",
    SIDE_X, y, font(SANS, 17), SIDE_W, 23)
y += 6
pen.text((SIDE_X, y), "5 KILLED AT MALL · 20+ DEAD IN 3 DAYS",
         font=font(SANS_BOLD, 15), fill=RED)

# ------------------------------------------------------- four short stories
hrule(644, weight=2)
COL_Y = 656
col_w = (RIGHT - MARGIN - 3 * 18) / 4
cols = [MARGIN + i * (col_w + 18) for i in range(4)]
for i in range(1, 4):
    pen.line([cols[i] - 9, COL_Y, cols[i] - 9, 892], fill=INK, width=1)

small = font(SANS, 14)


def short_story(i, kick, head_lines):
    x = cols[i]
    y = kicker(x, COL_Y, kick)
    y = headline(head_lines, x, y + 2, 24, 27, max_w=col_w)
    return x, y


# 1 — climate
x, y = short_story(0, "CLIMATE · GENEVA", ["STRONGEST EL NIÑO", "SINCE 1950"])
# thermometer glyph
pen.rounded_rectangle([x + 8, y + 4, x + 24, y + 44], radius=8, outline=RED, width=3)
pen.ellipse([x + 2, y + 38, x + 30, y + 64], fill=RED)
pen.rectangle([x + 13, y + 14, x + 19, y + 48], fill=RED)
pen.text((x + 40, y + 6), "+3.7°C", font=font(SANS_BOLD, 20), fill=RED)
for k in range(3):
    sx = x + 42 + k * 22
    pen.line([sx, y + 38, sx + 6, y + 49, sx, y + 60], fill=RED, width=3)
draw_block("The WMO warned the strongest El Niño on record will persist "
           "into 2027, the tropical Pacific averaging +3.7°C Dec–Feb, "
           "dwarfing the 2015–16 peak of +2.6°C.",
           x, y + 66, small, col_w, 17)

# 2 — chips
x, y = short_story(1, "CHIPS · WASHINGTON",
                   ["SENATE GRILLS NVIDIA", "CHIEF OVER CHINA CHIPS"])
cx, cy = x + 34, y + 30
pen.rectangle([cx - 24, cy - 24, cx + 24, cy + 24], fill=NAVY)
for k in range(-2, 3):
    pen.line([cx + k * 10, cy - 32, cx + k * 10, cy - 24], fill=NAVY, width=3)
    pen.line([cx + k * 10, cy + 24, cx + k * 10, cy + 32], fill=NAVY, width=3)
    pen.line([cx - 32, cy + k * 10, cx - 24, cy + k * 10], fill=NAVY, width=3)
    pen.line([cx + 24, cy + k * 10, cx + 32, cy + k * 10], fill=NAVY, width=3)
ai = font(SANS_BOLD, 17)
pen.text((cx - text_width("AI", ai) / 2, cy - 10), "AI", font=ai, fill=WHITE)
draw_block("Huang faced 3+ hours of questioning, conceding smuggling "
           "happens “with our chips in it.” Nvidia fell 1.3%; "
           "Lutnick faces a Dec 17 subpoena.",
           x, y + 66, small, col_w, 17)

# 3 — markets
x, y = short_story(2, "MARKETS · CRYPTO", ["BITCOIN SINKS 12%", "TO $51,956"])
pts = [(x + 4, y + 12), (x + 48, y + 22), (x + 92, y + 30),
       (x + 128, y + 50), (x + 160, y + 64)]
pen.line(pts, fill=RED, width=4)
pen.polygon([(x + 160, y + 64), (x + 144, y + 60), (x + 152, y + 48)], fill=RED)
draw_block("It hit $50,926 intraday, the lowest since August 2024, "
           "after the NSA urged an immediate switch to post-quantum "
           "encryption and eight tech giants backed the call.",
           x, y + 66, small, col_w, 17)

# 4 — Gaza
x, y = short_story(3, "GAZA · KHAN YOUNIS", ["STORM FLOODS", "20,000 TENTS"])
pen.polygon([(x + 14, y + 58), (x + 66, y + 14), (x + 118, y + 58)],
            outline=INK, width=3)
pen.line([x + 66, y + 36, x + 66, y + 58], fill=INK, width=3)
for k in range(3):
    rx = x + 140 + k * 16
    pen.line([rx, y + 14, rx - 8, y + 33], fill=NAVY, width=3)
    pen.line([rx, y + 39, rx - 8, y + 58], fill=NAVY, width=3)
draw_block("Winter rain inundated 67 displacement sites, displacing "
           "~4,900 families. A young boy drowned in a rain-filled "
           "pond near Khan Younis.",
           x, y + 66, small, col_w, 17)

# ---------------------------------------------------------------- ticker
pen.rectangle([MARGIN, 894, RIGHT, 964], fill=INK)
ticker = ("ALSO TODAY: INDIA PASSES 33% WOMEN'S QUOTA BILLS 177–65 · "
          "US SENATE SENDS EPSTEIN FILES BILL TO TRUMP · KIM JONG UN IN "
          "BEIJING ON FIRST STATE VISIT IN 44 YEARS · NASA'S EUROPA "
          "CLIPPER SWINGS PAST EARTH")
draw_block(ticker, MARGIN + 14, 903, font(SANS_BOLD, 15), RIGHT - MARGIN - 28,
           20, fill=WHITE)

foot = "THURSDAY 3 DECEMBER 2026 · REPORTS: REUTERS · CNN · WMO · COINDESK · BBC"
ff = font(SANS, 14)
pen.text(((W - text_width(foot, ff)) / 2, 970), foot, font=ff, fill=GREY)

img.save("entry.png")
print("wrote entry.png", img.size)
