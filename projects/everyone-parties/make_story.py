import json

with open("projects/everyone-parties/words.json") as f:
    data = json.load(f)
words = data["words"] if isinstance(data, dict) else data

def wf(word_idx):
    return round(words[word_idx]["t"] * 30)

def A(char, x, z, yaw=0, face="neutralTalk", faces=None, clips=None, talk=None, look=None, to=None, path=None):
    if faces is None:
        faces = [{"f": 0, "v": face}]
    elif len(faces) == 1 and faces[0].get("f", 0) == 0:
        pass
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

def med(tx, tz, dist=12.0, angle=0.0, push=0.18, y=4.0, h=4.3, whip=None):
    import math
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

def wide(tx, tz, dist=28.0, angle=8.0, push=0.16, y=4.5, h=8.5, fov=47):
    import math
    rad = math.radians(angle)
    dx = math.sin(rad) * dist
    dz = math.cos(rad) * dist
    ex = math.sin(rad) * dist * (1.0 - push)
    ez = math.cos(rad) * dist * (1.0 - push)
    return {
        "fov": fov,
        "keys": [
            {"u": 0, "pos": [round(tx + dx, 2), h, round(tz + dz, 2)], "target": [tx, y, tz]},
            {"u": 1, "pos": [round(tx + ex, 2), round(h * 0.94, 2), round(tz + ez, 2)], "target": [tx, y, tz], "ease": "linear"},
        ]
    }

def track(x0, z0, x1, z1, dist=11.5, angle=15.0, y=4.0, h=4.4):
    import math
    rad = math.radians(angle)
    dx = math.sin(rad) * dist
    dz = math.cos(rad) * dist
    return {
        "fov": 47,
        "keys": [
            {"u": 0, "pos": [round(x0 + dx, 2), h, round(z0 + dz, 2)], "target": [x0, y, z0]},
            {"u": 1, "pos": [round(x1 + dx * 0.85, 2), h, round(z1 + dz * 0.85, 2)], "target": [x1, y, z1], "ease": "linear"},
        ]
    }

DAY_HAZE = {"fog": {"color": "#c4d2ec", "density": 0.0038}, "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.28, "radius": 0.6, "threshold": 0.9}, "grade": {"saturation": 1.0, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1, 1, 1], "gamma": 1, "vignette": 0}}}
KITCHEN_LIGHT = {
    "lights": {
        "hemi": {"sky": "#e6ddd2", "ground": "#8a7a6a", "intensity": 1.9},
        "key": {"color": "#fff0dc", "intensity": 1.8, "from": [0.5, 0.8, 0.7], "shadow": True}
    },
    "fog": {"color": "#d8d0c4", "density": 0.0025}
}
NIGHT_SOFT = {
    "lights": {
        "hemi": {"sky": "#3a3456", "ground": "#1c1828", "intensity": 0.85},
        "key": {"color": "#ffd8c0", "intensity": 1.65, "from": [0.4, 0.75, 0.8], "shadow": True}
    },
    "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.32, "radius": 0.7, "threshold": 0.9}, "ao": {"radius": 1.5, "intensity": 1}, "grade": {"saturation": 1.05, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.0, 0.97, 0.93], "gamma": 1, "vignette": 0}}
}
LATE_AFTERNOON = {
    "lights": {
        "hemi": {"sky": "#f2cba6", "ground": "#7a6352", "intensity": 1.35},
        "key": {"color": "#ffd4a3", "intensity": 1.9, "from": [0.55, 0.65, 0.75], "shadow": True}
    },
    "fog": {"color": "#dfbfa8", "density": 0.0035},
    "post": {"toneMapping": "none", "exposure": 0.95, "bloom": {"strength": 0.28, "radius": 0.7, "threshold": 0.92}, "ao": {"radius": 1.5, "intensity": 1}, "grade": {"saturation": 0.95, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.04, 1.0, 0.95], "gamma": 1, "vignette": 0}}
}

# Reusable prop sets
def bball(x, z, y=0.55):
    return {"shape": "box", "pos": [x, y, z], "size": [1.0, 1.0, 1.0], "color": "#e06c24"}

def speaker_tower(x, z):
    return [
        {"shape": "box", "pos": [x, 3.2, z], "size": [3.2, 6.4, 2.4], "color": "#1e2028"},
        {"shape": "cyl", "pos": [x, 4.4, z + 1.25], "size": [1.1, 0.3], "color": "#383d4d", "rotX": 1.57},
        {"shape": "cyl", "pos": [x, 2.0, z + 1.25], "size": [1.1, 0.3], "color": "#383d4d", "rotX": 1.57},
    ]

def lamp_post(x, z, lit=True):
    items = [
        {"shape": "cyl", "pos": [x, 4.5, z], "size": [0.25, 9.0], "color": "#2b303c"},
        {"shape": "box", "pos": [x, 9.1, z], "size": [1.2, 0.5, 1.2], "color": "#fff2b2" if lit else "#3a3f4d"},
    ]
    if lit:
        items[1]["glow"] = 1.6
    return items

def ice_patch(x, z, w=5.0, d=4.0):
    return {"shape": "box", "pos": [x, 0.08, z], "size": [w, 0.16, d], "color": "#9fd8f0"}

