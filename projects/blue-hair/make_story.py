import json
import math

with open("projects/blue-hair/words.json") as f:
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


def med(tx, tz, dist=13.5, angle=0.0, push=0.14, y=3.6, h=4.6, whip=None):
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
    return {"fov": 46, "keys": keys}


def close(tx, tz, dist=8.2, angle=0.0, push=0.07, y=4.65, h=4.75, whip=None):
    return med(tx, tz, dist=dist, angle=angle, push=push, y=y, h=h, whip=whip)


def wide(tx, tz, dist=20.0, angle=8.0, push=0.14, y=3.8, h=6.5, fov=47):
    rad = math.radians(angle)
    dx = math.sin(rad) * dist
    dz = math.cos(rad) * dist
    ex = math.sin(rad) * dist * (1.0 - push)
    ez = math.cos(rad) * dist * (1.0 - push)
    return {
        "fov": fov,
        "keys": [
            {"u": 0, "pos": [round(tx + dx, 2), h, round(tz + dz, 2)], "target": [tx, y, tz]},
            {"u": 1, "pos": [round(tx + ex, 2), round(h * 0.95, 2), round(tz + ez, 2)], "target": [tx, y, tz], "ease": "linear"},
        ],
    }


def track(x0, z0, x1, z1, dist=13.0, angle=12.0, y=3.7, h=4.6):
    rad = math.radians(angle)
    dx = math.sin(rad) * dist
    dz = math.cos(rad) * dist
    return {
        "fov": 46,
        "keys": [
            {"u": 0, "pos": [round(x0 + dx, 2), h, round(z0 + dz, 2)], "target": [x0, y, z0]},
            {"u": 1, "pos": [round(x1 + dx * 0.9, 2), h, round(z1 + dz * 0.9, 2)], "target": [x1, y, z1], "ease": "linear"},
        ],
    }


# --- Upgraded ACES Looks ---
WINTER_DAY = {
    "sky": {
        "top": "#5d84b8",
        "horizon": "#d6e4f2",
        "gradientHeight": 0.42,
        "haze": "#dce7f4",
        "hazeHeight": 0.04,
        "cloudLight": "#ffffff",
        "cloudDark": "#b6c5d9",
        "cloudCover": 0.35,
        "cloudScale": 1.1,
        "cloudSeed": 4,
    },
    "fog": {"color": "#cfddeb", "density": 0.0038},
    "lights": {
        "hemi": {"sky": "#eef4fc", "ground": "#7c8899", "intensity": 1.35},
        "key": {"color": "#fff4e6", "intensity": 2.15, "from": [-0.6, 0.72, 0.65], "shadow": True},
    },
    "post": {
        "toneMapping": "aces",
        "exposure": 1.02,
        "bloom": {"strength": 0.16, "radius": 0.5, "threshold": 0.96},
        "ao": {"radius": 1.4, "intensity": 0.9},
        "grade": {"saturation": 1.08, "contrast": 1.04, "lift": [0.0, 0.0, 0.01], "gain": [1.0, 1.0, 1.02], "gamma": 1.0, "vignette": 0.08},
    },
}

BARBER_WARM = {
    "fog": {"color": "#d8c9b8", "density": 0.0022},
    "lights": {
        "hemi": {"sky": "#f5e3cc", "ground": "#755a44", "intensity": 1.55},
        "key": {"color": "#ffe2b8", "intensity": 2.0, "from": [0.45, 0.78, 0.75], "shadow": True},
    },
    "post": {
        "toneMapping": "aces",
        "exposure": 1.04,
        "bloom": {"strength": 0.18, "radius": 0.55, "threshold": 0.95},
        "ao": {"radius": 1.3, "intensity": 0.95},
        "grade": {"saturation": 1.1, "contrast": 1.04, "lift": [0.01, 0.005, 0.0], "gain": [1.03, 1.0, 0.95], "gamma": 1.0, "vignette": 0.1},
    },
}

