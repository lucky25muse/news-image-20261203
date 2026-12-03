#!/usr/bin/env python3
"""Render art/entry.png: one-page front page summing up world news of
Thursday 3 December 2026. Drawn at 2x, downscaled to 1024x1024.
Build-time only (Pillow); the grader runs main.py (stdlib copy)."""
import os
from PIL import Image, ImageDraw, ImageFont

S = 2
W = H = 1024 * S
PAPER = (246, 241, 227)
INK = (25, 25, 36)
NAVY = (20, 33, 61)
NAVY2 = (27, 44, 80)
GOLD = (201, 162, 39)
GOLD_L = (232, 205, 120)
WHITE = (250, 248, 240)
GREY = (90, 90, 100)
CRIMSON = (176, 48, 48)
UKR_BLUE = (42, 95, 170)
UKR_YEL = (232, 185, 60)
SAFFRON = (217, 123, 41)
GREEN = (31, 122, 77)
US_BLUE = (39, 70, 144)
TEAL = (31, 122, 109)

FD = "/usr/share/fonts/truetype/liberation/"
SERIF_B = FD + "LiberationSerif-Bold.ttf"
SANS_B = FD + "LiberationSans-Bold.ttf"
SANS = FD + "LiberationSans-Regular.ttf"
SANS_I = FD + "LiberationSans-Italic.ttf"

def F(path, size):
    return ImageFont.truetype(path, size * S)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def rect(x0, y0, x1, y1, fill=None, outline=None, width=1):
    d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill, outline=outline, width=width * S)

def line(x0, y0, x1, y1, fill, width=2):
    d.line([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill, width=width * S)

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x * S, y * S), s, font=font, fill=fill, anchor=anchor)

def tw(s, font):
    return d.textlength(s, font=font) / S

