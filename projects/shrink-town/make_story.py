import json
import math
import pathlib

with open("projects/shrink-town/words.json") as f:
    data = json.load(f)
words = data["words"] if isinstance(data, dict) else data
cast_data = json.loads(pathlib.Path("projects/shrink-town/cast.json").read_text())


def wf(word_idx):
    return round(words[word_idx]["t"] * 30)


def A(
    char, x, z, yaw=0, face="neutralTalk", faces=None, clips=None,
    talk=None, look=None, path=None, scale=None, scales=None, yOffset=None,
):
    if faces is None:
        faces = [{"f": 0, "v": face}]
    d = {"character": char, "pos": [x, z], "faces": faces}
    if yaw is not None:
        d["yaw"] = yaw
    if clips:
        d["clips"] = [{**c, "at": 0} if "at" not in c else c for c in clips]
    if talk is not None:
        d["talk"] = talk
    if look is not None:
        d["look"] = look
    if path is not None:
        d["path"] = path
    if scale is not None:
        d["scale"] = scale
    if scales is not None:
        d["scales"] = scales
    if yOffset is not None:
        d["yOffset"] = yOffset
    return d


def med(tx, tz, dist=12.0, angle=0.0, push=0.16, y=3.6, h=4.6, dur=60, whip=None, shake=None, fov=46):
    rad = math.radians(angle)
    dx, dz = math.sin(rad) * dist, math.cos(rad) * dist
    ex, ez = dx * (1.0 - push), dz * (1.0 - push)
    keys = []
    if whip == "in":
        keys.append({"f": -1, "pos": [round(tx + dx, 2), h, round(tz + dz, 2)], "target": [round(tx + 6.5, 2), y, round(tz, 2)]})
        keys.append({"f": 4, "pos": [round(tx + dx * 0.96, 2), h, round(tz + dz * 0.96, 2)], "target": [tx, y, tz], "ease": "easeOutCubic"})
        keys.append({"f": dur, "pos": [round(tx + ex, 2), h, round(tz + ez, 2)], "target": [tx, y, tz], "ease": "linear"})
    else:
        keys.append({"f": 0, "pos": [round(tx + dx, 2), h, round(tz + dz, 2)], "target": [tx, y, tz]})
        keys.append({"f": dur, "pos": [round(tx + ex, 2), h, round(tz + ez, 2)], "target": [tx, y, tz], "ease": "linear"})
    cam = {"fov": fov, "keys": keys}
    if shake:
        cam["shake"] = [shake]
    return cam


def close(tx, tz, dist=7.5, angle=0.0, push=0.12, y=4.4, h=4.6, dur=60, whip=None, shake=None, fov=44):
    return med(tx, tz, dist=dist, angle=angle, push=push, y=y, h=h, dur=dur, whip=whip, shake=shake, fov=fov)


def wide(tx, tz, dist=18.5, angle=8.0, push=0.14, y=4.2, h=6.2, dur=60, fov=49, shake=None):
    rad = math.radians(angle)
    dx, dz = math.sin(rad) * dist, math.cos(rad) * dist
    ex, ez = dx * (1.0 - push), dz * (1.0 - push)
    cam = {
        "fov": fov,
        "keys": [
            {"f": 0, "pos": [round(tx + dx, 2), h, round(tz + dz, 2)], "target": [tx, y, tz]},
            {"f": dur, "pos": [round(tx + ex, 2), round(h * 0.92, 2), round(tz + ez, 2)], "target": [tx, y, tz], "ease": "linear"},
        ],
    }
    if shake:
        cam["shake"] = [shake]
    return cam


def drone(x0, y0, z0, x1, y1, z1, tx, ty, tz, dur=60, fov=50):
    return {
        "fov": fov,
        "keys": [
            {"f": 0, "pos": [x0, y0, z0], "target": [tx, ty, tz]},
            {"f": dur, "pos": [x1, y1, z1], "target": [tx, ty, tz - 4.0], "ease": "easeOutCubic"},
        ],
    }