SNOW_DUSK = {
    "sky": {
        "top": "#2b3966",
        "horizon": "#f0a986",
        "gradientHeight": 0.42,
        "haze": "#e8b395",
        "hazeHeight": 0.05,
        "cloudLight": "#ffe1c4",
        "cloudDark": "#947899",
        "cloudCover": 0.34,
        "cloudScale": 1.1,
        "cloudSeed": 7,
    },
    "fog": {"color": "#c9a49c", "density": 0.0042},
    "lights": {
        "hemi": {"sky": "#f5cbb0", "ground": "#3f4659", "intensity": 1.15},
        "key": {"color": "#ffd29e", "intensity": 2.05, "from": [-0.6, 0.58, 0.72], "shadow": True},
    },
    "post": {
        "toneMapping": "aces",
        "exposure": 1.04,
        "bloom": {"strength": 0.2, "radius": 0.55, "threshold": 0.96},
        "ao": {"radius": 1.4, "intensity": 0.95},
        "grade": {"saturation": 1.12, "contrast": 1.05, "lift": [0.01, 0.01, 0.02], "gain": [1.04, 1.0, 0.95], "gamma": 1.0, "vignette": 0.12},
    },
}

SNOW_NIGHT = {
    "sky": {
        "top": "#121b38",
        "horizon": "#344978",
        "gradientHeight": 0.45,
        "haze": "#2a3e6b",
        "hazeHeight": 0.04,
        "cloudLight": "#586e9c",
        "cloudDark": "#141f3b",
        "cloudCover": 0.28,
        "cloudScale": 1.2,
        "cloudSeed": 9,
    },
    "fog": {"color": "#1d2947", "density": 0.0048},
    "lights": {
        "hemi": {"sky": "#6d88bd", "ground": "#1c2233", "intensity": 1.1},
        "key": {"color": "#d8e4ff", "intensity": 1.8, "from": [-0.4, 0.72, 0.8], "shadow": True},
    },
    "post": {
        "toneMapping": "aces",
        "exposure": 1.05,
        "bloom": {"strength": 0.22, "radius": 0.58, "threshold": 0.95},
        "ao": {"radius": 1.4, "intensity": 0.95},
        "grade": {"saturation": 1.1, "contrast": 1.05, "lift": [0.0, 0.0, 0.02], "gain": [0.98, 1.0, 1.06], "gamma": 1.0, "vignette": 0.14},
    },
}

SUNNY_MEMORY = {
    "sky": {
        "top": "#5d9be0",
        "horizon": "#fdecd2",
        "gradientHeight": 0.45,
        "haze": "#ffe9c7",
        "hazeHeight": 0.05,
        "cloudLight": "#ffffff",
        "cloudDark": "#d9e2ed",
        "cloudCover": 0.25,
        "cloudScale": 1.0,
        "cloudSeed": 2,
    },
    "fog": {"color": "#f5e3c8", "density": 0.003},
    "lights": {
        "hemi": {"sky": "#fff0d6", "ground": "#8f7a62", "intensity": 1.55},
        "key": {"color": "#ffdfa6", "intensity": 2.35, "from": [-0.5, 0.68, 0.68], "shadow": True},
    },
    "post": {
        "toneMapping": "aces",
        "exposure": 1.05,
        "bloom": {"strength": 0.2, "radius": 0.6, "threshold": 0.95},
        "ao": {"radius": 1.3, "intensity": 0.85},
        "grade": {"saturation": 1.15, "contrast": 1.04, "lift": [0.01, 0.005, 0.0], "gain": [1.06, 1.02, 0.94], "gamma": 1.0, "vignette": 0.06},
    },
}

SNOW = {"type": "rain", "count": 900, "box": [28, 16, 18], "centre": [0, 7, 1], "length": 0.22, "opacity": 0.55}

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


# --- ACT 1: THE LAW (Words 0..43) ---
add_shot(
    "s01_open_bridge", 0, 8, "winterBridge", "DAY_SUN",
    wide(0, -1.2, dist=18.5, angle=-14, push=0.14, y=3.5, h=5.8),
    [
        A("crowd_a", -3.8, -0.5, yaw=20, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "walk"}], to=[-2.0, 1.5]),
        A("crowd_c", 2.2, -1.0, yaw=-20, faces=[{"f": 0, "v": "smug"}], clips=[{"clip": "wave"}]),
        A("crowd_b", 5.5, -2.5, yaw=-35, faces=[{"f": 0, "v": "bigHappy"}]),
    ],
    set_params={"snowy": True, "lanterns": True, "showCocoa": True},
    look_over=WINTER_DAY,
    vfx=[SNOW],
    sfx=[{"type": "whoosh_air", "at": 2, "gain": -6}, {"type": "pop_soft_in", "word": 6}],
)

