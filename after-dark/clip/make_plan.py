"""Writes plan.json for "after_dark" (In This Village, No One Leaves After Dark)."""
import json
import math
import random
import sys

clip = sys.argv[1]
texts = [l for l in json.load(open(clip + "/plan.json"))["beats"]]
T = [b["text"] for b in texts]

V = "forest_village"
KEEPER = "gatekeeper:reach:red:bark"
DOORS_OPEN_L = dict(prop="door_leaf", name="door", pos=[-16.8, -16.3, 0])
DOORS_OPEN_R = dict(prop="door_leaf", name="door", pos=[13.2, -16.0, 0])


def flies(n, seed, cx, cy, r0, r1, z0, z1, scale=0.26, **kw):
    rng = random.Random(seed)
    out = []
    for k in range(n):
        a = rng.uniform(0, 2 * math.pi)
        r = rng.uniform(r0, r1)
        d = dict(id="ff%d_%d" % (seed, k), style="firefly", scale=scale,
                 at=[round(cx + r * math.cos(a), 2), round(cy + r * math.sin(a), 2), rng.uniform(0, 360)],
                 z=round(rng.uniform(z0, z1), 2), hover=0.35)
        d.update(kw)
        out.append(d)
    return out


def swarm(n, seed, targets, t_go):
    """fireflies pour out of the trees (y -34..-26, high) and settle in a ring around each target."""
    rng = random.Random(seed)
    out = []
    for k in range(n):
        tx, ty = targets[k % len(targets)]
        a = rng.uniform(0, 2 * math.pi)
        r = rng.uniform(1.7, 3.0)
        sx, sy = rng.uniform(-22, 22), rng.uniform(-34, -24)
        out.append(dict(id="sw%d" % k, style="firefly", scale=0.26, at=[round(sx, 2), round(sy, 2), 0],
                        z=round(rng.uniform(2.0, 5.0), 2), hover=0.35, speed=rng.uniform(16, 24),
                        walk=[[t_go if k < 6 else "%s+%.2f" % (t_go, 0.04 * k),
                               round(tx + r * math.cos(a), 2), round(ty + r * math.sin(a), 2)]]))
    return out


