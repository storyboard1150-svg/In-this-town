import json
import math

with open("projects/hold-it/words.json") as f:
    data = json.load(f)
words = data["words"] if isinstance(data, dict) else data


def wf(word_idx):
    return round(words[word_idx]["t"] * 30)


def A(char, x, z, yaw=0, face="neutralTalk", faces=None, clips=None, talk=None, look=None, to=None, path=None):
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
    if path is not None:
        d["path"] = path
    return d


def med(tx, tz, dist=13.0, angle=0.0, push=0.14, y=3.6, h=4.6, whip=None, shake=None):
    rad = math.radians(angle)
    dx = math.sin(rad) * dist
    dz = math.cos(rad) * dist
    ex = math.sin(rad) * dist * (1.0 - push)
    ez = math.cos(rad) * dist * (1.0 - push)
    keys = []
    if whip == "in":
        keys.append({"f": -1, "pos": [round(tx + dx, 2), h, round(tz + dz, 2)], "target": [round(tx + 6.5, 2), y, round(tz, 2)]})
        keys.append({"f": 4, "pos": [round(tx + dx * 0.96, 2), h, round(tz + dz * 0.96, 2)], "target": [tx, y, tz], "ease": "easeOutCubic"})
        keys.append({"u": 1, "pos": [round(tx + ex, 2), h, round(tz + ez, 2)], "target": [tx, y, tz], "ease": "linear"})
    else:
        keys.append({"u": 0, "pos": [round(tx + dx, 2), h, round(tz + dz, 2)], "target": [tx, y, tz]})
        keys.append({"u": 1, "pos": [round(tx + ex, 2), h, round(tz + ez, 2)], "target": [tx, y, tz], "ease": "linear"})
    cam = {"fov": 46, "keys": keys}
    if shake:
        cam["shake"] = [shake]
    return cam


def close(tx, tz, dist=8.2, angle=0.0, push=0.08, y=4.55, h=4.7, whip=None, shake=None):
    return med(tx, tz, dist=dist, angle=angle, push=push, y=y, h=h, whip=whip, shake=shake)


def wide(tx, tz, dist=19.5, angle=8.0, push=0.14, y=4.0, h=6.4, fov=48, shake=None):
    rad = math.radians(angle)
    dx = math.sin(rad) * dist
    dz = math.cos(rad) * dist
    ex = math.sin(rad) * dist * (1.0 - push)
    ez = math.cos(rad) * dist * (1.0 - push)
    cam = {
        "fov": fov,
        "keys": [
            {"u": 0, "pos": [round(tx + dx, 2), h, round(tz + dz, 2)], "target": [tx, y, tz]},
            {"u": 1, "pos": [round(tx + ex, 2), round(h * 0.95, 2), round(tz + ez, 2)], "target": [tx, y, tz], "ease": "linear"},
        ],
    }
    if shake:
        cam["shake"] = [shake]
    return cam


def track(x0, z0, x1, z1, dist=13.5, angle=14.0, y=3.7, h=4.7, shake=None):
    rad = math.radians(angle)
    dx = math.sin(rad) * dist
    dz = math.cos(rad) * dist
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


# --- Upgraded ACES Lighting Presets ---
SCHOOL_WARM = {
    "fog": {"color": "#dfd4c0", "density": 0.0024},
    "lights": {
        "hemi": {"sky": "#fff4de", "ground": "#7a634b", "intensity": 1.48},
        "key": {"color": "#ffe8c2", "intensity": 2.15, "from": [-0.55, 0.72, 0.72], "shadow": True},
    },
    "post": {
        "toneMapping": "aces",
        "exposure": 1.05,
        "bloom": {"strength": 0.2, "radius": 0.54, "threshold": 0.95},
        "ao": {"radius": 1.3, "intensity": 0.9},
        "grade": {"saturation": 1.1, "contrast": 1.04, "lift": [0.01, 0.005, 0.0], "gain": [1.03, 1.01, 0.96], "gamma": 1.0, "vignette": 0.08},
    },
}

