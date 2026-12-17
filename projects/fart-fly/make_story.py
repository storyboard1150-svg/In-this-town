import json
import math

with open("projects/fart-fly/words.json") as f:
    data = json.load(f)
words = data["words"] if isinstance(data, dict) else data


def wf(word_idx):
    return round(words[word_idx]["t"] * 30)


def A(char, x, z, yaw=0, face="neutralTalk", faces=None, clips=None, talk=None, look=None, to=None):
    if faces is None:
        faces = [{"f": 0, "v": face}]
    d = {"character": char, "pos": [x, z], "faces": faces}
    if yaw is not None:
        d["yaw"] = yaw
    if clips:
        d["clips"] = [{**c, "at": 0} if ("at" not in c and "word" not in c) else c for c in clips]
    if talk is not None:
        d["talk"] = talk
    if look is not None:
        d["look"] = look
    if to is not None:
        d["to"] = to
    return d


def med(tx, tz, dist=12.0, angle=0.0, push=0.16, y=3.6, h=4.6, whip=None, shake=None):
    rad = math.radians(angle)
    dx, dz = math.sin(rad) * dist, math.cos(rad) * dist
    ex, ez = dx * (1.0 - push), dz * (1.0 - push)
    keys = []
    if whip == "in":
        keys.append({"f": -1, "pos": [round(tx + dx, 2), h, round(tz + dz, 2)], "target": [round(tx + 7.0, 2), y, round(tz, 2)]})
        keys.append({"f": 4, "pos": [round(tx + dx * 0.96, 2), h, round(tz + dz * 0.96, 2)], "target": [tx, y, tz], "ease": "easeOutCubic"})
        keys.append({"u": 1, "pos": [round(tx + ex, 2), h, round(tz + ez, 2)], "target": [tx, y, tz], "ease": "linear"})
    else:
        keys.append({"u": 0, "pos": [round(tx + dx, 2), h, round(tz + dz, 2)], "target": [tx, y, tz]})
        keys.append({"u": 1, "pos": [round(tx + ex, 2), h, round(tz + ez, 2)], "target": [tx, y, tz], "ease": "linear"})
    cam = {"fov": 46, "keys": keys}
    if shake:
        cam["shake"] = [shake]
    return cam


def close(tx, tz, dist=7.6, angle=0.0, push=0.1, y=4.55, h=4.7, whip=None, shake=None):
    return med(tx, tz, dist=dist, angle=angle, push=push, y=y, h=h, whip=whip, shake=shake)


def wide(tx, tz, dist=18.5, angle=8.0, push=0.16, y=3.8, h=6.2, fov=48, shake=None):
    rad = math.radians(angle)
    dx, dz = math.sin(rad) * dist, math.cos(rad) * dist
    ex, ez = dx * (1.0 - push), dz * (1.0 - push)
    cam = {
        "fov": fov,
        "keys": [
            {"u": 0, "pos": [round(tx + dx, 2), h, round(tz + dz, 2)], "target": [tx, y, tz]},
            {"u": 1, "pos": [round(tx + ex, 2), round(h * 0.92, 2), round(tz + ez, 2)], "target": [tx, y, tz], "ease": "linear"},
        ],
    }
    if shake:
        cam["shake"] = [shake]
    return cam


def drone(x0, y0, z0, x1, y1, z1, tx, ty, tz, fov=50):
    return {
        "fov": fov,
        "keys": [
            {"u": 0, "pos": [x0, y0, z0], "target": [tx, ty, tz]},
            {"u": 1, "pos": [x1, y1, z1], "target": [tx, ty, tz - 5.0], "ease": "easeOutCubic"},
        ],
    }


