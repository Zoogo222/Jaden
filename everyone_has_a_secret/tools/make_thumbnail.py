"""Thumbnails for "Everyone Has A SECRET": the real characters, sinking into the ground, big title.

    python make_thumbnail.py <engine folder> <output folder>

Makes thumbnail_vertical.png (1080x1920: Shorts / TikTok / Reels cover) and thumbnail_wide.png (1280x720:
YouTube). Part 2 and 3 covers too.
"""
import math
import os
import random
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw_avatar import draw  # noqa: E402

ENGINE, OUT = sys.argv[1], sys.argv[2]
FONT = os.path.join(ENGINE, "assets", "fonts", "Montserrat-900.ttf")
FRED = os.path.join(ENGINE, "assets", "fonts", "Fredoka-var.ttf")
UP = {"Left Arm": (10, 150), "Right Arm": (10, 150)}
POINT = {"Right Arm": (10, 100)}
REACH = {"Left Arm": (10, 160), "Right Arm": (10, 160)}


def background(w, h, horizon):
    sky = np.zeros((h, w, 3), np.float32)
    top, mid = np.array([38, 18, 74]), np.array([255, 120, 70])
    for y in range(horizon):
        t = (y / horizon) ** 1.4
        sky[y] = top * (1 - t) + mid * t
    img = Image.fromarray(sky.astype(np.uint8))
    g = Image.open(os.path.join(ENGINE, "assets", "textures", "grass_col.jpg")).convert("RGB")
    g = g.resize((w, int(w * g.height / g.width)))
    grass = Image.new("RGB", (w, h - horizon))
    for y in range(0, grass.height, g.height):
        grass.paste(g, (0, y))
    tint = Image.new("RGB", grass.size, (70, 170, 60))
    grass = Image.blend(grass, tint, 0.45)
    shade = Image.linear_gradient("L").resize(grass.size)          # darker toward the bottom edge
    grass = Image.composite(Image.new("RGB", grass.size, (25, 60, 25)), grass, shade.point(lambda v: v * 0.45))
    img.paste(grass, (0, horizon))
    # sun glow behind the title
    glow = Image.new("L", (w, h), 0)
    ImageDraw.Draw(glow).ellipse([w * 0.2, horizon - h * 0.25, w * 0.8, horizon + h * 0.05], fill=200)
    glow = glow.filter(ImageFilter.GaussianBlur(w * 0.08))
    img = Image.composite(Image.new("RGB", (w, h), (255, 214, 120)), img, glow)
    return img.convert("RGBA")


def sunk(canvas, fig, cx, ground, depth, pit_w):
    """Paste fig with its feet `depth` px below `ground`, standing in a dark cracked pit."""
    rnd = random.Random(int(cx))
    d = ImageDraw.Draw(canvas)
    ph = pit_w * 0.28
    # cracks
    for k in range(9):
        a = math.pi * (k / 8.0) + rnd.uniform(-0.2, 0.2)
        x, y = cx, ground
        pts = [(x, y)]
        for s in range(3):
            x += math.cos(a) * pit_w * 0.12 * (1 + s * 0.15) * (1 if k % 2 else -1) + rnd.uniform(-8, 8)
            y += math.sin(a) * ph * 0.35 + rnd.uniform(-6, 6)
            pts.append((x, y))
        d.line(pts, fill=(40, 30, 20, 255), width=max(3, int(pit_w * 0.018)))
    d.ellipse([cx - pit_w / 2, ground - ph / 2, cx + pit_w / 2, ground + ph / 2], fill=(28, 18, 12, 255))
    d.ellipse([cx - pit_w * 0.42, ground - ph * 0.38, cx + pit_w * 0.42, ground + ph * 0.3], fill=(8, 5, 4, 255))
    top = ground + depth - fig.height
    vis = fig.crop((0, 0, fig.width, int(fig.height - depth + ph * 0.05)))
    canvas.alpha_composite(vis, (int(cx - fig.width / 2), int(top)))
    # front lip of the pit over the body, with dirt chunks
    lip = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(lip)
    ld.chord([cx - pit_w / 2, ground - ph / 2, cx + pit_w / 2, ground + ph / 2], 0, 180, fill=(96, 66, 40, 255))
    ld.chord([cx - pit_w / 2, ground - ph / 2 + ph * 0.18, cx + pit_w / 2, ground + ph / 2], 0, 180, fill=(122, 86, 52, 255))
    for k in range(7):
        x = cx + rnd.uniform(-pit_w * 0.55, pit_w * 0.55)
        y = ground + rnd.uniform(-ph * 0.1, ph * 0.6)
        r = rnd.uniform(pit_w * 0.03, pit_w * 0.06)
        ld.polygon([(x - r, y), (x - r * 0.3, y - r), (x + r, y - r * 0.4), (x + r * 0.6, y + r * 0.6)], fill=(110, 78, 48, 255))
    canvas.alpha_composite(lip)


def text(canvas, xy, s, size, fill, stroke=None, anchor="mm", font=FONT, rot=0):
    f = ImageFont.truetype(font, size)
    stroke = stroke or max(4, size // 9)
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    sx, sy = xy
    d.text((sx + size * 0.06, sy + size * 0.08), s, font=f, fill=(0, 0, 0, 150), anchor=anchor,
           stroke_width=stroke, stroke_fill=(0, 0, 0, 150))
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=(12, 8, 20, 255))
    if rot:
        layer = layer.rotate(rot, center=xy, resample=Image.BICUBIC)
    canvas.alpha_composite(layer)


