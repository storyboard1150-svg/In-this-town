import json
import math

with open("projects/shadow-pet/words.json") as f:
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


def med(tx, tz, dist=12.0, angle=0.0, push=0.14, y=4.0, h=4.3, whip=None):
    rad = math.radians(angle)
    dx = math.sin(rad) * dist
    dz = math.cos(rad) * dist
    ex = math.sin(rad) * dist * (1.0 - push)
    ez = math.cos(rad) * dist * (1.0 - push)
    keys = []
    if whip == "in":
        keys.append({"f": -1, "pos": [round(tx + dx, 2), h, round(tz + dz, 2)], "target": [round(tx + 7.5, 2), y, round(tz, 2)]})
        keys.append({"f": 4, "pos": [round(tx + dx * 0.96, 2), h, round(tz + dz * 0.96, 2)], "target": [tx, y, tz], "ease": "easeOutCubic"})
        keys.append({"u": 1, "pos": [round(tx + ex, 2), h, round(tz + ez, 2)], "target": [tx, y, tz], "ease": "linear"})
    elif whip == "out":
        keys.append({"u": 0, "pos": [round(tx + dx, 2), h, round(tz + dz, 2)], "target": [tx, y, tz]})
        keys.append({"u": 0.92, "pos": [round(tx + ex, 2), h, round(tz + ez, 2)], "target": [tx, y, tz], "ease": "linear"})
        keys.append({"u": 1.07, "pos": [round(tx + ex, 2), h, round(tz + ez, 2)], "target": [round(tx - 8.5, 2), y, round(tz, 2)], "ease": "easeInQuart"})
    else:
        keys.append({"u": 0, "pos": [round(tx + dx, 2), h, round(tz + dz, 2)], "target": [tx, y, tz]})
        keys.append({"u": 1, "pos": [round(tx + ex, 2), h, round(tz + ez, 2)], "target": [tx, y, tz], "ease": "linear"})
    return {"fov": 47, "keys": keys}


def close(tx, tz, dist=8.0, angle=0.0, push=0.07, y=4.7, h=4.75, whip=None):
    return med(tx, tz, dist=dist, angle=angle, push=push, y=y, h=h, whip=whip)


def wide(tx, tz, dist=26.0, angle=8.0, push=0.14, y=4.4, h=8.0, fov=47):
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


def track(x0, z0, x1, z1, dist=11.5, angle=14.0, y=4.0, h=4.4):
    rad = math.radians(angle)
    dx = math.sin(rad) * dist
    dz = math.cos(rad) * dist
    return {
        "fov": 47,
        "keys": [
            {"u": 0, "pos": [round(x0 + dx, 2), h, round(z0 + dz, 2)], "target": [x0, y, z0]},
            {"u": 1, "pos": [round(x1 + dx * 0.88, 2), h, round(z1 + dz * 0.88, 2)], "target": [x1, y, z1], "ease": "linear"},
        ],
    }


# Looks (every post override includes full toneMapping, exposure, bloom, grade)
DAY_HAZE = {
    "fog": {"color": "#c4d2ec", "density": 0.0038},
    "post": {
        "toneMapping": "none",
        "exposure": 1,
        "bloom": {"strength": 0.28, "radius": 0.6, "threshold": 0.9},
        "grade": {"saturation": 1.0, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1, 1, 1], "gamma": 1, "vignette": 0},
    },
}

WORKSHOP_LIGHT = {
    "lights": {
        "hemi": {"sky": "#e6ddd2", "ground": "#8a7a6a", "intensity": 1.9},
        "key": {"color": "#fff0dc", "intensity": 1.85, "from": [0.5, 0.8, 0.7], "shadow": True},
    },
    "fog": {"color": "#d8d0c4", "density": 0.0025},
}

NIGHT_BRIDGE = {
    "lights": {
        "hemi": {"sky": "#3a385c", "ground": "#1a1826", "intensity": 0.95},
        "key": {"color": "#d6dcff", "intensity": 1.45, "from": [-0.3, 0.75, 0.8], "shadow": True},
    },
    "fog": {"color": "#16192b", "density": 0.0042},
    "post": {
        "toneMapping": "none",
        "exposure": 1,
        "bloom": {"strength": 0.42, "radius": 0.75, "threshold": 0.88},
        "ao": {"radius": 1.5, "intensity": 1},
        "grade": {"saturation": 1.05, "contrast": 1.02, "lift": [0, 0, 0], "gain": [0.96, 0.98, 1.04], "gamma": 1, "vignette": 0},
    },
}

NIGHT_SPARK = {
    "lights": {
        "hemi": {"sky": "#46354d", "ground": "#1c1520", "intensity": 0.9},
        "key": {"color": "#ffd2a6", "intensity": 1.75, "from": [0.35, 0.65, 0.8], "shadow": True},
    },
    "fog": {"color": "#1f1928", "density": 0.0038},
    "post": {
        "toneMapping": "none",
        "exposure": 1,
        "bloom": {"strength": 0.26, "radius": 0.55, "threshold": 0.94},
        "ao": {"radius": 1.5, "intensity": 1},
        "grade": {"saturation": 1.08, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.04, 0.98, 0.94], "gamma": 1, "vignette": 0},
    },
}

GOLDEN_DUSK = {
    "lights": {
        "hemi": {"sky": "#f4cda8", "ground": "#7c6352", "intensity": 1.45},
        "key": {"color": "#ffd5a3", "intensity": 2.1, "from": [0.55, 0.65, 0.75], "shadow": True},
    },
    "fog": {"color": "#f0c8a4", "density": 0.0032},
    "post": {
        "toneMapping": "none",
        "exposure": 1,
        "bloom": {"strength": 0.32, "radius": 0.75, "threshold": 0.9},
        "ao": {"radius": 1.4, "intensity": 0.9},
        "grade": {"saturation": 1.04, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.05, 1.0, 0.94], "gamma": 1, "vignette": 0},
    },
}


# Reusable story props
def shadow_wolf(x, z, flat=False, glow=0.3):
    if flat:
        return [
            {"shape": "box", "pos": [x, 0.06, z], "size": [2.2, 0.1, 3.2], "color": "#151722"},
            {"shape": "box", "pos": [x, 0.08, z + 1.4], "size": [0.9, 0.1, 0.9], "color": "#1d202e"},
        ]
    return [
        {"shape": "box", "pos": [x, 1.2, z], "size": [1.5, 1.4, 2.8], "color": "#171924"},
        {"shape": "box", "pos": [x, 2.2, z + 1.2], "size": [1.1, 1.0, 1.1], "color": "#1c1f2c"},
        {"shape": "box", "pos": [x - 0.35, 2.85, z + 1.1], "size": [0.25, 0.5, 0.25], "color": "#171924"},
        {"shape": "box", "pos": [x + 0.35, 2.85, z + 1.1], "size": [0.25, 0.5, 0.25], "color": "#171924"},
        {"shape": "box", "pos": [x - 0.25, 2.35, z + 1.76], "size": [0.2, 0.16, 0.08], "color": "#ffd166", "glow": glow},
        {"shape": "box", "pos": [x + 0.25, 2.35, z + 1.76], "size": [0.2, 0.16, 0.08], "color": "#ffd166", "glow": glow},
    ]


