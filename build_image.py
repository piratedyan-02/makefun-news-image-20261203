#!/usr/bin/env python3
"""Build entry.png: a 1024x1024 front-page infographic summing up 3 Dec 2026 world news.
Drawn with PIL only; deterministic (no timestamps, no randomness)."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (18, 22, 30)
RED = (178, 34, 34)
NAVY = (16, 42, 67)
GREY = (90, 90, 88)
PANEL = (255, 253, 246)
LINE = (200, 192, 175)

FD = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = "DejaVuSerif-Bold.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

M = 48
# ---- masthead ----
y = 32
d.text((M, y), "THE WORLD IN ONE IMAGE", font=font(SERIF_B, 56), fill=INK)
y += 72
d.line([(M, y), (W - M, y)], fill=RED, width=5)
y += 12
d.text((M, y), "THURSDAY  \u00b7  3 DECEMBER 2026", font=font(SANS_B, 26), fill=RED)
d.text((W - M - d.textlength("6 STORIES  \u00b7  ONE DAY", font=font(SANS_B, 26)), y),
       "6 STORIES  \u00b7  ONE DAY", font=font(SANS_B, 26), fill=GREY)
y += 44
d.line([(M, y), (W - M, y)], fill=INK, width=2)
y += 22

# ---- lead story ----
LEAD_H = 232
lead_box = (M, y, W - M, y + LEAD_H)
d.rectangle(lead_box, fill=NAVY)
x = M + 28
ly = y + 22
d.text((x, ly), "01  \u2014  THE LEAD", font=font(SANS_B, 23), fill=(232, 190, 90))
ly += 40
headline = "Kim Jong Un arrives in Beijing for his first state visit to China"
for ln in wrap(headline, font(SERIF_B, 40), W - 2 * M - 56):
    d.text((x, ly), ln, font=font(SERIF_B, 40), fill=(255, 255, 255))
    ly += 48
ly += 4
summary = "North Korea's leader travelled by armoured train at Xi Jinping's invitation, for a summit on closer ties between Beijing and Pyongyang."
for ln in wrap(summary, font(SANS, 24), W - 2 * M - 56):
    d.text((x, ly), ln, font=font(SANS, 24), fill=(205, 215, 228))
    ly += 31
assert ly <= lead_box[3] - 8, f"lead overflow: {ly} vs {lead_box[3]}"
y = lead_box[3] + 22

# ---- 2x2 grid ----
stories = [
    ("02", "BUFFETT, 96", "Warren Buffett, billionaire investor and longtime Berkshire Hathaway chief, dies aged 96. Tributes led by Obama and Clinton."),
    ("03", "UKRAINE", "24 killed in Russian attacks across Ukraine, officials say; the German embassy in Kyiv was damaged in the strikes."),
    ("04", "ALASKA QUAKE", "Magnitude 7.5 earthquake strikes near Alaska's Aleutian Islands. A tsunami warning is issued for the region."),
    ("05", "LEBANON", "A UN report says Israel committed war crimes in Lebanon, adding to pressure over the conduct of the war."),
]
gw = (W - 2 * M - 24) // 2
gh = 196
for i, (num, head, body) in enumerate(stories):
    col, row = i % 2, i // 2
    bx = M + col * (gw + 24)
    by = y + row * (gh + 22)
    d.rectangle([bx, by, bx + gw, by + gh], fill=PANEL, outline=LINE, width=2)
    d.rectangle([bx, by, bx + gw, by + 6], fill=RED)
    tx = bx + 22
    ty = by + 20
    d.text((tx, ty), num, font=font(SERIF_B, 29), fill=RED)
    d.text((tx + 60, ty + 2), head, font=font(SANS_B, 27), fill=INK)
    ty += 46
    for ln in wrap(body, font(SANS, 22), gw - 44):
        d.text((tx, ty), ln, font=font(SANS, 22), fill=(52, 52, 52))
        ty += 29
    assert ty <= by + gh - 6, f"grid {num} overflow: {ty} vs {by+gh}"
y += 2 * gh + 22 + 18

# ---- bottom strip: story 06 ----
d.line([(M, y), (W - M, y)], fill=INK, width=2)
y += 14
d.text((M, y), "06", font=font(SERIF_B, 29), fill=RED)
d.text((M + 60, y + 2), "WASHINGTON", font=font(SANS_B, 27), fill=INK)
y += 42
for ln in wrap("Epstein files bill heads to President Trump's desk after passage in the U.S. Senate.",
               font(SANS, 23), W - 2 * M):
    d.text((M, y), ln, font=font(SANS, 23), fill=(52, 52, 52))
    y += 29
y += 10
d.line([(M, y), (W - M, y)], fill=LINE, width=2)
y += 8
d.text((M, y), "Sources: BBC \u00b7 The Hindu \u00b7 India Today \u00b7 Washington Post \u00b7 3 Dec 2026",
       font=font(SANS, 18), fill=GREY)
assert y + 24 <= H, f"bottom overflow: {y}"
print("bottom y:", y)

img.save("/home/hatch/workspace/makefun-news-image-20261203/entry.png", "PNG", optimize=True)
print("saved", img.size)