SCENES = {
    "aerial": {
        "set": "aerialKingdoms",
        "look": "DAY_SUN",
        "lookOverrides": {"fog": {"color": "#c4d2ec", "density": 0.0002}},
        "shadow": {"focus": [0, 0, -600], "extent": 700}
    },
    "street_day": {
        "set": "fireStreet",
        "setParams": {"flames": False, "houses": {"lit": 0.2}},
        "look": "DAY_SUN",
        "lookOverrides": DAY_HAZE,
        "shadow": {"focus": [0, 2, -6], "extent": 36}
    },
    "plaza_day": {
        "set": "tabletPlaza",
        "look": "DAY_COOL",
        "lookOverrides": DAY_HAZE,
        "shadow": {"focus": [0, 2, -4], "extent": 32}
    },
    "water_day": {
        "set": "waterStreet",
        "setParams": {"houses": {"lit": 0.2}},
        "look": "DAY_SUN",
        "lookOverrides": DAY_HAZE,
        "shadow": {"focus": [0, 2, -6], "extent": 36}
    },
    "street_dusk": {
        "set": "fireStreet",
        "setParams": {"flames": True, "houses": {"lit": 0.7}},
        "look": "DUSK_MAGENTA",
        "lookOverrides": {"fog": {"color": "#a87aa8", "density": 0.0032}, "lights": {"hemi": {"sky": "#d494b8", "ground": "#4d384f", "intensity": 1.25}, "key": {"color": "#ffd0b8", "intensity": 1.85, "from": [0.45, 0.65, 0.75], "shadow": True}}},
        "shadow": {"focus": [0, 2, -6], "extent": 36}
    },
    "kitchen": {
        "set": "kitchen",
        "setParams": {"chairs": [], "table": {"x": -1.0, "z": -7.5, "yaw": 0, "length": 4.5, "width": 2.0, "height": 1.6}},
        "look": "INTERIOR_NEUTRAL",
        "lookOverrides": KITCHEN_LIGHT,
        "shadow": {"focus": [-3, 3, -3], "extent": 24}
    },
    "courtyard_dusk": {
        "set": "fireCourtyard",
        "setParams": {"torches": True},
        "look": "DUSK_MAGENTA",
        "lookOverrides": {"fog": {"color": "#8e6a8c", "density": 0.003}},
        "shadow": {"focus": [0, 0, -8], "extent": 50}
    },
    "square_night": {
        "set": "fireCourtyard",
        "setParams": {"torches": False, "carpet": None},
        "look": "NIGHT_EMBER",
        "lookOverrides": NIGHT_SOFT,
        "shadow": {"focus": [0, 0, -8], "extent": 50}
    },
    "field_night": {
        "set": "nightField",
        "setParams": {"houses": {"z": -55, "count": 9, "lit": 0.15}},
        "look": "NIGHT_EMBER",
        "lookOverrides": NIGHT_SOFT,
        "shadow": {"focus": [0, 2, -6], "extent": 40}
    },
    "coda_court": {
        "set": "tabletPlaza",
        "look": "PEACH_HIGHKEY",
        "lookOverrides": LATE_AFTERNOON,
        "shadow": {"focus": [0, 2, -4], "extent": 36}
    }
}

STREET_CROWDS = [
    {"palette": "fire", "count": 18, "area": [-6, -32, 6, -4], "facing": 0, "mood": "cheer", "cheer": 0.5, "walk": 0.35, "bothWays": True, "seed": 11},
    {"palette": "water", "count": 16, "area": [-5, -55, 8, -28], "facing": 180, "mood": "cheer", "cheer": 0.4, "walk": 0.4, "bothWays": True, "seed": 22},
]

FESTIVAL_CROWDS = [
    {"palette": "fire", "count": 28, "area": [-18, -18, -4, 4], "facing": 0, "mood": "cheer", "cheer": 0.7, "seed": 31},
    {"palette": "water", "count": 28, "area": [4, -18, 18, 4], "facing": 0, "mood": "cheer", "cheer": 0.7, "seed": 32},
]

FROZEN_CROWDS = [
    {"palette": "fire", "count": 24, "area": [-18, -18, -5, 4], "facing": 0, "mood": "worried", "seed": 41},
    {"palette": "water", "count": 24, "area": [5, -18, 18, 4], "facing": 0, "mood": "stunned", "seed": 42},
]

shots = []
def S(id, cue, scene, actors, camera, crowds=None, vfx=None, sound=None, shake=None, setParams=None):
    sc = SCENES[scene]
    cam = dict(camera)
    if shake:
        cam["shake"] = shake
    sh = {
        "id": id,
        "cue": cue,
        "set": sc["set"],
        "look": sc["look"],
        "shadow": sc["shadow"],
        "actors": actors,
        "camera": cam,
    }
    if "setParams" in sc or setParams:
        sp = dict(sc.get("setParams", {}))
        if setParams:
            sp.update(setParams)
        sh["setParams"] = sp
    if "lookOverrides" in sc:
        sh["lookOverrides"] = sc["lookOverrides"]
    if crowds:
        sh["crowds"] = crowds
    if vfx:
        sh["vfx"] = vfx
    if sound:
        sh["sound"] = sound
    shots.append(sh)

# --- PART 1: PREMISE (L01: w0..20) ---
S("01_aerial_open", 0, "aerial", [],
  {"fov": 48, "keys": [{"u": 0, "pos": [0, 185, 65], "target": [0, 0, -240]}, {"u": 1, "pos": [0, 150, 35], "target": [0, 0, -270], "ease": "linear"}]},
  vfx=[{"type": "embers", "count": 180, "box": [160, 40, 200], "centre": [0, 30, -220], "size": 0.35}])

S("02_town_dancing", 11, "street_day",
  [A("toby", 0, -4, 15, "bigHappy", [{"f": 0, "v": "bigHappy"}, {"word": 16, "v": "laugh"}], [{"clip": "cheerLoop", "at": -5}], look=[0.02, 0]),
   A("brie", -3.2, -5, 25, "happyArcs", [{"f": 0, "v": "happyArcs"}, {"word": 17, "v": "bigHappy"}], [{"clip": "wave", "word": 14}]),
   A("milo", 3.5, -5.5, -20, "laugh", [{"f": 0, "v": "laugh"}, {"word": 18, "v": "happyArcs"}], [{"clip": "armsUp", "at": -5}])],
  wide(0, -5, dist=20, angle=8, y=4.2, h=6.5),
  crowds=STREET_CROWDS,
  vfx=[{"type": "props", "items": speaker_tower(-6.5, -6) + lamp_post(6.5, -6, True)}],
  sound="whoosh")

# --- PART 2: HOW IT WORKS (L02-L04: w21..50) ---
S("03_music_louder", 21, "street_day",
  [A("hero", -1.5, -2, 10, "neutralTalk", [{"f": 0, "v": "neutralTalk"}, {"word": 27, "v": "smug"}], [{"clip": "shrugOut", "word": 24}], talk=True, look=[0.03, 0])],
  med(-1.5, -2, dist=11.5, angle=10),
  crowds=STREET_CROWDS,
  vfx=[{"type": "props", "items": speaker_tower(4.5, -5) + [bball(-3.2, -2.5)]}])

S("04_fast_dancers", 33, "street_day",
  [A("toby", 0, -3, 15, "bigHappy", [{"f": 0, "v": "bigHappy"}, {"word": 37, "v": "laugh"}], [{"clip": "cheerLoop", "at": -10}], look=[0, -0.02])],
  med(0, -3, dist=11, angle=-12, whip="in"),
  crowds=[{"palette": "fire", "count": 14, "area": [-7, -26, 6, -8], "facing": 0, "mood": "cheer", "walk": 0.4, "bothWays": True, "seed": 5}],
  vfx=[{"type": "embers", "count": 220, "box": [12, 6, 12], "centre": [0, 1.5, -3], "size": 0.28, "gain": 2.0},
       {"type": "props", "items": lamp_post(-6, -4, True) + speaker_tower(5.5, -6)}],
  sound="hit")