# --- Warm Golden-Hour Sunset ACES Looks ---
SUNSET_GOLD = {
    "sky": {
        "top": "#2f3e6e",
        "horizon": "#f2a982",
        "gradientHeight": 0.44,
        "haze": "#e8b498",
        "hazeHeight": 0.05,
        "cloudLight": "#ffe4c7",
        "cloudDark": "#947899",
        "cloudCover": 0.34,
        "cloudScale": 1.1,
        "cloudSeed": 7,
    },
    "fog": {"color": "#d1a396", "density": 0.0030},
    "lights": {
        "hemi": {"sky": "#f7ccb0", "ground": "#463d4f", "intensity": 1.34},
        "key": {"color": "#ffd299", "intensity": 2.28, "from": [-0.58, 0.62, 0.72], "shadow": True},
    },
    "post": {
        "toneMapping": "aces",
        "exposure": 1.06,
        "bloom": {"strength": 0.22, "radius": 0.56, "threshold": 0.94},
        "ao": {"radius": 1.4, "intensity": 0.92},
        "grade": {"saturation": 1.16, "contrast": 1.06, "lift": [0.01, 0.008, 0.02], "gain": [1.05, 1.0, 0.94], "gamma": 1.0, "vignette": 0.09},
    },
}

BAKERY_WARM = {
    "lights": {
        "hemi": {"sky": "#ffd8b0", "ground": "#4a3326", "intensity": 1.25},
        "key": {"color": "#ffcb8a", "intensity": 2.15, "from": [-0.4, 0.7, 0.65], "shadow": True},
    },
    "post": {
        "toneMapping": "aces",
        "exposure": 1.04,
        "bloom": {"strength": 0.20, "radius": 0.52, "threshold": 0.92},
        "ao": {"radius": 1.3, "intensity": 0.9},
        "grade": {"saturation": 1.15, "contrast": 1.07, "lift": [0.01, 0.005, 0.015], "gain": [1.06, 1.0, 0.92], "gamma": 1.0, "vignette": 0.1},
    },
}

EMBERS = {"type": "embers", "count": 90, "box": [22, 12, 14], "centre": [0, 5.0, -4], "size": 0.14, "gain": 1.65}

shots = []
sounds = []


def sd(w0, w1):
    f0 = wf(w0)
    f1 = wf(w1 + 1) if w1 + 1 < len(words) else round(data["speech_end"] * 30) + 12
    return max(20, f1 - f0)


def add_shot(sid, w0, w1, set_id, look, cam_fn, actors, vfx=None, set_params=None, look_over=None, sfx=None, shadow=None):
    f0 = wf(w0)
    f1 = wf(w1 + 1) if w1 + 1 < len(words) else round(data["speech_end"] * 30) + 12
    dur = max(20, f1 - f0)
    s = {
        "id": sid,
        "frames": dur,
        "set": set_id,
        "look": look,
        "actors": actors,
        "camera": cam_fn(dur),
    }
    if len(shots) > 0:
        s["cue"] = w0
    if vfx:
        s["vfx"] = vfx
    if set_params:
        s["setParams"] = set_params
    if look_over:
        s["lookOverrides"] = look_over
    if shadow:
        s["shadow"] = shadow
    if sfx:
        s["sfx"] = sfx
    shots.append(s)
    if sfx:
        for item in sfx:
            sounds.append(item)


# --- ACT 1: TOWN RULE & CHAOS (Words 0..59) ---
add_shot(
    "s01_opener_shrink", 0, 7, "hussStreet", "DUSK_MAGENTA",
    lambda d: drone(0.0, 8.8, 16.0, 0.0, 5.2, 8.8, 0.0, 3.6, -5.0, dur=d, fov=50),
    [
        A("crowd_a", -1.8, -1.5, yaw=18, faces=[{"f": 0, "v": "bigHappy"}, {"f": 38, "v": "hollowShock"}],
          scales=[{"f": 0, "v": 1.0}, {"f": 42, "v": 1.0}, {"f": 62, "v": 0.42}], clips=[{"clip": "wave"}]),
        A("crowd_b", 2.0, -2.0, yaw=-22, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "pointUp"}]),
    ],
    set_params={"showCars": True, "showTaxi": True},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
    sfx=[{"type": "whoosh_quick", "word": 4, "gain": -6}, {"type": "pop_soft", "word": 7, "gain": -4}],
)

