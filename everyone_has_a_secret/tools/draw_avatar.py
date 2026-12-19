"""Draw a town-story-engine character to a transparent PNG, with no Blender: a small software renderer.

Used for the thumbnail and the cast preview. It reads the same files the engine renders from
(assets/avatars_classic/<name>/avatar.json + body.png + face.png + accessories).

    from draw_avatar import draw
    img = draw(engine, "vex", face="evil", pose={"Right Arm": (100, 0)}, yaw=20, px=900)

pose: part -> (swing forward deg, raise sideways deg). yaw turns the whole body (deg, + = to its left).
"""
import json
import math
import os

import numpy as np
from PIL import Image


def _rot(swing, raise_, yaw=0.0):
    a, b, c = math.radians(swing), math.radians(raise_), math.radians(yaw)
    rx = np.array([[1, 0, 0], [0, math.cos(a), math.sin(a)], [0, -math.sin(a), math.cos(a)]])
    rz = np.array([[math.cos(b), -math.sin(b), 0], [math.sin(b), math.cos(b), 0], [0, 0, 1]])
    ry = np.array([[math.cos(c), 0, math.sin(c)], [0, 1, 0], [-math.sin(c), 0, math.cos(c)]])
    return ry @ rz @ rx


def _tex(path):
    return np.asarray(Image.open(path).convert("RGBA")).astype(np.float32) / 255.0


def _sample(t, u, v):
    h, w = t.shape[:2]
    x = np.clip((u % 1.0) * w, 0, w - 1).astype(int)
    y = np.clip((v % 1.0) * h, 0, h - 1).astype(int)
    return t[y, x]


def draw(engine, name, face=None, pose=None, yaw=0.0, px=1000, light=(-0.45, 0.6, -0.65), outline=True):
    d = os.path.join(engine, "assets", "avatars_classic", name)
    av = json.load(open(os.path.join(d, "avatar.json")))
    body = _tex(os.path.join(d, "body.png"))
    fpath = os.path.join(engine, "assets", "generated", "faces", face + ".png") if face else os.path.join(d, "face.png")
    facet = _tex(fpath)
    pose = pose or {}
    R0 = _rot(0, 0, yaw)

    meshes = []   # (verts world, uvs, faces, shader)
    frames = {}
    for pn, p in av["parts"].items():
        sw, rs = pose.get(pn, (0, 0))
        if pn == "Left Arm":
            rs = -rs
        R = _rot(-sw, rs)
        piv = np.array(p["pivot"], float)
        cen = np.array(p["center"], float)
        frames[pn] = (R, piv, cen)
        V = np.array(p["verts"], float)
        W = (R @ (V + cen - piv).T).T + piv
        W = (R0 @ W.T).T
        if p["texture"] == "body.png" or p["texture"].startswith("limb_"):
            sh = ("tex", body, None)
        else:
            sh = ("head", facet, np.array(p.get("color") or [1, 1, 1], float))
        meshes.append((W, np.array(p["uvs"], float), np.array(p["faces"], int), sh))
    for acc in av["accessories"]:
        R, piv, cen = frames[acc["part"]]
        V = np.array(acc["verts"], float)
        W = (R @ (V + cen - piv).T).T + piv
        W = (R0 @ W.T).T
        t = _tex(os.path.join(d, acc["texture"])) if acc.get("texture") else None
        meshes.append((W, np.array(acc["uvs"], float), np.array(acc["faces"], int),
                       ("acc", t, np.array(acc.get("tint") or [1, 1, 1], float))))

    allv = np.concatenate([m[0] for m in meshes])
    lo, hi = allv.min(0), allv.max(0)
    S = 2  # supersample
    H = px * S
    scale = H / ((hi[1] - lo[1]) * 1.04)
    Wd = int((hi[0] - lo[0]) * scale * 1.04) + 4
    col = np.zeros((H, Wd, 4), np.float32)
    zb = np.full((H, Wd), np.inf, np.float32)
    L = np.array(light, float)
    L /= np.linalg.norm(L)
    cx = (hi[0] + lo[0]) / 2

    for W, UV, F, (kind, tex, tint) in meshes:
        # camera in front of the character (Roblox front = -z), looking toward +z; screen x = -world x
        sx = (-(W[:, 0] - cx)) * scale + Wd / 2
        sy = (hi[1] - W[:, 1]) * scale + H * 0.02
        sz = W[:, 2]
        for f in F:
            i0, i1, i2 = f
            x0, y0, x1, y1, x2, y2 = sx[i0], sy[i0], sx[i1], sy[i1], sx[i2], sy[i2]
            area = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
            if abs(area) < 1e-6:
                continue
            xa, xb = max(int(min(x0, x1, x2)), 0), min(int(max(x0, x1, x2)) + 1, Wd)
            ya, yb = max(int(min(y0, y1, y2)), 0), min(int(max(y0, y1, y2)) + 1, H)
            if xa >= xb or ya >= yb:
                continue
            gx, gy = np.meshgrid(np.arange(xa, xb) + 0.5, np.arange(ya, yb) + 0.5)
            w1 = ((gx - x0) * (y2 - y0) - (x2 - x0) * (gy - y0)) / area
            w2 = ((x1 - x0) * (gy - y0) - (gx - x0) * (y1 - y0)) / area
            w0 = 1 - w1 - w2
            m = (w0 >= -1e-4) & (w1 >= -1e-4) & (w2 >= -1e-4)
            if not m.any():
                continue
            z = w0 * sz[i0] + w1 * sz[i1] + w2 * sz[i2]
            sub = zb[ya:yb, xa:xb]
            m &= z < sub
            if not m.any():
                continue
            n = np.cross(W[i1] - W[i0], W[i2] - W[i0])
            nn = np.linalg.norm(n)
            n = n / nn if nn > 0 else np.array([0, 0, -1.0])
            if n[2] > 0:
                n = -n
            shade = 0.58 + 0.5 * max(0.0, float(np.dot(n, L)))
            u = w0 * UV[i0, 0] + w1 * UV[i1, 0] + w2 * UV[i2, 0]
            v = w0 * UV[i0, 1] + w1 * UV[i1, 1] + w2 * UV[i2, 1]
            if kind == "tex":
                c = _sample(tex, u[m], v[m])[:, :3]
            elif kind == "head":
                t = _sample(tex, u[m], v[m])
                c = tint[None, :] * (1 - t[:, 3:4]) + t[:, :3] * t[:, 3:4]
            else:
                c = (_sample(tex, u[m], v[m])[:, :3] if tex is not None else np.ones((m.sum(), 3))) * tint[None, :]
            blk = col[ya:yb, xa:xb]
            blk[m, :3] = np.clip(c * shade, 0, 1)
            blk[m, 3] = 1.0
            sub[m] = z[m]

    img = Image.fromarray((col * 255).astype(np.uint8), "RGBA")
    if outline:   # thin dark outline, the thumbnail look
        a = img.split()[3]
        from PIL import ImageFilter
        ring = a.filter(ImageFilter.MaxFilter(2 * S * 3 + 1))
        bg = Image.new("RGBA", img.size, (20, 16, 30, 0))
        bg.putalpha(ring)
        bg.alpha_composite(img)
        img = bg
    return img.resize((max(1, Wd // S), px), Image.LANCZOS)


if __name__ == "__main__":
    import sys
    eng, who = sys.argv[1], sys.argv[2]
    draw(eng, who, face=(sys.argv[3] if len(sys.argv) > 3 else None)).save(who + ".png")