PARK_SUNNY = {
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
    "fog": {"color": "#cfa497", "density": 0.0038},
    "lights": {
        "hemi": {"sky": "#f7ccb0", "ground": "#463d4f", "intensity": 1.25},
        "key": {"color": "#ffd199", "intensity": 2.2, "from": [-0.6, 0.6, 0.72], "shadow": True},
    },
    "post": {
        "toneMapping": "aces",
        "exposure": 1.05,
        "bloom": {"strength": 0.21, "radius": 0.55, "threshold": 0.95},
        "ao": {"radius": 1.4, "intensity": 0.95},
        "grade": {"saturation": 1.14, "contrast": 1.06, "lift": [0.01, 0.008, 0.02], "gain": [1.05, 1.0, 0.94], "gamma": 1.0, "vignette": 0.11},
    },
}

PARK_TENSE_GOLD = {
    "sky": {
        "top": "#3e629c",
        "horizon": "#f5c28e",
        "gradientHeight": 0.42,
        "haze": "#f0c99e",
        "hazeHeight": 0.05,
        "cloudLight": "#ffe7c9",
        "cloudDark": "#a88d82",
        "cloudCover": 0.36,
        "cloudScale": 1.15,
        "cloudSeed": 8,
    },
    "fog": {"color": "#e0c3a4", "density": 0.0038},
    "lights": {
        "hemi": {"sky": "#fce0be", "ground": "#575443", "intensity": 1.28},
        "key": {"color": "#ffcf94", "intensity": 2.25, "from": [-0.62, 0.58, 0.7], "shadow": True},
    },
    "post": {
        "toneMapping": "aces",
        "exposure": 1.04,
        "bloom": {"strength": 0.19, "radius": 0.52, "threshold": 0.96},
        "ao": {"radius": 1.4, "intensity": 0.95},
        "grade": {"saturation": 1.14, "contrast": 1.06, "lift": [0.01, 0.005, 0.0], "gain": [1.05, 1.0, 0.93], "gamma": 1.0, "vignette": 0.11},
    },
}

PARK_DUSK_FINALE = {
    "sky": {
        "top": "#2b3e73",
        "horizon": "#f2aa83",
        "gradientHeight": 0.44,
        "haze": "#eab496",
        "hazeHeight": 0.05,
        "cloudLight": "#ffe4c7",
        "cloudDark": "#8f7596",
        "cloudCover": 0.32,
        "cloudScale": 1.1,
        "cloudSeed": 11,
    },
    "fog": {"color": "#d1a89a", "density": 0.0036},
    "lights": {
        "hemi": {"sky": "#f7ccb0", "ground": "#424a59", "intensity": 1.25},
        "key": {"color": "#ffd29e", "intensity": 2.15, "from": [-0.55, 0.6, 0.72], "shadow": True},
    },
    "post": {
        "toneMapping": "aces",
        "exposure": 1.04,
        "bloom": {"strength": 0.2, "radius": 0.54, "threshold": 0.96},
        "ao": {"radius": 1.35, "intensity": 0.9},
        "grade": {"saturation": 1.13, "contrast": 1.05, "lift": [0.01, 0.01, 0.02], "gain": [1.04, 1.0, 0.95], "gamma": 1.0, "vignette": 0.09},
    },
}

shots = []


def add_shot(sid, w0, w1, set_id, look, cam, actors, vfx=None, set_params=None, look_over=None, sfx=None, sound=None):
    f0 = wf(w0)
    f1 = wf(w1 + 1) if w1 + 1 < len(words) else round(data["speech_end"] * 30) + 12
    dur = max(24, f1 - f0)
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
    if sound:
        s["sound"] = sound
    shots.append(s)


# --- ACT 1: THE RULE OF THE TOWN (Words 0..39) ---
add_shot(
    "s01_town_hook", 0, 12, "tacoPark", "PEACH_HIGHKEY",
    wide(0.0, -3.5, dist=18.5, angle=10, push=0.14, y=4.2, h=6.4, fov=48),
    [
        A("crowd_a", -2.2, -1.8, yaw=20, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "wave"}]),
        A("crowd_b", 2.0, -2.0, yaw=-25, faces=[{"f": 0, "v": "dotSmile"}], clips=[{"clip": "shrugOut"}]),
        A("crowd_c", 0.0, -3.0, yaw=0, faces=[{"f": 0, "v": "happyArcs"}]),
        A("brett", -4.8, -0.5, yaw=40, faces=[{"f": 0, "v": "laugh"}]),
    ],
    set_params={"showTables": True, "showRestroom": True, "showTruck": True, "clockHour": 9},
    look_over=PARK_SUNNY,
    vfx=[{"type": "embers", "count": 85, "box": [20, 9, 12], "centre": [0, 4.5, -4], "size": 0.13, "gain": 1.5}],
    sfx=[{"type": "pop_soft", "word": 4}],
)

