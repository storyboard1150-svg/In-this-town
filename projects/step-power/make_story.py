import json
import math
import pathlib

with open("projects/step-power/words.json") as f:
    data = json.load(f)
words = data["words"] if isinstance(data, dict) else data
cast_data = json.loads(pathlib.Path("projects/step-power/cast.json").read_text())


def wf(word_idx):
    return round(words[word_idx]["t"] * 30)


def sd(w0, w1):
    f0 = wf(w0)
    f1 = wf(w1 + 1) if w1 + 1 < len(words) else round(data["speech_end"] * 30) + 15
    return max(20, f1 - f0)


def A(
    char, x, z, yaw=0, face="neutralTalk", faces=None, clips=None,
    path=None, scale=None, yOffset=None,
):
    if faces is None:
        faces = [{"f": 0, "v": face}]
    d = {"character": char, "pos": [x, z], "faces": faces}
    if yaw is not None:
        d["yaw"] = yaw
    if clips:
        d["clips"] = [{**c, "at": 0} if "at" not in c else c for c in clips]
    if path is not None:
        d["path"] = path
    if scale is not None:
        d["scale"] = scale
    if yOffset is not None:
        d["yOffset"] = yOffset
    return d


def wide(tx, tz, dist=18.5, angle=0.0, push=0.14, y=6.2, h=6.4, dur=60, fov=54, shake=None):
    rad = math.radians(angle)
    dx, dz = math.sin(rad) * dist, math.cos(rad) * dist
    ex, ez = dx * (1.0 - push), dz * (1.0 - push)
    cam = {
        "fov": fov,
        "keys": [
            {"f": 0, "pos": [round(tx + dx, 2), h, round(tz + dz, 2)], "target": [tx, y, tz]},
            {"f": dur, "pos": [round(tx + ex, 2), round(h * 0.94, 2), round(tz + ez, 2)], "target": [tx, y, tz], "ease": "linear"},
        ],
    }
    if shake:
        cam["shake"] = [shake]
    return cam


def med(tx, tz, dist=12.5, angle=0.0, push=0.14, y=4.6, h=5.0, dur=60, whip=None, shake=None, fov=48):
    rad = math.radians(angle)
    dx, dz = math.sin(rad) * dist, math.cos(rad) * dist
    ex, ez = dx * (1.0 - push), dz * (1.0 - push)
    keys = []
    if whip == "in":
        keys.append({"f": -1, "pos": [round(tx + dx, 2), h, round(tz + dz, 2)], "target": [round(tx + 5.5, 2), y, tz]})
        keys.append({"f": 4, "pos": [round(tx + dx * 0.95, 2), h, round(tz + dz * 0.95, 2)], "target": [tx, y, tz], "ease": "easeOutCubic"})
        keys.append({"f": dur, "pos": [round(tx + ex, 2), h, round(tz + ez, 2)], "target": [tx, y, tz], "ease": "linear"})
    else:
        keys.append({"f": 0, "pos": [round(tx + dx, 2), h, round(tz + dz, 2)], "target": [tx, y, tz]})
        keys.append({"f": dur, "pos": [round(tx + ex, 2), h, round(tz + ez, 2)], "target": [tx, y, tz], "ease": "linear"})
    cam = {"fov": fov, "keys": keys}
    if shake:
        cam["shake"] = [shake]
    return cam


def close(tx, tz, dist=8.2, angle=0.0, push=0.12, y=4.6, h=4.8, dur=60, whip=None, shake=None, fov=44):
    return med(tx, tz, dist=dist, angle=angle, push=push, y=y, h=h, dur=dur, whip=whip, shake=shake, fov=fov)


# --- Bright Daytime Roblox Sky Look ---
DAY_KINGDOM = {
    "sky": {
        "top": "#2c82f2",
        "horizon": "#bfe8ff",
        "gradientHeight": 0.55,
        "haze": "#dff4ff",
        "hazeHeight": 0.08,
        "cloudLight": "#ffffff",
        "cloudDark": "#c9def5",
        "cloudCover": 0.32,
        "cloudScale": 1.15,
        "cloudSeed": 4,
    },
    "fog": {"color": "#d4eeff", "density": 0.0020},
    "lights": {
        "hemi": {"sky": "#cce9ff", "ground": "#5a8c4e", "intensity": 1.55},
        "key": {"color": "#fff5dc", "intensity": 2.35, "from": [0.45, 0.78, 0.65], "shadow": True},
    },
    "post": {
        "toneMapping": "aces",
        "exposure": 1.08,
        "bloom": {"strength": 0.16, "radius": 0.46, "threshold": 0.96},
        "ao": {"radius": 1.3, "intensity": 0.85},
        "grade": {"saturation": 1.18, "contrast": 1.05, "lift": [0.0, 0.0, 0.01], "gain": [1.02, 1.02, 1.0], "gamma": 1.0, "vignette": 0.04},
    },
}

