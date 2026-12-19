"""Cover image (thumbnail) for a video: big posed characters over a blurred frame of the video, a bold title.

    python make_video.py cover <name>            -> bounce/clips/<name>/cover.png (1080x1920, for Shorts/TikTok/Reels)
                                                    + cover_instagram.png (title and characters inside the middle
                                                    3:4, so the Instagram profile grid doesn't cut them off)
    python make_video.py cover <name> --redo     re-draw the characters too (after changing them in cover.json)

Reads bounce/clips/<name>/cover.json. If it is missing, a starter one is written from plan.json (the first two cast
members, the video's name as the title): edit it and run again.

cover.json
{
  "title": ["NORA'S", "SECRET"],          1-3 lines, top to bottom. The LAST line is the big yellow one.
  "badge": "PART 2",                       optional red tag under the title ("" = none)
  "background": {"video": "out.mp4", "at": 12.5},   a moment of this clip's video (or "clip": "other_clip")
  "characters": [                          drawn back to front (the last one is in front)
    {"avatar": "jax", "face": "evil", "pose": "arms_crossed", "x": 900, "bottom": 1560, "height": 780, "yaw": 15},
    {"avatar": "nora", "face": "scream", "pose": "both_arms_up", "x": 560, "bottom": 1660, "height": 1000,
     "sunk": 0.3},                         sunk: this much of the body is below ground, in a crater
    {"avatar": "red", "face": "shock", "pose": "hands_on_face", "x": 190, "bottom": 1930, "height": 820, "yaw": -20}
  ]
}
x / bottom: where the character's middle / feet go on the 1080x1920 picture. Faces: assets/generated/faces.
Poses: bounce/moves/act.py POSES (rest, point, wave, shrug, both_arms_up, hands_on_head, hands_on_face, cover,
arms_crossed, hips, facepalm, think, flex_r, ...).

Tips for a cover that gets clicks: one big emotion (a shocked or screaming face), the story's rule happening (a crater,
a creature), 2-4 words of title, faces never covered by the title or by each other.
"""
import argparse
import hashlib
import json
import math
import os
import random
import subprocess
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.dirname(HERE)
ROOT = os.path.dirname(B)
sys.path.insert(0, HERE)
FONT = os.path.join(ROOT, "assets", "fonts", "Montserrat-900.ttf")
W, H = 1080, 1920
IG_SCALE = 0.72        # Instagram cover: everything inside the middle 3:4 that the profile grid shows
YELLOW, WHITE, RED = (255, 214, 0, 255), (255, 255, 255, 255), (230, 30, 40)


# ------------------------------------------------------------------ starter cover.json

def starter(clip):
    plan = json.load(open(os.path.join(clip, "plan.json"), encoding="utf8"))
    cast = list(plan.get("cast", {}).values()) or ["red"]
    words = os.path.basename(clip).replace("_", " ").upper().split()
    title = [" ".join(words[:-1]), words[-1]] if len(words) > 1 else words
    chars = []
    if len(cast) > 1:
        chars.append(dict(avatar=cast[1], face="shock", pose="hands_on_head", x=800, bottom=1880, height=980, yaw=15))
    chars.append(dict(avatar=cast[0], face="scream", pose="both_arms_up", x=330, bottom=1700, height=1000, sunk=0.3))
    return dict(title=title, badge="", background=dict(video="out.mp4", at=1.0), characters=chars)


# ------------------------------------------------------------------ characters (drawn by Blender, cached)

def render_characters(clip, chars, redo=False):
    import thumb
    out = os.path.join(clip, "cover_chars")
    os.makedirs(out, exist_ok=True)
    specs, paths = {}, []
    for c in chars:
        key = json.dumps({k: c.get(k) for k in ("avatar", "face", "pose", "yaw")}, sort_keys=True)
        name = "c_" + hashlib.md5(key.encode()).hexdigest()[:10]
        p = os.path.join(out, name + "_full.png")
        paths.append(p)
        if redo or not os.path.exists(p):
            specs[name] = dict(avatar=c["avatar"], face=c.get("face", "neutral"), pose=c.get("pose", "rest"),
                               yaw=c.get("yaw", 0))
    if specs:
        print("drawing %d character(s) for the cover (a few minutes)..." % len(specs))
        thumb.OUT = out
        st, order = thumb.bake(specs)
        thumb.run_blender(dict(mode="render", chars=st, joint_order=order, out=out, res=1800, samples=24,
                               engine="eevee"))
    return paths


# ------------------------------------------------------------------ drawing helpers

def background(clip, bg):
    src = os.path.join(os.path.dirname(clip), bg["clip"]) if bg.get("clip") else clip
    video = os.path.join(src, bg.get("video", "out.mp4"))
    if not os.path.exists(video):
        sys.exit("no video at %s yet: render it first (preview or final), or point background at another clip" % video)
    frame = os.path.join(clip, "cover_bg.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(bg.get("at", 1.0)), "-i", video, "-frames:v", "1",
                    frame], check=True)
    im = Image.open(frame).convert("RGB").resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(10))
    im = ImageEnhance.Color(im).enhance(1.25)
    v = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(v)
    for i in range(60):
        d.ellipse((-300 + i * 8, -200 + i * 10, W + 300 - i * 8, H + 200 - i * 10), fill=int(i * 4.2))
    v = v.filter(ImageFilter.GaussianBlur(60))
    return Image.composite(im, Image.new("RGB", (W, H), (10, 10, 30)), v).convert("RGBA")


def cutout(path, height):
    im = Image.open(path)
    im = im.crop(im.getbbox())
    return im.resize((max(1, int(im.width * height / im.height)), height), Image.LANCZOS)


