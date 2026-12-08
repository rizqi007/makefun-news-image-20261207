#!/usr/bin/env python3
"""Generator lokal (bukan bagian repo) untuk infografik berita 7 Des 2026.
Menghasilkan entry.png 1024x1024 di direktori yang sama."""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))

NAVY = (26, 42, 74)
NAVY_DARK = (18, 30, 54)
PAPER = (247, 243, 232)
INK = (24, 24, 24)
RED = (178, 34, 34)
GOLD = (212, 175, 55)
GREY = (90, 90, 90)
LINE = (180, 172, 150)

FD = "/usr/share/fonts/truetype/dejavu/"
def f(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

F_SERIF_B = lambda s: f("DejaVuSerif-Bold.ttf", s)
F_SERIF = lambda s: f("DejaVuSerif.ttf", s)
F_SANS_B = lambda s: f("DejaVuSans-Bold.ttf", s)
F_SANS = lambda s: f("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def draw_lines(lines, font, x, y, fill, lh):
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y

def text_w(text, font):
    return d.textlength(text, font=font)

# ---------- HEADER ----------
d.rectangle([0, 0, W, 168], fill=NAVY)
d.rectangle([0, 168, W, 174], fill=GOLD)
mast = "THE WORLD IN ONE IMAGE"
mf = F_SANS_B(30)
d.text(((W - text_w(mast, mf)) / 2, 18), mast, font=mf, fill=(255, 255, 255))
date = "MONDAY 7 DECEMBER 2026"
df = F_SERIF_B(50)
d.text(((W - text_w(date, df)) / 2, 66), date, font=df, fill=(255, 255, 255))
sub = "Seven stories from a single day — all from 7 December 2026"
sf = F_SANS(24)
d.text(((W - text_w(sub, sf)) / 2, 132), sub, font=sf, fill=(200, 210, 230))

# ---------- LEAD STORY ----------
x0, x1 = 40, W - 40
y = 196
d.text((x0, y), "LEAD STORY  •  MIDDLE EAST", font=F_SANS_B(22), fill=RED)
y += 34
lead_head = "Houthi drone strike hits Faisaliah Tower in Riyadh"
lh = F_SERIF_B(44)
for ln in wrap(lead_head, lh, x1 - x0):
    d.text((x0, y), ln, font=lh, fill=INK)
    y += 52
y += 4
lead_body = ("Saudi defences intercepted several drones, but one projectile "
             "struck the landmark tower in the Saudi capital.")
bf = F_SANS(25)
for ln in wrap(lead_body, bf, x1 - x0):
    d.text((x0, y), ln, font=bf, fill=(50, 50, 50))
    y += 33

# divider
d.line([(x0, 420), (x1, 420)], fill=LINE, width=2)

# ---------- GRID: 6 stories, 2 cols x 3 rows ----------
stories = [
    ("GAZA", (150, 60, 60),
     "Hamas military chief killed, Israel says",
     "Israel's military says the leader of Hamas's military wing was killed "
     "in an overnight strike in Gaza City."),
    ("ISRAEL", (40, 90, 160),
     "Eisenkot agrees coalition to form new government",
     "PM-elect Gadi Eisenkot has agreed a coalition. A confidence vote "
     "within a week could end 19 years of Benjamin Netanyahu's rule."),
    ("GULF", (0, 110, 110),
     "US F-16 downed by friendly fire near Hormuz",
     "US Central Command confirms an F-16 near the Strait of Hormuz was "
     "downed by mistaken targeting from another US aircraft. The pilot ejected safely."),
    ("UKRAINE", (120, 70, 140),
     "Russian strikes kill 5, wound 40 in Zaporizhzhia",
     "Five people were killed and 40 wounded, including six children, in "
     "Russian strikes on Ukraine's Zaporizhzhia region."),
    ("SPACE", (20, 100, 160),
     "China's Tianwen-2 collects asteroid samples",
     "Tianwen-2 gathered samples from the asteroid Kamo'oalewa — making China "
     "the third country ever to do so."),
    ("USA", (0, 110, 110),
     "Schumer: no re-election bid in 2028",
     "US Senate Democratic leader Chuck Schumer says he will not seek "
     "re-election in 2028."),
]

col_w = (x1 - x0 - 36) // 2
row_h = 170
grid_y0 = 436
for i, (cat, color, head, body) in enumerate(stories):
    col = i % 2
    row = i // 2
    gx = x0 + col * (col_w + 36)
    gy = grid_y0 + row * row_h
    d.text((gx, gy), cat, font=F_SANS_B(19), fill=color)
    hy = gy + 26
    hf = F_SANS_B(25)
    for ln in wrap(head, hf, col_w):
        d.text((gx, hy), ln, font=hf, fill=INK)
        hy += 29
    by = hy + 2
    bf2 = F_SANS(18)
    for ln in wrap(body, bf2, col_w):
        d.text((gx, by), ln, font=bf2, fill=(60, 60, 60))
        by += 22

# ---------- FOOTER ----------
d.rectangle([0, 956, W, H], fill=NAVY_DARK)
foot = "All seven stories are from Monday, 7 December 2026."
ff = F_SANS_B(20)
d.text(((W - text_w(foot, ff)) / 2, 980), foot, font=ff, fill=(255, 255, 255))

out = os.path.join(HERE, "entry.png")
img.save(out, "PNG", optimize=True)
print("saved", out, img.size, os.path.getsize(out), "bytes")
