#!/usr/bin/env python3
"""Build a narrated story reel (1080x1920, H.264 + AAC) for one part of a series.

Usage:
  make_story_reel.py <series.json> <part> <narration.mp3|-> <music.m4a> <out.mp4>

Story-first format (see instagram/PLAYBOOK.md):
  - each segment shows one book illustration with a slow zoom; segments cross-fade
  - the on-screen hook sits at the top for the first ~4.5 s, readable with the sound off
  - "PART N" label stays in the top-left corner the whole time
  - burned-in captions (a few words at a time) follow the narration
  - narration on top, music quietly underneath
Segment timing comes from the pauses in the narration (silencedetect), snapped to a
character-count estimate. Pass "-" as narration to render a silent preview with estimated timing.
"""
import json, os, re, subprocess, sys, textwrap
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
XFADE = 0.45
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "fonts", "Inter-ExtraBold.otf")


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True).stdout.strip()
    return float(out)


def silences(path):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "silencedetect=noise=-38dB:d=0.22", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    return list(zip(starts, ends))


def segment_times(texts, total, sil):
    """Return [(start, end)] speech span per segment."""
    weights = [len(t) + 12 for t in texts]
    cum, acc = [], 0
    for w in weights:
        acc += w
        cum.append(acc / sum(weights) * total)
    bounds, used = [0.0], set()
    for est in cum[:-1]:
        best = None
        for i, (s, e) in enumerate(sil):
            mid = (s + e) / 2
            if i in used or mid <= bounds[-1] + 1.0:
                continue
            if abs(mid - est) <= 2.5 and (best is None or abs(mid - est) < abs(best[1] - est)):
                best = (i, mid)
        if best:
            used.add(best[0]); bounds.append(best[1])
        else:
            bounds.append(max(est, bounds[-1] + 1.0))
    bounds.append(total)
    return [(bounds[i], bounds[i + 1]) for i in range(len(texts))]


