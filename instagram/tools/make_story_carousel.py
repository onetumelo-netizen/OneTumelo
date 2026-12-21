#!/usr/bin/env python3
"""Build storybook-page carousel slides (1080x1350 JPEG) for one part of a series.

Usage: make_story_carousel.py <series.json> <part> <out_dir>

Each slide in part["carousel"] is {"img", "focus" (0-1 horizontal crop centre), "text", "kind"}.
kind "cover": big title text at the top; "page": story sentence on a soft panel at the bottom;
"end": closing card (cliffhanger + follow line). Pictures only, no video (videos go to reels).
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1350
HERE = os.path.dirname(os.path.abspath(__file__))
SANS = os.path.join(HERE, "fonts", "Inter-ExtraBold.otf")
SERIF_CANDIDATES = ["/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc",
                    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"]
SERIF = next((p for p in SERIF_CANDIDATES if os.path.exists(p)), SANS)


def cover_crop(im, focus):
    s = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    cx = int(im.width * focus)
    x = min(max(cx - W // 2, 0), im.width - W)
    y = (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))


def wrap(d, text, font, maxw):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=font) <= maxw:
                cur = t
            else:
                lines.append(cur); cur = w
        lines.append(cur)
    return lines


def fit(d, text, path, maxw, maxh, sizes):
    for s in sizes:
        f = ImageFont.truetype(path, s)
        lines = wrap(d, text, f, maxw)
        lh = int(s * 1.32)
        if len(lines) * lh <= maxh:
            return f, lines, lh
    return f, lines, lh


def gradient(h, top_alpha, bottom_alpha, at_bottom=True):
    g = Image.new("L", (1, h))
    for y in range(h):
        a = top_alpha + (bottom_alpha - top_alpha) * (y / max(h - 1, 1))
        g.putpixel((0, y), int(a))
    g = g.resize((W, h))
    layer = Image.new("RGBA", (W, h), (20, 10, 4, 255))
    layer.putalpha(g)
    return layer


def slide(art_dir, s, part_no, idx, total, series_name):
    im = cover_crop(Image.open(os.path.join(art_dir, s["img"])).convert("RGB"), s.get("focus", 0.5)).convert("RGBA")
    d = ImageDraw.Draw(im)
    kind = s.get("kind", "page")
    if kind == "cover":
        im.alpha_composite(gradient(620, 235, 0), (0, 0))
        d = ImageDraw.Draw(im)
        f, lines, lh = fit(d, s["text"], SERIF, W - 150, 400, (78, 72, 66, 60))
        y = 90
        for l in lines:
            d.text(((W - d.textlength(l, font=f)) / 2, y), l, font=f, fill=(255, 246, 230, 255)); y += lh
        tag = f"{series_name} \u00b7 Part {part_no}"
        tf = ImageFont.truetype(SANS, 36)
        tw = d.textlength(tag, font=tf)
        d.rounded_rectangle([(W - tw) / 2 - 26, H - 140, (W + tw) / 2 + 26, H - 80], radius=30, fill=(255, 196, 64, 240))
        d.text(((W - tw) / 2, H - 133), tag, font=tf, fill=(40, 22, 8, 255))
        sf = ImageFont.truetype(SANS, 30)
        d.text((W - 190, H - 212), "Swipe \u2192", font=sf, fill=(255, 246, 230, 235))
    else:
        im.alpha_composite(gradient(640, 0, 235), (0, H - 640))
        d = ImageDraw.Draw(im)
        f, lines, lh = fit(d, s["text"], SERIF, W - 140, 400, (52, 48, 44, 40))
        y = H - 90 - len(lines) * lh
        for l in lines:
            d.text(((W - d.textlength(l, font=f)) / 2, y), l, font=f, fill=(255, 246, 230, 255)); y += lh
        if kind == "end":
            ff = ImageFont.truetype(SANS, 34)
            follow = "Follow so you don't miss the next part"
            d.text(((W - d.textlength(follow, font=ff)) / 2, H - 70), follow, font=ff, fill=(255, 196, 64, 255))
    pf = ImageFont.truetype(SANS, 28)
    pn = f"{idx}/{total}"
    d.text((W - 40 - d.textlength(pn, font=pf), 36), pn, font=pf, fill=(255, 246, 230, 200))
    return im.convert("RGB")


def main():
    series_path, part_no, out_dir = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    series = json.load(open(series_path))
    part = next(p for p in series["parts"] if p["part"] == part_no)
    art = os.path.join(os.path.dirname(os.path.abspath(series_path)), "art")
    os.makedirs(out_dir, exist_ok=True)
    slides = part["carousel"]
    paths = []
    for i, s in enumerate(slides, 1):
        p = os.path.join(out_dir, f"{i}.jpg")
        slide(art, s, part_no, i, len(slides), series["series"]).save(p, quality=90)
        paths.append(p)
    print(json.dumps(paths))


if __name__ == "__main__":
    main()