def track(x0, z0, x1, z1, dist=11.5, angle=14.0, y=3.7, h=4.6, shake=None):
    rad = math.radians(angle)
    dx, dz = math.sin(rad) * dist, math.cos(rad) * dist
    cam = {
        "fov": 46,
        "keys": [
            {"u": 0, "pos": [round(x0 + dx, 2), h, round(z0 + dz, 2)], "target": [x0, y, z0]},
            {"u": 1, "pos": [round(x1 + dx * 0.9, 2), h, round(z1 + dz * 0.9, 2)], "target": [x1, y, z1], "ease": "linear"},
        ],
    }
    if shake:
        cam["shake"] = [shake]
    return cam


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
    "fog": {"color": "#d1a396", "density": 0.0032},
    "lights": {
        "hemi": {"sky": "#f7ccb0", "ground": "#463d4f", "intensity": 1.32},
        "key": {"color": "#ffd299", "intensity": 2.25, "from": [-0.58, 0.62, 0.72], "shadow": True},
    },
    "post": {
        "toneMapping": "aces",
        "exposure": 1.05,
        "bloom": {"strength": 0.21, "radius": 0.55, "threshold": 0.95},
        "ao": {"radius": 1.4, "intensity": 0.95},
        "grade": {"saturation": 1.15, "contrast": 1.06, "lift": [0.01, 0.008, 0.02], "gain": [1.05, 1.0, 0.94], "gamma": 1.0, "vignette": 0.09},
    },
}

SKY_HEAVEN = {
    "sky": {
        "top": "#3e4b8c",
        "horizon": "#ffba8a",
        "gradientHeight": 0.48,
        "haze": "#f5c4a2",
        "hazeHeight": 0.06,
        "cloudLight": "#fff0de",
        "cloudDark": "#a385a8",
        "cloudCover": 0.38,
        "cloudScale": 1.15,
        "cloudSeed": 12,
    },
    "fog": {"color": "#e0b4a2", "density": 0.0028},
    "lights": {
        "hemi": {"sky": "#ffe0c7", "ground": "#69566e", "intensity": 1.42},
        "key": {"color": "#ffd9a6", "intensity": 2.3, "from": [-0.5, 0.66, 0.7], "shadow": True},
    },
    "post": {
        "toneMapping": "aces",
        "exposure": 1.06,
        "bloom": {"strength": 0.22, "radius": 0.58, "threshold": 0.94},
        "ao": {"radius": 1.35, "intensity": 0.9},
        "grade": {"saturation": 1.16, "contrast": 1.05, "lift": [0.01, 0.01, 0.02], "gain": [1.06, 1.01, 0.94], "gamma": 1.0, "vignette": 0.08},
    },
}

EMBERS = {"type": "embers", "count": 95, "box": [20, 10, 12], "centre": [0, 4.8, -4], "size": 0.14, "gain": 1.6}

shots = []


def add_shot(sid, w0, w1, set_id, look, cam, actors, vfx=None, set_params=None, look_over=None, sfx=None):
    f0 = wf(w0)
    f1 = wf(w1 + 1) if w1 + 1 < len(words) else round(data["speech_end"] * 30) + 12
    dur = max(20, f1 - f0)
    s = {
        "id": sid,
        "frames": dur,
        "set": set_id,
        "look": look,
        "actors": actors,
        "camera": cam,
    }
    if len(shots) > 0:
        s["cue"] = w0
    if vfx:
        s["vfx"] = vfx
    if set_params:
        s["setParams"] = set_params
    if look_over:
        s["lookOverrides"] = look_over
    if sfx:
        s["sfx"] = sfx
    shots.append(s)


# --- ACT 1: SKY-HIGH HOOK & TOWN RULE (Words 0..52) ---
add_shot(
    "s01_sky_opener", 0, 7, "skySpire", "PEACH_HIGHKEY",
    drone(0.0, 9.8, 15.5, 0.0, 6.2, 6.8, 0.0, 4.0, -9.0, fov=50),
    [
        A("crowd_a", -2.8, -2.0, yaw=20, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "armsUp"}]),
        A("crowd_b", 2.8, -2.4, yaw=-25, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "cheerLoop"}]),
    ],
    look_over=SKY_HEAVEN, vfx=[EMBERS],
    sfx=[{"type": "whoosh_quick", "word": 4, "gain": -6}],
)