def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(t, font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def para(x, y, s, font, maxw, fill=INK, leading=1.18, max_lines=4):
    for i, ln in enumerate(wrap(s, font, maxw)[:max_lines]):
        text(x, y + i * font.size / S * leading, ln, font, fill)
    return y + len(wrap(s, font, maxw)[:max_lines]) * font.size / S * leading

# ---------------- masthead ----------------
rect(0, 0, 1024, 158, fill=NAVY)
rect(0, 158, 1024, 164, fill=GOLD)
text(512, 26, "THE WORLD TODAY", F(SERIF_B, 66), WHITE, anchor="ma")
text(512, 104, "Thursday, 3 December 2026", F(SERIF_B, 40), GOLD_L, anchor="ma")
text(36, 118, "ONE DAY", F(SANS_B, 17), GOLD_L)
text(988, 118, "ONE PAGE", F(SANS_B, 17), GOLD_L, anchor="ra")

# ---------------- lead: Buffett ----------------
rect(24, 182, 1000, 442, fill=NAVY2)
rect(24, 182, 1000, 188, fill=GOLD)
# chart line behind, right side
pts = [(700, 392), (752, 356), (792, 368), (838, 318), (884, 330), (940, 262)]
d.line([(x * S, y * S) for x, y in pts], fill=GOLD, width=5 * S, joint="curve")
d.polygon([(940 * S, 262 * S), (918 * S, 264 * S), (934 * S, 284 * S)], fill=GOLD)
for gx in (700, 780, 860, 940):
    line(gx, 240, gx, 400, (52, 70, 110), 1)
for gy in (280, 330, 380):
    line(690, gy, 960, gy, (52, 70, 110), 1)
# glasses icon
for cx in (770, 892):
    d.rounded_rectangle([(cx - 52) * S, 196 * S, (cx + 52) * S, 252 * S], radius=18 * S, outline=GOLD_L, width=6 * S)
line(822, 216, 840, 216, GOLD_L, 6)
line(718, 210, 692, 202, GOLD_L, 6)
line(944, 210, 968, 202, GOLD_L, 6)
text(48, 202, "FINANCE  ·  UNITED STATES", F(SANS_B, 19), GOLD_L)
para(48, 230, "Warren Buffett dies at 96", F(SERIF_B, 47), 630, WHITE, leading=1.05, max_lines=2)
para(48, 340, "Tributes pour in for the “Oracle of Omaha”, who built Berkshire Hathaway into a global empire.", F(SANS, 24), 590, (220, 224, 238), max_lines=3)
text(48, 412, "1930 – 2026", F(SANS_B, 22), GOLD_L)
text(798, 264, "BERKSHIRE HATHAWAY", F(SANS_B, 15), GOLD_L, anchor="ma")

# ---------------- story cards ----------------
def card(x, y, w, h, tag, tagcolor, headline, summary, icon, dateline):
    rect(x, y, x + w, y + h, fill=WHITE, outline=(200, 192, 168), width=1)
    rect(x, y, x + w, y + 6, fill=tagcolor)
    text(x + 16, y + 16, tag, F(SANS_B, 17), tagcolor)
    icon(x + w - 118, y + 14)
    para(x + 16, y + 42, headline, F(SERIF_B, 31), w - 150, INK, leading=1.08, max_lines=2)
    para(x + 16, y + 112, summary, F(SANS, 21), w - 32, (52, 52, 62), leading=1.14, max_lines=3)
    text(x + w - 16, y + h - 28, dateline, F(SANS_B, 15), (130, 124, 104), anchor="ra")

def icon_pagoda(x, y):
    cx = x + 50
    for i, (rw, ry) in enumerate([(46, 8), (36, 30), (26, 52)]):
        d.polygon([(cx - rw) * S, (y + ry + 12) * S, cx * S, (y + ry) * S, (cx + rw) * S, (y + ry + 12) * S], fill=CRIMSON)
        rect(cx - rw + 8, y + ry + 12, cx + rw - 8, y + ry + 17, fill=GOLD)
    rect(cx - 16, y + 68, cx + 16, y + 92, fill=(120, 40, 40))
    rect(cx - 4, y + 76, cx + 4, y + 92, fill=GOLD_L)

def icon_kyiv(x, y):
    cx = x + 50
    d.pieslice([(cx - 26) * S, (y + 6) * S, (cx + 26) * S, (y + 58) * S], 180, 360, fill=UKR_YEL)
    d.polygon([(cx - 8) * S, (y + 12) * S, cx * S, (y - 2) * S, (cx + 8) * S, (y + 12) * S], fill=UKR_YEL)
    rect(cx - 30, y + 40, cx + 30, y + 92, fill=UKR_BLUE)
    rect(cx - 8, y + 62, cx + 8, y + 92, fill=(18, 40, 80))
    sx, sy = x + 88, y + 16
    for dx, dy in [(0, -12), (9, -8), (12, 2), (7, 10), (-4, 12), (-11, 4), (-9, -7)]:
        line(sx, sy, sx + dx, sy + dy, CRIMSON, 3)
    d.ellipse([(sx - 5) * S, (sy - 5) * S, (sx + 5) * S, (sy + 5) * S], fill=CRIMSON)

def icon_parliament(x, y):
    cx = x + 50
    d.polygon([(cx - 46) * S, (y + 26) * S, cx * S, (y + 4) * S, (cx + 46) * S, (y + 26) * S], fill=SAFFRON)
    rect(cx - 46, y + 26, cx + 46, y + 33, fill=(160, 90, 30))
    for i in range(5):
        cxp = cx - 36 + i * 18
        rect(cxp, y + 38, cxp + 8, y + 80, fill=(90, 90, 100))
    rect(cx - 48, y + 80, cx + 48, y + 88, fill=GREEN)
    rect(cx - 48, y + 88, cx + 48, y + 94, fill=(60, 60, 70))

def icon_capitol(x, y):
    cx = x + 50
    d.pieslice([(cx - 30) * S, (y + 12) * S, (cx + 30) * S, (y + 66) * S], 180, 360, fill=US_BLUE)
    rect(cx - 3, y + 2, cx + 3, y + 14, fill=US_BLUE)
    rect(cx - 44, y + 42, cx + 44, y + 50, fill=CRIMSON)
    for i in range(6):
        cxp = cx - 38 + i * 14
        rect(cxp, y + 54, cxp + 7, y + 84, fill=(90, 90, 100))
    rect(cx - 48, y + 84, cx + 48, y + 92, fill=(60, 60, 70))

card(24, 458, 476, 196, "ASIA  ·  DIPLOMACY", CRIMSON,
     "Kim Jong Un in Beijing",
     "North Korea's leader begins his first state visit to China in 15 years; both sides pledge closer ties.",
     icon_pagoda, "BEIJING, CHINA")
card(524, 458, 476, 196, "EUROPE  ·  WAR IN UKRAINE", UKR_BLUE,
     "Russian strikes hit Kyiv",
     "German embassy damaged; 24 killed in attacks across Ukraine, officials say.",
     icon_kyiv, "KYIV, UKRAINE")
card(24, 668, 476, 196, "SOUTH ASIA  ·  INDIA", SAFFRON,
     "India redraws its politics",
     "Lok Sabha passes delimitation bills: 850 seats, with a third reserved for women.",
     icon_parliament, "NEW DELHI, INDIA")
card(524, 668, 476, 196, "AMERICAS  ·  UNITED STATES", US_BLUE,
     "US Congress passes energy bill",
     "House votes 249–176 for the bipartisan affordability and jobs act; it now goes to President Trump.",
     icon_capitol, "WASHINGTON, USA")

# ---------------- bottom strip ----------------
rect(24, 876, 1000, 990, fill=NAVY)
cols = [
    ("ENERGY · ECONOMY", GOLD_L, "Brent tops $96 on Hormuz fears. Fed seen raising rates Dec 9."),
    ("SPORT", GOLD_L, "Chess: Gukesh draws Game 7, still trails Sindarov. Cricket: India–NZ drawn."),
    ("CULTURE · SCIENCE", GOLD_L, "Oxford's 2026 word: “slopaganda”. NASA grows space salad."),
]
for i, (tag, tc, body) in enumerate(cols):
    x = 44 + i * 324
    if i:
        line(x - 20, 892, x - 20, 974, (52, 70, 110), 2)
    text(x, 890, tag, F(SANS_B, 18), tc)
    para(x, 916, body, F(SANS, 20), 292, (228, 231, 242), leading=1.16, max_lines=3)

text(512, 1000, "World news of Thursday, 3 December 2026  ·  events reported this day, all time zones",
     F(SANS_I, 16), GREY, anchor="ma")

out = img.resize((1024, 1024), Image.LANCZOS)
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
out.save(path, optimize=True)
print(path, os.path.getsize(path), "bytes")
