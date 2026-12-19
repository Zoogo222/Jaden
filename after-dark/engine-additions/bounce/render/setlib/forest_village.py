"""forest_village: a little log-cabin village in a clearing deep in a pine forest (saved set; metadata in
forest_village.json). Built for "no one leaves after dark" (2026-12-19).

Actors stand on the dirt village square around the origin. Behind them (-y): two cabins with lit windows and doors
facing the camera, the village bell on its wooden frame (right, x 11 y -13), a stone well (left, x -11 y -13) and a
dirt path (x -4..4) that runs out between the cabins into the dark forest. Left and right: more cabins facing the
square. Behind the camera (+y): two more cabins and the forest again. The whole clearing is ringed by a thick wall of
blocky pines and round trees, so every angle shows forest. Lantern posts around the square glow at dusk and night.
Looks: dusk (default), night, day.
"""
import math

import maze_kit as M
import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane

LOG_COLS = ("#8a5a35", "#9b6a40", "#7a4c2c", "#a0703f")
ROOF_COLS = ("#2f5d3a", "#8c3b2a", "#4a3b2f", "#365a7a")


def _cabin(B, rng, x, y, yaw, s, night):
    """A chunky log cabin. yaw 0/90/180/270; the front door faces local +y (like maze_kit.houses)."""
    w, d, h = 11 * s, 9 * s, 7 * s
    if yaw % 180:
        w, d = d, w
    logc = rng.choice(LOG_COLS)
    body = mat("fv_log_%s" % logc[1:], logc, 0.85)
    dark = mat("fv_logline", "#5a3a22", 0.9)
    roof = mat("fv_roof_%d" % rng.randrange(4), rng.choice(ROOF_COLS), 0.8)
    win = emit_mat("fv_window", "#ffcf73", 3.2 if night else 0.9)
    stone = mat("fv_found", "#7d7f82", 0.9)
    B.box((x, y, 0.5), (w + 0.6, d + 0.6, 1.0), stone)                       # stone foundation
    B.box((x, y, h / 2 + 0.5), (w, d, h), body)
    for k in range(1, int(h / 1.2)):                                          # log lines
        B.box((x, y, 0.5 + k * 1.2), (w + 0.25, d + 0.25, 0.18), dark)
    for cx in (-1, 1):                                                        # corner posts
        for cy in (-1, 1):
            B.box((x + cx * w / 2, y + cy * d / 2, h / 2 + 0.5), (0.9, 0.9, h + 0.2), dark)
    for k in range(4):                                                        # stepped roof
        B.box((x, y, h + 1.1 + k * 1.1), (w + 1.6 - k * (w / 4.5) if not yaw % 180 else w + 1.6,
                                            d + 1.6 - (k * d / 4.5 if yaw % 180 else 0), 1.1), roof)
    # chimney
    B.box((x + 0.3 * w * (1 if rng.random() < 0.5 else -1), y, h + 4.2), (1.4, 1.4, 4.0), stone)
    fx, fy = {0: (0, 1), 90: (-1, 0), 180: (0, -1), 270: (1, 0)}[int(yaw) % 360]
    half = (w if fx else d) / 2 + 0.08
    for off in (-0.3, 0.3):                                                   # two glowing windows + shutters
        if fx:
            px, py = x + fx * half, y + off * d
            B.box((px, py, h * 0.6), (0.3, 2.0 * s, 1.9 * s), win)
            B.box((px + fx * 0.1, py, h * 0.6 + 1.1 * s), (0.35, 2.4 * s, 0.3), dark)
        else:
            px, py = x + off * w, y + fy * half
            B.box((px, py, h * 0.6), (2.0 * s, 0.3, 1.9 * s), win)
            B.box((px, py + fy * 0.1, h * 0.6 + 1.1 * s), (2.4 * s, 0.35, 0.3), dark)
    dx, dy = x + fx * half, y + fy * half
    B.box((dx, dy, 2.3 * s), (0.3 if fx else 2.0 * s, 2.0 * s if fx else 0.3, 3.8 * s), mat("fv_door", "#5b3a1f", 0.7))
    B.box((dx + fx * 0.6, dy + fy * 0.6, 0.6), (1.6 if fx else 3.2 * s, 3.2 * s if fx else 1.6, 0.25), dark)  # step