S("05_loud_singers", 41, "water_day",
  [A("brie", 0, -3, 0, "scream", [{"f": 0, "v": "scream"}, {"word": 46, "v": "bigHappy"}], [{"clip": "castUpBoth", "word": 42}], talk=True, look=[0, 0.03])],
  med(0, -3, dist=11.5, angle=14),
  crowds=[{"palette": "water", "count": 16, "area": [-7, -30, 7, -8], "facing": 0, "mood": "cheer", "seed": 7}],
  vfx=[{"type": "props", "items": [{"shape": "box", "pos": [4.5, 2.2, -5], "size": [4.0, 2.6, 2.4], "color": "#3d5a80"}, {"shape": "box", "pos": [-5.5, 1.2, -5], "size": [2.2, 2.4, 1.8], "color": "#293241"}]}],
  sound="whoosh")

# --- PART 3: RULE (L05-L06: w51..62) ---
S("06_only_one_rule", 51, "plaza_day",
  [A("hero", -2.5, -2, 15, "angryTalk", [{"f": 0, "v": "angryTalk"}, {"word": 54, "v": "neutralTalk"}], [{"clip": "pointUp", "word": 53}], talk=True)],
  med(-2.5, -2, dist=11.5, angle=-8),
  vfx=[{"type": "props", "items": [bball(-4.2, -2.5)] + lamp_post(5, -6, True)}],
  sound="hit")

S("07_never_stop", 56, "plaza_day",
  [A("hero", -2.5, -2, 5, "angryTalk", [{"f": 0, "v": "angryTalk"}, {"word": 60, "v": "angryFrown"}], [{"clip": "handUpQuick", "word": 57}], talk=True, look=[0, 0])],
  close(-2.5, -2, dist=8.0, angle=6),
  vfx=[{"type": "props", "items": [bball(-4.2, -2.5)] + lamp_post(5, -6, True)}])

# --- PART 4: ODD DETAIL (L07-L09: w63..87) ---
S("08_weird_part", 63, "street_dusk",
  [A("hero", 0, -2, 5, "smug", [{"f": 0, "v": "smug"}, {"word": 66, "v": "worried"}], [{"clip": "shrugOut", "word": 65}], talk=True, look=[-0.04, 0])],
  close(0, -2, dist=8.2, angle=-8),
  vfx=[{"type": "props", "items": lamp_post(4.5, -5, True) + [bball(1.8, -2.2)]}])

S("09_flicker_three", 68, "street_dusk",
  [A("hero", -2, -2, 160, "worried", [{"f": 0, "v": "worried"}, {"word": 78, "v": "nervous"}], [{"clip": "rest"}], look=[0, 0.04])],
  wide(0, -10, dist=24, angle=10, y=5.5, h=7.5),
  crowds=[{"palette": "fire", "count": 14, "area": [-6, -34, 6, -12], "facing": 0, "mood": "calm", "walk": 0.3, "bothWays": True, "seed": 9}],
  vfx=[{"type": "props", "items": lamp_post(-5, -8, True) + lamp_post(5, -14, False) + speaker_tower(-6, -18)}],
  sound="whoosh")

S("10_nobody_knows", 85, "street_dusk",
  [A("hero", 0, -2, 0, "deadpan", [{"f": 0, "v": "deadpan"}, {"word": 86, "v": "worried"}], [{"clip": "shrugOut", "at": 0}], talk=True)],
  close(0, -2, dist=8.0, angle=5),
  vfx=[{"type": "props", "items": lamp_post(4.5, -5, False) + [bball(-1.8, -2.2)]}])

# --- PART 5: NARRATOR (L10-L15: w88..136) ---
S("11_never_goes_out", 88, "plaza_day",
  [A("hero", 0, -2, 0, "deadpan", [{"f": 0, "v": "deadpan"}, {"word": 93, "v": "neutralTalk"}], [{"clip": "rest"}], talk=True, look=[0.03, 0])],
  med(0, -2, dist=12.0, angle=-10),
  vfx=[{"type": "props", "items": [bball(2.0, -2.0)] + lamp_post(-5, -6, False)}])

S("12_no_party_power", 98, "plaza_day",
  [A("hero", 0, -2, 10, "worried", [{"f": 0, "v": "worried"}, {"word": 103, "v": "deadpan"}], [{"clip": "shrugOut", "word": 100}], talk=True)],
  close(0, -2, dist=8.2, angle=8),
  vfx=[{"type": "props", "items": [bball(2.0, -2.0)] + lamp_post(-5, -6, False)}])

S("13_empty_yard_ball", 106, "plaza_day",
  [A("hero", -4, -3, None, "neutralTalk", [{"f": 0, "v": "neutralTalk"}, {"word": 113, "v": "dotSmile"}], [{"clip": "walk", "at": -100}], talk=True, to=[2, -3])],
  track(-4, -3, 2, -3, dist=12.5, angle=14),
  vfx=[{"type": "props", "items": [bball(2.5, -3.2)] + lamp_post(-6, -8, False)},
       {"type": "props", "items": [bball(0, 1.8)], "follow": 0, "lag": 2}])

S("14_dribble_catch", 118, "plaza_day",
  [A("hero", 0, -2, 0, "angryTalk", [{"f": 0, "v": "angryTalk"}, {"word": 120, "v": "neutralTalk"}], [{"clip": "reachForward", "word": 118}, {"clip": "handUpQuick", "word": 120}], talk=True)],
  med(0, -2, dist=10.5, angle=-8),
  vfx=[{"type": "props", "items": [bball(1.5, -1.2)] + lamp_post(5, -7, False)}],
  sound="hit")

S("15_huss_huss_huss", 121, "plaza_day",
  [A("hero", 0, -2, 0, "angryTalk", [{"f": 0, "v": "angryTalk"}, {"word": 122, "v": "grittedAngry"}], [{"clip": "castForward", "word": 121}], talk=True, look=[0, 0])],
  close(0, -2, dist=7.8, angle=4),
  vfx=[{"type": "props", "items": [bball(1.2, -1.0)] + lamp_post(-4.5, -6, False)}],
  shake=[{"f0": 0, "f1": 10, "ampDeg": [0.45, 0.45], "mode": "alt", "decay": 0.75}],
  sound="hit")