add_shot(
    "s02_hair_keeps_score", 9, 17, "winterBridge", "DAY_SUN",
    med(1.5, -0.8, dist=12.5, angle=14, push=0.12, y=3.8, h=4.6),
    [
        A("crowd_c", 1.8, -0.8, yaw=12, faces=[{"f": 0, "v": "neutralTalk"}, {"f": 28, "v": "smug"}], clips=[{"clip": "pointUp", "word": 14}]),
        A("crowd_a", -2.5, -1.2, yaw=25, faces=[{"f": 0, "v": "happyArcs"}]),
    ],
    set_params={"snowy": True, "lanterns": True},
    look_over=WINTER_DAY,
    vfx=[SNOW],
    sfx=[{"type": "pop_soft", "word": 12}],
)

add_shot(
    "s03_pale_sky_streak", 18, 26, "winterBridge", "DAY_SUN",
    close(1.8, -0.8, dist=8.2, angle=-10, push=0.07),
    [
        A("crowd_c", 1.8, -0.8, yaw=-8, faces=[{"f": 0, "v": "nervous"}, {"f": 26, "v": "worried"}], look=[0.02, -0.02]),
    ],
    set_params={"snowy": True, "lanterns": True},
    look_over=WINTER_DAY,
    vfx=[SNOW],
    sfx=[{"type": "pop_b", "word": 24}],
)

add_shot(
    "s04_cruel_lie_navy", 27, 34, "winterBridge", "DAY_SUN",
    med(0, 0, dist=12.0, angle=12, push=0.13, y=3.8, h=4.6),
    [
        A("hero", 0, 0, yaw=12, faces=[{"f": 0, "v": "deadpan"}, {"f": 28, "v": "worried"}], look=[-0.02, 0]),
        A("crowd_a", -4.2, -2.5, yaw=35, faces=[{"f": 0, "v": "angryFrown"}]),
    ],
    set_params={"snowy": True, "lanterns": True},
    look_over=WINTER_DAY,
    vfx=[SNOW],
    sound="hit",
)

add_shot(
    "s05_honest_folks", 35, 43, "winterBridge", "DAY_SUN",
    wide(0, -1.0, dist=17.5, angle=-8, push=0.12, y=3.6, h=5.5),
    [
        A("crowd_a", -3.0, -0.5, yaw=18, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "walk"}], to=[-1.2, 1.0]),
        A("crowd_b", 0.5, -1.0, yaw=0, faces=[{"f": 0, "v": "dotSmile"}], clips=[{"clip": "wave"}]),
        A("derek", 4.2, -0.8, yaw=-20, faces=[{"f": 0, "v": "smug"}]),
    ],
    set_params={"snowy": True, "lanterns": True},
    look_over=WINTER_DAY,
    vfx=[SNOW],
    sfx=[{"type": "pop_c", "word": 38}],
)

# --- ACT 2: TESS INTRO (Words 44..70) ---
add_shot(
    "s06_tess_intro", 44, 53, "winterBridge", "DUSK_MAGENTA",
    close(0, 0, dist=8.2, angle=8, push=0.07),
    [
        A("hero", 0, 0, yaw=8, faces=[{"f": 0, "v": "neutralTalk"}, {"f": 32, "v": "deadpan"}], clips=[{"clip": "shrugOut", "word": 44}], talk=[44, 53]),
    ],
    set_params={"snowy": True, "lanterns": True},
    look_over=SNOW_DUSK,
    vfx=[SNOW],
    sfx=[{"type": "bell_pop", "word": 49}],
)

add_shot(
    "s07_midnight_cobalt", 54, 65, "winterBridge", "DUSK_MAGENTA",
    med(0, 0, dist=11.8, angle=-14, push=0.14, y=3.8, h=4.6),
    [
        A("hero", 0, 0, yaw=-10, faces=[{"f": 0, "v": "worried"}, {"f": 40, "v": "neutralTalk"}], talk=[54, 65], look=[0, -0.02]),
    ],
    set_params={"snowy": True, "lanterns": True},
    look_over=SNOW_DUSK,
    vfx=[SNOW, {"type": "embers", "count": 60, "box": [16, 8, 10], "centre": [0, 4.5, -1], "size": 0.12, "gain": 1.4}],
    sfx=[{"type": "pop_soft", "word": 57}],
)