# --- Golden Sky Summit Look (for Secret Milestone Reveal!) ---
SKY_SUMMIT = {
    "sky": {
        "top": "#2c5fc4",
        "horizon": "#ffca96",
        "gradientHeight": 0.50,
        "haze": "#ffe0bd",
        "hazeHeight": 0.06,
        "cloudLight": "#fff4e6",
        "cloudDark": "#a38eb8",
        "cloudCover": 0.36,
        "cloudScale": 1.15,
        "cloudSeed": 11,
    },
    "fog": {"color": "#ebd0bd", "density": 0.0026},
    "lights": {
        "hemi": {"sky": "#ffe4cc", "ground": "#6e5c78", "intensity": 1.45},
        "key": {"color": "#ffdba8", "intensity": 2.35, "from": [-0.5, 0.68, 0.7], "shadow": True},
    },
    "post": {
        "toneMapping": "aces",
        "exposure": 1.07,
        "bloom": {"strength": 0.22, "radius": 0.56, "threshold": 0.93},
        "ao": {"radius": 1.3, "intensity": 0.85},
        "grade": {"saturation": 1.18, "contrast": 1.05, "lift": [0.01, 0.01, 0.02], "gain": [1.05, 1.01, 0.95], "gamma": 1.0, "vignette": 0.06},
    },
}

EMBERS = {"type": "embers", "count": 65, "box": [18, 10, 10], "centre": [0, 4.5, -4], "size": 0.14, "gain": 1.7}

shots = []
sounds = []
ui = []


def add_shot(sid, w0, w1, set_id, cam_fn, actors, look_over=DAY_KINGDOM, set_params=None, vfx=None, sfx=None, mb="off"):
    f0 = wf(w0)
    f1 = wf(w1 + 1) if w1 + 1 < len(words) else round(data["speech_end"] * 30) + 15
    dur = max(20, f1 - f0)
    s = {
        "id": sid,
        "frames": dur,
        "set": set_id,
        "look": "PEACH_HIGHKEY",
        "lookOverrides": look_over,
        "actors": actors,
        "camera": cam_fn(dur),
        "motionBlur": mb,
    }
    if len(shots) > 0:
        s["cue"] = w0
    if set_params:
        s["setParams"] = set_params
    if vfx:
        s["vfx"] = vfx
    if sfx:
        s["sfx"] = sfx
        for item in sfx:
            sounds.append(item)
    shots.append(s)


def add_ui(w0, w1, **kwargs):
    f0 = wf(w0)
    f1 = wf(w1 + 1) if w1 + 1 < len(words) else round(data["speech_end"] * 30) + 15
    item = {"f": f0, "end": f1, **kwargs}
    ui.append(item)


# --- ACT 1: BRIGHT CASTLE WORLD & POWER SCALING (Words 0..57) ---
add_shot(
    "s01_kingdom_open", 0, 9, "royalKingdom",
    lambda d: wide(0.0, -10.5, dist=18.2, angle=0, push=0.12, y=6.8, h=6.4, dur=d, fov=55),
    [
        A("champ", 0.0, -4.6, yaw=0, yOffset=0.56, scale=1.08, faces=[{"f": 0, "v": "smug"}], clips=[{"clip": "armsUp"}]),
        A("hero", -3.8, -2.4, yaw=22, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "wave"}]),
        A("friend", 3.8, -2.4, yaw=-22, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "pointUp"}]),
    ],
    set_params={"showAltar": True, "showMonument": True},
    sfx=[{"type": "whoosh_quick", "word": 4, "gain": -5}],
)
add_ui(0, 9, kind="stat", color="gold", label="TOWN RULE", title="+POWER PER STEP", sub="WALK • TRAIN • DOMINATE")

add_shot(
    "s02_runner_10", 10, 22, "royalKingdom",
    lambda d: med(0.0, -3.5, dist=13.5, angle=-14, push=0.14, y=4.2, h=4.8, dur=d),
    [
        A("crowd_a", -1.5, -2.0, yaw=18, faces=[{"f": 0, "v": "bigHappy"}],
          path=[{"f": 0, "pos": [-3.0, -2.0]}, {"f": sd(10, 22), "pos": [1.8, -2.0]}], clips=[{"clip": "runLeaning"}]),
        A("crowd_b", 3.6, -4.2, yaw=-35, faces=[{"f": 0, "v": "hollowShock"}], clips=[{"clip": "armsUp"}]),
    ],
    set_params={"showAltar": False, "showMonument": True},
    sfx=[{"type": "pop", "word": 18, "gain": -5}],
)
add_ui(13, 22, kind="stat", color="green", label="COMMON BOOTS", title="+10 POWER / STEP")

