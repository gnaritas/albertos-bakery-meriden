#!/usr/bin/env python3
"""Generate public/og.png (1200x630 share-card art) for Alberto's Bakery:
flour-cream ground, crust-brown rails, bread-loaf motif with score lines,
serif wordmark, factual tagline + opening date from the card's verified facts.
Shop identity only — no builder/preview markers, no invented facts."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
FLOUR = (251, 247, 240); FLOUR2 = (243, 236, 223)
INK = (42, 30, 20); INK_SOFT = (74, 56, 38)
CRUST = (166, 90, 46); CRUST_DK = (138, 74, 36); GOLD = (217, 164, 65)

def font(sz, serif=True):
    cands = (["Iowan Old Style.ttc", "Georgia.ttf", "Times New Roman.ttf", "Palatino.ttc"]
             if serif else ["Helvetica.ttc"])
    for p in cands:
        try:
            return ImageFont.truetype(p, sz)
        except Exception:
            pass
    return ImageFont.load_default()

im = Image.new("RGB", (W, H), FLOUR)
d = ImageDraw.Draw(im)

# subtle diagonal flour texture
for x in range(-H, W, 26):
    d.line((x, H, x + H, 0), fill=FLOUR2, width=1)

# crust + gold rails top/bottom
for band0 in (0, H - 10):
    d.rectangle((0, band0, W, band0 + 4), fill=GOLD)
    d.rectangle((0, band0 + 4, W, band0 + 10), fill=CRUST)

# bread-loaf motif, right side: rounded loaf body + score lines + steam
lx, ly, lw, lh = 830, 190, 300, 190
d.rounded_rectangle((lx, ly, lx + lw, ly + lh), radius=88, fill=(200, 127, 66), outline=CRUST_DK, width=6)
# score lines (three diagonal cuts)
for i, off in enumerate((70, 140, 210)):
    d.line((lx + off, ly + 34, lx + off - 34, ly + 96), fill=FLOUR, width=9)
# steam wisps above the loaf
for sx in (lx + 80, lx + 150, lx + 220):
    d.arc((sx - 14, ly - 78, sx + 14, ly - 30), start=200, end=340, fill=INK_SOFT, width=5)

# wordmark
d.text((72, 150), "Alberto's Bakery", font=font(96), fill=INK)
# tagline (tracked caps)
tag = "OLD-FASHIONED BREAD  ·  MERIDEN, CT"
tf = font(30)
tx = 76
for ch in tag:
    d.text((tx, 300), ch, font=tf, fill=CRUST)
    tx += d.textlength(ch, font=tf) + 2
# opening line
d.text((76, 372), "Opening Saturday, December 5, 2026", font=font(40), fill=INK_SOFT)
# address line
d.text((76, 442), "587 Hanover Rd  ·  (860) 526-2666", font=font(30), fill=INK_SOFT)

# gold rule under the block
d.rectangle((76, 520, 560, 526), fill=GOLD)

im.save(__file__.rsplit("/", 1)[0] + "/public/og.png", optimize=True)
print("og.png written")