add_shot(
    "s02_empty_street", 8, 15, "hussStreet", "DUSK_MAGENTA",
    wide(0.0, -6.0, dist=17.5, angle=12, push=0.14, y=3.8, h=5.8),
    [
        A("crowd_c", -7.6, -4.0, yaw=25, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "wave"}]),
    ],
    set_params={"showCars": False, "showTaxi": False, "showBench": False},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
    sfx=[{"type": "pop_soft", "word": 12}],
)

add_shot(
    "s03_taco_float", 16, 21, "tacoPark", "DUSK_MAGENTA",
    med(-2.2, -3.2, dist=10.5, angle=-14, push=0.16, y=3.6, h=4.5),
    [
        A("crowd_a", -2.2, -3.2, yaw=15, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "castUpBoth"}]),
        A("crowd_b", 1.2, -3.4, yaw=-25, faces=[{"f": 0, "v": "bigHappy"}]),
    ],
    set_params={"showTables": True, "showTruck": True, "showRestroom": False, "clockHour": 9},
    look_over=SUNSET_GOLD,
)

add_shot(
    "s04_chili_clouds", 22, 26, "skySpire", "PEACH_HIGHKEY",
    wide(0.0, -4.0, dist=15.0, angle=-12, push=0.18, y=4.6, h=5.6),
    [
        A("crowd_b", 0.0, -3.0, yaw=0, faces=[{"f": 0, "v": "scream"}], clips=[{"clip": "armsUp"}]),
    ],
    look_over=SKY_HEAVEN, vfx=[EMBERS],
)

add_shot(
    "s05_poot_zoom_1", 27, 29, "skySpire", "PEACH_HIGHKEY",
    close(0.0, -3.0, dist=7.2, angle=10, push=0.14, whip="in", shake={"f0": 4, "f1": 34, "ampDeg": [1.0, 0.7], "mode": "random", "decay": 1.0}),
    [
        A("crowd_b", 0.0, -3.0, yaw=0, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "armsUp"}]),
    ],
    look_over=SKY_HEAVEN, vfx=[EMBERS],
    sfx=[{"type": "pop", "word": 27}, {"type": "pop_b", "word": 28}, {"type": "whoosh_quick", "word": 29}],
)

add_shot(
    "s06_cushioned_roofs", 30, 41, "hussStreet", "DUSK_MAGENTA",
    wide(0.0, -5.0, dist=17.5, angle=-14, push=0.14, y=4.4, h=6.4),
    [
        A("crowd_a", -7.8, -4.0, yaw=30, faces=[{"f": 0, "v": "dotSmile"}], clips=[{"clip": "pointUp"}]),
        A("crowd_c", 7.8, -4.5, yaw=-35, faces=[{"f": 0, "v": "happyArcs"}]),
    ],
    set_params={"showCars": False, "showTaxi": False},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
)

add_shot(
    "s07_mayor_nora_glides", 42, 52, "tacoPark", "DUSK_MAGENTA",
    med(0.0, -3.2, dist=11.0, angle=14, push=0.14, y=3.7, h=4.5),
    [
        A("mayor", 0.0, -3.2, yaw=15, faces=[{"f": 0, "v": "smug"}], clips=[{"clip": "presentPlate"}]),
        A("crowd_a", -3.0, -3.8, yaw=35, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "wave"}]),
    ],
    set_params={"showTables": False, "showTruck": False, "showRestroom": False, "clockHour": 10},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
    sfx=[{"type": "bell_pop", "word": 52}],
)