add_shot(
    "s02_insults_grow", 8, 14, "hussStreet", "DUSK_MAGENTA",
    lambda d: med(0.0, -2.0, dist=12.5, angle=-12, push=0.14, y=4.6, h=5.0, dur=d),
    [
        A("crowd_b", 1.8, -2.0, yaw=-25, faces=[{"f": 0, "v": "angryTalk"}],
          scales=[{"f": 0, "v": 0.8}, {"f": 55, "v": 1.55}], clips=[{"clip": "castUpBoth"}]),
        A("crowd_a", -2.2, -1.8, yaw=20, faces=[{"f": 0, "v": "hollowShock"}], scale=0.65),
    ],
    set_params={"showCars": False, "showTaxi": True},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
    sfx=[{"type": "whoosh_quick", "word": 14, "gain": -5}],
)

add_shot(
    "s03_neighbors_scream", 15, 28, "hussStreet", "DUSK_MAGENTA",
    lambda d: wide(0.0, -2.5, dist=15.5, angle=10, push=0.15, y=4.4, h=5.8, dur=d),
    [
        A("crowd_a", -2.8, -2.4, yaw=55, faces=[{"f": 0, "v": "scream"}],
          scales=[{"f": 0, "v": 1.0}, {"f": 70, "v": 1.45}], clips=[{"clip": "armsUp"}]),
        A("crowd_c", 2.8, -2.4, yaw=-55, faces=[{"f": 0, "v": "angryTalk"}],
          scales=[{"f": 0, "v": 1.0}, {"f": 70, "v": 1.38}], clips=[{"clip": "pointUp"}]),
    ],
    set_params={"showCars": True, "showTaxi": False},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
)

add_shot(
    "s04_hat_stupid", 29, 32, "hussStreet", "DUSK_MAGENTA",
    lambda d: close(-2.2, -2.2, dist=7.6, angle=14, push=0.12, y=5.4, h=5.2, dur=d, whip="in",
                    shake={"f0": 4, "f1": 28, "ampDeg": [0.9, 0.6], "mode": "random", "decay": 1.0}),
    [
        A("crowd_a", -2.2, -2.2, yaw=30, scale=1.3, faces=[{"f": 0, "v": "angryFrown"}], clips=[{"clip": "castForward"}]),
    ],
    set_params={"showCars": False, "showTaxi": False},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
    sfx=[{"type": "pop", "word": 32, "gain": -5}],
)

add_shot(
    "s05_wet_socks", 33, 38, "hussStreet", "DUSK_MAGENTA",
    lambda d: close(2.0, -2.2, dist=7.6, angle=-14, push=0.12, y=5.2, h=5.0, dur=d, whip="in",
                    shake={"f0": 4, "f1": 30, "ampDeg": [0.9, 0.6], "mode": "random", "decay": 1.0}),
    [
        A("crowd_c", 2.0, -2.2, yaw=-25, scale=1.25, faces=[{"f": 0, "v": "disgust"}], clips=[{"clip": "shrugOut"}]),
    ],
    set_params={"showCars": False, "showTaxi": False},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
    sfx=[{"type": "pop_b", "word": 38, "gain": -5}],
)

add_shot(
    "s06_school_roast", 39, 47, "schoolRoom", "PEACH_HIGHKEY",
    lambda d: med(0.0, -2.0, dist=11.0, angle=8, push=0.14, y=4.0, h=4.8, dur=d),
    [
        A("crowd_b", -2.2, -1.6, yaw=40, faces=[{"f": 0, "v": "smug"}],
          scales=[{"f": 0, "v": 0.9}, {"f": 60, "v": 1.32}], clips=[{"clip": "pointUp"}]),
        A("mayor", 2.0, -2.2, yaw=-40, faces=[{"f": 0, "v": "hollowShock"}], scale=0.85, clips=[{"clip": "armsUp"}]),
    ],
    look_over=BAKERY_WARM,
)

add_shot(
    "s07_bus_driver", 48, 59, "hussStreet", "DUSK_MAGENTA",
    lambda d: wide(0.0, -3.5, dist=15.0, angle=-10, push=0.16, y=3.9, h=5.4, dur=d),
    [
        A("crowd_b", -1.4, -1.8, yaw=18, scale=1.2, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "wave"}]),
        A("crowd_a", 3.6, -2.2, yaw=-35, scale=0.72, faces=[{"f": 0, "v": "worried"}], clips=[{"clip": "runLeaning"}]),
    ],
    set_params={"showCars": True, "showTaxi": True},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
    sfx=[{"type": "whoosh_quick", "word": 59, "gain": -6}],
)