add_shot(
    "s03_smash_boulder", 23, 28, "royalKingdom",
    lambda d: close(0.0, -2.5, dist=9.0, angle=10, push=0.14, y=4.4, h=4.6, dur=d, whip="in",
                    shake={"f0": 18, "f1": 40, "ampDeg": [1.2, 0.8], "mode": "random", "decay": 1.0}),
    [
        A("crowd_a", 0.0, -2.5, yaw=0, faces=[{"f": 0, "v": "angryTalk"}], clips=[{"clip": "castForward"}]),
    ],
    set_params={"showAltar": False, "showMonument": True},
    sfx=[{"type": "thunder", "word": 26, "gain": -4}],
)

add_shot(
    "s04_royal_champ", 29, 37, "royalKingdom",
    lambda d: wide(0.0, -10.5, dist=16.0, angle=6, push=0.14, y=6.6, h=5.8, dur=d, fov=55),
    [
        A("champ", 0.0, -4.6, yaw=0, yOffset=0.56, scale=1.15, faces=[{"f": 0, "v": "smug"}], clips=[{"clip": "armsUp"}]),
        A("crowd_b", -4.2, -3.0, yaw=30, faces=[{"f": 0, "v": "hollowShock"}]),
        A("crowd_c", 4.2, -3.0, yaw=-30, faces=[{"f": 0, "v": "bigHappy"}]),
    ],
    set_params={"showAltar": True, "showMonument": True},
)
add_ui(38, 57, kind="stat", color="gold", label="LEGENDARY BOOTS", title="+500 POWER / STEP", sub="ROYAL CHAMPION • 7 GENERATIONS")

add_shot(
    "s05_champ_500", 38, 48, "royalKingdom",
    lambda d: close(0.0, -4.6, dist=9.6, angle=-8, push=0.12, y=5.5, h=5.2, dur=d, whip="in"),
    [
        A("champ", 0.0, -4.6, yaw=0, yOffset=0.56, scale=1.15, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "castUpBoth"}]),
    ],
    set_params={"showAltar": True, "showMonument": True},
    sfx=[{"type": "bell_pop", "word": 44, "gain": -4}],
)

add_shot(
    "s06_7_generations", 49, 57, "royalKingdom",
    lambda d: wide(0.0, -12.0, dist=20.0, angle=0, push=0.10, y=9.5, h=7.5, dur=d, fov=56),
    [
        A("champ", 0.0, -4.6, yaw=0, yOffset=0.56, scale=1.1, faces=[{"f": 0, "v": "smug"}], clips=[{"clip": "pointUp"}]),
    ],
    set_params={"showAltar": True, "showMonument": True},
)

# --- ACT 2: ALTAR ROLL & UNDERDOG SANDALS (Words 58..108) ---
add_shot(
    "s07_altar_spin", 58, 68, "royalKingdom",
    lambda d: wide(0.0, -6.5, dist=15.0, angle=14, push=0.16, y=4.6, h=5.6, dur=d, fov=53),
    [
        A("hero", -3.4, -2.5, yaw=25, faces=[{"f": 0, "v": "nervous"}]),
        A("friend", 3.4, -2.5, yaw=-25, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "wave"}]),
        A("crowd_a", 0.0, -4.6, yaw=0, yOffset=0.56, faces=[{"f": 0, "v": "happyArcs"}], clips=[{"clip": "armsUp"}]),
    ],
    set_params={"showAltar": True, "showMonument": True},
    sfx=[{"type": "whoosh_quick", "word": 63, "gain": -5}],
)

add_shot(
    "s08_friend_lightning", 69, 80, "royalKingdom",
    lambda d: med(0.0, -4.6, dist=11.5, angle=-10, push=0.14, y=4.8, h=5.0, dur=d),
    [
        A("friend", 0.0, -4.6, yaw=0, yOffset=0.56, scale=1.08, faces=[{"f": 0, "v": "bigHappy"}], clips=[{"clip": "armsUp"}]),
        A("hero", -3.8, -2.6, yaw=30, faces=[{"f": 0, "v": "hollowShock"}]),
    ],
    set_params={"showAltar": True, "showMonument": True},
    sfx=[{"type": "thunder", "word": 73, "gain": -5}],
)
add_ui(72, 80, kind="stat", color="cyan", label="LIGHTNING BOOTS", title="+100 POWER / STEP", sub="RARE ROLL")