S("16_shoes_squeak", 124, "street_day",
  [A("hero", -3, -2, 20, "neutralTalk", [{"f": 0, "v": "neutralTalk"}, {"word": 131, "v": "worried"}], [{"clip": "rest"}], talk=True, look=[0.05, 0])],
  wide(0, -8, dist=24, angle=12, y=4.2, h=6.8),
  crowds=STREET_CROWDS,
  vfx=[{"type": "props", "items": [bball(-1.5, -2.0)] + speaker_tower(6, -12)}],
  sound="whoosh")

# --- PART 6: COST & KEEPSAKE (L16-L21: w137..173) ---
S("17_best_dancer_toby", 137, "street_day",
  [A("toby", 0, -2, 0, "smug", [{"f": 0, "v": "smug"}, {"word": 141, "v": "bigHappy"}], [{"clip": "cheerLoop", "word": 139}], look=[0, 0])],
  med(0, -2, dist=11.0, angle=-10, whip="in"),
  crowds=[{"palette": "fire", "count": 16, "area": [-7, -28, 7, -8], "facing": 0, "mood": "cheer", "seed": 15}],
  vfx=[{"type": "embers", "count": 160, "box": [8, 4, 8], "centre": [0, 1.2, -2], "size": 0.24},
       {"type": "props", "items": speaker_tower(-6, -6) + lamp_post(5.5, -6, True)}],
  sound="hit")

S("18_neon_kicks", 144, "street_dusk",
  [A("toby", -4, -3, None, "bigHappy", [{"f": 0, "v": "bigHappy"}, {"word": 148, "v": "laugh"}], [{"clip": "walk", "at": -100}], to=[3, -3])],
  track(-4, -3, 3, -3, dist=11.5, angle=12),
  crowds=[{"palette": "fire", "count": 14, "area": [-7, -30, 7, -10], "facing": 0, "mood": "cheer", "seed": 17}],
  vfx=[{"type": "embers", "count": 180, "box": [6, 3, 6], "centre": [0, 0.8, -3], "size": 0.25, "follow": 0, "lag": 3},
       {"type": "props", "items": lamp_post(-6, -8, True) + lamp_post(6, -8, True)}])

S("19_boring_bounce_toby", 152, "street_dusk",
  [A("toby", 2.5, -2, -35, "smug", [{"f": 0, "v": "smug"}, {"word": 155, "v": "laugh"}], [{"clip": "pointUp", "word": 154}], look=[-0.05, 0]),
   A("hero", -2.5, -2, 35, "deadpan", [{"f": 0, "v": "deadpan"}, {"word": 155, "v": "worried"}], [{"clip": "rest"}], look=[0.05, 0])],
  med(0, -2, dist=12.0, angle=6),
  vfx=[{"type": "props", "items": [bball(-4.0, -2.0)] + lamp_post(6, -6, True)}])

S("20_everyone_calls_me", 157, "street_dusk",
  [A("hero", 0, -2, 0, "worried", [{"f": 0, "v": "worried"}, {"word": 160, "v": "deadpan"}], [{"clip": "rest"}], talk=True, look=[0, -0.03])],
  close(0, -2, dist=8.0, angle=-6),
  crowds=[{"palette": "water", "count": 14, "area": [-8, -20, 8, -8], "facing": 0, "mood": "calm", "seed": 19}],
  vfx=[{"type": "props", "items": [bball(1.8, -2.0)] + lamp_post(-5, -6, True)}])

S("21_grandma_says", 163, "kitchen",
  [A("gran", -2.5, -2.5, 25, "dotSmile", [{"f": 0, "v": "dotSmile"}, {"word": 166, "v": "neutralTalk"}], [{"clip": "presentPlate", "word": 165}], look=[0.04, 0]),
   A("hero", 2.0, -2.5, -25, "neutralTalk", [{"f": 0, "v": "neutralTalk"}, {"word": 166, "v": "dotSmile"}], [{"clip": "rest"}], look=[-0.04, 0])],
  {"fov": 40, "keys": [{"u": 0, "pos": [2.5, 4.3, 8.5], "target": [-0.5, 4.0, -2.5]}, {"u": 1, "pos": [1.8, 4.3, 7.2], "target": [-0.5, 4.0, -2.5], "ease": "linear"}]},
  vfx=[{"type": "props", "items": [bball(3.6, -2.5)]}])

S("22_real_rhythm_quote", 168, "kitchen",
  [A("gran", -2.0, -2.5, 15, "dotSmile", [{"f": 0, "v": "dotSmile"}, {"word": 171, "v": "happyArcs"}], [{"clip": "pointUp", "word": 169}], talk=True, look=[0.03, 0])],
  close(-2.0, -2.5, dist=7.8, angle=10),
  vfx=[{"type": "props", "items": [bball(1.5, -4.0)]}])

# --- PART 7: THE TURN (L22-L27: w174..206) ---
S("23_biggest_festival", 174, "courtyard_dusk",
  [A("hero", -3, 2, 160, "neutralTalk", [{"f": 0, "v": "neutralTalk"}, {"word": 178, "v": "worried"}], [{"clip": "rest"}], talk=True)],
  wide(0, -10, dist=30, angle=6, y=5.5, h=9.0),
  crowds=FESTIVAL_CROWDS,
  vfx=[{"type": "props", "items": speaker_tower(-8, -14) + speaker_tower(8, -14) + lamp_post(0, -18, True)}],
  sound="whoosh")

S("24_five_hundred_kids", 182, "courtyard_dusk",
  [A("toby", 0, -4, 0, "bigHappy", [{"f": 0, "v": "bigHappy"}, {"word": 188, "v": "laugh"}], [{"clip": "cheerLoop", "at": -10}])],
  med(0, -4, dist=13.0, angle=-8, whip="in"),
  crowds=FESTIVAL_CROWDS,
  vfx=[{"type": "props", "items": speaker_tower(-7, -10) + speaker_tower(7, -10)},
       {"type": "embers", "count": 200, "box": [24, 10, 24], "centre": [0, 4, -8], "size": 0.25}],
  sound="hit")

S("25_flickered_once", 192, "square_night",
  [A("hero", -2, -2, 10, "worried", [{"f": 0, "v": "worried"}, {"word": 198, "v": "hollowShock"}], [{"clip": "rest"}], talk=True, look=[0, 0.04])],
  med(-2, -2, dist=11.5, angle=8),
  crowds=FROZEN_CROWDS,
  vfx=[{"type": "props", "items": lamp_post(5, -6, True) + speaker_tower(-7, -10) + [bball(-3.5, -2.2)]}])