def shadow_hawk(x, z, y=5.6, swoop=False):
    ang = 0.35 if swoop else 0.15
    return [
        {"shape": "box", "pos": [x, y, z], "size": [0.7, 0.9, 1.4], "color": "#1b1d28"},
        {"shape": "box", "pos": [x - 1.1, y + 0.25, z], "size": [1.8, 0.16, 0.9], "color": "#232636", "rotZ": ang},
        {"shape": "box", "pos": [x + 1.1, y + 0.25, z], "size": [1.8, 0.16, 0.9], "color": "#232636", "rotZ": -ang},
        {"shape": "box", "pos": [x, y + 0.2, z + 0.75], "size": [0.25, 0.25, 0.45], "color": "#f4b942", "glow": 0.25},
    ]


def shadow_bear(x, z):
    return [
        {"shape": "box", "pos": [x, 2.1, z], "size": [2.8, 3.6, 2.2], "color": "#1a1c24"},
        {"shape": "box", "pos": [x, 4.1, z + 0.4], "size": [1.8, 1.4, 1.5], "color": "#20222c"},
        {"shape": "box", "pos": [x - 0.65, 4.85, z + 0.3], "size": [0.45, 0.45, 0.35], "color": "#1a1c24"},
        {"shape": "box", "pos": [x + 0.65, 4.85, z + 0.3], "size": [0.45, 0.45, 0.35], "color": "#1a1c24"},
    ]


def flour_sacks(x, z):
    return [
        {"shape": "box", "pos": [x, 0.7, z], "size": [1.6, 1.4, 1.2], "color": "#ece4d4"},
        {"shape": "box", "pos": [x + 1.4, 0.6, z + 0.3], "size": [1.4, 1.2, 1.1], "color": "#e2d9c8"},
        {"shape": "box", "pos": [x + 0.6, 1.9, z + 0.1], "size": [1.3, 1.0, 1.0], "color": "#f2ece0"},
    ]


def paper_moth(x, z, y=0.1, glow=0.0, scale=1.0, rot_y=0.0):
    s = scale
    return [
        {"shape": "box", "pos": [x, y, z], "size": [0.25 * s, 0.08 * s, 0.9 * s], "color": "#d9d4c7", "glow": glow * 0.7, "rotY": rot_y},
        {"shape": "box", "pos": [x - 0.48 * s, y + 0.04 * s, z], "size": [0.85 * s, 0.06 * s, 1.05 * s], "color": "#f7f4ec", "glow": glow, "rotZ": 0.12, "rotY": rot_y},
        {"shape": "box", "pos": [x + 0.48 * s, y + 0.04 * s, z], "size": [0.85 * s, 0.06 * s, 1.05 * s], "color": "#f7f4ec", "glow": glow, "rotZ": -0.12, "rotY": rot_y},
    ]


def lantern_prop(x, z, y=6.8, lit=True):
    col = "#ff9f43" if lit else "#353847"
    glw = 1.3 if lit else 0.0
    return [
        {"shape": "cyl", "pos": [x, y, z], "size": [0.55, 1.1], "color": col, "glow": glw},
        {"shape": "cyl", "pos": [x, y + 0.65, z], "size": [0.35, 0.16], "color": "#2b2520"},
    ]


def bridge_rails(z=-4.5, broken=False):
    items = [
        {"shape": "box", "pos": [-8, 1.6, z], "size": [9, 3.0, 0.3], "color": "#7eb8da"},
        {"shape": "box", "pos": [-8, 3.1, z], "size": [9.2, 0.25, 0.45], "color": "#2c3342"},
        {"shape": "box", "pos": [8, 1.6, z], "size": [9, 3.0, 0.3], "color": "#7eb8da"},
        {"shape": "box", "pos": [8, 3.1, z], "size": [9.2, 0.25, 0.45], "color": "#2c3342"},
    ]
    if not broken:
        items.append({"shape": "box", "pos": [0, 1.6, z], "size": [7.0, 3.0, 0.3], "color": "#7eb8da"})
        items.append({"shape": "box", "pos": [0, 3.1, z], "size": [7.2, 0.25, 0.45], "color": "#2c3342"})
    else:
        items.append({"shape": "box", "pos": [-3.2, 0.6, z - 0.8], "size": [1.8, 0.25, 1.6], "color": "#557d99", "rotZ": 0.4})
        items.append({"shape": "box", "pos": [0, -0.6, z - 3.0], "size": [2.2, 0.5, 10.0], "color": "#3d4454"})
    return items


# Build shots
shots = []

def add_shot(sid, w0, w1, set_id, look, cam, actors, vfx=None, set_params=None, look_over=None, sfx=None, sound=None, shake=None, cue_sound=None):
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
    if shake:
        cam["shake"] = [shake]
    shots.append(s)


# --- ACT 1: WORLD LAW & EXAMPLES (Words 0..52) ---
# 1. Sunlit town square establishing (0..8: "In this world, every person gets a shadow pet.")
add_shot(
    "s01_town_open", 0, 8, "waterCourtyard", "DAY_SUN",
    wide(0, -2, dist=24.0, angle=-20, push=0.16, y=4.2, h=8.0, fov=47),
    [
        A("crowd_a", -4.5, -1.0, yaw=25, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "walk"}], to=[-2.5, 2.0]),
        A("crowd_b", 4.5, -2.5, yaw=-30, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "wave"}]),
        A("crowd_c", 0.5, -5.5, yaw=10, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "walk"}], to=[-1.0, -2.0]),
    ],
    vfx=[{"type": "props", "items": shadow_wolf(-2.8, -0.5, glow=0.7) + shadow_hawk(5.4, -2.2, y=5.6)}],
    set_params={"carpet": None, "shadow": {"focus": [0, 0, -8], "extent": 50}},
    look_over=DAY_HAZE,
    sfx=[{"type": "whoosh_air", "at": 2, "gain": -6}, {"type": "pop_soft_in", "word": 6}],
)

# 2. Street medium (9..17: "You see, your shadow doesn't just follow your feet.")
add_shot(
    "s02_street_law", 9, 17, "fireStreet", "DAY_SUN",
    med(0, 0, dist=12.0, angle=14, push=0.12, y=4.0, h=4.3),
    [
        A("hero", 0, 0, yaw=12, faces=[{"f": 0, "v": "neutralTalk"}, {"f": 32, "v": "smug"}], talk=[9, 17], look=[0.02, 0]),
        A("crowd_a", -5.2, -3.5, yaw=20, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "walk"}], to=[-5.2, 5.0]),
        A("crowd_b", 5.5, -2.0, yaw=-25, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "wave"}]),
    ],
    vfx=[{"type": "props", "items": paper_moth(0.9, 0.7) + [{"shape": "box", "pos": [-3.0, 0.9, -2.5], "size": [1.4, 1.8, 1.4], "color": "#8c5c3e"}]}],
    look_over=DAY_HAZE,
    sfx=[{"type": "pop_soft", "word": 9}],
)

# 3. Street wake & guard (18..23: "It wakes up. It guards you.")
add_shot(
    "s03_guards_you", 18, 23, "fireStreet", "DAY_SUN",
    close(0, 0, dist=8.2, angle=-10, push=0.07, y=4.7, h=4.75),
    [
        A("hero", 0, 0, yaw=-10, faces=[{"f": 0, "v": "neutralTalk"}, {"f": 20, "v": "bigHappy"}], clips=[{"clip": "handUpQuick", "word": 21}], talk=[18, 23]),
    ],
    vfx=[{"type": "props", "items": shadow_wolf(2.5, -1.5) + [{"shape": "box", "pos": [-2.8, 1.2, -2.8], "size": [1.2, 2.4, 1.2], "color": "#6e7a8a"}]}],
    look_over=DAY_HAZE,
    sound="hit",
)