add_shot(
    "s09_broken_sandals", 81, 94, "royalKingdom",
    lambda d: close(0.0, -4.6, dist=8.8, angle=8, push=0.12, y=4.5, h=4.6, dur=d, whip="in"),
    [
        A("hero", 0.0, -4.6, yaw=0, yOffset=0.56, faces=[{"f": 0, "v": "hollowShock"}, {"f": 40, "v": "worried"}], clips=[{"clip": "shrugOut"}]),
    ],
    set_params={"showAltar": True, "showMonument": True},
    sfx=[{"type": "pop_b", "word": 88, "gain": -4}],
)
add_ui(85, 94, kind="stat", color="red", label="BROKEN SANDALS", title="+0.1 POWER / STEP", sub="COMMON TRASH")

add_shot(
    "s10_everyone_laughed", 95, 108, "festivalPlaza",
    lambda d: med(0.0, -2.8, dist=13.0, angle=-8, push=0.14, y=4.0, h=4.8, dur=d),
    [
        A("hero", 0.0, -2.4, yaw=0, faces=[{"f": 0, "v": "worried"}],
          path=[{"f": 0, "pos": [-1.4, -2.4]}, {"f": sd(95, 108), "pos": [1.4, -2.4]}], clips=[{"clip": "walk"}]),
        A("crowd_a", -3.8, -3.5, yaw=40, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "pointUp"}]),
        A("crowd_b", 3.8, -3.5, yaw=-40, faces=[{"f": 0, "v": "laugh"}], clips=[{"clip": "cheerLoop"}]),
    ],
    set_params={"showFerris": True, "showStalls": True, "showSalsaCup": False, "showFlowerpot": False},
)

# --- ACT 3: 1,000-STEP SKY TOWER & SECRET SYSTEM UNLOCK (Words 109..182) ---
add_shot(
    "s11_sky_tower_base", 109, 119, "royalKingdom",
    lambda d: wide(0.0, -9.0, dist=17.5, angle=14, push=0.15, y=6.5, h=5.6, dur=d, fov=55),
    [
        A("hero", 0.0, -2.8, yaw=180, faces=[{"f": 0, "v": "grittedAngry"}],
          path=[{"f": 0, "pos": [0.0, -1.5]}, {"f": sd(109, 119), "pos": [0.0, -7.5]}], clips=[{"clip": "walk"}]),
    ],
    set_params={"showAltar": False, "showMonument": False, "showTower": True},
)
add_ui(112, 119, kind="bar", color="cyan", label="SKY TOWER", title="1,000 STEPS", barFrom=0, barTo=42)

add_shot(
    "s12_three_hours_climb", 120, 130, "skySpire",
    lambda d: med(0.0, -3.2, dist=11.5, angle=-12, push=0.14, y=4.2, h=5.0, dur=d),
    [
        A("hero", 0.0, -3.0, yaw=0, faces=[{"f": 0, "v": "worried"}, {"f": 55, "v": "hollowShock"}], clips=[{"clip": "walk"}]),
    ],
    look_over=SKY_SUMMIT, vfx=[EMBERS],
    sfx=[{"type": "pop_soft", "word": 130, "gain": -5}],
)
add_ui(120, 130, kind="bar", color="green", label="CLIMBING...", title="STEP 1,000 / 1,000", barFrom=42, barTo=100)

add_shot(
    "s13_system_alert_1", 131, 136, "skySpire",
    lambda d: close(0.0, -3.0, dist=8.2, angle=8, push=0.12, y=4.5, h=4.8, dur=d, whip="in"),
    [
        A("hero", 0.0, -3.0, yaw=0, faces=[{"f": 0, "v": "hollowShock"}], clips=[{"clip": "armsUp"}]),
    ],
    look_over=SKY_SUMMIT, vfx=[EMBERS],
    sfx=[{"type": "bell_pop", "word": 134, "gain": -3}],
)
add_ui(131, 136, kind="system", color="cyan", label="SYSTEM", title="NEW ALERT RECEIVED")

