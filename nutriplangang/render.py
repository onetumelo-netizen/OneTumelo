"""Typesets @nutriplangang carousel slides (1080x1350, 4:5) over Higgsfield photos.
All type is set here with real fonts, so no AI-garbled text ever appears."""
import json, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1350
CREAM = (246, 239, 230)
INK = (38, 24, 18)
BRICK = (122, 42, 30)
BLUSH = (233, 216, 210)
MUTED = (110, 92, 84)
import os, urllib.request
F = os.environ.get("NP_FONTS", "/mnt/files/np/fonts/")
_G = "https://raw.githubusercontent.com/google/fonts/main/"
_FONTS = {"Fraunces.ttf": "ofl/fraunces/Fraunces%5BSOFT,WONK,opsz,wght%5D.ttf",
          "Fraunces-Italic.ttf": "ofl/fraunces/Fraunces-Italic%5BSOFT,WONK,opsz,wght%5D.ttf",
          "Inter.ttf": "ofl/inter/Inter%5Bopsz,wght%5D.ttf"}


def ensure_fonts():
    os.makedirs(F, exist_ok=True)
    for n, u in _FONTS.items():
        if not os.path.exists(F + n):
            urllib.request.urlretrieve(_G + u, F + n)


def serif(size, wght=600, ital=False):
    f = ImageFont.truetype(F + ("Fraunces-Italic.ttf" if ital else "Fraunces.ttf"), size)
    f.set_variation_by_axes([min(144, size), wght, 50, 0])
    return f


def sans(size, wght=500):
    f = ImageFont.truetype(F + "Inter.ttf", size)
    f.set_variation_by_axes([min(32, max(14, size)), wght])
    return f


def wrap(draw, text, font, width):
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(" "), ""
        for w in words:
            t = (cur + " " + w).strip()
            if draw.textlength(t, font=font) <= width:
                cur = t
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def text_block(draw, xy, text, font, fill, width, lh=1.18):
    x, y = xy
    for ln in wrap(draw, text, font, width):
        draw.text((x, y), ln, font=font, fill=fill)
        y += int(font.size * lh)
    return y


def tracked(draw, xy, text, font, fill, track=3):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + track
    return x


def tracked_len(draw, text, font, track=3):
    return sum(draw.textlength(c, font=font) + track for c in text) - track


def photo(path):
    im = Image.open(path).convert("RGB")
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((l, t, l + W, t + H))


def fade(im, top=True, height=620, strength=235, color=CREAM):
    """Soft cream fade so type sits on calm ground, not on a busy photo."""
    g = Image.new("L", (1, H))
    for y in range(H):
        d = y if top else H - 1 - y
        a = max(0.0, 1 - d / height)
        g.putpixel((0, y), int(strength * (a ** 1.6)))
    g = g.resize((W, H))
    return Image.composite(Image.new("RGB", (W, H), color), im, g)


def footer(d, n, total, dark=True):
    c = INK if dark else CREAM
    f = sans(26, 600)
    d.text((72, H - 84), "@nutriplangang", font=f, fill=c)
    s = f"{n}/{total}"
    d.text((W - 72 - d.textlength(s, font=f), H - 84), s, font=f, fill=c)


def pill(d, xy, text, bg=BRICK, fg=CREAM, size=30):
    f = sans(size, 600)
    x, y = xy
    w = d.textlength(text, font=f)
    d.rounded_rectangle((x, y, x + w + 56, y + size + 34), radius=40, fill=bg)
    d.text((x + 28, y + 15), text, font=f, fill=fg)


def cover(s, n, total):
    im = fade(photo(s["photo"]), top=True, height=s.get("fade", 700))
    im = fade(im, top=False, height=240, strength=150, color=(30, 18, 12))
    d = ImageDraw.Draw(im)
    tracked(d, (72, 92), s["kicker"], sans(26, 700), BRICK, 4)
    y = text_block(d, (68, 140), s["title"], serif(s.get("size", 88), 620), INK, W - 140, 1.04)
    pill(d, (72, y + 26), s["pill"])
    f = sans(26, 600)
    d.text((72, H - 84), "@nutriplangang", font=f, fill=CREAM)
    sw = "Swipe for the recipe  →"
    d.text((W - 72 - d.textlength(sw, font=f), H - 84), sw, font=f, fill=CREAM)
    # subtle bottom shade so footer text reads on the photo
    return im, d


