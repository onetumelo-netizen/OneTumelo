#!/usr/bin/env python3
"""Render a reel's on-screen hook line as a transparent 1080x1920 PNG.

Usage: hook_overlay.py "<hook text>" <out.png>
The text sits in the top band of the 9:16 frame (above the slide), in large bold
white type on a dark pill, so it is readable from the very first frame - the
"text-on-screen hook" every fast-growing faceless account uses.
"""
import sys, os, textwrap
from PIL import Image, ImageDraw, ImageFont

text, out = sys.argv[1].strip(), sys.argv[2]
W, H = 1080, 1920
TOP, BOTTOM = 130, 430          # band above the slide (slide starts at y=440)
here = os.path.dirname(os.path.abspath(__file__))
font_path = os.path.join(here, "fonts", "Inter-ExtraBold.otf")

img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
def layout(size):
    font = ImageFont.truetype(font_path, size)
    best = None
    for width in range(8, 45):
        lines = textwrap.wrap(text, width=width)
        lens = [d.textlength(l, font=font) for l in lines]
        if max(lens) > W - 140:
            continue
        score = (len(lines), max(lens) - min(lens))   # fewest lines, then most even
        if best is None or score < best[0]:
            best = (score, lines)
    return font, (best[1] if best else None)

for size in (84, 78, 72, 66, 60, 54, 48):
    font, lines = layout(size)
    lh = int(size * 1.18)
    if lines and len(lines) <= 3 and len(lines) * lh <= BOTTOM - TOP - 40:
        break
block_h = len(lines) * lh
widest = max(d.textlength(l, font=font) for l in lines)
y0 = TOP + (BOTTOM - TOP - block_h) // 2
pad = 28
d.rounded_rectangle([(W - widest) / 2 - pad, y0 - pad, (W + widest) / 2 + pad, y0 + block_h + pad - 10],
                    radius=28, fill=(30, 18, 10, 200))
for i, l in enumerate(lines):
    w = d.textlength(l, font=font)
    d.text(((W - w) / 2, y0 + i * lh), l, font=font, fill=(255, 248, 238, 255))
img.save(out)
print(out, len(lines), "lines", size, "px")