def paste(canvas, im, cx, bottom):
    x, y = int(cx - im.width / 2), int(bottom - im.height)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.putalpha(im.split()[-1].point(lambda v: 150 if v > 10 else 0))
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)), (x + 14, y + 18))
    canvas.alpha_composite(im, (x, y))


def crater(canvas, cx, cy, rx, ry, front, seed=3):
    """front=False: the hole and its back rim; front=True: the front rim chunks, drawn over the body."""
    rnd = random.Random(seed)
    d = ImageDraw.Draw(canvas)
    if not front:
        d.ellipse((cx - rx - 30, cy - ry - 14, cx + rx + 30, cy + ry + 22), fill=(120, 112, 104, 255))
        d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=(26, 20, 18, 255))
    for k in range(10):
        a = math.pi * (0.05 + 0.9 * k / 9.0) + (0 if front else math.pi)
        px, py = cx + math.cos(a) * (rx + 10), cy + math.sin(a) * (ry + 8)
        w, h = rnd.randint(80, 130), rnd.randint(40, 62)
        col = rnd.choice([(126, 98, 78), (104, 80, 64), (146, 116, 92)])
        ch = Image.new("RGBA", (w + 20, h + 20))
        cd = ImageDraw.Draw(ch)
        cd.rectangle((10, 10, 10 + w, 10 + h), fill=col + (255,), outline=(40, 30, 24, 255), width=4)
        cd.rectangle((10, 10, 10 + w, 18), fill=tuple(min(255, c + 30) for c in col) + (255,))
        ch = ch.rotate(rnd.randint(-35, 35), expand=True, resample=Image.BICUBIC)
        canvas.alpha_composite(ch, (int(px - ch.width / 2), int(py - ch.height / 2)))


def text_line(canvas, s, cy, size, fill, stroke=16):
    f = ImageFont.truetype(FONT, size)
    d = ImageDraw.Draw(canvas)
    while d.textlength(s, font=f) > W - 80 and size > 40:
        size -= 6
        f = ImageFont.truetype(FONT, size)
    layer = Image.new("RGBA", (W, size + 120 + stroke * 2), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    x = (W - ld.textlength(s, font=f)) / 2
    ld.text((x + 10, 54), s, font=f, fill=(0, 0, 0, 170), stroke_width=stroke, stroke_fill=(0, 0, 0, 170))
    ld.text((x, 40), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
    canvas.alpha_composite(layer, (0, int(cy - layer.height / 2)))
    return size


def badge(canvas, s, cx, cy):
    f = ImageFont.truetype(FONT, 86)
    tw = ImageDraw.Draw(canvas).textlength(s, font=f)
    b = Image.new("RGBA", (int(tw + 90), 150), (0, 0, 0, 0))
    bd = ImageDraw.Draw(b)
    bd.rounded_rectangle((6, 6, b.width - 6, 144), 34, fill=RED + (255,), outline=(0, 0, 0, 255), width=10)
    bd.text((45, 18), s, font=f, fill=WHITE)
    b = b.rotate(-6, expand=True, resample=Image.BICUBIC)
    canvas.alpha_composite(b, (int(cx - b.width / 2), int(cy - b.height / 2)))


# ------------------------------------------------------------------ main

def make(clip, redo=False):
    cj = os.path.join(clip, "cover.json")
    if not os.path.exists(cj):
        json.dump(starter(clip), open(cj, "w", encoding="utf8"), indent=1)
        print("wrote a starter", cj, "(edit the title, characters and background moment, then run again)")
    cfg = json.load(open(cj, encoding="utf8"))
    bg = background(clip, cfg.get("background", {}))
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))           # title + characters, laid over bg below
    paths = render_characters(clip, cfg["characters"], redo)
    for c, p in zip(cfg["characters"], paths):
        im = cutout(p, int(c.get("height", 1000)))
        x, bottom = c.get("x", 540), c.get("bottom", 1800)
        if c.get("sunk"):
            im = im.crop((0, 0, im.width, int(im.height * (1 - c["sunk"]))))
            rx = int(im.width * 0.36)
            crater(canvas, x, bottom, rx, 70, front=False)
            paste(canvas, im, x, bottom + 8)
            crater(canvas, x, bottom, rx, 70, front=True)
        else:
            paste(canvas, im, x, bottom)
    lines = cfg.get("title", [])
    y = 230
    for k, s in enumerate(lines):
        big = k == len(lines) - 1
        small = (not big) and len(s) > 10
        size = 270 if big else (120 if small else 230)
        size = text_line(canvas, s, y + (size - 230) * 0.4, size, YELLOW if big else WHITE, 16 if size > 150 else 12)
        y += int(size * 0.92) + 10
    if cfg.get("badge"):
        badge(canvas, cfg["badge"], 820, y + 60)
    out = os.path.join(clip, "cover.png")
    full = bg.copy()
    full.alpha_composite(canvas)
    full.convert("RGB").save(out)
    print("cover ->", out)
    # Instagram: the profile grid shows only the middle 3:4 (1080x1440, y 240..1680) of a Reel's cover, so the
    # same picture with the title and characters shrunk into that middle part
    ig = bg.copy()
    small = canvas.resize((int(W * IG_SCALE), int(H * IG_SCALE)), Image.LANCZOS)
    ig.alpha_composite(small, ((W - small.width) // 2, (H - small.height) // 2))
    out_ig = os.path.join(clip, "cover_instagram.png")
    ig.convert("RGB").save(out_ig)
    print("instagram cover ->", out_ig)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("clip")
    ap.add_argument("--redo", action="store_true")
    a = ap.parse_args()
    make(os.path.abspath(a.clip), a.redo)