# 4. Fierce wolf (24..32: "If you are fierce, you get a shadow wolf.")
add_shot(
    "s04_fierce_wolf", 24, 32, "fireStreet", "DAY_SUN",
    med(1.0, 0, dist=11.8, angle=18, push=0.14, y=3.9, h=4.2),
    [
        A("cole", 0, 0, yaw=15, faces=[{"f": 0, "v": "angryTalk"}, {"f": 28, "v": "smug"}], clips=[{"clip": "castForward", "word": 28}], look=[0.03, 0]),
        A("crowd_c", -5.5, -4.0, yaw=35, faces=[{"f": 0, "v": "worried"}], look=[0.04, 0]),
    ],
    vfx=[{"type": "props", "items": shadow_wolf(2.6, 0.8, glow=0.8) + [{"shape": "box", "pos": [-3.5, 0.8, 2.2], "size": [1.5, 1.6, 1.2], "color": "#8f6246"}]}],
    look_over=DAY_HAZE,
    sfx=[{"type": "pop_b", "word": 32}],
)

# 5. Fast hawk (33..42: "If you are fast, a shadow hawk rides your shoulder.")
add_shot(
    "s05_fast_hawk", 33, 42, "waterStreet", "DAY_SUN",
    med(0, 0, dist=11.5, angle=-16, push=0.13, y=4.2, h=4.5, whip="in"),
    [
        A("nora", 0, 0, yaw=-15, faces=[{"f": 0, "v": "smug"}, {"f": 34, "v": "bigHappy"}], clips=[{"clip": "wave", "word": 37}], look=[-0.03, 0]),
        A("crowd_a", 5.2, -3.5, yaw=-35, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "walk"}], to=[5.2, 4.0]),
    ],
    vfx=[{"type": "props", "items": shadow_hawk(1.3, -0.4, y=5.7) + [{"shape": "box", "pos": [-3.8, 1.0, -2.5], "size": [1.2, 2.0, 1.2], "color": "#5e748c"}]}],
    look_over=DAY_HAZE,
    sfx=[{"type": "whoosh_quick", "at": 0, "gain": -5}],
)

# 6. Baker with bear (43..52: "Even the baker has a bear for heavy flour sacks.")
add_shot(
    "s06_baker_bear", 43, 52, "fireStreet", "DAY_SUN",
    med(0.5, 0, dist=13.5, angle=12, push=0.12, y=4.0, h=4.4),
    [
        A("baker", -1.5, 0, yaw=15, faces=[{"f": 0, "v": "dotSmile"}, {"f": 30, "v": "bigHappy"}], clips=[{"clip": "presentPlate", "word": 47}]),
        A("crowd_b", 5.8, -3.0, yaw=-25, faces=[{"f": 0, "v": "happyArcs"}]),
    ],
    vfx=[{"type": "props", "items": shadow_bear(2.2, -0.8) + flour_sacks(-3.6, 0.8)}],
    look_over=DAY_HAZE,
    sfx=[{"type": "pop_c", "word": 46}],
)

# --- ACT 2: NARRATOR'S TRAIT (Words 53..92) ---
# 7. Jude intro (53..58: "And me? My name is Jude.")
add_shot(
    "s07_jude_intro", 53, 58, "tabletPlaza", "DAY_COOL",
    close(0, 0, dist=8.0, angle=8, push=0.07, y=4.7, h=4.75),
    [
        A("hero", 0, 0, yaw=5, faces=[{"f": 0, "v": "deadpan"}, {"f": 24, "v": "neutralTalk"}], clips=[{"clip": "shrugOut", "word": 53}], talk=[53, 58]),
    ],
    vfx=[{"type": "props", "items": paper_moth(1.2, 1.0) + [{"shape": "box", "pos": [-3.2, 0.9, -2.5], "size": [1.5, 1.8, 1.5], "color": "#5b6575"}]}],
    sfx=[{"type": "bell_pop", "word": 55}],
)

# 8. No wolf, not a hawk (59..68: "My shadow is no wolf. It is not a hawk.")
add_shot(
    "s08_no_wolf_hawk", 59, 68, "tabletPlaza", "DAY_COOL",
    med(0, 0, dist=11.5, angle=-12, push=0.13, y=4.0, h=4.3),
    [
        A("hero", 0, 0, yaw=-8, faces=[{"f": 0, "v": "worried"}, {"f": 34, "v": "deadpan"}], clips=[{"clip": "rest"}], talk=[59, 68], look=[0, -0.04]),
    ],
    vfx=[{"type": "props", "items": paper_moth(0.0, 1.5, y=0.08, scale=0.8) + [{"shape": "box", "pos": [3.5, 0.7, -2.0], "size": [1.8, 1.4, 1.2], "color": "#4f5969"}]}],
    sfx=[{"type": "click", "word": 64}],
)

# 9. Tiny paper moth (69..74: "It is a tiny paper moth.")
add_shot(
    "s09_paper_moth", 69, 74, "tabletPlaza", "DAY_COOL",
    close(0, 1.0, dist=7.8, angle=14, push=0.08, y=2.5, h=3.8),
    [
        A("hero", -1.2, -0.5, yaw=20, faces=[{"f": 0, "v": "worried"}], look=[0.04, -0.04]),
    ],
    vfx=[{"type": "props", "items": paper_moth(0.5, 1.5, y=0.12, scale=1.15) + [{"shape": "box", "pos": [-2.5, 0.4, 2.2], "size": [0.9, 0.8, 0.9], "color": "#7b8494"}]}],
    sound="hit",
)

# 10. Cannot bite or roar (75..80: "It cannot bite. It cannot roar.")
add_shot(
    "s10_cannot_bite", 75, 80, "tabletPlaza", "DAY_COOL",
    close(0, 0, dist=8.2, angle=-8, push=0.06, y=4.7, h=4.75),
    [
        A("hero", 0, 0, yaw=-6, faces=[{"f": 0, "v": "deadpan"}, {"f": 20, "v": "worried"}], clips=[{"clip": "shrugOut", "word": 75}], talk=[75, 80]),
    ],
    vfx=[{"type": "props", "items": paper_moth(1.1, 1.1) + [{"shape": "box", "pos": [-3.0, 0.8, -2.2], "size": [1.4, 1.6, 1.4], "color": "#5d6878"}]}],
)

# 11. Flutters flat in breeze (81..92: "It just flutters flat against the pavement whenever a breeze blows past.")
add_shot(
    "s11_flutters_flat", 81, 92, "tabletPlaza", "DAY_COOL",
    track(-1.5, 0, 1.5, 0, dist=11.5, angle=10, y=3.9, h=4.3),
    [
        A("hero", -1.5, 0, yaw=80, faces=[{"f": 0, "v": "worried"}, {"f": 45, "v": "deadpan"}], clips=[{"clip": "walk"}], to=[1.5, 0], talk=[81, 92]),
    ],
    vfx=[{"type": "props", "items": paper_moth(0.2, 1.4, y=0.08, rot_y=0.4) + [{"shape": "box", "pos": [4.0, 1.1, -3.5], "size": [1.6, 2.2, 1.6], "color": "#647082"}]}],
    sfx=[{"type": "whoosh_short", "word": 90, "gain": -4}],
)

