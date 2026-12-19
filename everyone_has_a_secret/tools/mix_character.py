"""Build a new classic character by mixing parts of the bundled ones. No Roblox install needed.

The town engine's own `new_character.py` rebuilds clothing from Roblox's files, so it needs Roblox installed.
This tool skips that: every bundled character already has a finished body texture (body.png) in the same R6
layout, so we copy the shirt area from one character, the pants area from another, recolour the skin, and copy
the hair/hats from a third. The result is a normal folder in assets/avatars_classic/<name>/ that the engine
renders like any other character.

    python mix_character.py <engine folder> hana --like nora --shirt-from zoe --hair-from tess --skin "#E0AC86"
"""
import argparse
import json
import os
import shutil

import numpy as np
from PIL import Image, ImageDraw

TOP = ("Torso", "Left Arm", "Right Arm")
LEGS = ("Left Leg", "Right Leg")
PARTS = ("head", "torso", "left_arm", "right_arm", "left_leg", "right_leg")


def hex_rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float32)


def part_mask(avatar, parts, size):
    """Pixels of the body atlas that the given parts' UVs cover."""
    w, h = size
    m = Image.new("L", size, 0)
    d = ImageDraw.Draw(m)
    for pn in parts:
        p = avatar["parts"][pn]
        uv = p["uvs"]
        for f in p["faces"]:
            d.polygon([(uv[i][0] * w, uv[i][1] * h) for i in f], fill=255)
    return np.array(m.filter(__import__("PIL.ImageFilter", fromlist=["x"]).MaxFilter(31))) > 0


def recolour_skin(img, old_hex, new_hex, tol=26):
    """Swap the flat body colour (where the clothes leave skin showing) for the new skin colour."""
    a = np.asarray(img).astype(np.float32)
    old, new = hex_rgb(old_hex), hex_rgb(new_hex)
    dist = np.abs(a[..., :3] - old).max(axis=-1)
    hit = dist < tol
    a[..., :3][hit] = np.clip(a[..., :3][hit] - old + new, 0, 255)
    return Image.fromarray(a.astype(np.uint8), img.mode)


def spec_skin(engine, name):
    s = json.load(open(os.path.join(engine, "avatars_classic", name + ".json"), encoding="utf8"))
    return s["body_colors"]["torso"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("engine", help="the town-story-engine folder")
    ap.add_argument("name")
    ap.add_argument("--like", required=True, help="start from this character (body shape, head, face)")
    ap.add_argument("--shirt-from")
    ap.add_argument("--pants-from")
    ap.add_argument("--hair-from")
    ap.add_argument("--skin", help='new skin colour like "#E0AC86"')
    ap.add_argument("--height", type=float)
    ap.add_argument("--role", default="")
    a = ap.parse_args()

    src = os.path.join(a.engine, "assets", "avatars_classic")
    base_dir = os.path.join(src, a.like)
    out = os.path.join(src, a.name)
    os.makedirs(out, exist_ok=True)
    av = json.load(open(os.path.join(base_dir, "avatar.json")))
    skin = a.skin or spec_skin(a.engine, a.like)

    def body_of(who):
        img = Image.open(os.path.join(src, who, "body.png")).convert("RGBA")
        return recolour_skin(img, spec_skin(a.engine, who), skin)

    body = body_of(a.like)
    for who, parts in ((a.shirt_from, TOP), (a.pants_from, LEGS)):
        if who:
            donor = body_of(who)
            mask = part_mask(av, parts, body.size)
            b = np.asarray(body).copy()
            b[mask] = np.asarray(donor)[mask]
            body = Image.fromarray(b, "RGBA")
    body.save(os.path.join(out, "body.png"))
    shutil.copy(os.path.join(base_dir, "face.png"), os.path.join(out, "face.png"))

    av["name"] = a.name
    av["parts"]["Head"]["color"] = (hex_rgb(skin) / 255.0).tolist()
    if a.height:
        av["height"] = a.height
    if a.hair_from:
        hav = json.load(open(os.path.join(src, a.hair_from, "avatar.json")))
        for f in os.listdir(out):
            if f.startswith("acc_"):
                os.remove(os.path.join(out, f))
        av["accessories"] = hav["accessories"]
        for acc in hav["accessories"]:
            if acc.get("texture"):
                shutil.copy(os.path.join(src, a.hair_from, acc["texture"]), os.path.join(out, acc["texture"]))
    else:
        for acc in av["accessories"]:
            if acc.get("texture"):
                shutil.copy(os.path.join(base_dir, acc["texture"]), os.path.join(out, acc["texture"]))
    json.dump(av, open(os.path.join(out, "avatar.json"), "w"))

    # the recipe, next to the others, so `python make_video.py cast` lists the new character
    spec = json.load(open(os.path.join(a.engine, "avatars_classic", a.like + ".json"), encoding="utf8"))
    spec.update(name=a.name, role=a.role or spec.get("role", ""), height=av.get("height", 1.0),
                body_colors={p: skin for p in PARTS}, mixed_from=dict(like=a.like, shirt=a.shirt_from,
                                                                     pants=a.pants_from, hair=a.hair_from))
    json.dump(spec, open(os.path.join(a.engine, "avatars_classic", a.name + ".json"), "w", encoding="utf8"),
              indent=2)
    print("made %s -> %s" % (a.name, out))


if __name__ == "__main__":
    main()