def build(rng, lk):
    m = M.materials(lk)
    night = m["night"]
    dusk = lk.get("name") == "dusk"
    plane("fv_grass", -700, -700, 700, 700, 0.0, m["grass"])
    G = Batch("fv_ground")
    G.box((0, 2.0, 0.03), (52, 40, 0.06), m["dirt"])                          # village square
    G.box((0, -45.0, 0.035), (8, 70, 0.07), m["dirt"])                       # path into the forest
    G.box((0, 45.0, 0.035), (8, 50, 0.07), m["dirt"])
    G.build(shadows=False)

    C = Batch("fv_cabins")
    spots = [(-15, -21, 0, 1.0), (15, -21, 0, 1.05), (-31, -4, 270, 1.0), (31, -4, 90, 1.0),
             (-31, 14, 270, 0.95), (31, 15, 90, 1.0), (-15, 32, 180, 1.0), (15, 32, 180, 1.0),
             (-46, -24, 0, 0.9), (46, -24, 0, 0.9), (-48, 30, 270, 0.9), (48, 30, 90, 0.9)]
    for (x, y, yaw, s) in spots:
        _cabin(C, rng, x, y, yaw, s, night)
    C.build()

    wood, dark = mat("fv_wood", "#7a4f2c", 0.8), mat("fv_wood_dk", "#4e3220", 0.85)
    P = Batch("fv_props")
    # the village bell: two posts, a beam, a little roof and a bronze bell
    bx, by = 11.0, -13.0
    for sx in (-1, 1):
        P.box((bx + sx * 1.8, by, 3.5), (0.6, 0.6, 7.0), wood)
    P.box((bx, by, 7.1), (4.6, 0.8, 0.6), dark)
    P.box((bx, by, 7.9), (5.4, 2.2, 0.4), mat("fv_bellroof", "#8c3b2a", 0.8))
    bronze = mat("fv_bronze", "#c08a2e", 0.35)
    P.cone((bx, by, 4.6), 1.25, 0.7, 2.2, bronze, 10)
    P.box((bx, by, 6.9), (0.5, 0.5, 0.6), bronze)
    # the stone well
    wx, wy = -11.0, -13.0
    P.cone((wx, wy, 0.0), 2.0, 2.0, 1.6, mat("fv_wellstone", "#8d9094", 0.9), 10)
    P.cone((wx, wy, 1.55), 1.5, 1.5, 0.1, mat("fv_water", "#1f3b57", 0.2), 10)
    for sx in (-1, 1):
        P.box((wx + sx * 1.8, wy, 2.6), (0.4, 0.4, 3.2), wood)
    P.box((wx, wy, 4.4), (4.6, 2.6, 0.4), mat("fv_wellroof", "#2f5d3a", 0.8))
    # fences along the path out of the village
    for sx in (-1, 1):
        for k in range(7):
            yy = -30 - k * 4
            P.box((sx * 5.0, yy, 1.0), (0.4, 0.4, 2.0), wood)
            P.box((sx * 5.0, yy - 2, 1.3), (0.25, 4.0, 0.3), wood)
    # log piles and barrels by the cabins
    for (x, y) in ((-22, -16), (22, -15), (-25, 8), (25, 9), (-8, 27), (8, 27)):
        for k in range(3):
            P.cyl((x, y + k * 0.9 - 0.9, 0.45), 0.45, 0.45, 3.0, wood, 8) if hasattr(P, "cyl") else \
                P.box((x, y + k * 0.9 - 0.9, 0.45), (3.0, 0.8, 0.8), wood)
        P.cone((x + 2.6, y, 0.0), 0.8, 0.8, 1.7, dark, 8)
    P.build()

    # the forest: a thick ring of pines and round trees all around the clearing
    T = Batch("fv_forest")
    pine = mat("fv_pine", "#2f6b3a" if not night else "#24553a", 0.85)
    pine2 = mat("fv_pine2", "#3b7d3f", 0.85)
    leaf = mat("fv_leaf", "#3f8a3a", 0.85)
    trunk = mat("fv_trunk", "#5e3d22", 0.85)

    def clear(x, y):
        if abs(x) < 6.5 and abs(y) > 25:                                     # keep the paths open
            return False
        for (cx, cy, yaw, s) in spots:
            if abs(x - cx) < 10 and abs(y - cy) < 10:
                return False
        return math.hypot(x / 1.15, y) > 36.0

    n = 0
    tries = 0
    while n < 420 and tries < 6000:
        tries += 1
        r = rng.uniform(36, 190)
        a = rng.uniform(0, 2 * math.pi)
        x, y = r * math.cos(a), r * math.sin(a)
        if not clear(x, y):
            continue
        s = rng.uniform(1.1, 2.1) * (1.0 + (r - 36) / 220)
        k = rng.random()
        if k < 0.55:
            S.voxel_pine(T, x, y, s, rng.choice((pine, pine2)), trunk, rot=rng.uniform(0, 1.5))
        elif k < 0.8:
            S.lowpoly_pine(T, x, y, s * 1.6, rng.choice((pine, pine2)), trunk, rot=rng.uniform(0, 1.5))
        else:
            K._round_tree(T, x, y, s, leaf, trunk, rng)
        n += 1
    # a few trees inside the clearing edges and by the cabins for depth
    for (x, y, s) in ((-24, -30, 1.4), (25, -31, 1.5), (-40, 4, 1.3), (40, 6, 1.4), (-38, 24, 1.2), (39, 25, 1.3),
                      (-26, 40, 1.3), (26, 41, 1.2), (-9, -34, 1.2), (9, -36, 1.3)):
        S.voxel_pine(T, x, y, s, pine, trunk, rot=rng.uniform(0, 1.5))
    T.build()

    # lantern posts around the square
    pole = mat("fv_pole", "#3b2a1c", 0.7)
    L = Batch("fv_lamps")
    lamp_pts = [(-20, -10), (20, -10), (-21, 12), (21, 12), (-6, -17), (6, -17)]
    for (x, y) in lamp_pts:
        L.box((x, y, 2.6), (0.35, 0.35, 5.2), pole)
        L.box((x, y, 5.4), (0.9, 0.9, 1.0), emit_mat("fv_bulb", "#ffcf6a", 6.0 if (night or dusk) else 0.8))
        L.box((x, y, 6.05), (1.2, 1.2, 0.3), pole)
    L.build()
    if night or dusk:
        try:
            import bpy
            for (x, y) in lamp_pts:
                Lt = bpy.data.lights.new("fv_lamp", "POINT")
                Lt.energy = 420.0 if night else 160.0
                Lt.color = (1.0, 0.78, 0.45)
                Lt.shadow_soft_size = 0.8
                ob = bpy.data.objects.new("fv_lamp", Lt)
                bpy.context.scene.collection.objects.link(ob)
                ob.location = (x, y, 5.0)
        except Exception:
            pass
    if night:
        M.fill_lights([(-8, 14, 9, 420), (8, 14, 9, 420), (0, 4, 10, 220), (0, -9, 8, 240)])