# --- ACT 2: BRUNO & OLLIE (Words 60..104) ---
add_shot(
    "s08_bruno_bakery", 60, 70, "bakeryRoom", "PEACH_HIGHKEY",
    lambda d: med(0.0, -2.2, dist=12.8, angle=-8, push=0.14, y=5.5, h=4.8, dur=d),
    [
        A("bruno", 0.0, -2.6, yaw=8, scale=1.65, faces=[{"f": 0, "v": "angryFrown"}], clips=[{"clip": "shrugOut"}]),
    ],
    look_over=BAKERY_WARM,
    sfx=[{"type": "thunder", "word": 70, "gain": -6}],
)

add_shot(
    "s09_bruno_40_strangers", 71, 76, "bakeryRoom", "PEACH_HIGHKEY",
    lambda d: close(0.0, -2.4, dist=8.8, angle=12, push=0.12, y=6.2, h=5.2, dur=d, whip="in"),
    [
        A("bruno", 0.0, -2.4, yaw=0, scale=1.7, faces=[{"f": 0, "v": "grittedAngry"}], clips=[{"clip": "castForward"}]),
    ],
    look_over=BAKERY_WARM,
)

add_shot(
    "s10_ollie_intro", 77, 87, "tacoPark", "DUSK_MAGENTA",
    lambda d: med(0.0, -2.8, dist=10.5, angle=10, push=0.14, y=3.8, h=4.6, dur=d),
    [
        A("hero", 0.0, -2.8, yaw=0, scale=1.0, faces=[{"f": 0, "v": "happyArcs"}, {"f": 55, "v": "dotSmile"}], clips=[{"clip": "wave"}]),
        A("crowd_c", 3.4, -3.4, yaw=-35, faces=[{"f": 0, "v": "bigHappy"}]),
    ],
    set_params={"showTables": True, "showTruck": True, "showRestroom": False, "clockHour": 4},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
)

add_shot(
    "s11_ollie_shrinks", 88, 101, "tacoPark", "DUSK_MAGENTA",
    lambda d: med(0.4, -2.8, dist=9.6, angle=-12, push=0.16, y=3.0, h=4.2, dur=d),
    [
        A("hero", -1.4, -2.6, yaw=20, faces=[{"f": 0, "v": "bigHappy"}, {"f": 38, "v": "hollowShock"}],
          scales=[{"f": 0, "v": 1.0}, {"f": 36, "v": 1.0}, {"f": 68, "v": 0.36}], clips=[{"clip": "presentPlate"}]),
        A("crowd_c", 1.9, -2.8, yaw=-45, scale=1.0, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "pointUp"}]),
    ],
    set_params={"showTables": True, "showTruck": False, "showRestroom": False, "clockHour": 4},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
    sfx=[{"type": "pop", "word": 94, "gain": -5}],
)

add_shot(
    "s12_zap_tiny", 102, 104, "tacoPark", "DUSK_MAGENTA",
    lambda d: close(-1.4, -2.6, dist=5.4, angle=8, push=0.14, y=1.8, h=2.8, dur=d, whip="in",
                    shake={"f0": 2, "f1": 28, "ampDeg": [1.1, 0.8], "mode": "random", "decay": 1.0}),
    [
        A("hero", -1.4, -2.6, yaw=10, scale=0.36, faces=[{"f": 0, "v": "hollowShock"}], clips=[{"clip": "armsUp"}]),
    ],
    set_params={"showTables": True, "showTruck": False, "showRestroom": False, "clockHour": 4},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
    sfx=[{"type": "pop_b", "word": 102, "gain": -4}, {"type": "pop", "word": 103, "gain": -4}],
)