# --- ACT 3: TEASING AT SCHOOL & UNCLE BEN (Words 93..149) ---
# 12. At school everyone showed off (93..97: "At school, everyone showed off.")
add_shot(
    "s12_school_wide", 93, 97, "waterStreet", "DAY_SUN",
    wide(0, 0, dist=22.0, angle=12, push=0.14, y=4.0, h=6.5),
    [
        A("cole", -3.2, 0, yaw=20, faces=[{"f": 0, "v": "smug"}], clips=[{"clip": "cheerLoop"}]),
        A("nora", 2.8, -0.5, yaw=-20, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "wave"}]),
        A("hero", 0, 2.5, yaw=0, faces=[{"f": 0, "v": "worried"}]),
        A("crowd_a", -6.5, -3.5, yaw=25, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "walk"}], to=[-6.5, 4.0]),
        A("crowd_b", 6.5, -3.0, yaw=-25, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "wave"}]),
    ],
    vfx=[{"type": "props", "items": shadow_wolf(-5.0, 0.5) + shadow_hawk(4.0, -0.5)}],
    look_over=DAY_HAZE,
    sfx=[{"type": "pop_soft_in", "word": 93}],
)

# 13. Cole's wolf barked (98..106: "Cole's shadow wolf barked at my ankles every morning.")
add_shot(
    "s13_cole_wolf_bark", 98, 106, "waterStreet", "DAY_SUN",
    med(-0.5, 0, dist=11.0, angle=16, push=0.14, y=3.8, h=4.2),
    [
        A("cole", -2.2, 0, yaw=70, faces=[{"f": 0, "v": "laugh"}, {"f": 32, "v": "smug"}], clips=[{"clip": "castForward", "word": 100}]),
        A("hero", 2.0, 0.2, yaw=-75, faces=[{"f": 0, "v": "nervous"}, {"f": 34, "v": "worried"}], clips=[{"clip": "handUpQuick", "word": 102}]),
    ],
    vfx=[{"type": "props", "items": shadow_wolf(0.1, 0.8, glow=0.7) + [{"shape": "box", "pos": [-4.5, 0.8, -2.5], "size": [1.4, 1.6, 1.4], "color": "#5c708a"}]}],
    look_over=DAY_HAZE,
    sound="hit",
)

# 14. Nora's hawk tipped tray (107..118: "Nora's hawk swooped down and tipped my lunch tray onto the grass.")
add_shot(
    "s14_nora_hawk_tray", 107, 118, "waterStreet", "DAY_SUN",
    med(0.5, 0, dist=11.5, angle=-14, push=0.14, y=3.9, h=4.3),
    [
        A("nora", 2.8, -0.5, yaw=-65, faces=[{"f": 0, "v": "smug"}, {"f": 40, "v": "laugh"}], clips=[{"clip": "castForward", "word": 110}]),
        A("hero", -1.5, 0.4, yaw=50, faces=[{"f": 0, "v": "hollowShock"}, {"f": 45, "v": "worried"}], clips=[{"clip": "shrugOut", "word": 113}]),
    ],
    vfx=[{"type": "props", "items": shadow_hawk(0.0, 0.4, y=4.2, swoop=True) + [
        {"shape": "box", "pos": [-0.6, 0.1, 1.4], "size": [1.4, 0.14, 1.0], "color": "#c9ced6", "rotZ": 0.25},
        {"shape": "box", "pos": [-0.3, 0.18, 1.8], "size": [0.4, 0.25, 0.4], "color": "#e07a5f"},
    ]}],
    look_over=DAY_HAZE,
    sfx=[{"type": "whoosh_air", "word": 109, "gain": -3}, {"type": "pop_soft", "word": 113}],
)

# 15. Cole yells Moth-Boy (119..126: ""Watch out, Moth-Boy!" Cole yelled. "Don't blow away!"")
add_shot(
    "s15_moth_boy_yell", 119, 126, "waterStreet", "DAY_SUN",
    close(0, 0, dist=8.0, angle=10, push=0.07, y=4.7, h=4.75),
    [
        A("cole", 0, 0, yaw=10, faces=[{"f": 0, "v": "laugh"}, {"f": 28, "v": "smug"}], clips=[{"clip": "pointUp", "word": 119}], talk=[119, 126]),
    ],
    vfx=[{"type": "props", "items": shadow_wolf(2.4, -1.6) + [{"shape": "box", "pos": [-2.8, 1.1, -2.5], "size": [1.4, 2.2, 1.2], "color": "#586d87"}]}],
    look_over=DAY_HAZE,
    sfx=[{"type": "pop_b", "word": 121}],
)

# 16. Uncle Ben workshop (127..137: "Only Uncle Ben didn't laugh. He fixed lanterns by the river.")
add_shot(
    "s16_uncle_ben", 127, 137, "kitchen", "INTERIOR_NEUTRAL",
    med(-3.5, -2.5, dist=11.5, angle=32, push=0.12, y=4.0, h=4.4),
    [
        A("ben", -4.2, -3.2, yaw=25, faces=[{"f": 0, "v": "dotSmile"}, {"f": 38, "v": "happyArcs"}], clips=[{"clip": "presentPlate", "word": 133}]),
        A("hero", -1.5, -2.0, yaw=-45, faces=[{"f": 0, "v": "worried"}, {"f": 42, "v": "neutralTalk"}], look=[-0.03, 0]),
    ],
    vfx=[{"type": "props", "items": lantern_prop(-3.5, -1.2, y=2.9, lit=True) + lantern_prop(-4.8, -1.0, y=2.9, lit=False)}],
    set_params={"table": {"x": -4.0, "z": -1.1, "yaw": 0, "length": 4.2, "width": 2.0, "height": 2.3}, "chairs": []},
    look_over=WORKSHOP_LIGHT,
    sfx=[{"type": "bell_pop", "word": 128}],
)

# 17. Uncle Ben smiles & quotes (138..149: "He tapped my shoulder and smiled. "Flat things slip through cracks, Jude."")
add_shot(
    "s17_flat_things", 138, 149, "kitchen", "INTERIOR_NEUTRAL",
    close(-4.2, -3.2, dist=8.2, angle=20, push=0.07, y=4.7, h=4.75),
    [
        A("ben", -4.2, -3.2, yaw=20, faces=[{"f": 0, "v": "dotSmile"}, {"f": 36, "v": "bigHappy"}], clips=[{"clip": "handUpQuick", "word": 139}], talk=[144, 149]),
        A("hero", -1.6, -2.5, yaw=-55, faces=[{"f": 0, "v": "neutralTalk"}], look=[-0.04, 0]),
    ],
    vfx=[{"type": "props", "items": lantern_prop(-3.8, -1.2, y=2.9, lit=True) + paper_moth(-2.8, -1.2, y=2.45)}],
    set_params={"table": {"x": -4.0, "z": -1.1, "yaw": 0, "length": 4.2, "width": 2.0, "height": 2.3}, "chairs": []},
    look_over=WORKSHOP_LIGHT,
    sfx=[{"type": "pop_c", "word": 144}],
)