add_shot(
    "s02_rumble_bathroom", 13, 20, "schoolRoom", "PEACH_HIGHKEY",
    med(2.8, -4.5, dist=12.5, angle=-14, push=0.14, y=3.6, h=4.6),
    [
        A("crowd_a", 1.8, -3.2, yaw=70, faces=[{"f": 0, "v": "neutralTalk"}, {"f": 30, "v": "bigHappy"}], clips=[{"clip": "walk"}], to=[5.8, -6.2]),
    ],
    set_params={"showRestroom": True, "showDesks": False, "clockHour": 9},
    look_over=SCHOOL_WARM,
    sfx=[{"type": "whoosh_quick", "word": 16}],
)

add_shot(
    "s03_every_house_school", 21, 29, "schoolRoom", "PEACH_HIGHKEY",
    wide(0.5, -3.5, dist=17.0, angle=8, push=0.12, y=3.8, h=5.6),
    [
        A("crowd_a", -2.5, -2.8, yaw=30, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "presentPlate"}]),
        A("crowd_b", 2.8, -3.8, yaw=-25, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "pointUp"}]),
    ],
    set_params={"showRestroom": True, "showSink": True, "clockHour": 9},
    look_over=SCHOOL_WARM,
    sfx=[{"type": "pop", "word": 25}, {"type": "pop_b", "word": 29}],
)

add_shot(
    "s04_mayor_speech_stall", 30, 39, "tacoPark", "PEACH_HIGHKEY",
    med(6.2, -4.2, dist=12.2, angle=-18, push=0.14, y=3.7, h=4.5),
    [
        A("mayor", 5.2, -3.2, yaw=-20, faces=[{"f": 0, "v": "bigHappy"}, {"f": 40, "v": "smug"}], clips=[{"clip": "castUpBoth"}], talk=[30, 39]),
        A("crowd_c", 2.2, -2.2, yaw=55, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "cheerLoop"}]),
        A("crowd_a", 3.4, -0.8, yaw=35, faces=[{"f": 0, "v": "dotSmile"}]),
    ],
    set_params={"showRestroom": True, "showTables": False, "clockHour": 9},
    look_over=PARK_SUNNY,
    sfx=[{"type": "crowd_cheer", "word": 34, "gain": -10}],
)

# --- ACT 2: NATE & THE SECRET RULE (Words 40..81) ---
add_shot(
    "s05_meet_nate", 40, 52, "schoolRoom", "PEACH_HIGHKEY",
    close(0.0, -2.2, dist=8.6, angle=10, push=0.1),
    [
        A("hero", 0.0, -2.2, yaw=8, faces=[{"f": 0, "v": "dotSmile"}, {"f": 45, "v": "bigHappy"}], clips=[{"clip": "wave", "word": 45}], talk=[40, 52]),
    ],
    set_params={"showDesks": True, "clockHour": 9},
    look_over=SCHOOL_WARM,
    sfx=[{"type": "pop_soft", "word": 45}],
)

add_shot(
    "s06_secret_note_sink", 53, 66, "schoolRoom", "PEACH_HIGHKEY",
    med(-6.2, -6.4, dist=9.6, angle=26, push=0.18, y=3.9, h=4.4),
    [
        A("hero", -5.8, -5.2, yaw=-145, faces=[{"f": 0, "v": "neutralTalk"}, {"f": 40, "v": "hollowShock"}], clips=[{"clip": "reachForward", "word": 60}], talk=[53, 66]),
    ],
    set_params={"showSink": True, "showDesks": False, "clockHour": 9},
    look_over=SCHOOL_WARM,
    sfx=[{"type": "transition", "word": 53, "gain": -8}, {"type": "bell_pop", "word": 61}],
)