def card(s, n, total):
    """Photo on top, cream card at bottom holding step / list text."""
    im = photo(s["photo"])
    d = ImageDraw.Draw(im)
    body_f, hf, tf = sans(34, 450), serif(58, 600), sans(28, 500)

    def layout(dd, y0, draw=True):
        y = y0
        if draw:
            tracked(dd, (72, y), s["label"], sans(24, 700), BRICK, 4)
        y += 46
        if s.get("head"):
            n_ = len(wrap(dd, s["head"], hf, W - 144))
            if draw:
                text_block(dd, (70, y), s["head"], hf, INK, W - 144, 1.05)
            y += n_ * int(58 * 1.05) + 18
        for it in s.get("items", []):
            n_ = len(wrap(dd, it, body_f, W - 184))
            if draw:
                dd.ellipse((74, y + 18, 86, y + 30), fill=BRICK)
                text_block(dd, (106, y), it, body_f, INK, W - 184, 1.38)
            y += n_ * int(34 * 1.38) + 10
        if s.get("body"):
            n_ = len(wrap(dd, s["body"], body_f, W - 144))
            if draw:
                text_block(dd, (72, y), s["body"], body_f, INK, W - 144, 1.38)
            y += n_ * int(34 * 1.38)
        if s.get("tip"):
            tl = wrap(dd, s["tip"], tf, W - 192)
            y += 18
            if draw:
                dd.rounded_rectangle((72, y, W - 72, y + len(tl) * 37 + 36), radius=18, fill=BLUSH)
                text_block(dd, (96, y + 18), s["tip"], tf, INK, W - 192, 1.34)
            y += len(tl) * 37 + 36
        return y

    need = layout(d, 0, draw=False) + 56 + 130
    top = H - need
    if top < H * 0.42:
        raise ValueError(f"slide {n}: card text too long ({need}px); shorten it")
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((0, top - 6, W, H + 40), radius=36, fill=(40, 20, 10, 70))
    sh = sh.filter(ImageFilter.GaussianBlur(16))
    im.paste(sh, (0, 0), sh)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, top, W, H + 40), radius=36, fill=CREAM)
    layout(d, top + 56)
    footer(d, n, total)
    return im, d


def kit_page(day, week, title, todo, mins):
    """Clean redraw of a real Day page from the kit (same layout, real text)."""
    pw, ph = 520, 736
    p = Image.new("RGB", (pw, ph), (255, 255, 255))
    d = ImageDraw.Draw(p)
    d.rounded_rectangle((24, 24, pw - 24, 112), radius=14, fill=BRICK)
    d.rounded_rectangle((40, 40, 120, 70), radius=15, fill=(255, 255, 255))
    d.text((52, 44), "DAY " + str(day), font=sans(18, 800), fill=BRICK)
    d.text((44, 78), "WEEK " + str(week), font=sans(13, 700), fill=BLUSH)
    text_block(d, (134, 38), title, serif(23, 650), (255, 255, 255), pw - 24 - 150, 1.1)
    d.rounded_rectangle((24, 132, pw - 24, 400), radius=14, fill=(236, 226, 222))
    d.rounded_rectangle((44, 150, 210, 180), radius=15, fill=BRICK)
    d.text((58, 155), "DO THIS TODAY", font=sans(15, 800), fill=CREAM)
    d.rounded_rectangle((pw - 120, 150, pw - 44, 180), radius=15, fill=(255, 255, 255))
    d.text((pw - 108, 155), mins, font=sans(15, 700), fill=INK)
    y = text_block(d, (44, 198), todo, sans(19, 450), INK, pw - 100, 1.45)
    d.line((44, 340, pw - 44, 340), fill=(210, 196, 190), width=2)
    d.rounded_rectangle((44, 354, 70, 380), radius=5, outline=BRICK, width=3)
    d.text((84, 356), "I did today's action", font=sans(17, 650), fill=INK)
    d.rounded_rectangle((24, 420, pw - 24, ph - 24), radius=14, outline=BRICK, width=3)
    d.rectangle((26, 422, pw - 26, 462), fill=BRICK)
    d.text((44, 432), "LOG TODAY", font=sans(15, 800), fill=CREAM)
    for i in range(10):
        cx = 52 + i * 44
        d.ellipse((cx, 482, cx + 30, 512), outline=(190, 150, 140), width=3)
    for j, lab in enumerate(["Today's win", "Where I struggled", "Tomorrow's focus"]):
        yy = 540 + j * 56
        d.text((44, yy), lab, font=sans(16, 650), fill=MUTED)
        d.line((44, yy + 36, pw - 44, yy + 36), fill=(215, 205, 200), width=2)
    return p