add_shot(
    "s08_nobody_bluer", 66, 70, "winterBridge", "DUSK_MAGENTA",
    close(0, 0, dist=8.0, angle=6, push=0.06),
    [
        A("hero", 0, 0, yaw=6, faces=[{"f": 0, "v": "deadpan"}], talk=[66, 70]),
    ],
    set_params={"snowy": True, "lanterns": True},
    look_over=SNOW_DUSK,
    vfx=[SNOW],
    sound="hit",
)

# --- ACT 3: SCHOOL TEASING & SAM THE BARBER (Words 71..125) ---
add_shot(
    "s09_school_stared", 71, 82, "winterBridge", "DAY_SUN",
    wide(0.5, -1.0, dist=18.0, angle=14, push=0.13, y=3.6, h=5.5),
    [
        A("hero", -2.5, 0.2, yaw=20, faces=[{"f": 0, "v": "worried"}], look=[0.04, 0]),
        A("derek", 2.8, -0.8, yaw=-45, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "pointUp", "word": 76}]),
        A("crowd_a", 0.5, -3.0, yaw=15, faces=[{"f": 0, "v": "smug"}]),
        A("crowd_b", 5.8, -2.5, yaw=-35, faces=[{"f": 0, "v": "laugh"}]),
    ],
    set_params={"snowy": True, "lanterns": False, "showLockers": True},
    look_over=WINTER_DAY,
    sfx=[{"type": "transition", "at": 0, "gain": -4}],
)

add_shot(
    "s10_derek_locker", 83, 91, "winterBridge", "DAY_SUN",
    med(1.5, -0.5, dist=12.2, angle=16, push=0.14, y=3.8, h=4.6),
    [
        A("derek", 2.2, -0.5, yaw=-55, faces=[{"f": 0, "v": "angryTalk"}, {"f": 28, "v": "smug"}], clips=[{"clip": "castForward", "word": 85}]),
        A("hero", -2.0, 0.5, yaw=50, faces=[{"f": 0, "v": "nervous"}]),
    ],
    set_params={"snowy": True, "lanterns": False, "showLockers": True},
    look_over=WINTER_DAY,
    sound="hit",
    sfx=[{"type": "click", "word": 86}],
)

add_shot(
    "s11_watch_out_indigo", 92, 101, "winterBridge", "DAY_SUN",
    close(2.2, -0.5, dist=8.2, angle=-10, push=0.07),
    [
        A("derek", 2.2, -0.5, yaw=-10, faces=[{"f": 0, "v": "laugh"}, {"f": 28, "v": "angryTalk"}], clips=[{"clip": "pointUp", "word": 92}], talk=[92, 101]),
    ],
    set_params={"snowy": True, "lanterns": False, "showLockers": True},
    look_over=WINTER_DAY,
    sfx=[{"type": "pop_b", "word": 95}],
)

add_shot(
    "s12_sam_barber_open", 102, 115, "barberShop", "INTERIOR_NEUTRAL",
    med(-1.5, -3.5, dist=12.5, angle=14, push=0.12, y=3.8, h=4.7),
    [
        A("hero", -2.6, -3.4, yaw=18, faces=[{"f": 0, "v": "worried"}, {"f": 45, "v": "neutralTalk"}]),
        A("sam", 0.6, -3.8, yaw=-45, faces=[{"f": 0, "v": "dotSmile"}, {"f": 48, "v": "happyArcs"}], clips=[{"clip": "presentPlate", "word": 109}]),
    ],
    look_over=BARBER_WARM,
    sfx=[{"type": "bell_pop", "word": 103}],
)

add_shot(
    "s13_sam_quote", 116, 125, "barberShop", "INTERIOR_NEUTRAL",
    close(0.6, -3.8, dist=8.0, angle=-12, push=0.07),
    [
        A("sam", 0.6, -3.8, yaw=-15, faces=[{"f": 0, "v": "dotSmile"}, {"f": 28, "v": "bigHappy"}], talk=[119, 125]),
    ],
    look_over=BARBER_WARM,
    sfx=[{"type": "pop_c", "word": 119}],
)