add_shot(
    "s07_hundred_dollar_rule", 67, 81, "schoolRoom", "PEACH_HIGHKEY",
    close(-5.8, -5.2, dist=7.6, angle=14, push=0.12),
    [
        A("hero", -5.8, -5.2, yaw=12, faces=[{"f": 0, "v": "hollowShock"}, {"f": 50, "v": "bigHappy"}], clips=[{"clip": "pointUp", "word": 74}, {"clip": "armsUp", "word": 79}], talk=[67, 81]),
    ],
    set_params={"showSink": True, "showDesks": False, "clockHour": 9},
    look_over=SCHOOL_WARM,
    sfx=[{"type": "money", "word": 79, "gain": -4}],
)

# --- ACT 3: CLASSROOM TEST (Words 82..169) ---
add_shot(
    "s08_thought_prank_test", 82, 91, "schoolRoom", "PEACH_HIGHKEY",
    med(0.0, -2.8, dist=11.0, angle=-12, push=0.12, y=3.6, h=4.5),
    [
        A("hero", 0.0, -2.8, yaw=5, faces=[{"f": 0, "v": "deadpan"}, {"f": 35, "v": "smug"}], clips=[{"clip": "shrugOut", "word": 87}]),
    ],
    set_params={"showDesks": True, "clockHour": 9},
    look_over=SCHOOL_WARM,
    sfx=[{"type": "pop_c", "word": 90}],
)

add_shot(
    "s09_nine_oclock_rumble", 92, 104, "schoolRoom", "PEACH_HIGHKEY",
    med(0.0, -3.5, dist=10.5, angle=12, push=0.15, y=3.5, h=4.4, shake={"f0": 45, "f1": 65, "ampDeg": [0.9, 0.7], "mode": "random", "decay": 1.2}),
    [
        A("hero", 0.0, -3.5, yaw=0, faces=[{"f": 0, "v": "worried"}, {"f": 35, "v": "hollowShock"}], clips=[{"clip": "rest"}]),
    ],
    set_params={"showDesks": True, "clockHour": 9},
    look_over=SCHOOL_WARM,
    sfx=[{"type": "clock_tick", "word": 92, "dur": "shot", "gain": -12}, {"type": "thunder", "word": 97, "gain": -10}],
)

add_shot(
    "s10_brett_teases", 105, 112, "schoolRoom", "PEACH_HIGHKEY",
    med(0.8, -3.0, dist=11.2, angle=-16, push=0.12, y=3.6, h=4.5),
    [
        A("hero", -0.8, -3.4, yaw=15, faces=[{"f": 0, "v": "worried"}]),
        A("brett", 2.0, -2.4, yaw=-35, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "pointUp", "word": 108}]),
    ],
    set_params={"showDesks": True, "clockHour": 9},
    look_over=SCHOOL_WARM,
    sfx=[{"type": "pop", "word": 112}],
)

add_shot(
    "s11_brett_yells", 113, 121, "schoolRoom", "PEACH_HIGHKEY",
    close(1.6, -2.4, dist=8.2, angle=-12, push=0.1),
    [
        A("brett", 1.8, -2.4, yaw=-30, faces=[{"f": 0, "v": "laugh"}, {"f": 35, "v": "bigHappy"}], clips=[{"clip": "handUpQuick", "word": 113}], talk=[113, 121]),
        A("hero", -0.6, -3.2, yaw=20, faces=[{"f": 0, "v": "hollowShock"}]),
    ],
    set_params={"showDesks": True, "clockHour": 9},
    look_over=SCHOOL_WARM,
)

add_shot(
    "s12_janitor_nods", 122, 135, "schoolRoom", "PEACH_HIGHKEY",
    med(3.4, -4.6, dist=10.5, angle=16, push=0.14, y=3.7, h=4.6),
    [
        A("janitor", 3.2, -4.8, yaw=-25, faces=[{"f": 0, "v": "dotSmile"}, {"f": 45, "v": "smug"}], clips=[{"clip": "rest"}]),
    ],
    set_params={"showMop": True, "showRestroom": True, "showDesks": False, "clockHour": 10},
    look_over=SCHOOL_WARM,
    sfx=[{"type": "pop_soft", "word": 126}],
)

add_shot(
    "s13_janitor_warning", 136, 142, "schoolRoom", "PEACH_HIGHKEY",
    close(3.2, -4.8, dist=7.8, angle=12, push=0.08),
    [
        A("janitor", 3.2, -4.8, yaw=-20, faces=[{"f": 0, "v": "smug"}, {"f": 30, "v": "neutralTalk"}], clips=[{"clip": "pointUp", "word": 139}], talk=[136, 142]),
    ],
    set_params={"showMop": True, "showDesks": False, "clockHour": 10},
    look_over=SCHOOL_WARM,
    sfx=[{"type": "bell_pop", "word": 141}],
)