# --- ACT 4: THE TURN — GLASS BRIDGE AT DUSK (Words 150..178) ---
# 18. Friday night lantern fair (150..164: "Then one Friday night, the whole town crossed the Glass Bridge for the lantern fair.")
add_shot(
    "s18_glass_bridge_fair", 150, 164, "fireCourtyard", "DUSK_MAGENTA",
    wide(0, 2, dist=24.0, angle=10, push=0.14, y=4.5, h=7.5),
    [
        A("hero", -1.5, 4.0, yaw=175, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "walk"}], to=[-1.5, -2.0]),
        A("pip", 2.2, 3.0, yaw=180, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "walk"}], to=[2.2, -3.0]),
        A("cole", -5.2, 2.0, yaw=170, faces=[{"f": 0, "v": "smug"}], clips=[{"clip": "walk"}], to=[-5.2, -3.0]),
        A("crowd_a", 5.5, 3.5, yaw=-175, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "walk"}], to=[5.5, -2.5]),
        A("crowd_b", -8.0, 0.0, yaw=180, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "wave"}]),
        A("crowd_c", 8.0, -1.0, yaw=180, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "wave"}]),
    ],
    vfx=[
        {"type": "water", "pos": [0, -2.8], "size": [70, 50], "deep": "#1b2845", "light": "#48639c", "line": "#f2a6c4", "lineAmount": 0.35},
        {"type": "props", "items": bridge_rails(z=-4.5) + lantern_prop(-6, -4.5, y=6.5) + lantern_prop(0, -4.5, y=6.5) + lantern_prop(6, -4.5, y=6.5)},
    ],
    set_params={"carpet": None, "shadow": {"focus": [0, 0, -8], "extent": 50}},
    sfx=[{"type": "transition", "at": 0, "gain": -4}, {"type": "crowd_cheer", "dur": "shot", "gain": -14}],
)

# 19. Bright paper lamps (165..171: "Bright paper lamps hung over the rails.")
add_shot(
    "s19_paper_lamps", 165, 171, "fireCourtyard", "DUSK_MAGENTA",
    med(0, -2.0, dist=12.0, angle=-14, push=0.14, y=4.6, h=4.5),
    [
        A("hero", -1.5, -1.5, yaw=165, faces=[{"f": 0, "v": "bigHappy"}, {"f": 24, "v": "happyArcs"}], look=[0, -0.05]),
        A("pip", 2.0, -1.2, yaw=-165, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "wave", "word": 167}]),
    ],
    vfx=[{"type": "props", "items": bridge_rails(z=-4.5) + lantern_prop(-3.5, -4.2, y=6.2) + lantern_prop(3.5, -4.2, y=6.2)}],
    set_params={"carpet": None, "shadow": {"focus": [0, 0, -8], "extent": 50}},
    sfx=[{"type": "pop_soft", "word": 166}],
)

# 20. River deep and cold (172..178: "The river below looked deep and cold.")
add_shot(
    "s20_river_below", 172, 178, "fireCourtyard", "DUSK_MAGENTA",
    wide(0, -10.0, dist=20.0, angle=5, push=0.12, y=0.5, h=8.5),
    [
        A("hero", -1.5, -3.5, yaw=180, faces=[{"f": 0, "v": "worried"}], look=[0, 0.04]),
    ],
    vfx=[
        {"type": "water", "pos": [0, -12.0], "size": [70, 50], "deep": "#111b33", "light": "#2d426e", "line": "#9fb4e0", "lineAmount": 0.4},
        {"type": "props", "items": bridge_rails(z=-4.5) + lantern_prop(0, -4.5, y=6.5)},
    ],
    set_params={"carpet": None, "shadow": {"focus": [0, 0, -8], "extent": 50}},
    sfx=[{"type": "riser", "at": 0, "lead": 1.84, "gain": -4}],
)

# --- ACT 5: BLACKOUT & CRISIS (Words 179..273) ---
# 21. Power station boom (179..186: "Suddenly, a loud boom shook the power station.")
add_shot(
    "s21_power_boom", 179, 186, "nightField", "NIGHT_EMBER",
    wide(0, -8, dist=26.0, angle=-10, push=0.15, y=4.5, h=7.5),
    [
        A("hero", -2.5, 2.0, yaw=170, faces=[{"f": 0, "v": "hollowShock"}], clips=[{"clip": "armsUp", "word": 182}]),
        A("crowd_a", 4.5, 1.0, yaw=-170, faces=[{"f": 0, "v": "scream"}], clips=[{"clip": "armsUp", "word": 182}]),
    ],
    vfx=[
        {"type": "flame", "pos": [0, 4.5, -16], "size": 2.6, "light": 14},
        {"type": "embers", "count": 320, "box": [30, 18, 25], "centre": [0, 8, -14], "size": 0.25, "gain": 2.0},
        {"type": "props", "items": [
            {"shape": "box", "pos": [0, 3.0, -16], "size": [10, 6, 6], "color": "#262b38"},
            {"shape": "cyl", "pos": [-3, 7.5, -16], "size": [0.7, 3.5], "color": "#1e222e"},
        ]},
    ],
    sound="hit",
    shake={"f0": 4, "f1": 24, "ampDeg": [0.6, 0.6], "mode": "alt", "decay": 0.78},
    sfx=[{"type": "thunder", "word": 182, "gain": 2}],
)

# 22. Pop, pop, pop! Streetlights black (187..196: "Pop, pop, pop! Every streetlight on the bridge went black.")
add_shot(
    "s22_lights_out", 187, 196, "nightField", "NIGHT_EMBER",
    med(0, 0, dist=13.5, angle=14, push=0.14, y=4.0, h=4.5),
    [
        A("hero", -1.5, 0, yaw=15, faces=[{"f": 0, "v": "hollowShock"}, {"f": 32, "v": "nervous"}], look=[0, -0.05]),
        A("cole", 2.5, -0.5, yaw=-15, faces=[{"f": 0, "v": "hollowShock"}]),
    ],
    vfx=[
        {"type": "props", "items": bridge_rails(z=-4.5) + lantern_prop(-4, -4.5, y=6.5, lit=False) + lantern_prop(4, -4.5, y=6.5, lit=False)},
    ],
    look_over=NIGHT_BRIDGE,
    cue_sound="Pop, pop, pop!",
    sfx=[{"type": "pop", "word": 187}, {"type": "pop_b", "word": 188}, {"type": "pop_c", "word": 189}, {"type": "hiss", "word": 193, "gain": -4}],
)

# 23. Without light shadows vanish (197..202: "Without light, shadow pets cannot stand.")
add_shot(
    "s23_no_light", 197, 202, "nightField", "NIGHT_EMBER",
    close(-1.5, 0, dist=8.2, angle=10, push=0.07, y=4.7, h=4.75),
    [
        A("hero", -1.5, 0, yaw=10, faces=[{"f": 0, "v": "worried"}, {"f": 22, "v": "nervous"}], talk=[197, 202]),
    ],
    vfx=[{"type": "props", "items": bridge_rails(z=-4.5) + lantern_prop(0, -4.5, y=6.5, lit=False)}],
    look_over=NIGHT_BRIDGE,
)

# 24. Cole's wolf melted (203..208: "Cole's wolf melted into the floor.")
add_shot(
    "s24_wolf_melted", 203, 208, "nightField", "NIGHT_EMBER",
    med(1.0, 0, dist=11.5, angle=-14, push=0.14, y=3.8, h=4.2),
    [
        A("cole", 0, 0, yaw=-15, faces=[{"f": 0, "v": "hollowShock"}, {"f": 24, "v": "scream"}], clips=[{"clip": "armsUp", "word": 205}], look=[0.04, 0.04]),
    ],
    vfx=[{"type": "props", "items": shadow_wolf(2.5, 0.5, flat=True) + bridge_rails(z=-4.5)}],
    look_over=NIGHT_BRIDGE,
    sfx=[{"type": "loading_soft", "word": 205}],
)