# --- ACT 2: BENNY & RIVAL GABE (Words 53..90) ---
add_shot(
    "s08_meet_benny", 53, 58, "tacoPark", "DUSK_MAGENTA",
    close(0.0, -2.5, dist=7.6, angle=10, push=0.1, whip="in"),
    [
        A("hero", 0.0, -2.5, yaw=8, faces=[{"f": 0, "v": "dotSmile"}, {"f": 25, "v": "bigHappy"}], clips=[{"clip": "wave"}], talk=[53, 58]),
    ],
    set_params={"showTables": False, "showTruck": True, "showRestroom": False, "clockHour": 10},
    look_over=SUNSET_GOLD,
)

add_shot(
    "s09_benny_cant_fly", 59, 68, "tacoPark", "DUSK_MAGENTA",
    med(0.0, -2.5, dist=10.5, angle=-14, push=0.12, y=3.6, h=4.5),
    [
        A("hero", 0.0, -2.5, yaw=0, faces=[{"f": 0, "v": "worried"}, {"f": 38, "v": "deadpan"}], clips=[{"clip": "shrugOut"}]),
    ],
    set_params={"showTables": True, "showTruck": True, "showRestroom": False, "clockHour": 10},
    look_over=SUNSET_GOLD,
    sfx=[{"type": "pop_soft", "word": 66}],
)

add_shot(
    "s10_gabe_laughs", 69, 76, "skySpire", "PEACH_HIGHKEY",
    med(0.0, -3.0, dist=10.5, angle=16, push=0.14, y=3.8, h=4.4),
    [
        A("gabe", 0.0, -3.0, yaw=-15, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "armsUp"}]),
    ],
    look_over=SKY_HEAVEN, vfx=[EMBERS],
    sfx=[{"type": "pop_b", "word": 72}],
)

add_shot(
    "s11_ground_boy_yell", 77, 90, "skySpire", "PEACH_HIGHKEY",
    close(0.0, -3.0, dist=7.6, angle=-12, push=0.12),
    [
        A("gabe", 0.0, -3.0, yaw=12, faces=[{"f": 0, "v": "smug"}, {"f": 40, "v": "laugh"}], clips=[{"clip": "pointUp"}], talk=[77, 81]),
    ],
    look_over=SKY_HEAVEN, vfx=[EMBERS],
)

# --- ACT 3: SKY-HIGH LANTERN RACE & TRIPLE-BEAN SPECIAL (Words 91..135) ---
add_shot(
    "s12_lantern_race_wide", 91, 106, "skySpire", "PEACH_HIGHKEY",
    wide(0.0, -6.0, dist=18.0, angle=10, push=0.16, y=5.0, h=6.2),
    [
        A("crowd_a", -3.8, -2.5, yaw=20, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "cheerLoop"}]),
        A("crowd_b", 0.0, -2.8, yaw=0, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "wave"}]),
        A("crowd_c", 3.8, -2.5, yaw=-20, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "cheerLoop"}]),
    ],
    look_over=SKY_HEAVEN, vfx=[EMBERS],
    sfx=[{"type": "crowd_cheer", "word": 98, "gain": -10}, {"type": "money", "word": 104, "gain": -5}],
)

add_shot(
    "s13_taco_truck_order", 107, 120, "tacoPark", "DUSK_MAGENTA",
    med(-6.5, -5.2, dist=10.5, angle=22, push=0.14, y=3.5, h=4.4),
    [
        A("hero", -6.2, -4.6, yaw=-35, faces=[{"f": 0, "v": "deadpan"}, {"f": 45, "v": "smug"}], clips=[{"clip": "reachForward"}], talk=[114, 118]),
    ],
    set_params={"showTruck": True, "showTables": False, "showRestroom": False, "clockHour": 10.5},
    look_over=SUNSET_GOLD,
    sfx=[{"type": "pop_c", "word": 117}],
)