add_shot(
    "s14_eleven_ding", 143, 154, "schoolRoom", "PEACH_HIGHKEY",
    close(0.0, -3.5, dist=8.0, angle=-8, push=0.14, whip="in"),
    [
        A("hero", 0.0, -3.5, yaw=5, faces=[{"f": 0, "v": "worried"}, {"f": 40, "v": "hollowShock"}], clips=[{"clip": "armsUp", "word": 150}]),
    ],
    set_params={"showDesks": True, "clockHour": 11},
    look_over=SCHOOL_WARM,
    vfx=[{"type": "embers", "count": 70, "box": [12, 8, 8], "centre": [0, 3.8, -3], "size": 0.14, "gain": 1.6}],
    sfx=[{"type": "bell_pop", "word": 150}, {"type": "money", "word": 153, "gain": -3}],
)

add_shot(
    "s15_jaw_floor", 155, 169, "schoolRoom", "PEACH_HIGHKEY",
    med(0.0, -3.5, dist=10.2, angle=12, push=0.12, y=3.5, h=4.5),
    [
        A("hero", 0.0, -3.5, yaw=0, faces=[{"f": 0, "v": "hollowShock"}, {"f": 55, "v": "bigHappy"}], clips=[{"clip": "presentPlate", "word": 161}]),
    ],
    set_params={"showDesks": True, "clockHour": 11},
    look_over=SCHOOL_WARM,
    vfx=[{"type": "embers", "count": 50, "box": [10, 6, 8], "centre": [0, 3.6, -3], "size": 0.12, "gain": 1.4}],
    sfx=[{"type": "pop_b", "word": 166}],
)

# --- ACT 4: TACO EATING CONTEST (Words 170..228) ---
add_shot(
    "s16_taco_contest_wide", 170, 184, "tacoPark", "PEACH_HIGHKEY",
    wide(0.0, -5.0, dist=19.8, angle=12, push=0.14, y=4.0, h=6.4, fov=48),
    [
        A("crowd_a", -4.2, -2.5, yaw=20, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "cheerLoop"}]),
        A("crowd_b", 0.0, -2.6, yaw=0, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "wave"}]),
        A("crowd_c", 4.2, -2.5, yaw=-25, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "cheerLoop"}]),
        A("brett", -1.8, -3.2, yaw=12, faces=[{"f": 0, "v": "bigHappy"}]),
    ],
    set_params={"showTables": True, "showClockTower": True, "showRestroom": True, "showTruck": True, "clockHour": 9},
    look_over=PARK_SUNNY,
    vfx=[{"type": "embers", "count": 90, "box": [20, 9, 12], "centre": [0, 4.5, -4], "size": 0.13, "gain": 1.5}],
    sfx=[{"type": "transition", "word": 170, "gain": -8}, {"type": "crowd_cheer", "word": 182, "gain": -10}],
)

add_shot(
    "s17_salsa_lemonade", 185, 197, "tacoPark", "PEACH_HIGHKEY",
    med(-1.5, -4.8, dist=10.5, angle=-18, push=0.16, y=3.1, h=4.2),
    [
        A("crowd_a", -3.4, -3.2, yaw=25, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "presentPlate"}]),
        A("crowd_b", 2.0, -3.2, yaw=-20, faces=[{"f": 0, "v": "happyArcs"}]),
    ],
    set_params={"showTables": True, "clockHour": 9},
    look_over=PARK_SUNNY,
    sfx=[{"type": "pop_soft", "word": 192}],
)

add_shot(
    "s18_nate_easy_money", 198, 215, "tacoPark", "PEACH_HIGHKEY",
    track(-3.2, -1.2, 0.2, -2.5, dist=11.5, angle=10, y=3.7, h=4.6),
    [
        A("hero", -3.2, -1.2, yaw=65, faces=[{"f": 0, "v": "smug"}, {"f": 55, "v": "bigHappy"}], clips=[{"clip": "walk"}], to=[0.2, -2.5], talk=[202, 215]),
    ],
    set_params={"showTables": True, "clockHour": 9},
    look_over=PARK_SUNNY,
    sfx=[{"type": "money", "word": 209, "gain": -7}],
)