def fit_image(path):
    """Blurred cover background + full-width illustration, returned at 1.12x for zoom room."""
    im = Image.open(path).convert("RGB")
    bg = im.copy()
    s = max(W / bg.width, H / bg.height)
    bg = bg.resize((int(bg.width * s) + 1, int(bg.height * s) + 1))
    bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
    bg = bg.filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(v * 0.72))
    s = W / im.width
    fg = im.resize((W, int(im.height * s)))
    if fg.height > H:
        fg = fg.crop((0, (fg.height - H) // 2, W, (fg.height - H) // 2 + H))
    bg.paste(fg, (0, (H - fg.height) // 2))
    return bg


def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def caption_chunks(text, start, end, size=5):
    words = text.split()
    chunks = [" ".join(words[i:i + size]) for i in range(0, len(words), size)]
    if len(chunks) > 1 and len(chunks[-1].split()) <= 2:
        chunks[-2] += " " + chunks.pop()
    total = sum(len(c) + 3 for c in chunks)
    t, out = start, []
    for c in chunks:
        d = (end - start) * (len(c) + 3) / total
        out.append((t, t + d, c)); t += d
    return out


def render_overlay(hook, label, cap):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    if label:
        f = ImageFont.truetype(FONT, 40)
        tw = d.textlength(label, font=f)
        d.rounded_rectangle([48, 70, 48 + tw + 44, 70 + 66], radius=33, fill=(255, 196, 64, 235))
        d.text((70, 80), label, font=f, fill=(40, 22, 8, 255))
    if hook:
        f = ImageFont.truetype(FONT, 70)
        lines = wrap(d, hook, f, W - 170)
        lh = 84; y0 = 200
        widest = max(d.textlength(l, font=f) for l in lines)
        d.rounded_rectangle([(W - widest) / 2 - 30, y0 - 26, (W + widest) / 2 + 30, y0 + lh * len(lines) + 14],
                            radius=30, fill=(30, 18, 10, 215))
        for i, l in enumerate(lines):
            d.text(((W - d.textlength(l, font=f)) / 2, y0 + i * lh), l, font=f, fill=(255, 248, 238, 255))
    if cap:
        f = ImageFont.truetype(FONT, 64)
        lines = wrap(d, cap, f, W - 160)
        lh = 80; y0 = 1560 - (len(lines) - 1) * lh // 2
        for i, l in enumerate(lines):
            x = (W - d.textlength(l, font=f)) / 2
            d.text((x, y0 + i * lh), l, font=f, fill=(255, 255, 255, 255), stroke_width=7, stroke_fill=(0, 0, 0, 255))
    return ov


def probe_wh(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                          "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip()
    w, h = out.split(",")[:2]
    return int(w), int(h)


def build_clip_background(clip_paths, end_t, out):
    """Animated clips in a 4:5 window over a blurred copy, each stretched to an equal slot, cross-faded.
    Landscape clips pan slowly left to right inside the window. Clip audio is dropped."""
    n = len(clip_paths)
    slot = (end_t + XFADE * (n - 1)) / n
    ins, filt = [], ""
    for i, p in enumerate(clip_paths):
        ins += ["-i", p]
        src = duration(p)
        speed = src / slot
        cw, ch = probe_wh(p)
        head = f"[{i}:v]setpts=PTS/{speed:.4f},fps={FPS},trim=0:{slot:.3f},setpts=PTS-STARTPTS"
        if cw > ch:
            # wide clip: 4:5 window panning left to right, over a blurred copy
            wh = f"{int(ch * 4 / 5)}:{ch}"
            x = f"(iw-{int(ch * 4 / 5)})*(0.15+0.55*t/{slot:.3f})"
            filt += (f"{head},split[a{i}][b{i}];"
                     f"[a{i}]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:2,eq=brightness=-0.2[bg{i}];"
                     f"[b{i}]crop={wh}:x='{x}':y=(ih-oh)/2,scale={W}:1350[fg{i}];"
                     f"[bg{i}][fg{i}]overlay=0:285,setsar=1,format=yuv420p[s{i}];")
        else:
            # tall clip: fill the 9:16 frame, keeping the left third (where the character sits) in view
            filt += (f"{head},scale=-2:{H},crop={W}:{H}:x='(iw-{W})*0.25':y=0,setsar=1,format=yuv420p[s{i}];")
    prev, off = "s0", slot - XFADE
    for i in range(1, n):
        filt += f"[{prev}][s{i}]xfade=transition=fade:duration={XFADE}:offset={off:.3f}[x{i}];"
        prev = f"x{i}"; off += slot - XFADE
    filt += f"[{prev}]null[v]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", filt, "-map", "[v]", "-an",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-t", f"{end_t:.3f}", out], check=True)


def main():
    series_path, part_no, narration, music, out = sys.argv[1:6]
    series = json.load(open(series_path))
    part = next(p for p in series["parts"] if p["part"] == int(part_no))
    art = os.path.join(os.path.dirname(os.path.abspath(series_path)), "art")
    segs = part["segments"]
    texts = [s["text"] for s in segs]
    if narration == "-":
        total = sum(len(t) for t in texts) / 15.0 + 0.7 * len(texts)
        sil = []
    else:
        total = duration(narration); sil = silences(narration)
    lead, tail = 0.3, 1.2
    spans = segment_times(texts, total, sil)
    spans = [(a + lead, b + lead) for a, b in spans]
    end_t = total + lead + tail
    caps = []
    for (a, b), t in zip(spans, texts):
        caps += caption_chunks(t, a + 0.05, b - 0.15)
    clips = part.get("clips")
    bgpipe = None
    if clips:
        anim = os.path.join(os.path.dirname(os.path.abspath(series_path)), "anim")
        bgfile = out + ".bg.mp4"
        build_clip_background([os.path.join(anim, c) for c in clips], end_t, bgfile)
        bgpipe = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", bgfile, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                                  stdout=subprocess.PIPE)
        imgs = []
    else:
        imgs = [fit_image(os.path.join(art, s["img"])) for s in segs]
    vis = [(0.0 if i == 0 else spans[i][0], end_t if i == len(spans) - 1 else spans[i][1]) for i in range(len(spans))]
    label = f"PART {part['part']}"
    hook_until = 4.5

    tmpv = out + ".video.mp4"
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                            "-pix_fmt", "yuv420p", tmpv], stdin=subprocess.PIPE)
    ov_cache = {}
    nframes = int(end_t * FPS)
    for fi in range(nframes):
        t = fi / FPS
        idx = max(i for i in range(len(vis)) if vis[i][0] <= t + 1e-6)

        def frame_of(i):
            a, b = vis[i]
            p = min(max((t - a) / max(b - a, 0.1), 0), 1)
            z = 1.0 + 0.08 * p
            cw, ch = int(W / z), int(H / z)
            x, y = (W - cw) // 2, (H - ch) // 2
            return imgs[i].crop((x, y, x + cw, y + ch)).resize((W, H), Image.BILINEAR)

        if bgpipe:
            raw = bgpipe.stdout.read(W * H * 3)
            if len(raw) < W * H * 3:
                raw = last_raw
            last_raw = raw
            fr = Image.frombytes("RGB", (W, H), raw)
        else:
            fr = frame_of(idx)
        if not bgpipe and idx > 0 and t - vis[idx][0] < XFADE:
            prev = frame_of(idx - 1)
            fr = Image.blend(prev, fr, (t - vis[idx][0]) / XFADE)
        cap = next((c for a, b, c in caps if a <= t < b), None)
        hook = part["hook"] if t < hook_until else None
        key = (hook, cap)
        if key not in ov_cache:
            ov_cache[key] = render_overlay(hook, label, cap)
        fr = fr.convert("RGBA"); fr.alpha_composite(ov_cache[key])
        enc.stdin.write(fr.convert("RGB").tobytes())
    enc.stdin.close(); enc.wait()
    if bgpipe:
        bgpipe.stdout.close(); bgpipe.wait(); os.remove(bgfile)

    fade_st = max(end_t - 2.0, 0)
    if narration == "-":
        ins = ["-stream_loop", "-1", "-i", music]
        filt = f"[1:a]volume=0.5,atrim=0:{end_t:.2f},afade=t=out:st={fade_st:.2f}:d=2[a]"
    else:
        ins = ["-i", narration, "-stream_loop", "-1", "-i", music]
        filt = (f"[1:a]adelay={int(lead*1000)}|{int(lead*1000)},apad=pad_dur={tail+1}[v];"
                f"[2:a]volume=0.14,atrim=0:{end_t:.2f},afade=t=out:st={fade_st:.2f}:d=2[m];"
                f"[v][m]amix=inputs=2:duration=longest:normalize=0,atrim=0:{end_t:.2f}[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmpv] + ins +
                   ["-filter_complex", filt, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "44100",
                    "-movflags", "+faststart", "-t", f"{end_t:.2f}", out], check=True)
    os.remove(tmpv)
    print(json.dumps({"out": out, "seconds": round(end_t, 2), "segments": [[round(a, 2), round(b, 2)] for a, b in spans]}))


if __name__ == "__main__":
    main()