# --- ACT 4: SNOWY BRIDGE COCOA FAIR (Words 126..151) ---
add_shot(
    "s14_snowy_bridge_fair", 126, 140, "winterBridge", "DUSK_MAGENTA",
    wide(0, -1.2, dist=19.0, angle=-10, push=0.14, y=3.6, h=6.0),
    [
        A("hero", -2.2, 0.4, yaw=15, faces=[{"f": 0, "v": "happyArcs"}]),
        A("owen", 0.2, 0.6, yaw=10, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "wave", "word": 136}]),
        A("crowd_a", -5.2, -1.5, yaw=25, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "walk"}], to=[-3.5, 0.5]),
        A("crowd_b", 4.0, -1.2, yaw=-25, faces=[{"f": 0, "v": "bigHappy"}]),
        A("derek", 6.2, -0.5, yaw=-35, faces=[{"f": 0, "v": "smug"}]),
    ],
    set_params={"snowy": True, "lanterns": True, "showCocoa": True},
    look_over=SNOW_DUSK,
    vfx=[SNOW, {"type": "embers", "count": 80, "box": [18, 9, 10], "centre": [0, 4.5, -2], "size": 0.13, "gain": 1.4}],
    sfx=[{"type": "transition", "at": 0, "gain": -4}, {"type": "crowd_cheer", "dur": "shot", "gain": -14}],
)

add_shot(
    "s15_warm_lamps_scarves", 141, 151, "winterBridge", "DUSK_MAGENTA",
    med(-0.5, -0.2, dist=12.8, angle=14, push=0.12, y=3.8, h=4.6),
    [
        A("hero", -1.8, 0.2, yaw=20, faces=[{"f": 0, "v": "bigHappy"}]),
        A("owen", 1.2, 0.4, yaw=-20, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "cheerLoop", "word": 145}]),
    ],
    set_params={"snowy": True, "lanterns": True, "showCocoa": True},
    look_over=SNOW_DUSK,
    vfx=[SNOW],
    sfx=[{"type": "pop_soft_in", "word": 143}],
)

# --- ACT 5: OWEN RUNS & THE COLLAR (Words 152..226) ---
add_shot(
    "s16_owen_slips_past", 152, 163, "winterBridge", "DUSK_MAGENTA",
    track(0.5, 0.4, 4.8, -1.2, dist=12.5, angle=16, y=3.6, h=4.6),
    [
        A("owen", 0.5, 0.4, yaw=80, faces=[{"f": 0, "v": "worried"}], clips=[{"clip": "runLeaning"}], to=[4.8, -1.2]),
        A("hero", -2.2, 0.5, yaw=70, faces=[{"f": 0, "v": "hollowShock"}], clips=[{"clip": "handUpQuick", "word": 161}]),
    ],
    set_params={"snowy": True, "lanterns": True},
    look_over=SNOW_NIGHT,
    vfx=[SNOW],
    sfx=[{"type": "riser", "at": 0, "lead": 1.84, "gain": -4}, {"type": "pop", "word": 161}],
)

add_shot(
    "s17_bolted_icy_steps", 164, 173, "winterBridge", "DUSK_MAGENTA",
    med(3.2, -1.2, dist=12.0, angle=-14, push=0.14, y=3.6, h=4.6),
    [
        A("owen", 1.8, -0.8, yaw=85, faces=[{"f": 0, "v": "nervous"}], clips=[{"clip": "runLeaning"}], to=[6.0, -2.2]),
    ],
    set_params={"snowy": True, "lanterns": True},
    look_over=SNOW_NIGHT,
    vfx=[SNOW],
    sfx=[{"type": "whoosh_quick", "word": 165}],
)

add_shot(
    "s18_tess_derek_chase", 174, 195, "winterBridge", "DUSK_MAGENTA",
    track(-3.5, 0.0, 2.2, -0.5, dist=13.5, angle=12, y=3.7, h=4.6),
    [
        A("hero", -2.2, 0.2, yaw=85, faces=[{"f": 0, "v": "angryTalk"}], clips=[{"clip": "runLeaning"}], to=[2.8, -0.4]),
        A("derek", -5.2, -0.8, yaw=85, faces=[{"f": 0, "v": "angryFrown"}], clips=[{"clip": "runLeaning"}], to=[-0.5, -1.2]),
        A("crowd_a", -7.2, 1.0, yaw=85, faces=[{"f": 0, "v": "worried"}], clips=[{"clip": "walk"}], to=[-2.5, 0.6]),
    ],
    set_params={"snowy": True, "lanterns": True},
    look_over=SNOW_NIGHT,
    vfx=[SNOW],
    sfx=[{"type": "crowd_panic", "dur": "shot", "gain": -13}],
)