S("26_twice", 200, "square_night",
  [A("toby", 0, -3, 0, "blank", [{"f": 0, "v": "blank"}], [{"clip": "rest"}], look=[0, 0.05])],
  close(0, -3, dist=8.2, angle=-6),
  vfx=[{"type": "props", "items": lamp_post(4, -6, False) + speaker_tower(-5, -8)}],
  sound="hit")

S("27_three_times", 201, "square_night",
  [A("brie", 0, -3, 0, "worried", [{"f": 0, "v": "worried"}, {"word": 202, "v": "hollowShock"}], [{"clip": "rest"}], look=[0, 0.05])],
  close(0, -3, dist=8.2, angle=8),
  vfx=[{"type": "props", "items": lamp_post(-4, -6, True) + speaker_tower(5, -8)}],
  sound="hit")

S("28_speaker_died", 203, "square_night",
  [A("hero", 0, -2, 0, "hollowShock", [{"f": 0, "v": "hollowShock"}, {"word": 206, "v": "scream"}], [{"clip": "armsUp", "word": 205}], talk=True)],
  med(0, -2, dist=12.0, angle=-5),
  crowds=FROZEN_CROWDS,
  vfx=[{"type": "props", "items": speaker_tower(-6, -8) + speaker_tower(6, -8) + lamp_post(0, -14, False)}],
  shake=[{"f0": 0, "f1": 12, "ampDeg": [0.6, 0.5], "mode": "alt", "decay": 0.75}],
  sound="hit")

# --- PART 8: EVERYONE FAILS (L28-L34: w207..259) ---
S("29_thick_dark_fog", 207, "field_night",
  [A("hero", -2, -2, 15, "hollowShock", [{"f": 0, "v": "hollowShock"}, {"word": 215, "v": "nervous"}], [{"clip": "rest"}], talk=True)],
  wide(0, -8, dist=26, angle=10, y=4.5, h=7.5),
  crowds=[{"palette": "fire", "count": 20, "area": [-16, -24, 16, -10], "facing": 0, "mood": "panic", "seed": 51}],
  vfx=[{"type": "steam", "pos": [0, 1.5, -8], "count": 40, "spread": 18, "rise": 0.4, "size": 3.5, "color": "#262a3d", "opacity": 0.75},
       {"type": "props", "items": [ice_patch(0, -5, 16, 12), bball(-3.5, -2.0)]}],
  sound="whoosh")

S("30_toby_tried", 220, "field_night",
  [A("toby", 0, -3, 0, "angryTalk", [{"f": 0, "v": "angryTalk"}, {"word": 223, "v": "nervous"}], [{"clip": "cheerLoop", "word": 220}], look=[0, -0.03])],
  med(0, -3, dist=11.0, angle=-10, whip="in"),
  vfx=[{"type": "props", "items": [ice_patch(0, -3, 8, 6)] + speaker_tower(-6, -8)}],
  sound="hit")

S("31_toby_failed", 226, "field_night",
  [A("toby", 0, -3, 0, "blank", [{"f": 0, "v": "blank"}, {"word": 227, "v": "worried"}], [{"clip": "rest"}], look=[0, -0.04])],
  close(0, -3, dist=7.8, angle=6),
  vfx=[{"type": "props", "items": [ice_patch(0, -3, 8, 6)]}])

S("32_brie_tried", 228, "field_night",
  [A("brie", 0, -3, 0, "scream", [{"f": 0, "v": "scream"}, {"word": 232, "v": "nervous"}], [{"clip": "castUpBoth", "word": 228}])],
  med(0, -3, dist=11.0, angle=12, whip="in"),
  vfx=[{"type": "props", "items": [ice_patch(0, -3, 8, 6)] + lamp_post(5, -7, False)}],
  sound="whoosh")

S("33_voice_cracked", 235, "field_night",
  [A("brie", 0, -3, 0, "worried", [{"f": 0, "v": "worried"}, {"word": 239, "v": "hollowShock"}], [{"clip": "shrugOut", "word": 237}])],
  close(0, -3, dist=8.0, angle=-8),
  vfx=[{"type": "props", "items": [ice_patch(0, -3, 8, 6)]}])

S("34_milo_tried", 241, "field_night",
  [A("milo", 0, -3, 0, "grittedAngry", [{"f": 0, "v": "grittedAngry"}, {"word": 247, "v": "hollowShock"}], [{"clip": "castForward", "word": 241}, {"clip": "rest", "word": 248}])],
  med(0, -3, dist=11.5, angle=-12, whip="in"),
  vfx=[{"type": "props", "items": [ice_patch(0, -3, 10, 8)] + speaker_tower(6, -9)}],
  sound="hit")

S("35_no_rhythm_left", 252, "field_night",
  [A("toby", -4, -5, 20, "worried", [{"f": 0, "v": "worried"}], [{"clip": "rest"}]),
   A("brie", 0, -6, 0, "nervous", [{"f": 0, "v": "nervous"}], [{"clip": "rest"}]),
   A("milo", 4, -5, -20, "blank", [{"f": 0, "v": "blank"}], [{"clip": "rest"}])],
  wide(0, -5, dist=20, angle=5, y=4.0, h=6.0),
  crowds=FROZEN_CROWDS,
  vfx=[{"type": "steam", "pos": [0, 1.0, -6], "count": 30, "spread": 14, "rise": 0.3, "size": 3.0, "color": "#262a3d", "opacity": 0.65},
       {"type": "props", "items": [ice_patch(0, -5, 16, 10)]}])

# --- PART 9: REFRAME (L35-L38: w260..295) ---
S("36_understood", 260, "square_night",
  [A("hero", 0, -2, 0, "blank", [{"f": 0, "v": "blank"}, {"word": 262, "v": "angryTalk"}], [{"clip": "rest"}], talk=True, look=[0, 0])],
  close(0, -2, dist=7.8, angle=4),
  vfx=[{"type": "props", "items": [bball(1.5, -2.0)] + lamp_post(-5, -6, False)}],
  sound="hit")

S("37_never_from_music", 264, "square_night",
  [A("hero", 0, -2, 10, "angryTalk", [{"f": 0, "v": "angryTalk"}, {"word": 269, "v": "smug"}], [{"clip": "pointUp", "word": 266}], talk=True)],
  med(0, -2, dist=11.0, angle=-10),
  vfx=[{"type": "props", "items": speaker_tower(-6, -8) + [bball(1.8, -2.0)]}])