beats = [
    # 0 hook: night, a kid sprints for home and the ground swallows him mid-run
    dict(set=V, look="night", place={"jax": [-9, 1, -90]},
         do=[{"who": "jax", "do": "run", "to": [2, 1], "at": 0},
             {"who": "jax", "do": "face", "face": "terror", "at": "w3"},
             {"who": "jax", "do": "sink", "to": 2.0, "slam": True, "at": "w8"},
             {"who": "jax", "do": "face", "face": "scream", "at": "w8"},
             {"who": "jax", "do": "sink", "to": 4.0, "dur": 0.4, "at": "w10"}],
         shots=[{"at": 0, "on": "jax", "size": "medium", "height": "ground", "az": 40, "follow": True},
                {"at": "w8", "on": "jax", "size": "close", "height": "chest", "az": 10, "kick": "w8"}],
         life=[0, 0], not_shown={"after": "-"} if False else None),
    # 1 sunset bell, everybody runs home
    dict(set=V, place={"ben": [10, -2, 90]},
         do=[{"who": "ben", "do": "run", "to": [-9, -2], "at": "w1"}, {"who": "ben", "do": "face", "face": "terror", "at": "w1"}],
         followers=[{"leader": "ben", "n": 6, "cols": 3, "gap": 4.2, "back": 4.4, "row": 4.0, "gait": "run"}],
         shots=[{"at": 0, "on": "ben", "size": "medium", "height": "chest", "az": 35, "follow": True},
                {"at": "w5", "on": "ben", "size": "medium", "height": "chest", "az": 15, "follow": True}],
         signs=[{"text": "DONG!", "pos": [11, -13, 10.5], "show": "w3", "sfx": "ding"}],
         life=[0, 0], not_shown={"home": "the cabins of the village are their homes; they run to the cabin doors"}),
    # 2 the mailman was late once
    dict(set=V, look="night", place={"fogg": [6, 2, 90]},
         do=[{"who": "fogg", "do": "hold", "item": "mailbag", "arm": "down", "at": 0},
             {"who": "fogg", "do": "walk", "to": [-2, 2], "at": 0},
             {"who": "fogg", "do": "face", "face": "worried", "at": "w3"}],
         life=[0, 0]),
    # 3 now he lives underground
    dict(set=V, look="day", place={"fogg": [0, 1, 15, 4.2]},
         do=[{"who": "fogg", "do": "face", "face": "sad", "at": 0},
             {"who": "fogg", "do": "wave", "face": "sad", "at": "w2"}],
         life=[2, 0]),
    # 4 Leo, the slowest kid in the whole village
    dict(set=V, look="day", place={"leo": [-6, 3, -90], "nora": [-4, -1, -90], "kai": [-6, -6, -90]},
         do=[{"who": "nora", "do": "run", "to": [16, -1], "at": 0},
             {"who": "kai", "do": "run", "to": [16, -6], "at": "w1"},
             {"who": "leo", "do": "walk", "to": [3, 3], "at": "w1"},
             {"who": "leo", "do": "face", "face": "pain", "at": "w3"}],
         shots=[{"at": 0, "on": "nora", "size": "medium", "height": "ground", "az": 30, "follow": True},
                {"at": "w4", "on": "leo", "size": "medium", "height": "chest", "az": 25, "follow": True}],
         life=[2, 1]),
    # 5 every night I barely make it inside (door slams right behind him)
    dict(set=V, place={"leo": [4, 3, 140]},
         do=[{"who": "leo", "do": "run", "to": [-15, -15.2], "at": 0},
             {"who": "leo", "do": "face", "face": "terror", "at": "w1"},
             {"who": "leo", "do": "hide", "at": "w7"},
             {"who": "leo", "do": "sfx", "name": "door_close", "gain": 0.8, "at": "w7"}],
         props=[dict(DOORS_OPEN_L, path=[[0, -16.8, -16.3, -100], ["w7", -16.8, -16.3, -100],
                                         ["w7+0.18", -16.8, -16.3, 0]])],
         life=[0, 0], not_shown={"inside": "he dives through the cabin door and it slams behind him"}),
    # 6 grandma's secret (bedroom)
    dict(set="bedroom", place={"grandma": [-5.9, -3.0, -90], "leo": [-2.0, -1.6, 50]},
         shots=[{"at": 0, "on": "grandma", "size": "medium", "height": "chest", "az": -55},
                {"at": "w4", "on": "leo", "size": "close", "height": "chest", "az": 0}],
         do=[{"who": "grandma", "do": "sit", "on": "bed", "at": 0},
             {"who": "grandma", "do": "point", "xy": [-2.2, -2.6], "face": "sus", "at": "w3"},
             {"who": "leo", "do": "face", "face": "worried", "at": "w4"}],
         life=[0, 0]),
    # 7 the rule's loophole: the Night Keeper can't touch a kid glowing with fireflies
    dict(set=V, look="night", place={"leo": [0, 2, 0]},
         turkeys=[dict(id="nk", style=KEEPER, scale=2.4, at=[0, -10, 0], walk=[["w0", 0, -7]], speed=3.0,
                       pecks=["w5"])] + flies(8, 7, 0, 2, 2.2, 3.0, 1.5, 5.0),
         do=[{"who": "leo", "do": "face", "face": "smug", "at": 0},
             {"who": "leo", "do": "sfx", "name": "sparkle", "gain": 0.5, "at": "w6"}],
         life=[0, 0]),
    # 8 Mia chases her ball into the forest
    dict(set=V, place={"mia": [3, 4, 180]},
         props=[dict(prop="soccer_ball", name="ball", pos=[1.5, 2, 0],
                     path=[[0, 1.5, 2, 0], ["w6", 1.5, 0.5, 0], ["w12", 0, -24, 0]])],
         do=[{"who": "mia", "do": "face", "face": "happy", "at": 0},
             {"who": "mia", "do": "run", "to": [0, -20], "at": "w7"}],
         shots=[{"at": 0, "on": "mia", "size": "medium", "height": "chest", "az": 20},
                {"at": "w7", "on": "mia", "size": "medium", "height": "chest", "az": 0, "follow": True}],
         life=[2, 1]),
    # 9 the bell rang
    dict(set=V, place={"leo": [6, -6, 30]},
         signs=[{"text": "DONG!", "pos": [11, -13, 10.5], "show": "w1", "sfx": "ding"}],
         frames=[{"name": "bell", "pos": [11, -13, 0], "size": [6, 4, 12]}],
         shots=[{"at": 0, "on": "prop:bell", "size": "medium", "height": "chest", "az": 0},
                {"at": "w1+0.3", "on": "leo", "size": "close", "height": "chest", "az": 0}],
         do=[{"who": "leo", "do": "shock", "at": "w1"}],
         life=[0, 0]),
    # 10 everyone slammed their doors
    dict(set=V, place={"leo": [0, -4, 0]},
         props=[dict(DOORS_OPEN_L, path=[[0, -16.8, -16.3, -100], ["w1", -16.8, -16.3, -100],
                                         ["w1+0.18", -16.8, -16.3, 0]]),
                dict(DOORS_OPEN_R, name="doors", path=[[0, 13.2, -16.0, -100], ["w2", 13.2, -16.0, -100],
                                         ["w2+0.18", 13.2, -16.0, 0]])],
         do=[{"who": "leo", "do": "sfx", "name": "door_close", "gain": 0.8, "at": "w1"},
             {"who": "leo", "do": "sfx", "name": "door_close", "gain": 0.8, "at": "w2"},
             {"who": "leo", "do": "face", "face": "shock", "at": "w2"}],
         shots=[{"at": 0, "on": "prop:door", "size": "wide", "height": "chest", "az": 0},
                {"at": "w2", "on": "prop:doors", "size": "wide", "height": "chest", "az": 0}],
         life=[0, 0]),
    # 11 Mia didn't come back
    dict(set=V, place={"leo": [0, -10, 10]},
         do=[{"who": "leo", "do": "face", "face": "worried", "at": 0},
             {"who": "leo", "do": "look", "turn": -40, "at": "w2"}],
         shots=[{"at": 0, "on": "leo", "size": "close", "height": "chest", "az": 5}],
         life=[0, 0]),
    # 12 so I ran out after her
    dict(set=V, place={"leo": [-12, 0, -114]},
         do=[{"who": "leo", "do": "run", "to": [6, -8], "at": 0},
             {"who": "leo", "do": "face", "face": "angry", "at": "w1"}],
         shots=[{"at": 0, "on": "leo", "size": "medium", "height": "chest", "az": 20, "follow": True}],
         life=[0, 0]),
    # 13 the sun went down and the ground cracked open
    dict(set=V, look="night", place={"leo": [3, 1, -20], "mia": [-2.5, -2, 20]},
         do=[{"who": "mia", "do": "sink", "to": 1.2, "slam": True, "at": "w7"},
             {"who": "mia", "do": "face", "face": "terror", "at": "w7"},
             {"who": "leo", "do": "shock", "at": "w8"}],
         shots=[{"at": 0, "on": "mia", "size": "medium", "height": "ground", "az": 0, "kick": "w7"},
                {"at": "w8", "on": "leo", "size": "close", "height": "chest", "az": 0}],
         life=[0, 0]),
    # 14 Mia sinking up to her waist
    dict(set=V, look="night", place={"mia": [0, 0, 0, 1.2]},
         do=[{"who": "mia", "do": "face", "face": "cry", "at": 0},
             {"who": "mia", "do": "sink", "to": 2.4, "dur": 0.8, "at": "w2"},
             {"who": "mia", "do": "face", "face": "scream", "at": "w5"}],
         life=[0, 0]),
    # 15 the Night Keeper climbs out of the trees
    dict(set=V, look="night", place={"leo": [2, 2, 0], "mia": [-2, 1, 0, 2.4]},
         turkeys=[dict(id="nk", style=KEEPER, scale=3.0, at=[0, -20, 0], z_keys=[["w0", -22], ["w7", 0]])],
         do=[{"who": "leo", "do": "face", "face": "terror", "at": "w4"},
             {"who": "mia", "do": "face", "face": "scream", "at": "w3"},
             {"who": "leo", "do": "sfx", "name": "metal_heavy", "gain": 0.6, "at": "w5"}],
         shots=[{"at": 0, "on": "mia", "size": "medium", "height": "chest", "az": 0},
                {"at": "w4", "on": "leo", "size": "medium", "height": "ground", "az": 0}],
         life=[0, 0], not_shown={"trees": "the forest of pines is the whole background"}),
    # 16 its eyes glowed red
    dict(set=V, look="night", place={},
         turkeys=[dict(id="nk", style=KEEPER, scale=3.0, at=[0, -26, 0])],
         frames=[{"name": "keeper", "pos": [0, -25, 15], "size": [8, 6, 8]}],
         shots=[{"at": 0, "on": "prop:keeper", "size": "medium", "height": "chest", "az": 0}],
         do=[{"who": "_", "do": "sfx", "name": "ui_glitch", "gain": 0.6, "at": "w2"}],
         life=[0, 0]),
    # 17 Dad screams from the window; nobody opens their door
    dict(set=V, look="night", place={"dad": [-18.4, -15.4, 20]},
         props=[dict(DOORS_OPEN_R, pos=[13.2, -16.0, 0])],
         do=[{"who": "dad", "do": "face", "face": "scream", "at": 0},
             {"who": "dad", "do": "point", "xy": [0, 0], "face": "scream", "at": "w2"},
             {"who": "dad", "do": "sfx", "name": "wood_knock", "gain": 0.6, "at": "w9"}],
         shots=[{"at": 0, "on": "dad", "size": "medium", "height": "chest", "az": 15},
                {"at": "w6", "on": "prop:door", "size": "wide", "height": "chest", "az": 0}],
         life=[0, 0], not_shown={"window": "Dad stands right at his cabin's glowing window"}),
    # 18 I started sinking too
    dict(set=V, look="night", place={"leo": [2, 1, -10], "mia": [-2, 0.5, 15, 2.4]},
         do=[{"who": "leo", "do": "sink", "to": 1.6, "slam": True, "at": "w2"},
             {"who": "leo", "do": "face", "face": "terror", "at": "w2"}],
         shots=[{"at": 0, "on": "leo", "size": "medium", "height": "chest", "az": 5, "kick": "w2"}],
         life=[0, 0]),
    # 19 that's when I remembered why I'm always last home
    dict(set=V, look="night", place={"leo": [0, 1, 0, 1.6]},
         do=[{"who": "leo", "do": "face", "face": "terror", "at": 0},
             {"who": "leo", "do": "face", "face": "shock", "at": "w2"},
             {"who": "leo", "do": "face", "face": "grin", "at": "w6"}],
         shots=[{"at": 0, "on": "leo", "size": "close", "height": "chest", "az": 0}],
         life=[0, 0], not_shown={"home": "flashback line; the cabins behind him are the village homes"}),
    # 20 flashback: I stop every night to watch the fireflies
    dict(set=V, look="dusk", place={"leo": [0, 0, 0]},
         turkeys=flies(9, 20, 0, -1, 2.6, 4.5, 2.0, 6.0),
         do=[{"who": "leo", "do": "sit", "on": "floor", "at": 0},
             {"who": "leo", "do": "face", "face": "joy", "at": "w2"}],
         life=[0, 0]),
    # 21 and I know exactly where they sleep
    dict(set=V, look="dusk", place={"leo": [-3, 2, -20]},
         turkeys=flies(8, 21, 5, -9, 0.4, 1.8, 0.1, 0.6),
         do=[{"who": "leo", "do": "point", "xy": [5, -9], "face": "smug", "at": "w2"}],
         life=[0, 0], not_shown={"sleep": "the fireflies rest in a glowing pile on the ground by the trees where he points"}),
    # 22 I yelled as loud as I could
    dict(set=V, look="night", place={"leo": [0, 1, 0, 1.6], "mia": [-3.5, 0, 20, 2.4]},
         do=[{"who": "leo", "do": "pose", "pose": {"larm.swing": 150, "rarm.swing": 150, "head.nod": -15},
              "face": "scream", "at": "w1", "keep": True},
             {"who": "leo", "do": "sfx", "name": "whoosh", "gain": 0.6, "at": "w1"}],
         life=[0, 0]),
    # 23 hundreds of fireflies flew out of the trees and covered us
    dict(set=V, look="night", place={"leo": [2, 1, 0, 1.6], "mia": [-2.5, 0.5, 10, 2.4]},
         turkeys=swarm(30, 23, [(2, 1), (-2.5, 0.5)], "w0"),
         do=[{"who": "leo", "do": "face", "face": "shock", "at": 0},
             {"who": "mia", "do": "face", "face": "shock", "at": 0},
             {"who": "leo", "do": "sfx", "name": "sparkle", "gain": 0.6, "at": "w8"},
             {"who": "leo", "do": "face", "face": "joy", "at": "w9"}],
         shots=[{"at": 0, "on": "leo", "size": "medium", "height": "chest", "az": 0},
                {"at": "w5", "on": "mia", "size": "medium", "height": "chest", "az": 0},
                {"at": "w8", "on": "leo", "size": "medium", "height": "chest", "az": 20}],
         life=[0, 0], not_shown={"trees": "they pour out of the pine forest behind the kids"}),
    # 24 we glowed like lanterns
    dict(set=V, look="night", place={"leo": [2.2, 1, -10, 1.6], "mia": [-2.2, 1, 10, 2.4]},
         turkeys=flies(16, 24, 0, 1, 4.4, 5.2, 1.0, 5.0),
         do=[{"who": "leo", "do": "face", "face": "joy", "at": 0},
             {"who": "mia", "do": "face", "face": "happy", "at": 0},
             {"who": "leo", "do": "sfx", "name": "sparkle", "gain": 0.6, "at": "w1"}],
         life=[0, 0]),
    # 25 the Night Keeper screamed and sank back into the forest
    dict(set=V, look="night", place={"leo": [0, 2, 0, 1.6]},
         turkeys=[dict(id="nk", style=KEEPER, scale=3.0, at=[0, -20, 0], z_keys=[["w4", 0], ["w9", -24]])]
                 + flies(10, 25, 0, 2, 2.4, 3.2, 1.0, 4.5),
         shots=[{"at": 0, "on": "leo", "size": "medium", "height": "ground", "az": 0}],
         do=[{"who": "leo", "do": "face", "face": "joy", "at": 0},
             {"who": "_", "do": "sfx", "name": "metal_heavy", "gain": 0.7, "at": "w3"},
             {"who": "_", "do": "sfx", "name": "whoosh", "gain": 0.6, "at": "w5"}],
         life=[0, 0], not_shown={"sank": "the Night Keeper (a creature) sinks into the ground behind the trees"}),
    # 26 the ground spat us right back out
    dict(set=V, look="night", place={"leo": [2.6, 1, -10, 1.6], "mia": [-2.6, 1, 10, 2.4]},
         do=[{"who": "leo", "do": "pop", "at": "w2"},
             {"who": "mia", "do": "pop", "at": "w3"},
             {"who": "leo", "do": "face", "face": "joy", "at": "w4"},
             {"who": "mia", "do": "face", "face": "joy", "at": "w4"}],
         shots=[{"at": 0, "on": "leo", "size": "medium", "height": "chest", "az": 0},
                {"at": "w3", "on": "mia", "size": "medium", "height": "chest", "az": 0}],
         life=[0, 0]),
    # 27 now everybody waits for me after the bell
    dict(set=V, place={"leo": [-9, 3, -90], "ben": [5, -3, -20], "nora": [9.5, 1, -40], "dad": [3, -6, 0],
                       "mia": [9, -5, -30]},
         do=[{"who": "leo", "do": "walk", "to": [-1, 3], "at": 0},
             {"who": "leo", "do": "face", "face": "happy", "at": "w2"},
             {"who": "ben", "do": "wave", "at": "w1"},
             {"who": "nora", "do": "wave", "at": "w2"},
             {"who": "mia", "do": "wave", "at": "w3"}],
         life=[0, 2]),
    # 28 except the mailman
    dict(set=V, look="night", place={"fogg": [0, 1, 10, 4.2]},
         do=[{"who": "fogg", "do": "face", "face": "sad", "at": 0}],
         life=[0, 0]),
    # 29 he's still underground
    dict(set=V, look="night", place={"fogg": [0, 1, 10, 4.2]},
         do=[{"who": "fogg", "do": "wave", "face": "cry", "at": "w1"}],
         life=[0, 0]),
]

assert len(beats) == len(T), (len(beats), len(T))
out = []
for t, b in zip(T, beats):
    b = {k: v for k, v in b.items() if v is not None}
    b["do"] = [d for d in b.get("do", []) if d.get("who") != "_" or d["do"] == "sfx"]
    out.append(dict(text=t, **b))
# the scene-only sfx ("who": "_") need an actor in plan_story: give them to nobody by using beat-level sfx
for b in out:
    sf = [d for d in b["do"] if d.get("who") == "_"]
    if sf:
        b["do"] = [d for d in b["do"] if d.get("who") != "_"]
        b["sfx"] = [[d["name"], d["at"], d.get("gain", 0.6)] for d in sf]
cast = {"leo": "red", "mia": "mia", "jax": "jax", "ben": "ben", "nora": "nora", "kai": "kai", "fogg": "fogg",
        "grandma": "grandma", "dad": "dad"}
json.dump({"cast": cast, "beats": out}, open(clip + "/plan.json", "w"), indent=1)
print("beats", len(out))