# 25. Nora's hawk vanished (209..214: "Nora's hawk vanished in a blink.")
add_shot(
    "s25_hawk_vanished", 209, 214, "nightField", "NIGHT_EMBER",
    close(0, 0, dist=8.0, angle=12, push=0.07, y=4.7, h=4.75),
    [
        A("nora", 0, 0, yaw=12, faces=[{"f": 0, "v": "blank"}, {"f": 20, "v": "hollowShock"}], clips=[{"clip": "handUpQuick", "word": 211}], look=[-0.04, -0.04]),
    ],
    vfx=[{"type": "props", "items": bridge_rails(z=-4.5) + lantern_prop(-2, -4.5, y=6.5, lit=False)}],
    look_over=NIGHT_BRIDGE,
    sfx=[{"type": "whoosh_quick", "word": 211}],
)

# 26. Panic hit the crowd (215..225: "Panic hit the crowd. People tripped and shouted in the dark.")
add_shot(
    "s26_crowd_panic", 215, 225, "nightField", "NIGHT_EMBER",
    wide(0, 0, dist=22.0, angle=10, push=0.14, y=4.2, h=7.0),
    [
        A("crowd_a", -4.5, 1.0, yaw=80, faces=[{"f": 0, "v": "scream"}], clips=[{"clip": "runLeaning"}], to=[2.0, 2.0]),
        A("crowd_b", 4.5, -1.0, yaw=-85, faces=[{"f": 0, "v": "scream"}], clips=[{"clip": "armsUp"}]),
        A("crowd_c", -1.0, 3.0, yaw=150, faces=[{"f": 0, "v": "nervous"}], clips=[{"clip": "runLeaning"}], to=[-5.0, 4.0]),
        A("hero", 0, -1.5, yaw=0, faces=[{"f": 0, "v": "worried"}]),
    ],
    vfx=[{"type": "props", "items": bridge_rails(z=-4.5) + lantern_prop(-5, -4.5, y=6.5, lit=False)}],
    look_over=NIGHT_BRIDGE,
    sfx=[{"type": "crowd_panic", "dur": "shot", "gain": -10}],
)

# 27. Glass rail snapped (226..232: "Near the center, a glass rail snapped.")
add_shot(
    "s27_rail_snapped", 226, 232, "nightField", "NIGHT_EMBER",
    med(0, -3.0, dist=11.0, angle=8, push=0.15, y=3.5, h=4.8),
    [
        A("pip", 0.5, -2.5, yaw=165, faces=[{"f": 0, "v": "hollowShock"}], clips=[{"clip": "armsUp", "word": 231}]),
        A("hero", -3.5, 0.5, yaw=140, faces=[{"f": 0, "v": "hollowShock"}]),
    ],
    vfx=[{"type": "props", "items": bridge_rails(z=-4.5, broken=True)}],
    look_over=NIGHT_BRIDGE,
    sound="hit",
    shake={"f0": 18, "f1": 34, "ampDeg": [0.5, 0.5], "mode": "alt", "decay": 0.75},
    sfx=[{"type": "click", "word": 232}],
)

# 28. Pip slipped onto beam (233..246: "Little Pip slipped through the gap onto a narrow steel beam above the water.")
add_shot(
    "s28_pip_slipped", 233, 246, "nightField", "NIGHT_EMBER",
    med(0, -7.0, dist=13.5, angle=22, push=0.14, y=1.5, h=4.0),
    [
        A("pip", 0, -7.2, yaw=20, faces=[{"f": 0, "v": "scream"}, {"f": 48, "v": "nervous"}], clips=[{"clip": "armsUp"}]),
    ],
    vfx=[
        {"type": "water", "pos": [0, -12.0], "size": [70, 50], "deep": "#0b1326", "light": "#1e2e52", "line": "#6982b8", "lineAmount": 0.32},
        {"type": "props", "items": bridge_rails(z=-4.5, broken=True)},
    ],
    look_over=NIGHT_BRIDGE,
    sfx=[{"type": "whoosh_air", "word": 235}, {"type": "splash", "word": 244, "gain": -6}],
)

# 29. Clung to cold iron (247..252: "He clung to the cold iron.")
add_shot(
    "s29_clung_iron", 247, 252, "nightField", "NIGHT_EMBER",
    close(0, -7.2, dist=8.0, angle=-18, push=0.07, y=4.7, h=4.75),
    [
        A("pip", 0, -7.2, yaw=-15, faces=[{"f": 0, "v": "nervous"}, {"f": 22, "v": "worried"}], clips=[{"clip": "reachForward"}], look=[0, -0.05]),
    ],
    vfx=[
        {"type": "water", "pos": [0, -12.0], "size": [70, 50], "deep": "#0b1326", "light": "#1e2e52", "line": "#6982b8", "lineAmount": 0.3},
        {"type": "props", "items": bridge_rails(z=-4.5, broken=True)},
    ],
    look_over=NIGHT_BRIDGE,
)

# 30. Nobody could reach him (253..261: "Nobody could reach him through the tight metal grate.")
add_shot(
    "s30_tight_grate", 253, 261, "nightField", "NIGHT_EMBER",
    med(-1.0, -2.5, dist=11.5, angle=14, push=0.12, y=3.8, h=4.4),
    [
        A("cole", -2.0, -2.5, yaw=175, faces=[{"f": 0, "v": "worried"}, {"f": 32, "v": "nervous"}], clips=[{"clip": "reachForward"}]),
        A("nora", 2.0, -2.5, yaw=-175, faces=[{"f": 0, "v": "worried"}], clips=[{"clip": "reachForward"}]),
    ],
    vfx=[{"type": "props", "items": bridge_rails(z=-4.5, broken=True) + [
        {"shape": "box", "pos": [0, 1.5, -4.5], "size": [0.22, 3.0, 0.22], "color": "#2c3342"},
        {"shape": "box", "pos": [-1.2, 1.5, -4.5], "size": [0.22, 3.0, 0.22], "color": "#2c3342"},
        {"shape": "box", "pos": [1.2, 1.5, -4.5], "size": [0.22, 3.0, 0.22], "color": "#2c3342"},
    ]}],
    look_over=NIGHT_BRIDGE,
    sfx=[{"type": "clock_tick", "dur": "shot", "gain": -10}],
)

# 31. Not enough light for wolf/bear (262..273: "And nobody had enough light to wake a heavy wolf or bear.")
add_shot(
    "s31_heavy_beasts_flat", 262, 273, "nightField", "NIGHT_EMBER",
    med(0, 0, dist=12.5, angle=-12, push=0.14, y=3.9, h=4.3),
    [
        A("cole", -2.5, 0, yaw=10, faces=[{"f": 0, "v": "nervous"}], clips=[{"clip": "shrugOut"}]),
        A("baker", 2.5, -0.5, yaw=-15, faces=[{"f": 0, "v": "worried"}]),
    ],
    vfx=[{"type": "props", "items": shadow_wolf(-2.5, 2.0, flat=True) + bridge_rails(z=-4.5, broken=True)}],
    look_over=NIGHT_BRIDGE,
    sfx=[{"type": "riser_fear", "at": 0, "lead": 3.0, "gain": -8}],
)

