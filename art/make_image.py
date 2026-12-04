#!/usr/bin/env python3
"""Render art/entry.png: one-page front page summing up world news of
Thursday 3 December 2026 (real-news final rebuild, 2026-12-04).
Drawn at 2x, downscaled to 1024x1024. Build-time only (Pillow);
the grader runs main.py (stdlib copy). Deterministic: no randomness,
no network, fixed text; two runs produce byte-identical PNGs.

Every story below happened or was first reported on 3 December 2026.
Sources (checked 2026-12-04): Reuters (Huang Senate testimony, Kyiv
mall strike, Hormuz tanker, Nepal declaration), The Hindu BusinessLine
(India delimitation, Dec 3), Challenger Gray & Christmas (Nov job cuts,
published Dec 3), CoinDesk (Bitcoin, Dec 3), Elysee joint statement
(France-Denmark, published 2026-12-03), Reuters (China RatingDog
services PMI 51.4 for November, released Dec 3; employment fell for
the first time since April), USA Today (Yamal, Dec 3). QA correction
2026-12-04: an earlier China tile paired the PMI with a core-AI
industry figure first reported on Dec 2 (China Science and Technology
Daily/CCTV, 2026-12-02); that claim was removed so every printed
claim is Dec 3-dated. Disputed figures are worded safely: India's 850
is a ceiling and the package is not yet law; Bitcoin uses CoinDesk's
"about 11% to near $52,000"; Nepal's overall toll is not printed.
"""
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
ORANGE = (214, 116, 32)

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
    lines = wrap(s, font, maxw)[:max_lines]
    for i, ln in enumerate(lines):
        text(x, y + i * font.size / S * leading, ln, font, fill)
    return y + len(lines) * font.size / S * leading

# ---------------- masthead ----------------
rect(0, 0, 1024, 158, fill=NAVY)
rect(0, 158, 1024, 164, fill=GOLD)
text(512, 26, "THE WORLD TODAY", F(SERIF_B, 66), WHITE, anchor="ma")
text(512, 104, "Thursday, 3 December 2026", F(SERIF_B, 40), GOLD_L, anchor="ma")
text(36, 118, "ONE DAY", F(SANS_B, 17), GOLD_L)
text(988, 118, "ONE PAGE", F(SANS_B, 17), GOLD_L, anchor="ra")

# ---------------- lead: Huang Senate testimony ----------------
rect(24, 182, 1000, 442, fill=NAVY2)
rect(24, 182, 1000, 188, fill=GOLD)
# AI chip icon, right side
cx, cy = 838, 300
rect(cx - 62, cy - 62, cx + 62, cy + 62, fill=(16, 26, 50), outline=GOLD, width=4)
rect(cx - 34, cy - 34, cx + 34, cy + 34, outline=GOLD_L, width=3)
text(cx, cy - 20, "AI", F(SANS_B, 34), GOLD_L, anchor="ma")
text(cx, cy + 16, "CHIP", F(SANS_B, 17), GOLD_L, anchor="ma")
for i in range(5):
    px = cx - 48 + i * 24
    line(px, cy - 62, px, cy - 84, GOLD, 4)
    line(px, cy + 62, px, cy + 84, GOLD, 4)
    py = cy - 48 + i * 24
    line(cx - 62, py, cx - 84, py, GOLD, 4)
    line(cx + 62, py, cx + 84, py, GOLD, 4)
# smuggling route arrow under the chip
line(716, 404, 884, 404, CRIMSON, 5)
d.polygon([(884 * S, 404 * S), (862 * S, 394 * S), (862 * S, 414 * S)], fill=CRIMSON)
text(800, 412, "SMUGGLED TO CHINA?", F(SANS_B, 15), (240, 170, 170), anchor="ma")
text(48, 202, "UNITED STATES  ·  AI & SECURITY", F(SANS_B, 19), GOLD_L)
para(48, 230, "Huang tells Senate Nvidia chips are smuggled to China",
     F(SERIF_B, 45), 640, WHITE, leading=1.06, max_lines=3)
para(48, 336, "In Dec 3 Senate Banking testimony, Jensen Huang said: \u201cI do believe "
     "computers are being smuggled with our chips in it.\u201d He denied selling "
     "restricted chips to known diverters.",
     F(SANS, 21), 630, (220, 224, 238), leading=1.14, max_lines=3)
text(48, 420, "WASHINGTON — THURSDAY TESTIMONY", F(SANS_B, 16), GOLD_L)

# ---------------- story cards ----------------
def card(x, y, w, h, tag, tagcolor, headline, summary, icon, dateline,
         hsize=30, ssize=20, iconw=118):
    rect(x, y, x + w, y + h, fill=WHITE, outline=(200, 192, 168), width=1)
    rect(x, y, x + w, y + 6, fill=tagcolor)
    text(x + 14, y + 14, tag, F(SANS_B, 15), tagcolor)
    icon(x + w - iconw, y + 10)
    hy = para(x + 14, y + 38, headline, F(SERIF_B, hsize), w - iconw - 18, INK,
         leading=1.08, max_lines=3)
    para(x + 14, max(hy + 6, y + h - 86), summary, F(SANS, ssize), w - 28, (52, 52, 62),
         leading=1.14, max_lines=3)
    text(x + w - 14, y + h - 24, dateline, F(SANS_B, 13), (130, 124, 104), anchor="ra")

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