S("38_drained_grid", 272, "square_night",
  [A("hero", -2, -2, 20, "angryTalk", [{"f": 0, "v": "angryTalk"}, {"word": 282, "v": "neutralTalk"}], [{"clip": "shrugOut", "word": 278}], talk=True, look=[-0.04, 0])],
  wide(0, -8, dist=24, angle=12, y=4.5, h=7.5),
  crowds=FROZEN_CROWDS,
  vfx=[{"type": "props", "items": speaker_tower(-7, -10) + speaker_tower(7, -10) + lamp_post(0, -14, False)},
       {"type": "steam", "pos": [0, 1.5, -10], "count": 25, "spread": 14, "rise": 0.3, "size": 2.8, "color": "#242838", "opacity": 0.6}],
  sound="whoosh")

S("39_real_rhythm_reframe", 290, "square_night",
  [A("hero", 0, -2, 0, "dotSmile", [{"f": 0, "v": "dotSmile"}, {"word": 293, "v": "angryTalk"}], [{"clip": "rest"}], talk=True)],
  close(0, -2, dist=7.8, angle=-4),
  vfx=[{"type": "props", "items": [bball(1.5, -1.8)] + lamp_post(5, -6, False)}],
  sound="hit")

# --- PART 10: THE ACT (L39-L53: w296..385) ---
S("40_stepped_into_square", 296, "square_night",
  [A("hero", -5, -3, None, "angryTalk", [{"f": 0, "v": "angryTalk"}, {"word": 302, "v": "grittedAngry"}], [{"clip": "walk", "at": -100}], talk=True, to=[0, -3])],
  track(-5, -3, 0, -3, dist=12.0, angle=14),
  crowds=FROZEN_CROWDS,
  vfx=[{"type": "props", "items": [ice_patch(0, -3, 14, 10)] + speaker_tower(-8, -12)},
       {"type": "props", "items": [bball(0, 1.8)], "follow": 0, "lag": 2}],
  sound="whoosh")

S("41_bounce", 307, "square_night",
  [A("hero", 0, -2, 0, "grittedAngry", [{"f": 0, "v": "grittedAngry"}], [{"clip": "reachForward", "at": 0}], talk=True)],
  close(0, -2, dist=7.8, angle=6),
  vfx=[{"type": "props", "items": [bball(0, -0.5), ice_patch(0, -2, 8, 6)]}],
  sound="hit")

S("42_nothing_happened", 308, "square_night",
  [A("hero", 0, -2, 0, "blank", [{"f": 0, "v": "blank"}, {"word": 309, "v": "worried"}], [{"clip": "rest"}], talk=True, look=[0, -0.03])],
  med(0, -2, dist=11.0, angle=-8),
  vfx=[{"type": "props", "items": [bball(0, -0.8), ice_patch(0, -2, 8, 6)]}])

S("43_shivering_staring", 310, "square_night",
  [A("toby", -4, -6, 15, "worried", [{"f": 0, "v": "worried"}], [{"clip": "rest"}]),
   A("brie", 0, -7, 0, "nervous", [{"f": 0, "v": "nervous"}], [{"clip": "rest"}]),
   A("milo", 4, -6, -15, "worried", [{"f": 0, "v": "worried"}], [{"clip": "rest"}])],
  wide(0, -6, dist=22, angle=-6, y=4.2, h=6.5),
  crowds=FROZEN_CROWDS,
  vfx=[{"type": "props", "items": [ice_patch(0, -6, 16, 12)] + speaker_tower(8, -14)}])

S("44_planted_feet", 319, "square_night",
  [A("hero", 0, -2, 0, "grittedAngry", [{"f": 0, "v": "grittedAngry"}, {"word": 324, "v": "angryTalk"}], [{"clip": "rest"}], talk=True)],
  close(0, -2, dist=7.6, angle=5),
  vfx=[{"type": "props", "items": [bball(1.2, -1.2), ice_patch(0, -2, 8, 6)]}],
  sound="hit")

S("45_huss_one", 327, "square_night",
  [A("hero", 0, -2, 0, "angryTalk", [{"f": 0, "v": "angryTalk"}, {"word": 331, "v": "grittedAngry"}], [{"clip": "castForward", "at": 0}], talk=True)],
  med(0, -2, dist=10.5, angle=-10),
  vfx=[{"type": "props", "items": [bball(0, -0.5), ice_patch(0, -2, 8, 6)]},
       {"type": "embers", "count": 120, "box": [6, 3, 6], "centre": [0, 0.5, -1], "size": 0.25}],
  shake=[{"f0": 0, "f1": 10, "ampDeg": [0.5, 0.5], "mode": "alt", "decay": 0.75}],
  sound="hit")

S("46_huss_two", 335, "square_night",
  [A("hero", 0, -2, 0, "grittedAngry", [{"f": 0, "v": "grittedAngry"}, {"word": 340, "v": "bigHappy"}], [{"clip": "castUpBoth", "word": 336}], talk=True)],
  med(0, -2, dist=11.5, angle=10),
  vfx=[{"type": "flame", "pos": [-3.6, 0.3, -2.5], "size": 1.0, "light": 4},
       {"type": "flame", "pos": [3.6, 0.3, -2.5], "size": 1.0, "light": 4},
       {"type": "embers", "count": 280, "box": [14, 6, 14], "centre": [0, 1.5, -2], "size": 0.3},
       {"type": "props", "items": [bball(1.5, -1.5), ice_patch(0, -2, 10, 8)]}],
  shake=[{"f0": 0, "f1": 12, "ampDeg": [0.55, 0.55], "mode": "alt", "decay": 0.75}],
  sound="hit")

S("47_huss_triple", 345, "square_night",
  [A("hero", 0, -2, 0, "angryTalk", [{"f": 0, "v": "angryTalk"}, {"word": 347, "v": "bigHappy"}], [{"clip": "cheerLoop", "at": 0}], talk=True)],
  close(0, -2, dist=8.2, angle=-6),
  vfx=[{"type": "embers", "count": 350, "box": [16, 10, 16], "centre": [0, 3, -2], "size": 0.3},
       {"type": "props", "items": [bball(1.4, -1.2)]}],
  shake=[{"f0": 0, "f1": 35, "ampDeg": [0.06, 0.5], "mode": "alt", "bursts": 3}],
  sound="hit")