add_shot(
    "s19_three_spicy_tacos", 216, 228, "tacoPark", "PEACH_HIGHKEY",
    med(-1.8, -3.4, dist=10.2, angle=14, push=0.12, y=3.5, h=4.4),
    [
        A("hero", -2.2, -3.4, yaw=12, faces=[{"f": 0, "v": "bigHappy"}, {"f": 45, "v": "dotSmile"}], clips=[{"clip": "castForward", "word": 218}]),
        A("brett", 0.5, -3.4, yaw=-25, faces=[{"f": 0, "v": "laugh"}]),
    ],
    set_params={"showTables": True, "clockHour": 9.5},
    look_over=PARK_SUNNY,
    sfx=[{"type": "pop", "word": 220}],
)

# --- ACT 5: STOMACH THUNDER & MAYOR HANK (Words 229..307) ---
add_shot(
    "s20_rumble_thunder", 229, 241, "tacoPark", "DUSK_MAGENTA",
    close(-2.0, -3.4, dist=8.2, angle=-10, push=0.12, shake={"f0": 75, "f1": 115, "ampDeg": [1.5, 1.1], "mode": "random", "decay": 1.0}),
    [
        A("hero", -2.0, -3.4, yaw=6, faces=[{"f": 0, "v": "worried"}, {"f": 45, "v": "hollowShock"}], clips=[{"clip": "rest"}]),
    ],
    set_params={"showTables": True, "clockHour": 10.2},
    look_over=PARK_TENSE_GOLD,
    sfx=[{"type": "thunder", "word": 238, "gain": -5}, {"type": "riser", "word": 239, "gain": -10}],
)

add_shot(
    "s21_brett_fourth_taco", 242, 253, "tacoPark", "DUSK_MAGENTA",
    med(-0.6, -3.4, dist=10.6, angle=16, push=0.12, y=3.6, h=4.5),
    [
        A("hero", -2.0, -3.4, yaw=18, faces=[{"f": 0, "v": "hollowShock"}]),
        A("brett", 0.6, -3.2, yaw=-40, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "cheerLoop"}, {"clip": "presentPlate", "word": 247}]),
    ],
    set_params={"showTables": True, "clockHour": 10.5},
    look_over=PARK_TENSE_GOLD,
    sfx=[{"type": "crowd_cheer", "word": 243, "gain": -12}],
)

add_shot(
    "s22_stare_clock_tower", 254, 269, "tacoPark", "DUSK_MAGENTA",
    wide(0.0, -10.5, dist=20.0, angle=6, push=0.18, y=10.5, h=5.5, fov=48),
    [
        A("hero", -1.4, -2.8, yaw=175, faces=[{"f": 0, "v": "worried"}]),
    ],
    set_params={"showClockTower": True, "showTables": False, "clockHour": 10.92},
    look_over=PARK_TENSE_GOLD,
    sfx=[{"type": "clock_tick", "word": 258, "dur": "shot", "gain": -10}],
)

add_shot(
    "s23_mayor_iced_coffee", 270, 289, "tacoPark", "DUSK_MAGENTA",
    med(-0.6, -3.0, dist=11.0, angle=-14, push=0.14, y=3.7, h=4.5),
    [
        A("hero", -2.0, -3.0, yaw=40, faces=[{"f": 0, "v": "worried"}, {"f": 55, "v": "hollowShock"}]),
        A("mayor", 1.8, -2.6, yaw=-65, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "walk"}, {"clip": "presentPlate", "word": 276}], to=[0.4, -2.8], talk=[285, 289]),
    ],
    set_params={"showTables": True, "clockHour": 10.95},
    look_over=PARK_TENSE_GOLD,
    sfx=[{"type": "pop_b", "word": 271}, {"type": "bell_pop", "word": 283}],
)