def fit(s, max_w, size, font=FONT):
    while ImageFont.truetype(font, size).getlength(s) > max_w and size > 20:
        size -= 4
    return size


def tag(canvas, xy, s, size, bg, fg=(255, 255, 255, 255), rot=-6):
    f = ImageFont.truetype(FONT, size)
    w = f.getlength(s) + size
    h = size * 1.5
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x, y = xy
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=h * 0.25, fill=bg,
                        outline=(12, 8, 20, 255), width=max(4, size // 10))
    d.text((x, y + size * 0.04), s, font=f, fill=fg, anchor="mm")
    canvas.alpha_composite(layer.rotate(rot, center=xy, resample=Image.BICUBIC))


def vertical(part=1):
    W, H = 1080, 1920
    ground = 1180
    c = background(W, H, 1000)
    if part == 1:
        vex = draw(ENGINE, "vex", face="evil", pose=POINT, yaw=-20, px=820)
        c.alpha_composite(vex, (W - vex.width + 150, ground + 170 - vex.height))
        mom = draw(ENGINE, "june", face="sob", pose=REACH, px=760)
        sunk(c, mom, 215, ground + 40, 430, 360)
        kai = draw(ENGINE, "kai", face="terror", pose=UP, px=1040)
        sunk(c, kai, W / 2 + 20, ground + 250, 430, 560)
        text(c, (W / 2, 175), "EVERYONE HAS", fit("EVERYONE HAS", W - 90, 120), (255, 255, 255, 255))
        text(c, (W / 2, 345), "A SECRET", fit("A SECRET", W - 80, 210), (255, 214, 40, 255), rot=2)
        tag(c, (W - 250, 560), "DON'T TELL", 62, (168, 85, 247, 255), rot=8)
        text(c, (W / 2, 1780), "...AND SECRETS MAKE YOU SINK", fit("...AND SECRETS MAKE YOU SINK", W - 80, 70),
             (255, 255, 255, 255))
    elif part == 2:
        d = ImageDraw.Draw(c)
        hana = draw(ENGINE, "hana", face="pain", pose={"Right Arm": (10, 165), "Left Arm": (10, 165)}, px=620)
        hx, hg, hdep = W / 2, ground + 360, 90
        floaters = [("kai", "joy", 440, (790, 520)), ("june", "scream", 420, (250, 560)), ("vex", "terror", 330, (560, 450))]
        hand = (hx, hg + hdep - hana.height + 30)
        figs = []
        for who, face, px_, (fx, fy) in floaters:
            f = draw(ENGINE, who, face=face, pose=UP, px=px_)
            figs.append((f, fx, fy))
            d.line([hand, (fx, fy + f.height - 12)], fill=(245, 245, 235, 255), width=7)
        for f, fx, fy in figs:
            c.alpha_composite(f, (int(fx - f.width / 2), int(fy)))
        sunk(c, hana, hx, hg, hdep, 330)
        text(c, (W / 2, 175), "THE WHOLE TOWN", fit("THE WHOLE TOWN", W - 90, 120), (255, 255, 255, 255))
        text(c, (W / 2, 345), "IS FLOATING", fit("IS FLOATING", W - 80, 190), (125, 211, 252, 255), rot=-2)
        tag(c, (W / 2, 1780), "PART 2", 90, (239, 68, 68, 255), rot=-4)
    else:
        kai = draw(ENGINE, "kai", face="shock", pose=UP, px=900)
        c.alpha_composite(kai, (int(W / 2 - kai.width / 2), 560))
        d = ImageDraw.Draw(c)
        d.ellipse([W / 2 - 230, ground + 260, W / 2 + 230, ground + 330], fill=(0, 0, 0, 90))
        mayor = draw(ENGINE, "mayor", face="sus", px=760)
        sunk(c, mayor, 200, ground + 300, 560, 420)
        text(c, (W / 2, 175), "THE MAYOR'S", fit("THE MAYOR'S", W - 90, 130), (255, 255, 255, 255))
        text(c, (W / 2, 345), "SECRET", 230, (255, 214, 40, 255), rot=2)
        tag(c, (W / 2, 1780), "PART 3", 90, (239, 68, 68, 255), rot=-4)
    return c.convert("RGB")


def wide():
    W, H = 1280, 720
    ground = 560
    c = background(W, H, 470)
    vex = draw(ENGINE, "vex", face="evil", pose=POINT, yaw=-25, px=520)
    c.alpha_composite(vex, (W - vex.width - 10, ground + 150 - vex.height))
    kai = draw(ENGINE, "kai", face="terror", pose=UP, px=700)
    sunk(c, kai, 820, ground + 140, 330, 400)
    text(c, (345, 220), "EVERYONE", fit("EVERYONE", 610, 120), (255, 255, 255, 255), anchor="mm")
    text(c, (345, 360), "HAS A", 110, (255, 255, 255, 255), anchor="mm")
    text(c, (345, 515), "SECRET", fit("SECRET", 630, 150), (255, 214, 40, 255), anchor="mm", rot=3)
    tag(c, (1080, 110), "DON'T TELL", 46, (168, 85, 247, 255), rot=8)
    return c.convert("RGB")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    vertical(1).save(os.path.join(OUT, "thumbnail_vertical.png"))
    wide().save(os.path.join(OUT, "thumbnail_wide.png"))
    vertical(2).save(os.path.join(OUT, "thumbnail_part2.png"))
    vertical(3).save(os.path.join(OUT, "thumbnail_part3.png"))
    print("thumbnails ->", OUT)