S("48_echoed_drum", 348, "square_night",
  [A("hero", 0, -2, 0, "bigHappy", [{"f": 0, "v": "bigHappy"}, {"word": 355, "v": "laugh"}], [{"clip": "cheerLoop", "at": -5}], talk=True)],
  wide(0, -6, dist=24, angle=8, y=4.5, h=7.0),
  crowds=[{"palette": "fire", "count": 24, "area": [-18, -18, -5, 4], "facing": 0, "mood": "cheer", "cheer": 0.5, "seed": 61},
          {"palette": "water", "count": 24, "area": [5, -18, 18, 4], "facing": 0, "mood": "cheer", "cheer": 0.5, "seed": 62}],
  vfx=[{"type": "embers", "count": 400, "box": [32, 14, 32], "centre": [0, 4, -6], "size": 0.28},
       {"type": "props", "items": [bball(1.5, -1.5)] + lamp_post(-7, -10, True) + lamp_post(7, -10, True)}],
  sound="whoosh")

S("49_crack_shatter", 360, "square_night",
  [A("hero", 0, -2, 0, "bigHappy", [{"f": 0, "v": "bigHappy"}, {"word": 366, "v": "laugh"}], [{"clip": "armsUp", "at": 0}], talk=True)],
  wide(0, -6, dist=26, angle=-8, y=5.0, h=8.0),
  crowds=[{"palette": "fire", "count": 24, "area": [-18, -18, -5, 4], "facing": 0, "mood": "cheer", "cheer": 0.8, "seed": 71},
          {"palette": "water", "count": 24, "area": [5, -18, 18, 4], "facing": 0, "mood": "cheer", "cheer": 0.8, "seed": 72}],
  vfx=[{"type": "fireballs", "count": 6, "from": [0, 1.5, -3], "velocity": [0, 0.8, -0.4], "spread": 1.2, "size": 2.4, "every": 6},
       {"type": "embers", "count": 420, "box": [40, 20, 40], "centre": [0, 6, -6], "size": 0.28},
       {"type": "props", "items": lamp_post(-7, -10, True) + lamp_post(7, -10, True)}],
  shake=[{"f0": 0, "f1": 15, "ampDeg": [0.7, 0.6], "mode": "alt", "decay": 0.72}],
  sound="hit")

S("50_toby_looks", 374, "square_night",
  [A("toby", 2.5, -2, -35, "blank", [{"f": 0, "v": "blank"}, {"word": 379, "v": "dotSmile"}], [{"clip": "rest"}], look=[-0.05, -0.03]),
   A("hero", -2.5, -2, 35, "dotSmile", [{"f": 0, "v": "dotSmile"}, {"word": 380, "v": "bigHappy"}], [{"clip": "rest"}], look=[0.05, 0])],
  med(0, -2, dist=11.5, angle=4),
  vfx=[{"type": "embers", "count": 180, "box": [16, 8, 16], "centre": [0, 2, -2], "size": 0.22},
       {"type": "props", "items": [bball(-4.0, -2.0)] + lamp_post(6, -6, True)}])

S("51_teach_me_that", 383, "square_night",
  [A("toby", 0, -2, 0, "dotSmile", [{"f": 0, "v": "dotSmile"}, {"word": 384, "v": "bigHappy"}], [{"clip": "handUpQuick", "word": 383}], talk=True)],
  close(0, -2, dist=7.8, angle=-6),
  vfx=[{"type": "props", "items": lamp_post(4.5, -5, True)}],
  sound="hit")

# --- PART 11: CODA (L54-L57: w386..418) ---
S("52_checking_my_court", 386, "coda_court",
  [A("hero", -2, -2, 15, "bigHappy", [{"f": 0, "v": "bigHappy"}, {"word": 391, "v": "smug"}], [{"clip": "wave", "word": 388}], talk=True),
   A("toby", 2.5, -3, -25, "happyArcs", [{"f": 0, "v": "happyArcs"}], [{"clip": "rest"}]),
   A("brie", 5.0, -4, -35, "happyArcs", [{"f": 0, "v": "happyArcs"}], [{"clip": "rest"}]),
   A("milo", -5.0, -4, 35, "happyArcs", [{"f": 0, "v": "happyArcs"}], [{"clip": "rest"}])],
  wide(0, -3, dist=20, angle=6, y=4.2, h=6.5),
  crowds=[{"palette": "fire", "count": 14, "area": [-12, -18, 12, -8], "facing": 0, "mood": "cheer", "cheer": 0.4, "seed": 81}],
  vfx=[{"type": "props", "items": [bball(-0.5, -2.0)] + lamp_post(7, -8, True)}],
  sound="whoosh")

S("53_neon_and_music", 396, "coda_court",
  [A("toby", -2, -3, 15, "laugh", [{"f": 0, "v": "laugh"}, {"word": 401, "v": "bigHappy"}], [{"clip": "cheerLoop", "at": -5}]),
   A("brie", 2.5, -3.5, -15, "bigHappy", [{"f": 0, "v": "bigHappy"}], [{"clip": "wave", "word": 398}])],
  med(0, -3, dist=12.5, angle=-8),
  vfx=[{"type": "props", "items": speaker_tower(6, -7) + lamp_post(-6, -7, True)}])

S("54_still_bounce_ball", 405, "coda_court",
  [A("hero", 0, -2, 0, "dotSmile", [{"f": 0, "v": "dotSmile"}, {"word": 409, "v": "smug"}], [{"clip": "reachForward", "word": 408}], talk=True)],
  med(0, -2, dist=11.0, angle=6),
  vfx=[{"type": "props", "items": [bball(1.5, -1.5)] + lamp_post(-5, -6, False)}])

S("55_boring_bounce_coda", 413, "coda_court",
  [A("hero", 0, -2, 0, "smug", [{"f": 0, "v": "smug"}, {"word": 416, "v": "bigHappy"}], [{"clip": "shrugOut", "word": 415}], talk=True, look=[0, 0])],
  close(0, -2, dist=7.8, angle=-4),
  vfx=[{"type": "props", "items": [bball(1.3, -1.4)] + lamp_post(5, -6, False)}],
  sound="hit")


# Enrich shots without crowds (except aerial & kitchen) with a background crowd for visual density
for idx_s, sh in enumerate(shots):
    if sh["set"] not in ("aerialKingdoms", "kitchen") and "crowds" not in sh:
        mood = "calm"
        if sh["look"] == "NIGHT_EMBER":
            mood = "worried" if idx_s < 42 else "cheer"
        sh["crowds"] = [
            {"palette": "fire" if idx_s % 2 == 0 else "water", "count": 18, "area": [-14, -24, 14, -10], "facing": 0, "mood": mood, "seed": 100 + idx_s}
        ]
    # Add extra background crates/boxes if props has fewer than 3 items
    if sh["set"] != "aerialKingdoms":
        vfx_list = sh.setdefault("vfx", [])
        has_props = any(v.get("type") == "props" for v in vfx_list)
        if not has_props:
            vfx_list.append({"type": "props", "items": [
                {"shape": "box", "pos": [-6.5, 0.8, -8.5], "size": [1.8, 1.6, 1.8], "color": "#5c4d42"},
                {"shape": "box", "pos": [6.5, 0.7, -9.0], "size": [1.6, 1.4, 1.6], "color": "#455063"},
            ]})