# --- ACT 3: THE 50-FOOT BAKER (Words 105..168) ---
add_shot(
    "s13_bruno_pigeon", 105, 115, "festivalPlaza", "DUSK_MAGENTA",
    lambda d: med(0.0, -3.0, dist=11.0, angle=14, push=0.14, y=4.0, h=4.6, dur=d,
                  shake={"f0": 18, "f1": 40, "ampDeg": [1.0, 0.7], "mode": "random", "decay": 1.0}),
    [
        A("bruno", 0.0, -3.0, yaw=0, scale=1.2, faces=[{"f": 0, "v": "hollowShock"}, {"f": 32, "v": "scream"}], clips=[{"clip": "armsUp"}]),
    ],
    set_params={"showFerris": True, "showStalls": True, "showSalsaCup": False, "showFlowerpot": False},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
)

add_shot(
    "s14_bruno_screams_sky", 116, 128, "festivalPlaza", "DUSK_MAGENTA",
    lambda d: wide(0.0, -3.5, dist=16.5, angle=-10, push=0.12, y=6.0, h=5.0, dur=d),
    [
        A("bruno", 0.0, -3.4, yaw=0, faces=[{"f": 0, "v": "angryTalk"}],
          scales=[{"f": 0, "v": 1.2}, {"f": max(30, sd(116, 128) - 5), "v": 2.1}], clips=[{"clip": "castUpBoth"}]),
    ],
    set_params={"showFerris": True, "showStalls": True, "showSalsaCup": False, "showFlowerpot": False},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
)

add_shot(
    "s15_boom_50ft", 129, 134, "hussStreet", "DUSK_MAGENTA",
    lambda d: wide(0.0, -4.0, dist=24.0, angle=10, push=0.08, y=9.5, h=6.5, dur=d, fov=54,
                   shake={"f0": 0, "f1": 42, "ampDeg": [1.8, 1.3], "mode": "random", "decay": 0.9}),
    [
        A("bruno", 0.0, -4.2, yaw=0, faces=[{"f": 0, "v": "scream"}],
          scales=[{"f": 0, "v": 1.8}, {"f": 18, "v": 3.8}, {"f": sd(129, 134), "v": 3.8}], clips=[{"clip": "armsUp"}]),
        A("crowd_a", -5.2, -1.0, yaw=30, scale=0.9, faces=[{"f": 0, "v": "hollowShock"}], clips=[{"clip": "armsUp"}]),
        A("crowd_c", 5.2, -1.0, yaw=-30, scale=0.9, faces=[{"f": 0, "v": "scream"}], clips=[{"clip": "armsUp"}]),
    ],
    set_params={"showCars": True, "showTaxi": True},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
    shadow={"focus": [0, 6, -4], "extent": 28},
    sfx=[{"type": "thunder", "word": 129, "gain": -2}, {"type": "whoosh_quick", "word": 131, "gain": -4}],
)

add_shot(
    "s16_giant_stomping", 135, 147, "hussStreet", "DUSK_MAGENTA",
    lambda d: wide(0.0, -3.5, dist=26.0, angle=-14, push=0.14, y=9.0, h=6.8, dur=d, fov=54,
                   shake={"f0": 6, "f1": d, "ampDeg": [1.1, 0.8], "mode": "alt", "decay": 1.0}),
    [
        A("bruno", 0.0, -8.5, yaw=0, scale=3.6, faces=[{"f": 0, "v": "grittedAngry"}],
          path=[{"f": 0, "pos": [0.0, -9.5]}, {"f": sd(135, 147), "pos": [0.0, -1.5]}], clips=[{"clip": "walk"}]),
        A("crowd_a", -5.8, -0.5, yaw=150, scale=0.85, faces=[{"f": 0, "v": "hollowShock"}], clips=[{"clip": "runLeaning"}]),
        A("crowd_b", 5.8, -0.5, yaw=-150, scale=0.85, faces=[{"f": 0, "v": "scream"}], clips=[{"clip": "runLeaning"}]),
    ],
    set_params={"showCars": True, "showTaxi": True},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
    shadow={"focus": [0, 6, -4], "extent": 30},
)