def wall_chart():
    pw, ph = 520, 736
    p = Image.new("RGB", (pw, ph), (255, 255, 255))
    d = ImageDraw.Draw(p)
    d.rectangle((24, 24, pw - 24, 76), fill=BLUSH)
    tracked(d, (44, 38), "30-DAY WALL CHART", sans(20, 800), BRICK, 3)
    for k in range(30):
        r, c = divmod(k, 5)
        x, y = 44 + c * 88, 104 + r * 102
        done = k < 9
        d.rounded_rectangle((x, y, x + 76, y + 88), radius=8,
                            fill=(196, 150, 140) if done else (255, 255, 255), outline=(190, 150, 140), width=2)
        d.text((x + 8, y + 6), str(k + 1), font=sans(16, 700), fill=(255, 255, 255) if done else INK)
        if done:
            d.line((x + 24, y + 52, x + 36, y + 64), fill=(255, 255, 255), width=5)
            d.line((x + 36, y + 64, x + 58, y + 36), fill=(255, 255, 255), width=5)
    return p


def place(im, page, cx, cy, ang):
    fr = Image.new("RGB", (page.width + 2, page.height + 2), (222, 210, 202))
    fr.paste(page, (1, 1))
    sh = Image.new("RGBA", (fr.width + 80, fr.height + 80), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((40, 56, fr.width + 40, fr.height + 56), fill=(70, 35, 20, 60))
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    sh.paste(fr, (40, 40))
    sh = sh.rotate(ang, resample=Image.BICUBIC, expand=True)
    im.paste(sh, (int(cx - sh.width / 2), int(cy - sh.height / 2)), sh)


def cta(s, n, total):
    im = Image.new("RGB", (W, H), CREAM)
    sc = 0.74
    wc, kp = wall_chart(), kit_page(*s["page"])
    wc = wc.resize((int(wc.width * sc), int(wc.height * sc)), Image.LANCZOS)
    kp = kp.resize((int(kp.width * sc), int(kp.height * sc)), Image.LANCZOS)
    place(im, wc, W / 2 - 150, 640, 6)
    place(im, kp, W / 2 + 125, 632, -4)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 300), fill=CREAM)
    tracked(d, (72, 92), s["kicker"], sans(26, 700), BRICK, 4)
    text_block(d, (68, 136), s["title"], serif(64, 620), INK, W - 140, 1.06)
    d.rectangle((0, 968, W, H), fill=CREAM)
    y = 990
    for b in s["bullets"]:
        d.text((72, y), "✓", font=sans(32, 700), fill=BRICK)
        d.text((118, y), b, font=sans(32, 500), fill=INK)
        y += 46
    y += 20
    f = sans(34, 700)
    t = s["cta"]
    w = d.textlength(t, font=f)
    d.rounded_rectangle(((W - w) / 2 - 44, y, (W + w) / 2 + 44, y + 86), radius=44, fill=BRICK)
    d.text(((W - w) / 2, y + 22), t, font=f, fill=CREAM)
    footer(d, n, total)
    return im, d


KIND = {"cover": cover, "card": card, "cta": cta}



def render(slides, outdir, prefix):
    """slides: list of slide dicts whose "photo" is a local path. Returns the saved paths."""
    ensure_fonts()
    os.makedirs(outdir, exist_ok=True)
    paths = []
    for i, s in enumerate(slides, 1):
        im, _ = KIND[s["kind"]](s, i, len(slides))
        p = f"{outdir}/{prefix}_{i:02d}.jpg"
        im.save(p, quality=92)
        paths.append(p)
    return paths