add_shot(
    "s14_whistle_launch", 121, 132, "skySpire", "PEACH_HIGHKEY",
    wide(0.0, -4.0, dist=16.5, angle=-12, push=0.18, y=4.6, h=5.8),
    [
        A("gabe", -2.4, -2.8, yaw=12, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "armsUp"}]),
        A("crowd_a", 2.2, -2.8, yaw=-12, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "castUpBoth"}]),
    ],
    look_over=SKY_HEAVEN, vfx=[EMBERS],
    sfx=[{"type": "bell_pop", "word": 125}, {"type": "whoosh_quick", "word": 128}],
)

add_shot(
    "s15_poot_zoom_2", 133, 135, "skySpire", "PEACH_HIGHKEY",
    close(0.0, -2.8, dist=7.6, angle=8, push=0.16, whip="in", shake={"f0": 0, "f1": 36, "ampDeg": [1.1, 0.8], "mode": "random", "decay": 0.9}),
    [
        A("gabe", -1.4, -2.8, yaw=10, faces=[{"f": 0, "v": "scream"}], clips=[{"clip": "armsUp"}]),
        A("crowd_a", 1.4, -2.8, yaw=-10, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "armsUp"}]),
    ],
    look_over=SKY_HEAVEN, vfx=[EMBERS],
    sfx=[{"type": "pop", "word": 133}, {"type": "pop_b", "word": 134}, {"type": "whoosh_quick", "word": 135}],
)

# --- ACT 4: STUCK ON GRASS → SNEEZE BOOM! (Words 136..209) ---
add_shot(
    "s16_stomach_jet_engine", 136, 144, "tacoPark", "DUSK_MAGENTA",
    close(0.0, -2.8, dist=7.8, angle=-10, push=0.12, shake={"f0": 18, "f1": 48, "ampDeg": [1.2, 0.9], "mode": "random", "decay": 1.0}),
    [
        A("hero", 0.0, -2.8, yaw=5, faces=[{"f": 0, "v": "grittedAngry"}, {"f": 55, "v": "blank"}], clips=[{"clip": "rest"}]),
    ],
    set_params={"showTables": True, "showTruck": False, "showRestroom": False, "clockHour": 11},
    look_over=SUNSET_GOLD,
    sfx=[{"type": "thunder", "word": 138, "gain": -8}],
)

add_shot(
    "s17_stuck_on_grass", 145, 157, "tacoPark", "DUSK_MAGENTA",
    wide(0.0, -7.5, dist=18.5, angle=8, push=0.16, y=6.2, h=5.2),
    [
        A("hero", -1.4, -2.6, yaw=160, faces=[{"f": 0, "v": "worried"}]),
    ],
    set_params={"showClockTower": True, "showTables": False, "showTruck": False, "showRestroom": False, "clockHour": 11},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
)

add_shot(
    "s18_suddenly_sneezed", 158, 160, "tacoPark", "DUSK_MAGENTA",
    close(0.0, -2.6, dist=6.8, angle=10, push=0.16),
    [
        A("hero", 0.0, -2.6, yaw=8, faces=[{"f": 0, "v": "hollowShock"}], clips=[{"clip": "armsUp"}]),
    ],
    set_params={"showTables": False, "showTruck": False, "showRestroom": False},
    look_over=SUNSET_GOLD,
    sfx=[{"type": "riser_burst", "word": 158, "gain": -6}],
)

add_shot(
    "s19_boom_rocket_blast", 161, 179, "skySpire", "PEACH_HIGHKEY",
    track(-3.0, -2.0, 2.5, -5.0, dist=11.0, angle=18, y=4.2, h=4.8, shake={"f0": 0, "f1": 65, "ampDeg": [1.8, 1.4], "mode": "random", "decay": 0.6}),
    [
        A("hero", -3.0, -2.0, yaw=65, faces=[{"f": 0, "v": "scream"}], clips=[{"clip": "runLeaning"}], to=[2.5, -5.0]),
        A("gabe", 1.8, -3.2, yaw=-45, faces=[{"f": 0, "v": "hollowShock"}]),
    ],
    look_over=SKY_HEAVEN, vfx=[EMBERS],
    sfx=[{"type": "thunder", "word": 161, "gain": -3}, {"type": "whoosh_quick", "word": 165}],
)