# --- ACT 6: THE LIGHTER & MOTH RESCUE (Words 274..368) ---
# 32. Reached for brass lighter (274..285: "I reached into my coat pocket and pulled out a brass lighter.")
add_shot(
    "s32_brass_lighter", 274, 285, "nightField", "NIGHT_EMBER",
    close(0, 0, dist=8.0, angle=12, push=0.08, y=4.7, h=4.75),
    [
        A("hero", 0, 0, yaw=12, faces=[{"f": 0, "v": "neutralTalk"}, {"f": 40, "v": "angryTalk"}], clips=[{"clip": "handUpQuick", "word": 281}], talk=[274, 285]),
    ],
    vfx=[{"type": "props", "items": [
        {"shape": "box", "pos": [0.9, 3.6, 0.9], "size": [0.35, 0.55, 0.22], "color": "#d4a843"},
        {"shape": "box", "pos": [-2.5, 1.5, -4.5], "size": [4.0, 3.0, 0.3], "color": "#7eb8da"},
    ]}],
    look_over=NIGHT_BRIDGE,
    sfx=[{"type": "loading_anim", "word": 281}],
)

# 33. Flick! Tiny flame (286..293: "Flick! One tiny flame danced in the wind.")
add_shot(
    "s33_flick_flame", 286, 293, "nightField", "NIGHT_EMBER",
    close(0.3, 0, dist=7.6, angle=-10, push=0.07, y=4.6, h=4.7),
    [
        A("hero", 0, 0, yaw=-8, faces=[{"f": 0, "v": "bigHappy"}, {"f": 25, "v": "smug"}], clips=[{"clip": "presentPlate"}], look=[0.04, 0.02]),
    ],
    vfx=[
        {"type": "flame", "pos": [0.95, 4.15, 0.95], "size": 0.42, "light": 4.5},
        {"type": "props", "items": [
            {"shape": "box", "pos": [0.95, 3.6, 0.95], "size": [0.35, 0.55, 0.22], "color": "#d4a843"},
            {"shape": "box", "pos": [-2.5, 1.5, -4.5], "size": [4.0, 3.0, 0.3], "color": "#7eb8da"},
        ]},
    ],
    look_over=NIGHT_SPARK,
    cue_sound="Flick!",
    sound="hit",
    sfx=[{"type": "click", "word": 286}, {"type": "fire", "dur": "shot", "gain": -12}],
)

# 34. Too weak for giant beasts (294..308: "It was too weak for a giant beast. Their shadows stayed flat on the stone.")
add_shot(
    "s34_too_weak_beasts", 294, 308, "nightField", "NIGHT_EMBER",
    med(0, 0, dist=12.0, angle=14, push=0.13, y=3.9, h=4.3),
    [
        A("cole", -2.5, 0, yaw=20, faces=[{"f": 0, "v": "nervous"}, {"f": 45, "v": "worried"}], look=[0.04, 0.04]),
        A("hero", 2.0, 0.2, yaw=-25, faces=[{"f": 0, "v": "neutralTalk"}], clips=[{"clip": "presentPlate"}], talk=[294, 308]),
    ],
    vfx=[
        {"type": "flame", "pos": [1.3, 4.1, 0.9], "size": 0.40, "light": 4.0},
        {"type": "props", "items": shadow_wolf(-2.5, 1.8, flat=True) + bridge_rails(z=-4.5, broken=True)},
    ],
    look_over=NIGHT_SPARK,
)

# 35. Paper moth only needs a spark (309..316: "But a paper moth only needs a spark.")
add_shot(
    "s35_only_needs_spark", 309, 316, "nightField", "NIGHT_EMBER",
    close(0, 0, dist=7.8, angle=-8, push=0.07, y=4.7, h=4.75),
    [
        A("hero", 0, 0, yaw=-8, faces=[{"f": 0, "v": "smug"}, {"f": 24, "v": "bigHappy"}], clips=[{"clip": "presentPlate"}], talk=[309, 316]),
    ],
    vfx=[
        {"type": "flame", "pos": [0.95, 4.15, 0.95], "size": 0.42, "light": 4.5},
        {"type": "props", "items": paper_moth(0.0, 1.4, y=0.3, glow=0.85, scale=1.15) + [{"shape": "box", "pos": [0.95, 3.6, 0.95], "size": [0.35, 0.55, 0.22], "color": "#d4a843"}]},
    ],
    look_over=NIGHT_SPARK,
    sfx=[{"type": "bell_pop", "word": 316}],
)

# 36. Moth peeled off deck (317..328: "My moth peeled off the deck. Flat things slip through cracks, Jude.")
add_shot(
    "s36_moth_peeled_off", 317, 328, "nightField", "NIGHT_EMBER",
    med(0, -1.5, dist=11.0, angle=14, push=0.14, y=3.6, h=4.5),
    [
        A("hero", -1.5, 0.5, yaw=165, faces=[{"f": 0, "v": "bigHappy"}, {"f": 38, "v": "smug"}], clips=[{"clip": "castForward", "word": 319}], talk=[317, 328]),
    ],
    vfx=[
        {"type": "embers", "count": 180, "box": [12, 8, 12], "centre": [0, 3, -2], "size": 0.18, "gain": 1.8},
        {"type": "props", "items": paper_moth(0.0, -2.8, y=2.6, glow=0.95, scale=1.35) + bridge_rails(z=-4.5, broken=True)},
    ],
    look_over=NIGHT_SPARK,
    sfx=[{"type": "whoosh_short", "word": 319}],
)

# 37. Slipped between bars, glowed beneath Pip's boots (329..344: "It slipped between the iron bars, stretched its wide white wings, and glowed beneath Pip's boots.")
add_shot(
    "s37_glowed_under_pip", 329, 344, "nightField", "NIGHT_EMBER",
    med(0, -6.5, dist=12.5, angle=-18, push=0.14, y=2.2, h=4.0),
    [
        A("pip", 0, -7.2, yaw=-15, faces=[{"f": 0, "v": "hollowShock"}, {"f": 55, "v": "bigHappy"}], clips=[{"clip": "armsUp", "word": 340}], look=[0, 0.05]),
    ],
    vfx=[
        {"type": "water", "pos": [0, -12.0], "size": [70, 50], "deep": "#0b1326", "light": "#243b6b", "line": "#8cb3f0", "lineAmount": 0.36},
        {"type": "props", "items": paper_moth(0, -6.8, y=0.6, glow=1.0, scale=2.4) + bridge_rails(z=-4.5, broken=True)},
    ],
    look_over=NIGHT_SPARK,
    sfx=[{"type": "riser_burst", "word": 335, "gain": -4}],
)

# 38. Follow the wings! (345..350: ""Follow the wings!" I shouted down.")
add_shot(
    "s38_follow_wings", 345, 350, "nightField", "NIGHT_EMBER",
    close(0, 0, dist=8.0, angle=10, push=0.07, y=4.7, h=4.75),
    [
        A("hero", 0, 0, yaw=170, faces=[{"f": 0, "v": "angryTalk"}, {"f": 20, "v": "bigHappy"}], clips=[{"clip": "pointUp", "word": 345}], talk=[345, 350]),
    ],
    vfx=[{"type": "props", "items": bridge_rails(z=-4.5, broken=True) + paper_moth(0.8, -2.0, y=3.2, glow=0.85)}],
    look_over=NIGHT_SPARK,
)

