#!/usr/bin/env python3
"""Draw the entry image: a one-page newspaper front page summing up the
world news of Thursday 26 November 2026.

Everything is drawn with PIL primitives and set in DejaVu; no photos, no
network, no fetched assets. Re-running this file reproduces entry.png
byte-for-byte. Output: entry.png, 1024x1024, under 1 MiB."""

import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 247, 239)
INK = (22, 22, 22)
NAVY = (18, 44, 88)
CRIMSON = (176, 32, 32)
GOLD = (182, 136, 42)
GREEN = (12, 100, 36)
TEAL = (13, 94, 90)
GREY = (98, 98, 98)
CARD = (255, 255, 255)
CREAM = (239, 232, 217)
SKY = (64, 128, 180)

FDIR = "/usr/share/fonts/truetype/dejavu/"


def serif_b(size):
    return ImageFont.truetype(FDIR + "DejaVuSerif-Bold.ttf", size)


def serif(size):
    return ImageFont.truetype(FDIR + "DejaVuSerif.ttf", size)


def sans_b(size):
    return ImageFont.truetype(FDIR + "DejaVuSans-Bold.ttf", size)


def sans(size):
    return ImageFont.truetype(FDIR + "DejaVuSans.ttf", size)


def wrap_lines(d, text, font, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    out, cur = [], ""
    for word in text.split():
        cand = word if not cur else cur + " " + word
        if d.textlength(cand, font=font) <= max_w:
            cur = cand
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def para(d, x, y, text, font, max_w, fill=INK, gap=None):
    """Draw wrapped text; return the y just past the last line."""
    step = gap if gap is not None else int(font.size * 1.3)
    for line in wrap_lines(d, text, font, max_w):
        d.text((x, y), line, font=font, fill=fill)
        y += step
    return y


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead: paper-white band, black serif nameplate, red dateline -----
d.rectangle([0, 0, W, 108], fill=CARD)
d.rectangle([0, 108, W, 112], fill=INK)
d.text((512, 6), "THE WORLD TODAY", font=serif_b(52), fill=INK, anchor="ma")
d.text((512, 66), "THURSDAY  ·  26 NOVEMBER 2026", font=sans_b(25),
       fill=CRIMSON, anchor="ma")

# ---- hero: Trump fires a new tariff salvo at 14 nations -------------------
hx, hy, hw, hh = 24, 124, W - 48, 272
d.rectangle([hx, hy, hx + hw, hy + hh], outline=INK, width=3, fill=CARD)
d.rectangle([hx, hy, hx + hw, hy + 8], fill=NAVY)
# globe + percent pictogram, left
gx0, gy0 = 140, 252
d.ellipse([gx0 - 62, gy0 - 62, gx0 + 62, gy0 + 62], fill=SKY, outline=INK,
          width=3)
d.ellipse([gx0 - 62, gy0 - 62, gx0 + 62, gy0 + 62], outline=INK, width=3)
d.arc([gx0 - 62, gy0 - 62, gx0 + 62, gy0 + 62], 0, 360, fill=INK, width=2)
d.line([(gx0 - 62, gy0), (gx0 + 62, gy0)], fill=INK, width=2)
d.ellipse([gx0 - 26, gy0 - 62, gx0 + 26, gy0 + 62], outline=INK, width=2)
d.arc([gx0 - 48, gy0 - 30, gx0 + 48, gy0 + 30], 0, 360, fill=INK, width=2)
d.text((gx0 + 52, gy0 - 6), "%", font=serif_b(64), fill=CRIMSON)
burst = []
for i in range(10):
    ang = i * math.pi / 5
    r = 20 if i % 2 == 0 else 8
    burst.append((gx0 + 88 + r * math.cos(ang), gy0 - 52 + r * math.sin(ang)))
d.polygon(burst, fill=(255, 190, 40), outline=INK)
# hero copy
tx = 300
d.text((tx, hy + 20), "TRADE  •  WASHINGTON", font=sans_b(20), fill=NAVY)
d.text((tx, hy + 50), "Trump fires new tariff", font=serif_b(40), fill=INK)
d.text((tx, hy + 98), "salvo at 14 nations", font=serif_b(40), fill=INK)
para(d, tx, hy + 158,
     "New levies target Japan, the EU, China and 11 more over excess "
     "industrial capacity; CPTPP and ASEAN ministers meet in Vietnam.",
     serif(23), hw - (tx - hx) - 24, gap=30)
d.text((tx, hy + 240), "Duties will not stack on top of July's tariffs.",
       font=sans_b(19), fill=CRIMSON)

# ---- story cards ----------------------------------------------------------
gx, gy = 24, 410
pw, ph, gap = 304, 238, 14


def card(col, row, strip, kicker, head, summ, draw_icon, tag):
    x = gx + col * (pw + gap)
    y = gy + row * (ph + gap)
    d.rectangle([x, y, x + pw, y + ph], outline=INK, width=2, fill=CARD)
    d.rectangle([x, y, x + pw, y + 8], fill=strip)
    d.text((x + 14, y + 18), kicker, font=sans_b(15), fill=strip)
    draw_icon(x, y)
    d.text((x + 118, y + 52), tag, font=serif_b(24), fill=INK)
    end = para(d, x + 14, y + 98, head, serif_b(20), pw - 28, gap=25)
    para(d, x + 14, end + 6, summ, sans(15), pw - 28, gap=19)


def icon_fall(x, y):
    bx, by = x + 18, y + 44
    heights = [46, 36, 26, 14]
    for i, h in enumerate(heights):
        d.rectangle([bx + i * 24, by + 46 - h, bx + i * 24 + 16, by + 46],
                    fill=CRIMSON if i else NAVY)
    d.line([(bx - 2, by + 46), (bx + 96, by + 46)], fill=INK, width=2)
    d.line([(bx + 4, by + 4), (bx + 92, by + 34)], fill=CRIMSON, width=4)
    d.polygon([(bx + 92, by + 34), (bx + 78, by + 30), (bx + 88, by + 44)],
              fill=CRIMSON)


def icon_talks(x, y):
    bx, by = x + 14, y + 48
    d.rounded_rectangle([bx, by, bx + 44, by + 30], radius=8, fill=NAVY,
                        outline=INK)
    d.polygon([(bx + 10, by + 30), (bx + 18, by + 42), (bx + 22, by + 30)],
              fill=NAVY, outline=INK)
    d.rounded_rectangle([bx + 52, by + 10, bx + 96, by + 40], radius=8,
                        fill=CRIMSON, outline=INK)
    d.polygon([(bx + 78, by + 40), (bx + 70, by + 52), (bx + 66, by + 40)],
              fill=CRIMSON, outline=INK)
    for i, cx in enumerate([bx + 12, bx + 22, bx + 32]):
        d.ellipse([cx, by + 11, cx + 6, by + 17], fill=CARD)
    for i, cx in enumerate([bx + 64, bx + 74, bx + 84]):
        d.ellipse([cx, by + 21, cx + 6, by + 27], fill=CARD)


def icon_barrel(x, y):
    bx, by = x + 34, y + 44
    d.rectangle([bx, by, bx + 44, by + 48], fill=NAVY, outline=INK)
    d.line([(bx, by + 12), (bx + 44, by + 12)], fill=INK, width=2)
    d.line([(bx, by + 36), (bx + 44, by + 36)], fill=INK, width=2)
    d.text((bx + 22, by + 18), "OIL", font=sans_b(13), fill=CARD,
           anchor="mm")


def icon_warn(x, y):
    bx, by = x + 58, y + 72
    d.polygon([(bx, by - 30), (bx + 34, by + 24), (bx - 34, by + 24)],
              fill=(255, 190, 40), outline=INK, width=2)
    d.text((bx, by - 22), "!", font=serif_b(34), fill=INK, anchor="ma")


def icon_helmet(x, y):
    bx, by = x + 58, y + 66
    d.pieslice([bx - 34, by - 30, bx + 34, by + 22], 180, 360, fill=GOLD,
               outline=INK)
    d.rectangle([bx - 42, by + 18, bx + 42, by + 26], fill=GOLD, outline=INK)
    d.rectangle([bx - 8, by - 34, bx + 8, by - 16], fill=CRIMSON, outline=INK)


card(0, 0, CRIMSON, "MARKETS  •  ASIA",
     "Asia bounces as AI selloff steadies",
     "Nvidia -3.9% to $149.30 after a 4% intraday Nasdaq plunge; Nikkei "
     "+1.6%, Seoul +1.9%.",
     icon_fall, "-3.9%")
card(1, 0, NAVY, "WAR  •  UKRAINE",
     "Trump and NATO chief warn Russia",
     "After Florida talks, Trump and Rutte urge Moscow not to widen the "
     "war; Ukraine funding tops the EU agenda.",
     icon_talks, "No widening")
card(2, 0, (90, 40, 40), "ENERGY  •  GULF",
     "Houthis hit Saudi's biggest refinery",
     "Brent holds near $94.71 as Iran is blamed for mines in the Strait of "
     "Hormuz; OPEC+ meets 29 Nov.",
     icon_barrel, "$94.71")
card(0, 1, (120, 84, 20), "WAR  •  SUDAN",
     "Sudan drone strikes kill 19 civilians",
     "Nineteen people are reported killed in Blue Nile state as the war's "
     "toll on civilians grows.",
     icon_warn, "19 dead")
card(1, 1, TEAL, "DISASTER  •  INDONESIA",
     "13 dead, 13 trapped in Java gold mine",
     "Rescuers resume the search at an illegal mine in West Java after 13 "
     "workers are confirmed dead.",
     icon_helmet, "13 trapped")

# ---- also today -----------------------------------------------------------
ax = gx + 2 * (pw + gap)
ay = gy + 1 * (ph + gap)
d.rectangle([ax, ay, ax + pw, ay + ph], outline=INK, width=2, fill=CREAM)
d.rectangle([ax, ay, ax + pw, ay + 8], fill=GOLD)
d.text((ax + 14, ay + 18), "ALSO TODAY", font=sans_b(15), fill=(120, 84, 20))
extra = [
    "SpaceX wins approval for up to 1 million orbital computing satellites.",
    "EU leaders clash over a \u20ac1.6 trillion seven-year budget.",
    "Bangladesh raises garment workers' pay 36%.",
    "Gukesh\u2013Sindarov chess final tied 1\u20131 after a 30-move draw.",
]
yy = ay + 46
for item in extra:
    yy = para(d, ax + 28, yy, "\u2022  " + item, sans(15), pw - 42, gap=18)
    yy += 6

# ---- footer ---------------------------------------------------------------
d.rectangle([24, 914, W - 24, 916], fill=GREY)
d.text((512, 926), "Six stories, one day  •  As reported 26 Nov 2026  •  "
       "Reuters", font=sans(16), fill=GREY, anchor="ma")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