add_shot(
    "s20_gabe_shocked_scream", 180, 189, "skySpire", "PEACH_HIGHKEY",
    close(1.8, -3.2, dist=7.6, angle=-14, push=0.14, whip="in"),
    [
        A("gabe", 1.8, -3.2, yaw=-15, faces=[{"f": 0, "v": "hollowShock"}, {"f": 28, "v": "scream"}], clips=[{"clip": "armsUp"}], talk=[180, 189]),
    ],
    look_over=SKY_HEAVEN, vfx=[EMBERS],
    sfx=[{"type": "crowd_panic", "word": 180, "gain": -10}],
)

add_shot(
    "s21_grab_finish_ribbon", 190, 199, "skySpire", "PEACH_HIGHKEY",
    med(0.0, -6.5, dist=11.0, angle=10, push=0.18, y=4.4, h=5.0),
    [
        A("hero", 0.0, -6.0, yaw=0, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "armsUp"}]),
    ],
    set_params={"showRibbon": True},
    look_over=SKY_HEAVEN, vfx=[EMBERS],
)

add_shot(
    "s22_ding_money_rain", 200, 209, "skySpire", "PEACH_HIGHKEY",
    wide(0.0, -4.0, dist=15.5, angle=-12, push=0.14, y=4.2, h=5.2),
    [
        A("hero", 0.0, -3.2, yaw=0, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "cheerLoop"}]),
        A("crowd_a", -3.4, -2.5, yaw=25, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "wave"}]),
        A("crowd_c", 3.4, -2.5, yaw=-25, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "cheerLoop"}]),
    ],
    look_over=SKY_HEAVEN, vfx=[EMBERS],
    sfx=[{"type": "bell_pop", "word": 200}, {"type": "money", "word": 202, "gain": -2}],
)

# --- ACT 5: SPARE BURRITO CODA & SEAMLESS LOOP (Words 210..228) ---
add_shot(
    "s23_gabe_burrito", 210, 218, "tacoPark", "DUSK_MAGENTA",
    med(0.0, -3.0, dist=10.5, angle=14, push=0.12, y=3.6, h=4.5),
    [
        A("gabe", -1.4, -3.0, yaw=20, faces=[{"f": 0, "v": "deadpan"}], clips=[{"clip": "presentPlate"}]),
        A("hero", 1.6, -3.0, yaw=-25, faces=[{"f": 0, "v": "smug"}], clips=[{"clip": "wave"}]),
    ],
    set_params={"showTables": True, "showTruck": True, "showRestroom": False, "clockHour": 11},
    look_over=SUNSET_GOLD, vfx=[EMBERS],
)

add_shot(
    "s24_sky_loop_finale", 219, 228, "skySpire", "PEACH_HIGHKEY",
    drone(0.0, 6.2, 6.8, 0.0, 9.8, 15.5, 0.0, 4.0, -9.0, fov=50),
    [
        A("crowd_a", -2.8, -2.0, yaw=20, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "armsUp"}]),
        A("crowd_b", 2.8, -2.4, yaw=-25, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "cheerLoop"}]),
    ],
    look_over=SKY_HEAVEN, vfx=[EMBERS],
    sfx=[{"type": "money", "word": 228, "gain": -6}],
)

story = {
    "title": "In This Town, Every Fart Makes You Fly",
    "fps": 30,
    "width": 720,
    "height": 960,
    "shots": shots,
}

with open("projects/fart-fly/story.json", "w") as f:
    json.dump(story, f, indent=2)

total_frames = sum(s["frames"] for s in shots)
print(f"Wrote {len(shots)} shots, {total_frames} frames ({total_frames/30:.2f}s), mean {total_frames/len(shots)/30:.2f}s/shot")