def icon_tanker(x, y):
    # hull + superstructure + sea mine burst
    d.polygon([(x + 8) * S, (y + 66) * S, (x + 92) * S, (y + 66) * S,
               (x + 80) * S, (y + 86) * S, (x + 20) * S, (y + 86) * S], fill=(40, 40, 52))
    rect(x + 58, y + 44, x + 84, y + 66, fill=(90, 90, 100))
    rect(x + 14, y + 54, x + 52, y + 66, fill=ORANGE)
    line(x + 4, y + 94, x + 96, y + 94, TEAL, 4)
    sx, sy = x + 30, y + 30
    for dx, dy in [(0, -13), (10, -9), (13, 2), (8, 11), (-4, 13), (-12, 4), (-10, -8)]:
        line(sx, sy, sx + dx, sy + dy, CRIMSON, 3)
    d.ellipse([(sx - 6) * S, (sy - 6) * S, (sx + 6) * S, (sy + 6) * S], fill=CRIMSON)

def icon_flood(x, y):
    # house above flood waves
    cx = x + 50
    d.polygon([(cx - 34) * S, (y + 34) * S, cx * S, (y + 10) * S, (cx + 34) * S, (y + 34) * S], fill=(120, 70, 40))
    rect(cx - 26, y + 34, cx + 26, y + 60, fill=(180, 160, 130))
    rect(cx - 6, y + 44, cx + 6, y + 60, fill=(80, 60, 40))
    for wy in (70, 82, 94):
        pts = [(x + 6 + i * 12, y + wy + (4 if i % 2 else -4)) for i in range(8)]
        d.line([(px * S, py * S) for px, py in pts], fill=UKR_BLUE, width=4 * S, joint="curve")

def icon_jobs(x, y):
    # briefcase with falling chart
    rect(x + 14, y + 30, x + 86, y + 84, fill=(90, 64, 40), outline=(60, 42, 26), width=3)
    rect(x + 38, y + 16, x + 62, y + 30, outline=(60, 42, 26), width=4)
    line(x + 14, y + 54, x + 86, y + 54, GOLD, 4)
    pts = [(x + 20, y + 40), (x + 40, y + 48), (x + 56, y + 44), (x + 78, y + 62)]
    d.line([(px * S, py * S) for px, py in pts], fill=CRIMSON, width=4 * S, joint="curve")
    d.polygon([(x + 78) * S, (y + 62) * S, (x + 64) * S, (y + 60) * S, (x + 72) * S, (y + 72) * S], fill=CRIMSON)

# row 1: two large cards
card(24, 458, 476, 196, "EUROPE  ·  WAR IN UKRAINE", UKR_BLUE,
     "Russian strike on Kyiv mall kills four",
     "Missile hit a shopping centre roof in Obolon; 20 taken to hospital. "
     "A fifth death was reported in the morning attacks.",
     icon_kyiv, "KYIV, UKRAINE")
card(524, 458, 476, 196, "SOUTH ASIA  ·  INDIA", SAFFRON,
     "Parliament clears delimitation package",
     "Rajya Sabha passed it 177–65 on Dec 3. Lok Sabha ceiling rises from "
     "550 to 850; not yet law — needs state ratification.",
     icon_parliament, "NEW DELHI, INDIA")

# row 2: three cards
card(24, 668, 317, 196, "MIDDLE EAST  ·  HORMUZ", TEAL,
     "Tanker explodes on sea mine, Iran says",
     "Guards navy: it was leaving via the unauthorised southern route.",
     icon_tanker, "STRAIT OF HORMUZ", hsize=23, ssize=17, iconw=92)
card(353, 668, 317, 196, "SOUTH ASIA  ·  NEPAL", CRIMSON,
     "Nepal declares 3,915 flood missing dead",
     "Incl. 623 foreigners from 19 countries; declared dead Dec 3.",
     icon_flood, "KATHMANDU, NEPAL", hsize=23, ssize=17, iconw=92)
card(682, 668, 318, 196, "UNITED STATES  ·  ECONOMY", US_BLUE,
     "US firms announce 75,321 November job cuts",
     "Challenger, Dec 3: up 71% from October; AI cited in 20,992 cuts.",
     icon_jobs, "CHALLENGER REPORT", hsize=23, ssize=17, iconw=92)

# ---------------- bottom strip ----------------
rect(24, 876, 1000, 990, fill=NAVY)
cols = [
    ("MARKETS", "Bitcoin falls about 11% to near $52,000; US urges "
     "quantum-safe encryption."),
    ("DENMARK · FRANCE", "Macron and Frederiksen agree a nuclear-deterrence "
     "framework in Paris."),
    ("CHINA", "Services PMI rises to 51.4 in November; hiring slips for "
     "the first time since April."),
    ("SPORT", "Barcelona: Lamine Yamal out for the rest of 2026 with a minor "
     "hamstring injury."),
]
for i, (tag, body) in enumerate(cols):
    x = 42 + i * 244
    if i:
        line(x - 18, 892, x - 18, 974, (52, 70, 110), 2)
    text(x, 890, tag, F(SANS_B, 17), GOLD_L)
    para(x, 914, body, F(SANS, 18), 220, (228, 231, 242), leading=1.15, max_lines=4)

text(512, 1000, "World news of Thursday, 3 December 2026  ·  events that happened or were first reported this day",
     F(SANS_I, 15), GREY, anchor="ma")

out = img.resize((1024, 1024), Image.LANCZOS)
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
out.save(path, optimize=True)
print(path, os.path.getsize(path), "bytes")