add_shot(
    "s19_owen_torn_collar", 196, 214, "winterBridge", "DUSK_MAGENTA",
    med(0.5, -0.5, dist=10.8, angle=14, push=0.14, y=2.6, h=4.2),
    [
        A("owen", 0.0, -0.8, yaw=12, faces=[{"f": 0, "v": "worried"}, {"f": 45, "v": "nervous"}], clips=[{"clip": "reachForward", "word": 207}], look=[0, 0.05]),
    ],
    set_params={"snowy": True, "lanterns": True, "showCollar": True},
    look_over=SNOW_NIGHT,
    vfx=[SNOW],
    sound="hit",
)

add_shot(
    "s20_owen_asks_biscuit", 215, 226, "winterBridge", "DUSK_MAGENTA",
    close(0.0, -0.8, dist=8.2, angle=-8, push=0.07),
    [
        A("owen", 0.0, -0.8, yaw=-8, faces=[{"f": 0, "v": "worried"}, {"f": 24, "v": "hollowShock"}], talk=[221, 226]),
    ],
    set_params={"snowy": True, "lanterns": True, "showCollar": True},
    look_over=SNOW_NIGHT,
    vfx=[SNOW],
    sfx=[{"type": "bell_pop", "word": 221}],
)

# --- ACT 6: THE MEMORY & TRUTH (Words 227..329) ---
add_shot(
    "s21_crowd_silent", 227, 234, "winterBridge", "DUSK_MAGENTA",
    wide(0, -1.0, dist=17.5, angle=10, push=0.1, y=3.6, h=5.5),
    [
        A("hero", -1.5, 0.2, yaw=20, faces=[{"f": 0, "v": "hollowShock"}]),
        A("derek", 3.5, -0.8, yaw=-35, faces=[{"f": 0, "v": "blank"}]),
        A("crowd_a", -5.2, -2.0, yaw=25, faces=[{"f": 0, "v": "worried"}]),
        A("crowd_b", 5.8, -2.2, yaw=-30, faces=[{"f": 0, "v": "worried"}]),
    ],
    set_params={"snowy": True, "lanterns": True},
    look_over=SNOW_NIGHT,
    vfx=[SNOW],
    sfx=[{"type": "loading_soft", "word": 231}],
)

add_shot(
    "s22_summer_memory_biscuit", 235, 250, "winterBridge", "PEACH_HIGHKEY",
    med(0.6, 0.0, dist=13.2, angle=14, push=0.12, y=3.4, h=4.5),
    [
        A("hero", -1.8, 0.2, yaw=20, faces=[{"f": 0, "v": "bigHappy"}]),
        A("owen", -0.2, 0.5, yaw=28, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "wave", "word": 244}]),
    ],
    set_params={"snowy": False, "lanterns": False, "showDog": True},
    look_over=SUNNY_MEMORY,
    sfx=[{"type": "transition", "at": 0, "gain": -4}],
)

add_shot(
    "s23_morning_lies_darker", 251, 281, "winterBridge", "PEACH_HIGHKEY",
    med(-0.5, 0.2, dist=12.5, angle=-14, push=0.14, y=3.6, h=4.6),
    [
        A("hero", -1.5, 0.2, yaw=25, faces=[{"f": 0, "v": "dotSmile"}, {"f": 55, "v": "worried"}], clips=[{"clip": "presentPlate", "word": 258}], talk=[251, 281]),
        A("owen", 1.2, 0.4, yaw=-25, faces=[{"f": 0, "v": "bigHappy"}]),
    ],
    set_params={"snowy": False, "lanterns": False, "showDog": True},
    look_over=SUNNY_MEMORY,
    sfx=[{"type": "clock_tick", "dur": "shot", "gain": -12}],
)

add_shot(
    "s24_callback_hug_owen", 282, 297, "winterBridge", "DUSK_MAGENTA",
    med(-0.4, -0.4, dist=11.0, angle=12, push=0.14, y=3.6, h=4.4),
    [
        A("hero", -1.1, -0.4, yaw=50, faces=[{"f": 0, "v": "worried"}, {"f": 40, "v": "dotSmile"}], clips=[{"clip": "reachForward", "word": 294}]),
        A("owen", 0.9, -0.6, yaw=-50, faces=[{"f": 0, "v": "worried"}]),
    ],
    set_params={"snowy": True, "lanterns": True, "showCollar": True},
    look_over=SNOW_NIGHT,
    vfx=[SNOW],
    sfx=[{"type": "bell_pop", "word": 282}],
)