# Split long shots (>2.7s) at natural midpoint words to increase cut pace toward ~35 cuts/min
extra_splits = [
    (6, "02b_every_night", -12),
    (27, "03b_stronger_power", 12),
    (77, "09b_before_music_stops", -10),
    (112, "13b_old_orange_ball", 10),
    (130, "16b_cheers_down_street", -12),
    (187, "24b_giant_speakers", 10),
    (213, "29b_froze_stone", -8),
    (246, "34b_boots_froze", 8),
    (280, "38b_fog_only_waited", -10),
    (301, "40b_old_orange_ball_act", 10),
    (331, "45b_hit_frozen_stone", -8),
    (339, "46b_warm_light_shot", 8),
    (354, "48b_like_a_drum", -10),
    (367, "49b_blew_back_sky", 10),
    (391, "52b_checking_court", -8),
]
for split_cue, new_id, ang_shift in extra_splits:
    # find shot containing split_cue
    for si in range(len(shots)):
        c0 = shots[si]["cue"]
        c1 = shots[si+1]["cue"] if si + 1 < len(shots) else 419
        if c0 < split_cue < c1:
            import copy
            ns = copy.deepcopy(shots[si])
            ns["id"] = new_id
            ns["cue"] = split_cue
            # adjust camera angle slightly for a fresh cut
            for k in ns["camera"]["keys"]:
                k["pos"] = [round(k["pos"][0] + (ang_shift * 0.25), 2), k["pos"][1], k["pos"][2]]
            shots.insert(si + 1, ns)
            break


# --- STAGE 6: SOUND DESIGN (user pack + story-world layers) ---
POPS = ["pop_soft_in", "pop_b", "pop_c", "bell_pop", "pop_soft", "click"]
WHOOSHES = ["whoosh_air", "whoosh_quick", "whoosh_short"]
pop_i = 0
whoosh_i = 0
def next_pop():
    global pop_i
    s = POPS[pop_i % len(POPS)]
    pop_i += 1
    return s
def next_whoosh():
    global whoosh_i
    s = WHOOSHES[whoosh_i % len(WHOOSHES)]
    whoosh_i += 1
    return s

TRANSITION_IDS = {
    "02_town_dancing", "06_only_one_rule", "08_weird_part", "11_never_goes_out",
    "21_grandma_says", "23_biggest_festival", "29_thick_dark_fog",
    "36_understood", "52_checking_my_court"
}
CHEER_IDS = {
    "02_town_dancing", "02b_every_night", "04_fast_dancers", "05_loud_singers",
    "17_best_dancer_toby", "23_biggest_festival", "24_five_hundred_kids",
    "24b_giant_speakers", "48_echoed_drum", "48b_like_a_drum",
    "49_crack_shatter", "49b_blew_back_sky", "52_checking_my_court", "53_neon_and_music"
}
PANIC_IDS = {"29_thick_dark_fog", "29b_froze_stone", "35_no_rhythm_left", "43_shivering_staring"}
FIRE_IDS = {"46_huss_two", "46b_warm_light_shot", "48_echoed_drum"}

for sh in shots:
    sid = sh["id"]
    sfx = list(sh.get("sfx", []))
    # 1. Story-world background layers
    if sid in CHEER_IDS:
        sfx.append({"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -13})
    if sid in PANIC_IDS:
        sfx.append({"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -11})
    if sid in FIRE_IDS:
        sfx.append({"type": "fire", "at": 0, "dur": "shot", "gain": -12})
    # 2. Transitions on place/time changes
    if sid in TRANSITION_IDS:
        sfx.append({"type": "transition", "at": 0, "gain": -3})
    # 3. Whooshes on whips/fast moves
    has_whip = any(k.get("f", 0) < 0 for k in sh["camera"]["keys"])
    if has_whip or sh.get("sound") == "whoosh":
        sfx.append({"type": next_whoosh(), "at": 0, "gain": -3})
    # 4. Risers, clocks, shutters, and world hits
    if sid == "25_flickered_once":
        sfx.append({"type": "clock_tick", "at": 0, "gain": -4})
        sfx.append({"type": next_pop(), "at": 12, "gain": -3})
    elif sid == "26_twice":
        sfx.append({"type": "camera_shutter", "at": 0, "gain": -2})
    elif sid == "28_speaker_died":
        sfx.append({"type": "riser_fear", "at": 0, "lead": 7.15, "gain": -2})
    elif sid == "29_thick_dark_fog":
        sfx.append({"type": "hiss", "at": 4, "gain": -5})
    elif sid == "36_understood":
        sfx.append({"type": "riser", "at": 0, "lead": 1.84, "gain": -2})
    elif sid == "42_nothing_happened":
        sfx.append({"type": "camera_shutter", "at": 0, "gain": -3})
    elif sid == "44_planted_feet":
        sfx.append({"type": "loading_soft", "at": 0, "gain": -4})
    elif sid == "45_huss_one":
        sfx.append({"type": "riser", "at": 0, "lead": 1.84, "gain": -2})
        sfx.append({"type": next_pop(), "at": 2, "gain": -1})
    elif sid == "49_crack_shatter":
        sfx.append({"type": "riser_burst", "at": 0, "lead": 2.31, "gain": -1})
        sfx.append({"type": "thunder", "at": 0, "gain": -2})
    elif sid == "51_teach_me_that":
        sfx.append({"type": "camera_shutter", "at": 0, "gain": -3})
    elif sid not in TRANSITION_IDS and not has_whip:
        sfx.append({"type": next_pop(), "at": 0, "gain": -3})
    if sfx:
        sh["sfx"] = sfx

story = {
    "audio": "audio/everyone-parties.wav",
    "names": ["Toby", "Brie", "Milo", "Grandma", "Boring", "Bounce"],
    "sfx": ["Huss", "Crack", "Bounce"],
    "endHoldFrames": 32,
    "shots": shots
}

with open("projects/everyone-parties/story.json", "w") as f:
    json.dump(story, f, indent=2)

print(f"Wrote {len(shots)} shots to projects/everyone-parties/story.json")