add_shot(
    "s17_crowd_grow_panic", 148, 156, "hussStreet", "DUSK_MAGENTA",
    lambda d: wide(0.0, -2.5, dist=17.0, angle=8, push=0.12, y=5.5, h=5.8, dur=d),
    [
        A("crowd_a", -3.2, -2.0, yaw=20, faces=[{"f": 0, "v": "angryTalk"}],
          scales=[{"f": 0, "v": 1.0}, {"f": max(20, sd(148, 156) - 5), "v": 1.75}], clips=[{"clip": "castUpBoth"}]),
        A("crowd_b", 0.0, -2.6, yaw=0, faces=[{"f": 0, "v": "scream"}],
          scales=[{"f": 0, "v": 1.0}, {"f": max(20, sd(148, 156) - 5), "v": 1.68}], clips=[{"clip": "armsUp"}]),
        A("crowd_c", 3.2, -2.0, yaw=-20, faces=[{"f": 0, "v": "angryFrown"}],
          scales=[{"f": 0, "v": 1.0}, {"f": max(20, sd(148, 156) - 5), "v": 1.72}], clips=[{"clip": "castForward"}]),
    ],
    set_params={"showCars": False, "showTaxi": False},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
)

add_shot(
    "s18_bowling_pins", 157, 168, "hussStreet", "DUSK_MAGENTA",
    lambda d: med(0.0, -2.2, dist=14.0, angle=-12, push=0.14, y=5.0, h=5.2, dur=d,
                  shake={"f0": 10, "f1": 55, "ampDeg": [1.3, 0.9], "mode": "random", "decay": 1.0}),
    [
        A("crowd_a", -2.2, -2.0, yaw=40, scale=1.55, faces=[{"f": 0, "v": "hollowShock"}],
          path=[{"f": 0, "pos": [-3.8, -2.0]}, {"f": sd(157, 168), "pos": [-1.2, -2.0]}], clips=[{"clip": "shrugOut"}]),
        A("crowd_c", 2.2, -2.0, yaw=-40, scale=1.55, faces=[{"f": 0, "v": "scream"}],
          path=[{"f": 0, "pos": [3.8, -2.0]}, {"f": sd(157, 168), "pos": [1.2, -2.0]}], clips=[{"clip": "armsUp"}]),
    ],
    set_params={"showCars": False, "showTaxi": False},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
    sfx=[{"type": "pop_b", "word": 161, "gain": -4}],
)

# --- ACT 4: COMPLIMENT CLIMAX & LOOP (Words 169..240) ---
add_shot(
    "s19_ollie_megaphone", 169, 182, "tacoPark", "DUSK_MAGENTA",
    lambda d: med(-1.5, -2.8, dist=11.0, angle=14, push=0.15, y=6.8, h=6.4, dur=d),
    [
        A("hero", -1.5, -2.8, yaw=20, scale=0.95, yOffset=3.2, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "pointUp"}]),
        A("mayor", 2.8, -3.0, yaw=-45, scale=1.0, faces=[{"f": 0, "v": "hollowShock"}], clips=[{"clip": "armsUp"}]),
    ],
    set_params={"showTables": False, "showTruck": True, "showRestroom": False, "clockHour": 5},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
    sfx=[{"type": "whoosh_quick", "word": 178, "gain": -6}],
)

add_shot(
    "s20_eyebrows_zap", 183, 192, "tacoPark", "DUSK_MAGENTA",
    lambda d: wide(0.0, -4.0, dist=24.0, angle=12, push=0.1, y=8.2, h=6.6, dur=d, fov=53,
                   shake={"f0": max(10, d - 26), "f1": d, "ampDeg": [1.5, 1.0], "mode": "random", "decay": 1.0}),
    [
        A("bruno", 0.5, -5.0, yaw=0, faces=[{"f": 0, "v": "hollowShock"}],
          scales=[{"f": 0, "v": 3.4}, {"f": max(20, sd(183, 192) - 28), "v": 3.4}, {"f": max(30, sd(183, 192) - 12), "v": 2.4}], clips=[{"clip": "armsUp"}]),
        A("hero", -5.2, -1.5, yaw=45, scale=0.95, yOffset=2.6, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "castForward"}]),
    ],
    set_params={"showTables": False, "showTruck": True, "showRestroom": False, "clockHour": 5},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
    shadow={"focus": [0, 5, -4], "extent": 26},
    sfx=[{"type": "pop", "word": 190, "gain": -3}],
)