# 39. Pip climbed up step by step (351..358: "Pip climbed up the beam step by step.")
add_shot(
    "s39_pip_climbs", 351, 358, "nightField", "NIGHT_EMBER",
    track(0, -7.2, 0, -3.5, dist=10.5, angle=18, y=2.6, h=4.2),
    [
        A("pip", 0, -7.2, yaw=0, faces=[{"f": 0, "v": "worried"}, {"f": 28, "v": "bigHappy"}], clips=[{"clip": "walk"}], to=[0, -3.5]),
    ],
    vfx=[{"type": "props", "items": paper_moth(0, -5.0, y=1.5, glow=0.95, scale=2.0) + bridge_rails(z=-4.5, broken=True)}],
    look_over=NIGHT_SPARK,
)

# 40. Grabbed jacket & pulled onto bridge (359..368: "I grabbed his jacket and pulled him onto the bridge.")
add_shot(
    "s40_pulled_safe", 359, 368, "nightField", "NIGHT_EMBER",
    med(0, -1.5, dist=11.0, angle=-14, push=0.14, y=3.8, h=4.3),
    [
        A("hero", -1.4, -1.5, yaw=60, faces=[{"f": 0, "v": "angryTalk"}, {"f": 32, "v": "bigHappy"}], clips=[{"clip": "reachForward", "word": 361}], talk=[359, 368]),
        A("pip", 1.2, -2.5, yaw=-60, faces=[{"f": 0, "v": "nervous"}, {"f": 34, "v": "bigHappy"}], clips=[{"clip": "walk"}], to=[0.8, -1.2]),
    ],
    vfx=[{"type": "props", "items": bridge_rails(z=-4.5, broken=True) + paper_moth(0, -1.8, y=2.2, glow=0.85)}],
    look_over=NIGHT_SPARK,
    sound="hit",
)

# --- ACT 7: GENERATORS ON & RESOLUTION CODA (Words 369..407) ---
# 41. Generators roared back on (369..376: "Just then, the backup generators roared back on.")
add_shot(
    "s41_generators_on", 369, 376, "waterCourtyard", "PEACH_HIGHKEY",
    wide(0, 0, dist=24.0, angle=8, push=0.14, y=4.4, h=7.5),
    [
        A("hero", -1.2, 0, yaw=12, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "armsUp", "word": 374}]),
        A("pip", 1.4, 0.2, yaw=-12, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "cheerLoop", "word": 374}]),
        A("crowd_a", -5.5, -2.0, yaw=20, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "cheerLoop"}]),
        A("crowd_b", 5.5, -2.0, yaw=-20, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "cheerLoop"}]),
    ],
    vfx=[{"type": "props", "items": bridge_rails(z=-4.5) + lantern_prop(-4, -4.5, y=6.5, lit=True) + lantern_prop(4, -4.5, y=6.5, lit=True)}],
    set_params={"carpet": None, "shadow": {"focus": [0, 0, -8], "extent": 50}},
    look_over=GOLDEN_DUSK,
    sound="whoosh",
    sfx=[{"type": "crowd_cheer", "dur": "shot", "gain": -11}],
)

# 42. Gold light flooded crowd (377..381: "Gold light flooded the crowd.")
add_shot(
    "s42_gold_light", 377, 381, "waterCourtyard", "PEACH_HIGHKEY",
    med(0, 0, dist=12.0, angle=-12, push=0.12, y=4.0, h=4.4),
    [
        A("hero", -1.2, 0, yaw=10, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "wave"}]),
        A("pip", 1.4, 0.2, yaw=-10, faces=[{"f": 0, "v": "laugh"}]),
    ],
    vfx=[{"type": "props", "items": lantern_prop(-2.5, -3.5, y=6.2, lit=True) + lantern_prop(2.5, -3.5, y=6.2, lit=True)}],
    set_params={"carpet": None, "shadow": {"focus": [0, 0, -8], "extent": 50}},
    look_over=GOLDEN_DUSK,
    sfx=[{"type": "money", "word": 377, "gain": -6}],
)

# 43. Cole stared at tiny moth (382..391: "Cole stared at my tiny moth resting by my shoes.")
add_shot(
    "s43_cole_stares", 382, 391, "waterCourtyard", "PEACH_HIGHKEY",
    med(0, 0, dist=11.0, angle=14, push=0.12, y=3.9, h=4.3),
    [
        A("cole", -2.0, 0, yaw=50, faces=[{"f": 0, "v": "blank"}, {"f": 32, "v": "worried"}], look=[0.04, 0.04]),
        A("hero", 1.8, 0.2, yaw=-45, faces=[{"f": 0, "v": "smug"}], look=[-0.03, 0]),
    ],
    vfx=[{"type": "props", "items": paper_moth(1.0, 1.0, y=0.1, glow=0.8) + lantern_prop(0, -4.0, y=6.5, lit=True)}],
    set_params={"carpet": None, "shadow": {"focus": [0, 0, -8], "extent": 50}},
    look_over=GOLDEN_DUSK,
    sfx=[{"type": "camera_shutter", "word": 384, "gain": -6}],
)

# 44. Nobody called me Moth-Boy again (392..396: "Nobody called me Moth-Boy again.")
add_shot(
    "s44_no_more_mothboy", 392, 396, "waterCourtyard", "PEACH_HIGHKEY",
    close(0, 0, dist=8.0, angle=-8, push=0.07, y=4.7, h=4.75),
    [
        A("hero", 0, 0, yaw=-6, faces=[{"f": 0, "v": "smug"}, {"f": 18, "v": "bigHappy"}], talk=[392, 396]),
    ],
    vfx=[{"type": "props", "items": paper_moth(1.0, 1.0, y=0.1, glow=0.8) + lantern_prop(-2, -3.5, y=6.2, lit=True)}],
    set_params={"carpet": None, "shadow": {"focus": [0, 0, -8], "extent": 50}},
    look_over=GOLDEN_DUSK,
    sfx=[{"type": "bell_pop", "word": 395}],
)

# 45. Coda: everyone walks closer to me (397..407: "Now when streetlights flicker at dusk, everyone walks closer to me.")
add_shot(
    "s45_coda_closer", 397, 407, "fireStreet", "PEACH_HIGHKEY",
    track(-1.5, 0, 1.8, 0, dist=13.0, angle=14, y=4.0, h=4.4),
    [
        A("hero", -1.5, 0, yaw=85, faces=[{"f": 0, "v": "bigHappy"}, {"f": 38, "v": "smug"}], clips=[{"clip": "walk"}], to=[1.8, 0], talk=[397, 407]),
        A("pip", -2.8, -1.6, yaw=85, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "walk"}], to=[0.5, -1.6]),
        A("nora", -3.2, 1.8, yaw=85, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "walk"}], to=[0.2, 1.8]),
        A("crowd_a", -4.5, -2.8, yaw=85, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "walk"}], to=[-1.0, -2.8]),
    ],
    vfx=[{"type": "props", "items": paper_moth(-0.2, 1.2, y=0.15, glow=1.1) + lantern_prop(1.0, -3.5, y=6.2, lit=True)}],
    look_over=GOLDEN_DUSK,
    sfx=[{"type": "pop_soft", "word": 405}],
)


story = {
    "title": "Everyone Has A Shadow Pet",
    "fps": 30,
    "width": 720,
    "height": 960,
    "shots": shots,
}

with open("projects/shadow-pet/story.json", "w") as f:
    json.dump(story, f, indent=2)

total_frames = sum(s["frames"] for s in shots)
print(f"Wrote {len(shots)} shots, {total_frames} frames ({total_frames/30:.2f}s), mean {total_frames/len(shots)/30:.2f}s/shot")
