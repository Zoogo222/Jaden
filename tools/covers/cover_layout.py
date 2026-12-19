import sys, random, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
SC = "/tmp/claude-0/s/453182484413/scratchpad/"
T = SC + "thumbs/"
FONT = "/home/user/Jaden/assets/fonts/Montserrat-900.ttf"
W, H = 1080, 1920

def bg_from(video, sec):
    p = SC + "bgframe.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(sec), "-i", video, "-frames:v", "1", p], check=True)
    im = Image.open(p).convert("RGB").resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(10))
    im = ImageEnhance.Color(im).enhance(1.25)
    # vignette
    v = Image.new("L", (W, H), 0); d = ImageDraw.Draw(v)
    for i in range(60):
        d.ellipse((-300 + i * 8, -200 + i * 10, W + 300 - i * 8, H + 200 - i * 10), fill=int(i * 4.2))
    v = v.filter(ImageFilter.GaussianBlur(60))
    dark = Image.new("RGB", (W, H), (10, 10, 30))
    return Image.composite(im, dark, v).convert("RGBA")

def cut(name, height):
    im = Image.open(T + name + "_full.png"); im = im.crop(im.getbbox())
    return im.resize((int(im.width * height / im.height), height), Image.LANCZOS)

def shadow(im, r=18, a=150):
    s = Image.new("RGBA", im.size, (0, 0, 0, 0)); al = im.split()[-1].point(lambda v: a if v > 10 else 0)
    s.putalpha(al); return s.filter(ImageFilter.GaussianBlur(r))

def paste(canvas, im, cx, bottom):
    x, y = int(cx - im.width / 2), int(bottom - im.height)
    sh = shadow(im); canvas.alpha_composite(sh, (x + 14, y + 18)); canvas.alpha_composite(im, (x, y))

def crater(canvas, cx, cy, rx, ry, front=False, seed=3):
    """front=False: back half (hole + back rim); front=True: front rim chunks drawn over the body."""
    rnd = random.Random(seed); d = ImageDraw.Draw(canvas)
    if not front:
        d.ellipse((cx - rx - 30, cy - ry - 14, cx + rx + 30, cy + ry + 22), fill=(120, 112, 104, 255))
        d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=(26, 20, 18, 255))
    import math
    for k in range(10):
        a = math.pi * (0.05 + 0.9 * k / 9.0) if front else math.pi + math.pi * (0.05 + 0.9 * k / 9.0)
        px, py = cx + math.cos(a) * (rx + 10), cy + math.sin(a) * (ry + 8)
        w, h = rnd.randint(80, 130), rnd.randint(40, 62)
        rot = rnd.randint(-35, 35)
        ch = Image.new("RGBA", (w + 20, h + 20)); cd = ImageDraw.Draw(ch)
        col = rnd.choice([(126, 98, 78), (104, 80, 64), (146, 116, 92)])
        cd.rectangle((10, 10, 10 + w, 10 + h), fill=col + (255,), outline=(40, 30, 24, 255), width=4)
        cd.rectangle((10, 10, 10 + w, 18), fill=tuple(min(255, c + 30) for c in col) + (255,))
        ch = ch.rotate(rot, expand=True, resample=Image.BICUBIC)
        canvas.alpha_composite(ch, (int(px - ch.width / 2), int(py - ch.height / 2)))

def sunk(canvas, name, height, cx, ground_y, depth_frac):
    """character standing in a crater, cut off at ground_y (depth_frac of their height below ground)."""
    im = cut(name, height)
    keep = int(im.height * (1 - depth_frac))
    im = im.crop((0, 0, im.width, keep))
    crater(canvas, cx, ground_y, int(im.width * 0.36), 70, front=False)
    paste(canvas, im, cx, ground_y + 8)
    crater(canvas, cx, ground_y, int(im.width * 0.36), 70, front=True)

def text(canvas, s, cy, size, fill, stroke=16, rot=0):
    f = ImageFont.truetype(FONT, size)
    l = Image.new("RGBA", (W + 400, size + 120 + stroke * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(l)
    tw = d.textlength(s, font=f)
    while tw > W - 80:
        size -= 6; f = ImageFont.truetype(FONT, size); tw = d.textlength(s, font=f)
    x = (l.width - tw) / 2
    d.text((x + 10, 40 + 14), s, font=f, fill=(0, 0, 0, 170), stroke_width=stroke, stroke_fill=(0, 0, 0, 170))
    d.text((x, 40), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
    if rot: l = l.rotate(rot, expand=True, resample=Image.BICUBIC)
    canvas.alpha_composite(l, (int(W / 2 - l.width / 2), int(cy - l.height / 2)))

def badge(canvas, s, cx, cy, color=(230, 30, 40)):
    f = ImageFont.truetype(FONT, 86); d = ImageDraw.Draw(canvas); tw = d.textlength(s, font=f)
    b = Image.new("RGBA", (int(tw + 90), 150), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
    bd.rounded_rectangle((6, 6, b.width - 6, 144), 34, fill=color + (255,), outline=(0, 0, 0, 255), width=10)
    bd.text((45, 18), s, font=f, fill=(255, 255, 255, 255))
    b = b.rotate(-6, expand=True, resample=Image.BICUBIC)
    canvas.alpha_composite(b, (int(cx - b.width / 2), int(cy - b.height / 2)))

which = sys.argv[1]
if which == "p2":
    c = bg_from("/home/user/Jaden/bounce/clips/everyone_has_a_secret/out.mp4", 42.9)
    paste(c, cut("p2_jax", 780), 900, 1560)
    sunk(c, "p2_nora", 1000, 560, 1660, 0.30)
    paste(c, cut("p2_leo", 820), 190, 1930)
    text(c, "NORA'S", 250, 230, (255, 255, 255, 255))
    text(c, "SECRET", 470, 260, (255, 214, 0, 255))
    badge(c, "PART 2", 820, 640)
    c.convert("RGB").save(SC + "cover_part2.png")
else:
    c = bg_from("/home/user/Jaden/bounce/clips/everyone_has_a_secret/out.mp4", 42.9)
    paste(c, cut("p1_leo", 1000), 250, 1850)
    sunk(c, "p1_mayor", 1250, 690, 1650, 0.45)
    text(c, "EVERYONE HAS A", 230, 120, (255, 255, 255, 255), stroke=12)
    text(c, "SECRET", 420, 280, (255, 214, 0, 255))
    c.convert("RGB").save(SC + "cover_part1.png")
print("ok", which)