add_shot(
    "s21_sourdough_zap", 193, 200, "tacoPark", "DUSK_MAGENTA",
    lambda d: med(0.0, -3.6, dist=15.0, angle=-10, push=0.14, y=5.5, h=5.4, dur=d,
                  shake={"f0": max(10, d - 22), "f1": d, "ampDeg": [1.4, 0.9], "mode": "random", "decay": 1.0}),
    [
        A("bruno", 0.0, -3.8, yaw=0, faces=[{"f": 0, "v": "scream"}],
          scales=[{"f": 0, "v": 2.4}, {"f": max(20, sd(193, 200) - 24), "v": 2.4}, {"f": max(26, sd(193, 200) - 8), "v": 1.25}], clips=[{"clip": "shrugOut"}]),
    ],
    set_params={"showTables": False, "showTruck": True, "showRestroom": False, "clockHour": 5},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
    sfx=[{"type": "pop_b", "word": 198, "gain": -3}],
)

add_shot(
    "s22_precious_cupcake", 201, 206, "tacoPark", "DUSK_MAGENTA",
    lambda d: close(-1.5, -2.8, dist=7.2, angle=10, push=0.14, y=6.8, h=6.4, dur=d, whip="in"),
    [
        A("hero", -1.5, -2.8, yaw=12, scale=0.95, yOffset=3.2, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "armsUp"}]),
    ],
    set_params={"showTables": False, "showTruck": True, "showRestroom": False, "clockHour": 5},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
)

add_shot(
    "s23_poof_salsa", 207, 221, "festivalPlaza", "DUSK_MAGENTA",
    lambda d: med(0.0, -3.0, dist=13.5, angle=4, push=0.16, y=3.9, h=5.0, dur=d,
                  shake={"f0": 0, "f1": 24, "ampDeg": [1.5, 1.0], "mode": "random", "decay": 1.0}),
    [
        A("bruno", 0.0, -2.0, yaw=0, faces=[{"f": 0, "v": "scream"}, {"f": 28, "v": "hollowShock"}],
          scales=[{"f": 0, "v": 1.25}, {"f": 18, "v": 0.30}, {"f": sd(207, 221), "v": 0.30}], clips=[{"clip": "armsUp"}]),
        A("crowd_a", -3.4, -3.6, yaw=35, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "cheerLoop"}]),
        A("crowd_c", 3.4, -3.6, yaw=-35, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "wave"}]),
    ],
    set_params={"showFerris": True, "showStalls": True, "showSalsaCup": True, "showFlowerpot": False},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
    sfx=[{"type": "thunder", "word": 207, "gain": -3}, {"type": "pop_soft", "word": 221, "gain": -4}],
)

add_shot(
    "s24_tiny_flowerpot", 222, 230, "festivalPlaza", "DUSK_MAGENTA",
    lambda d: close(0.0, -2.2, dist=7.6, angle=-10, push=0.12, y=3.6, h=4.4, dur=d),
    [
        A("bruno", 0.0, -2.1, yaw=0, scale=0.36, yOffset=2.75, faces=[{"f": 0, "v": "dotSmile"}], clips=[{"clip": "wave"}]),
    ],
    set_params={"showFerris": True, "showStalls": True, "showSalsaCup": False, "showFlowerpot": True},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
    sfx=[{"type": "bell_pop", "word": 230, "gain": -5}],
)

add_shot(
    "s25_loop_ending", 231, 240, "hussStreet", "DUSK_MAGENTA",
    lambda d: wide(0.0, -3.0, dist=16.5, angle=6, push=0.14, y=4.0, h=5.6, dur=d),
    [
        A("hero", 0.0, -2.4, yaw=0, scale=1.0, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "wave"}]),
        A("crowd_a", -3.2, -3.2, yaw=20, scale=0.72, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "cheerLoop"}]),
        A("crowd_b", 3.2, -3.2, yaw=-20, scale=1.18, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "armsUp"}]),
    ],
    set_params={"showCars": True, "showTaxi": True},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
)

story = {
    "fps": 30,
    "width": 1080,
    "height": 1920,
    "cast": cast_data,
    "shots": shots,
}

pathlib.Path("projects/shrink-town/story.json").write_text(json.dumps(story, indent=2))
pathlib.Path("projects/shrink-town/sounds.json").write_text(json.dumps(sounds, indent=2))
print(f"Wrote story.json ({len(shots)} shots) and sounds.json ({len(sounds)} sounds)")