add_shot(
    "s25_tess_truth", 298, 314, "winterBridge", "DUSK_MAGENTA",
    close(-1.1, -0.4, dist=8.2, angle=10, push=0.07),
    [
        A("hero", -1.1, -0.4, yaw=15, faces=[{"f": 0, "v": "worried"}, {"f": 42, "v": "dotSmile"}], talk=[298, 314]),
    ],
    set_params={"snowy": True, "lanterns": True},
    look_over=SNOW_NIGHT,
    vfx=[SNOW],
    sfx=[{"type": "pop_soft", "word": 303}],
)

add_shot(
    "s26_hair_stays_cobalt", 315, 329, "winterBridge", "DUSK_MAGENTA",
    med(0.0, -0.2, dist=11.8, angle=-12, push=0.12, y=3.8, h=4.6),
    [
        A("hero", -1.1, -0.4, yaw=12, faces=[{"f": 0, "v": "neutralTalk"}, {"f": 40, "v": "deadpan"}]),
        A("owen", 1.1, -0.4, yaw=-12, faces=[{"f": 0, "v": "blank"}]),
    ],
    set_params={"snowy": True, "lanterns": True},
    look_over=SNOW_NIGHT,
    vfx=[SNOW],
    sound="hit",
)

# --- ACT 7: RESOLUTION & CODA (Words 330..370) ---
add_shot(
    "s27_owen_smiles_back", 330, 352, "winterBridge", "DUSK_MAGENTA",
    med(0.0, -0.2, dist=10.8, angle=10, push=0.12, y=3.7, h=4.5),
    [
        A("hero", -1.1, -0.4, yaw=30, faces=[{"f": 0, "v": "dotSmile"}, {"f": 45, "v": "bigHappy"}]),
        A("owen", 1.1, -0.4, yaw=-30, faces=[{"f": 0, "v": "happyArcs"}, {"f": 35, "v": "bigHappy"}], clips=[{"clip": "wave", "word": 347}], talk=[347, 352]),
    ],
    set_params={"snowy": True, "lanterns": True},
    look_over=SNOW_DUSK,
    vfx=[SNOW, {"type": "embers", "count": 90, "box": [18, 9, 10], "centre": [0, 4.5, -2], "size": 0.14, "gain": 1.5}],
    sfx=[{"type": "money", "word": 347, "gain": -6}],
)

add_shot(
    "s28_final_coda_square", 353, 370, "winterBridge", "PEACH_HIGHKEY",
    track(-1.5, 0.2, 1.5, 0.0, dist=15.0, angle=12, y=3.6, h=4.8),
    [
        A("hero", -1.5, 0.2, yaw=82, faces=[{"f": 0, "v": "bigHappy"}, {"f": 42, "v": "smug"}], clips=[{"clip": "walk"}], to=[1.5, 0.0], talk=[358, 370]),
        A("owen", -2.8, -1.2, yaw=82, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "walk"}], to=[0.2, -1.4]),
        A("crowd_a", 3.5, -2.2, yaw=-30, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "wave"}]),
        A("crowd_b", 5.2, -1.8, yaw=-45, faces=[{"f": 0, "v": "bigHappy"}]),
    ],
    set_params={"snowy": True, "lanterns": True, "showCocoa": True},
    look_over=SNOW_DUSK,
    vfx=[{"type": "embers", "count": 100, "box": [18, 9, 10], "centre": [0, 4.5, -2], "size": 0.14, "gain": 1.5}],
    sfx=[{"type": "bell_pop", "word": 366}],
)

story = {
    "title": "Every Lie Turns Your Hair Blue",
    "fps": 30,
    "width": 720,
    "height": 960,
    "shots": shots,
}

with open("projects/blue-hair/story.json", "w") as f:
    json.dump(story, f, indent=2)

total_frames = sum(s["frames"] for s in shots)
print(f"Wrote {len(shots)} shots, {total_frames} frames ({total_frames/30:.2f}s), mean {total_frames/len(shots)/30:.2f}s/shot")