add_shot(
    "s24_tiny_sip_flashback", 290, 307, "tacoPark", "DUSK_MAGENTA",
    close(-2.0, -3.0, dist=7.6, angle=10, push=0.14),
    [
        A("hero", -2.0, -3.0, yaw=15, faces=[{"f": 0, "v": "worried"}, {"f": 40, "v": "hollowShock"}], clips=[{"clip": "reachForward", "word": 297}]),
        A("crowd_a", -4.2, -4.6, yaw=45, faces=[{"f": 0, "v": "neutralTalk"}]),
        A("crowd_b", 1.6, -4.4, yaw=-35, faces=[{"f": 0, "v": "dotSmile"}]),
    ],
    set_params={"showTables": True, "clockHour": 10.97},
    look_over=PARK_TENSE_GOLD,
    sfx=[{"type": "riser_burst", "word": 300, "gain": -8}],
)

# --- ACT 6: ROCKET SPRINT & $100 SAVE (Words 308..349) ---
add_shot(
    "s25_cold_sweat_rocket", 308, 326, "tacoPark", "DUSK_MAGENTA",
    track(-1.5, -2.5, 7.6, -5.6, dist=13.5, angle=18, y=3.6, h=4.8, shake={"f0": 40, "f1": 90, "ampDeg": [0.85, 0.65], "mode": "random", "decay": 0.8}),
    [
        A("hero", -1.5, -2.5, yaw=110, faces=[{"f": 0, "v": "hollowShock"}], clips=[{"clip": "runLeaning", "word": 318}], to=[7.6, -5.6]),
        A("brett", -3.4, -3.4, yaw=70, faces=[{"f": 0, "v": "hollowShock"}]),
        A("mayor", 0.2, -2.2, yaw=75, faces=[{"f": 0, "v": "hollowShock"}]),
    ],
    set_params={"showRestroom": True, "showTables": True, "clockHour": 10.99},
    look_over=PARK_TENSE_GOLD,
    sfx=[{"type": "whoosh_quick", "word": 319}, {"type": "crowd_panic", "word": 322, "gain": -11}],
)

add_shot(
    "s26_ding_hundred_save", 327, 349, "tacoPark", "DUSK_MAGENTA",
    med(7.8, -5.8, dist=10.5, angle=-22, push=0.14, y=3.5, h=4.5, whip="in"),
    [
        A("hero", 7.8, -5.2, yaw=150, faces=[{"f": 0, "v": "hollowShock"}, {"f": 45, "v": "bigHappy"}], clips=[{"clip": "armsUp", "word": 337}, {"clip": "runLeaning", "word": 347}], to=[9.2, -6.4]),
    ],
    set_params={"showRestroom": True, "showTables": False, "clockHour": 11},
    look_over=PARK_DUSK_FINALE,
    vfx=[{"type": "embers", "count": 90, "box": [12, 8, 8], "centre": [8.2, 3.8, -5.5], "size": 0.14, "gain": 1.6}],
    sfx=[{"type": "bell_pop", "word": 337}, {"type": "money", "word": 340, "gain": -2}],
)

# --- ACT 7: ENDING CODA (Words 350..368) ---
add_shot(
    "s27_taco_truck_coda", 350, 368, "tacoPark", "PEACH_HIGHKEY",
    track(-5.5, -3.5, -2.5, -2.0, dist=14.0, angle=14, y=3.8, h=4.9),
    [
        A("hero", -5.5, -3.5, yaw=45, faces=[{"f": 0, "v": "smug"}, {"f": 55, "v": "bigHappy"}], clips=[{"clip": "walk"}], to=[-2.5, -2.0], talk=[357, 368]),
        A("crowd_a", -8.0, -5.8, yaw=20, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "wave"}]),
        A("crowd_c", 0.5, -3.0, yaw=-45, faces=[{"f": 0, "v": "dotSmile"}]),
    ],
    set_params={"showTruck": True, "showTables": True, "showClockTower": True, "showRestroom": True, "clockHour": 11},
    look_over=PARK_DUSK_FINALE,
    vfx=[{"type": "embers", "count": 95, "box": [20, 9, 12], "centre": [-2, 4.5, -3], "size": 0.14, "gain": 1.5}],
    sfx=[{"type": "money", "word": 367, "gain": -5}],
)

story = {
    "title": "Hold It For Two Hours",
    "fps": 30,
    "width": 720,
    "height": 960,
    "shots": shots,
}

with open("projects/hold-it/story.json", "w") as f:
    json.dump(story, f, indent=2)

total_frames = sum(s["frames"] for s in shots)
print(f"Wrote {len(shots)} shots, {total_frames} frames ({total_frames/30:.2f}s), mean {total_frames/len(shots)/30:.2f}s/shot")