add_shot(
    "s14_milestone_10x", 137, 146, "skySpire",
    lambda d: wide(0.0, -3.5, dist=13.5, angle=-8, push=0.14, y=4.6, h=5.2, dur=d,
                   shake={"f0": 0, "f1": 24, "ampDeg": [1.2, 0.8], "mode": "random", "decay": 1.0}),
    [
        A("hero", 0.0, -3.0, yaw=0, faces=[{"f": 0, "v": "scream"}, {"f": 35, "v": "bigHappy"}], clips=[{"clip": "castUpBoth"}]),
    ],
    look_over=SKY_SUMMIT, vfx=[EMBERS],
    sfx=[{"type": "thunder", "word": 145, "gain": -4}],
)
add_ui(137, 146, kind="system", color="green", label="SECRET MILESTONE", title="POWER x10 FOREVER!", sub="PERMANENT UPGRADE")

add_shot(
    "s15_counter_tick", 147, 155, "skySpire",
    lambda d: close(0.0, -3.0, dist=8.0, angle=6, push=0.12, y=4.6, h=4.7, dur=d),
    [
        A("hero", 0.0, -3.0, yaw=0, faces=[{"f": 0, "v": "hollowShock"}, {"f": 45, "v": "smug"}], clips=[{"clip": "pointUp"}]),
    ],
    look_over=SKY_SUMMIT, vfx=[EMBERS],
    sfx=[{"type": "pop", "word": 154, "gain": -4}],
)
add_ui(147, 155, kind="counter", color="gold", label="SANDAL MULTIPLIER", title="+1.00", from_=0.10, to=1.00, prefix="+", suffix=" / STEP", decimals=2)

add_shot(
    "s16_second_alert", 156, 161, "skySpire",
    lambda d: med(0.0, -3.0, dist=10.5, angle=-10, push=0.14, y=4.5, h=4.8, dur=d),
    [
        A("hero", 0.0, -3.0, yaw=0, faces=[{"f": 0, "v": "hollowShock"}], clips=[{"clip": "armsUp"}]),
    ],
    look_over=SKY_SUMMIT, vfx=[EMBERS],
    sfx=[{"type": "bell_pop", "word": 159, "gain": -3}],
)

add_shot(
    "s17_hidden_passive", 162, 172, "skySpire",
    lambda d: wide(0.0, -3.5, dist=14.2, angle=10, push=0.12, y=4.8, h=5.4, dur=d,
                   shake={"f0": 0, "f1": 28, "ampDeg": [1.0, 0.7], "mode": "random", "decay": 1.0}),
    [
        A("hero", 0.0, -3.0, yaw=0, faces=[{"f": 0, "v": "smug"}], clips=[{"clip": "castUpBoth"}]),
    ],
    look_over=SKY_SUMMIT, vfx=[EMBERS],
    sfx=[{"type": "thunder", "word": 169, "gain": -4}],
)
add_ui(162, 172, kind="system", color="purple", label="HIDDEN PASSIVE", title="x2 EVERY 1,000 STEPS", sub="INFINITE SCALING ∞")

add_shot(
    "s18_cliffhanger_jog", 173, 182, "royalKingdom",
    lambda d: wide(0.0, -6.5, dist=16.5, angle=0, push=0.16, y=5.8, h=5.6, dur=d, fov=55),
    [
        A("hero", 0.0, -1.0, yaw=180, faces=[{"f": 0, "v": "smug"}],
          path=[{"f": 0, "pos": [0.0, -0.5]}, {"f": sd(173, 182), "pos": [0.0, -11.0]}], clips=[{"clip": "runLeaning"}]),
        A("champ", 0.0, -14.5, yaw=0, scale=1.1, faces=[{"f": 0, "v": "hollowShock"}]),
    ],
    set_params={"showAltar": False, "showMonument": True},
    sfx=[{"type": "whoosh_quick", "word": 182, "gain": -4}],
)
add_ui(173, 182, kind="stat", color="gold", label="PART 1 COMPLETE", title="ROYAL TOURNAMENT", sub="FOLLOW FOR PART 2 🔥")

# Fix Python reserved key `from_` -> `from` in UI items
fixed_ui = []
for item in ui:
    if "from_" in item:
        item["from"] = item.pop("from_")
    fixed_ui.append(item)

story = {
    "fps": 30,
    "width": 1080,
    "height": 1920,
    "cast": cast_data,
    "shots": shots,
}

pathlib.Path("projects/step-power/story.json").write_text(json.dumps(story, indent=2))
pathlib.Path("projects/step-power/sounds.json").write_text(json.dumps(sounds, indent=2))
pathlib.Path("projects/step-power/ui.json").write_text(json.dumps(fixed_ui, indent=2))
print(f"Wrote story.json ({len(shots)} shots), sounds.json ({len(sounds)} sounds), ui.json ({len(fixed_ui)} UI cards)")
