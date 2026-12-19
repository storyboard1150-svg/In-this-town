import json
from pathlib import Path

ROOT = Path(__file__).parent
WORDS = json.loads((ROOT / "words.json").read_text())["words"]
SPEECH_END = json.loads((ROOT / "words.json").read_text())["speech_end"]
CAST = json.loads((ROOT / "cast.json").read_text())
FPS = 30
F = lambda s: int(round(s * FPS))
WT = lambda i: WORDS[i]["t"]

# Clean twilight-neon look for Plaza
PLAZA_LOOK = {
    "sky": {"top": "#0f2759", "horizon": "#3b6eb8", "gradientHeight": 0.6, "haze": "#5c92db", "hazeHeight": 0.1, "cloudLight": "#d8ecff", "cloudDark": "#4b6ea8", "cloudCover": 0.25, "cloudScale": 1.1, "cloudSeed": 7},
    "fog": {"color": "#284c82", "density": 0.0045},
    "lights": {"hemi": {"sky": "#93c5fd", "ground": "#1e293b", "intensity": 1.4}, "key": {"color": "#fff2cc", "intensity": 2.15, "from": [0.45, 0.75, 0.65], "shadow": True}},
    "post": {"toneMapping": "aces", "exposure": 1.12, "bloom": {"strength": 0.34, "radius": 0.55, "threshold": 0.85}, "ao": {"radius": 1.3, "intensity": 0.85}, "grade": {"saturation": 1.22, "contrast": 1.08, "lift": [0.0, 0.01, 0.03], "gain": [1.0, 1.02, 1.05], "gamma": 1.0, "vignette": 0.05}}
}

# Readable moody neon-red look for Dead Zone (brightened hemi so alley details & kid show cleanly on iPhone!)
ALLEY_LOOK = {
    "sky": {"top": "#0b1120", "horizon": "#232e42", "gradientHeight": 0.5, "haze": "#361e30", "hazeHeight": 0.12, "cloudLight": "#475569", "cloudDark": "#0f172a", "cloudCover": 0.2, "cloudScale": 1.0, "cloudSeed": 2},
    "fog": {"color": "#1a1f2e", "density": 0.01},
    "lights": {"hemi": {"sky": "#8ea2bd", "ground": "#2b1d26", "intensity": 1.5}, "key": {"color": "#e2ecff", "intensity": 2.05, "from": [0.35, 0.8, 0.75], "shadow": True}},
    "post": {"toneMapping": "aces", "exposure": 1.18, "bloom": {"strength": 0.42, "radius": 0.6, "threshold": 0.8}, "ao": {"radius": 1.3, "intensity": 0.85}, "grade": {"saturation": 1.24, "contrast": 1.1, "lift": [0.02, 0.01, 0.02], "gain": [1.04, 1.0, 1.02], "gamma": 1.0, "vignette": 0.11}}
}

# 19 tight cuts anchored to exact spoken words (total ends cleanly ~0.45s after last word)
CUTS = [
    ("s01_intro",     WT(0),  WT(5),  "plaza",    {"mode": "plaza"}),      # In this town, nobody ages.
    ("s02_lifespan",  WT(5),  WT(11), "plaza",    {"mode": "plaza"}),      # Your battery percentage is your lifespan.
    ("s03_rich",      WT(11), WT(18), "plaza",    {"mode": "plaza"}),      # Rich citizens buy solar chargers...
    ("s04_glow100",   WT(18), WT(24), "plaza",    {"mode": "plaza"}),      # ...glowing at 100%.
    ("s05_below10",   WT(24), WT(35), "plaza",    {"mode": "plaza"}),      # The rest of us? Pray we don't drop below ten.
    ("s06_eleven",    WT(35), WT(42), "plaza",    {"mode": "plaza"}),      # I started today with 11% left.
    ("s07_walkhome",  WT(42), WT(50), "plaza",    {"mode": "plaza"}),      # Just enough to make it home before midnight.
    ("s08_hearcry",   WT(50), WT(57), "plaza",    {"mode": "plaza"}),      # Then I heard someone crying inside the...
    ("s09_deadzone",  WT(57), WT(67), "deadZone", {"mode": "deadZone"}),   # Dead Zone — dark alley 3x faster!
    ("s10_kid1pct",   WT(67), WT(75), "deadZone", {"mode": "deadZone"}),   # A little kid was collapsed on the ground...
    ("s11_flashred",  WT(75), WT(81), "deadZone", {"mode": "deadZone"}),   # ...flashing bright red at 1%.
    ("s12_rule",      WT(81), WT(89), "deadZone", {"mode": "deadZone"}),   # The rule is simple: never share your charge.
    ("s13_cable",     WT(89), WT(99), "deadZone", {"mode": "deadZone"}),   # I pulled out my cable anyway and plugged us together.
    ("s14_drain",     WT(99), WT(102),"deadZone", {"mode": "deadZone"}),   # Ten... six... four...
    ("s15_jumpgreen", WT(102),WT(114),"deadZone", {"mode": "deadZone"}),   # My vision flickered as kid jumped back to green!
    ("s16_unplug",    WT(114),WT(124),"deadZone", {"mode": "deadZone"}),   # When I unplugged, my display flashed 2%!
    ("s17_critical",  WT(124),WT(131),"deadZone", {"mode": "deadZone"}),   # Critical power. Shutting down in 10 seconds.
    ("s18_footsteps", WT(131),WT(139),"deadZone", {"mode": "deadZone"}),   # Then footsteps stopped right in front of me—
    ("s19_goldcable", WT(139), SPEECH_END + 0.55, "deadZone", {"mode": "deadZone"}), # and a stranger lifted a glowing golden cable!
]

def talk_in(t0, t1):
    res = []
    for w in WORDS:
        if w["end"] > t0 and w["t"] < t1:
            a = max(0, F(w["t"] - t0))
            b = min(F(t1 - t0), F(w["end"] - t0))
            if b > a:
                res.append([a, b])
    return res

shots = []
CUES = [0, 5, 11, 18, 24, 35, 42, 50, 57, 67, 75, 81, 89, 99, 102, 114, 124, 131, 139]
for idx_c, (sid, t0, t1, mode, sp) in enumerate(CUTS):
    dur = max(12, F(t1) - F(t0))
    look = PLAZA_LOOK if mode == "plaza" else ALLEY_LOOK
    tlk = talk_in(t0, t1)

    if sid == "s01_intro":
        actors = [
            {"character": "hero", "pos": [-2.0, -2.2], "yaw": 18, "battery": 11, "faces": [{"f": 0, "v": "neutralTalk"}], "clips": [{"clip": "rest", "at": 0}], "talk": tlk},
            {"character": "rich", "pos": [2.2, -4.6], "yaw": -22, "battery": 100, "faces": [{"f": 0, "v": "smug"}], "clips": [{"clip": "rest", "at": 0}]},
        ]
        cam = {"fov": 52, "keys": [{"f": 0, "pos": [0.0, 5.4, 13.5], "target": [0.0, 5.2, -10.0]}, {"f": dur, "pos": [0.0, 4.9, 11.4], "target": [0.0, 4.7, -8.0]}]}

    elif sid == "s02_lifespan":
        actors = [
            {"character": "hero", "pos": [-1.8, -2.0], "yaw": 20, "battery": 11, "faces": [{"f": 0, "v": "worried"}], "clips": [{"clip": "pointUp", "at": 0}], "talk": tlk},
            {"character": "rich", "pos": [2.3, -4.2], "yaw": -24, "battery": 100, "faces": [{"f": 0, "v": "bigHappy"}], "clips": [{"clip": "rest", "at": 0}]},
        ]
        cam = {"fov": 50, "keys": [{"f": 0, "pos": [-0.3, 4.6, 10.6], "target": [0.1, 4.5, -5.0]}, {"f": dur, "pos": [0.2, 4.8, 9.6], "target": [0.1, 4.8, -4.0]}]}

    elif sid == "s03_rich":
        actors = [
            {"character": "rich", "pos": [4.2, -5.4], "yaw": -28, "battery": 100, "faces": [{"f": 0, "v": "smug"}], "clips": [{"clip": "fistPump", "at": 0}]},
        ]
        cam = {"fov": 48, "keys": [{"f": 0, "pos": [0.8, 4.2, 2.2], "target": [4.2, 3.8, -5.4]}, {"f": dur, "pos": [1.8, 4.3, 1.0], "target": [4.2, 4.0, -5.4]}]}

    elif sid == "s04_glow100":
        actors = [
            {"character": "rich", "pos": [4.2, -5.4], "yaw": -16, "battery": 100, "faces": [{"f": 0, "v": "laugh"}], "clips": [{"clip": "laughBounce", "at": 0}]},
        ]
        cam = {"fov": 46, "keys": [{"f": 0, "pos": [2.5, 4.8, 0.8], "target": [4.2, 4.8, -5.4]}, {"f": dur, "pos": [2.8, 5.1, -0.2], "target": [4.2, 5.1, -5.4]}]}

    elif sid == "s05_below10":
        actors = [
            {"character": "hero", "pos": [-1.2, -2.2], "yaw": 12, "battery": 11, "faces": [{"f": 0, "v": "nervous"}, {"f": dur // 2, "v": "worried"}], "clips": [{"clip": "shrugOut", "at": 0}], "talk": tlk},
        ]
        cam = {"fov": 46, "keys": [{"f": 0, "pos": [-0.2, 4.4, 5.4], "target": [-1.2, 4.1, -2.2]}, {"f": dur, "pos": [-0.6, 4.5, 4.4], "target": [-1.2, 4.3, -2.2]}]}

    elif sid == "s06_eleven":
        actors = [
            {"character": "hero", "pos": [-0.6, -2.6], "yaw": 0, "battery": 11, "faces": [{"f": 0, "v": "worried"}], "clips": [{"clip": "handUpQuick", "at": 0}], "talk": tlk},
        ]
        cam = {"fov": 45, "keys": [{"f": 0, "pos": [0.2, 4.9, 4.8], "target": [-0.6, 4.9, -2.6]}, {"f": dur, "pos": [-0.2, 5.1, 4.0], "target": [-0.6, 5.2, -2.6]}]}

    elif sid == "s07_walkhome":
        actors = [
            {"character": "hero", "pos": [0.0, -1.5], "path": [{"f": 0, "pos": [0.4, -1.2]}, {"f": dur, "pos": [-1.8, -5.2]}], "battery": 11, "faces": [{"f": 0, "v": "neutralTalk"}], "clips": [{"clip": "walk", "at": 0}], "talk": tlk},
        ]
        cam = {"fov": 50, "keys": [{"f": 0, "pos": [1.8, 3.8, 5.4], "target": [-0.6, 3.4, -3.5]}, {"f": dur, "pos": [0.6, 3.9, 3.8], "target": [-1.4, 3.5, -5.2]}]}

    elif sid == "s08_hearcry":
        # Visual bridge: hero stops right by the glowing "← DEAD ZONE" neon sign!
        actors = [
            {"character": "hero", "pos": [-2.2, -5.2], "yaw": -52, "battery": 11, "faces": [{"f": 0, "v": "hollowShock"}], "clips": [{"clip": "reachForward", "at": 0}], "talk": tlk},
        ]
        cam = {"fov": 48, "keys": [{"f": 0, "pos": [1.2, 4.1, 1.4], "target": [-3.6, 3.8, -5.6]}, {"f": dur, "pos": [0.4, 4.0, 0.2], "target": [-4.0, 3.8, -5.8]}]}

    elif sid == "s09_deadzone":
        actors = [
            {"character": "hero", "pos": [-0.4, -2.2], "yaw": 10, "batteries": [{"f": 0, "v": 11}, {"f": dur, "v": 10}], "faces": [{"f": 0, "v": "nervous"}], "clips": [{"clip": "walk", "at": 0}], "talk": tlk},
        ]
        cam = {"fov": 54, "keys": [{"f": 0, "pos": [0.0, 4.8, 9.2], "target": [0.0, 5.0, -14.0]}, {"f": dur, "pos": [0.0, 4.4, 6.8], "target": [0.0, 4.8, -12.0]}], "shake": [{"f0": 0, "f1": 18, "ampDeg": [0.6, 0.4], "decay": 0.85}]}

    elif sid == "s10_kid1pct":
        actors = [
            {"character": "kid", "pos": [0.2, -3.2], "yaw": -14, "scale": 0.72, "yOffset": -0.35, "battery": 1, "faces": [{"f": 0, "v": "worried"}], "clips": [{"clip": "sadSlump", "at": 0}]},
        ]
        cam = {"fov": 46, "keys": [{"f": 0, "pos": [-1.2, 2.8, 3.6], "target": [0.2, 2.6, -3.2]}, {"f": dur, "pos": [-0.6, 2.6, 2.6], "target": [0.2, 2.5, -3.2]}]}

    elif sid == "s11_flashred":
        actors = [
            {"character": "kid", "pos": [0.0, -3.2], "yaw": 0, "scale": 0.72, "yOffset": -0.35, "battery": 1, "faces": [{"f": 0, "v": "hollowShock"}], "clips": [{"clip": "sadSlump", "at": 0}]},
        ]
        cam = {"fov": 44, "keys": [{"f": 0, "pos": [0.2, 4.2, 2.6], "target": [0.0, 4.0, -3.2]}, {"f": dur, "pos": [0.0, 4.4, 2.0], "target": [0.0, 4.2, -3.2]}], "shake": [{"f0": 0, "f1": 12, "ampDeg": [0.7, 0.4], "decay": 0.9}]}

    elif sid == "s12_rule":
        actors = [
            {"character": "hero", "pos": [-0.8, -2.4], "yaw": 16, "battery": 10, "faces": [{"f": 0, "v": "angryFrown"}], "clips": [{"clip": "rest", "at": 0}], "talk": tlk},
        ]
        cam = {"fov": 44, "keys": [{"f": 0, "pos": [0.6, 4.1, 3.2], "target": [-0.8, 3.9, -2.4]}, {"f": dur, "pos": [0.3, 4.1, 2.6], "target": [-0.8, 4.0, -2.4]}]}

    elif sid == "s13_cable":
        actors = [
            {"character": "hero", "pos": [-1.8, -2.6], "yaw": 68, "prop": "cableBlue", "battery": 10, "faces": [{"f": 0, "v": "grittedAngry"}], "clips": [{"clip": "reachForward", "at": 0}], "talk": tlk},
            {"character": "kid", "pos": [1.5, -2.8], "yaw": -55, "scale": 0.72, "yOffset": -0.35, "battery": 1, "faces": [{"f": 0, "v": "worried"}], "clips": [{"clip": "sadSlump", "at": 0}]},
        ]
        cam = {"fov": 50, "keys": [{"f": 0, "pos": [0.0, 3.8, 6.2], "target": [-0.1, 3.2, -2.7]}, {"f": dur, "pos": [-0.2, 3.6, 5.2], "target": [-0.1, 3.2, -2.7]}]}

    elif sid == "s14_drain":
        actors = [
            {"character": "hero", "pos": [-1.9, -2.6], "yaw": 58, "prop": "cableBlue", "batteries": [{"f": 0, "v": 10}, {"f": dur // 2, "v": 6}, {"f": dur, "v": 4}], "faces": [{"f": 0, "v": "scream"}], "clips": [{"clip": "reachForward", "at": 0}], "talk": tlk},
            {"character": "kid", "pos": [1.5, -2.8], "yaw": -52, "scale": 0.72, "batteries": [{"f": 0, "v": 1}, {"f": dur, "v": 34}], "faces": [{"f": 0, "v": "hollowShock"}], "clips": [{"clip": "rest", "at": 0}]},
        ]
        cam = {"fov": 52, "keys": [{"f": 0, "pos": [0.0, 4.5, 9.6], "target": [0.0, 3.8, -2.7]}, {"f": dur, "pos": [-0.2, 4.3, 8.6], "target": [0.0, 3.8, -2.7]}], "shake": [{"f0": 0, "f1": dur, "ampDeg": [0.85, 0.55], "mode": "random"}]}

    elif sid == "s15_jumpgreen":
        actors = [
            {"character": "hero", "pos": [-1.8, -2.6], "yaw": 54, "prop": "cableBlue", "batteries": [{"f": 0, "v": 4}, {"f": dur, "v": 2}], "faces": [{"f": 0, "v": "tiredWipe"}], "clips": [{"clip": "sadSlump", "at": 0}], "talk": tlk},
            {"character": "kid", "pos": [1.4, -2.6], "yaw": -36, "scale": 0.72, "batteries": [{"f": 0, "v": 34}, {"f": dur // 2, "v": 52}], "faces": [{"f": 0, "v": "happyArcs"}], "clips": [{"clip": "cheerLoop", "at": 0}]},
        ]
        cam = {"fov": 50, "keys": [{"f": 0, "pos": [0.2, 4.2, 6.8], "target": [0.0, 3.8, -2.6]}, {"f": dur, "pos": [0.6, 4.2, 5.8], "target": [0.6, 3.8, -2.6]}]}

    elif sid == "s16_unplug":
        actors = [
            {"character": "hero", "pos": [-0.2, -2.4], "yaw": 12, "battery": 2, "faces": [{"f": 0, "v": "hollowShock"}], "clips": [{"clip": "tiredWipe", "at": 0}], "talk": tlk},
        ]
        cam = {"fov": 45, "keys": [{"f": 0, "pos": [0.4, 4.3, 4.8], "target": [-0.2, 4.1, -2.4]}, {"f": dur, "pos": [0.1, 4.5, 4.0], "target": [-0.2, 4.3, -2.4]}], "shake": [{"f0": 0, "f1": 24, "ampDeg": [0.65, 0.45], "decay": 0.9}]}

    elif sid == "s17_critical":
        actors = [
            {"character": "hero", "pos": [-0.4, -2.4], "yaw": 18, "battery": 2, "faces": [{"f": 0, "v": "nervous"}], "clips": [{"clip": "sadSlump", "at": 0}], "talk": tlk},
        ]
        cam = {"fov": 48, "keys": [{"f": 0, "pos": [0.0, 4.6, 5.8], "target": [-0.2, 4.4, -2.4]}, {"f": dur, "pos": [0.0, 4.4, 4.8], "target": [-0.2, 4.2, -2.4]}], "shake": [{"f0": 0, "f1": 28, "ampDeg": [0.95, 0.65], "mode": "random"}]}

    elif sid == "s18_footsteps":
        actors = [
            {"character": "hero", "pos": [-1.8, -2.0], "yaw": 48, "battery": 2, "faces": [{"f": 0, "v": "hollowShock"}], "clips": [{"clip": "sadSlump", "at": 0}]},
            {"character": "stranger", "pos": [2.0, -7.8], "path": [{"f": 0, "pos": [2.2, -8.5]}, {"f": dur, "pos": [1.8, -4.5]}], "yaw": -20, "faces": [{"f": 0, "v": "deadpan"}], "clips": [{"clip": "walk", "at": 0}]},
        ]
        cam = {"fov": 50, "keys": [{"f": 0, "pos": [-0.4, 3.8, 6.2], "target": [0.8, 3.4, -4.8]}, {"f": dur, "pos": [-0.2, 3.8, 5.4], "target": [0.6, 3.6, -4.0]}]}

    elif sid == "s19_goldcable":
        actors = [
            {"character": "hero", "pos": [-1.9, -2.0], "yaw": 44, "battery": 2, "faces": [{"f": 0, "v": "hollowShock"}], "clips": [{"clip": "sadSlump", "at": 0}]},
            {"character": "stranger", "pos": [1.8, -4.4], "yaw": -26, "prop": "cableGold", "faces": [{"f": 0, "v": "smug"}], "clips": [{"clip": "holdUp", "at": 0}]},
        ]
        cam = {"fov": 52, "keys": [{"f": 0, "pos": [0.0, 4.5, 9.8], "target": [0.1, 4.1, -3.8]}, {"f": dur, "pos": [0.2, 4.6, 8.8], "target": [0.2, 4.2, -4.0]}]}

    shots.append({
        "id": sid, "cue": CUES[idx_c], "frames": dur, "set": "neonCity", "setParams": sp,
        "look": "PEACH_HIGHKEY", "lookOverrides": look, "motionBlur": "off",
        "actors": actors, "camera": cam,
    })

story = {
    "fps": FPS, "width": 1080, "height": 1920, "cast": CAST, "endPad": 0.55, "shots": shots,
}
(ROOT / "story.json").write_text(json.dumps(story, indent=1))

# Dense GameUI v2 synced directly to spoken words! (15 dynamic moments across 42s)
ui = [
    {"f": F(0.2),  "end": F(3.6),  "kind": "stat",    "color": "cyan",   "label": "BATTERY TOWN",  "title": "1% = LIFESPAN",    "sub": "DON'T HIT ZERO"},
    {"f": F(4.2),  "end": F(7.5),  "kind": "stat",    "color": "green",  "label": "SOLAR CHARGER", "title": "100% FULL POWER",  "sub": "RICH CITIZENS"},
    {"f": F(8.4),  "end": F(10.2), "kind": "badge",   "color": "red",    "title": "⚠️ < 10% DANGER", "x": 50, "y": 24},
    {"f": F(10.6), "end": F(13.8), "kind": "counter", "color": "gold",   "label": "MY BATTERY",    "title": "11%", "countFrom": 14, "countTo": 11, "countPrefix": "", "countSuffix": "%"},
    {"f": F(15.6), "end": F(18.6), "kind": "system",  "color": "red",    "label": "ENTERING",      "title": "DEAD ZONE",        "sub": "3x FASTER DRAIN"},
    {"f": F(19.2), "end": F(22.4), "kind": "badge",   "color": "red",    "title": "🔋 KID: 1%",     "x": 50, "y": 24},
    {"f": F(22.6), "end": F(24.8), "kind": "system",  "color": "gold",   "label": "TOWN RULE #1",  "title": "NEVER SHARE",      "sub": "YOUR CHARGE"},
    {"f": F(25.2), "end": F(27.0), "kind": "badge",   "color": "cyan",   "title": "⚡ CABLE LINKED", "x": 50, "y": 24},
    {"f": F(27.0), "end": F(28.6), "kind": "bar",     "color": "red",    "label": "HERO BATTERY",  "title": "10% → 4%", "barFrom": 80, "barTo": 22},
    {"f": F(27.2), "end": F(27.8), "kind": "popNum",  "color": "red",    "title": "-4%", "x": 28, "y": 42},
    {"f": F(27.9), "end": F(28.6), "kind": "popNum",  "color": "red",    "title": "-2%", "x": 32, "y": 38},
    {"f": F(29.8), "end": F(31.7), "kind": "bar",     "color": "green",  "label": "KID BATTERY",   "title": "1% → 52% SAFE", "barFrom": 6, "barTo": 56},
    {"f": F(30.4), "end": F(31.4), "kind": "popNum",  "color": "green",  "title": "+51%!", "x": 68, "y": 42},
    {"f": F(33.4), "end": F(35.0), "kind": "badge",   "color": "red",    "title": "⚠️ 2% LEFT",     "x": 50, "y": 24},
    {"f": F(35.1), "end": F(37.6), "kind": "system",  "color": "red",    "label": "SYSTEM ALERT",  "title": "CRITICAL: 2%",     "sub": "SHUTTING DOWN IN 10s"},
    {"f": F(39.6), "end": F(SPEECH_END + 0.5), "kind": "stat", "color": "gold", "label": "MYSTERY ITEM", "title": "GOLDEN CABLE", "sub": "PART 2 COMING"},
]
(ROOT / "ui.json").write_text(json.dumps(ui, indent=1))

# Rich SFX timeline every ~1.5-2s using verified sfx/ assets!
sounds = [
    {"file": "whoosh_quick", "t": 0.0,   "vol": 0.35},
    {"file": "bell_pop",     "t": 0.3,   "vol": 0.32},
    {"file": "money",        "t": 4.2,   "vol": 0.35},
    {"file": "pop_soft",     "t": 6.6,   "vol": 0.3},
    {"file": "riser_fear",   "t": 8.4,   "vol": 0.28},
    {"file": "clock_tick",   "t": 11.1,  "vol": 0.38},
    {"file": "whoosh_short", "t": 14.1,  "vol": 0.34},
    {"file": "thunder",      "t": 15.65, "vol": 0.4},
    {"file": "riser",        "t": 18.8,  "vol": 0.26},
    {"file": "pop",          "t": 21.7,  "vol": 0.38},
    {"file": "hit",          "t": 22.7,  "vol": 0.34},
    {"file": "whoosh_air",   "t": 25.2,  "vol": 0.36},
    {"file": "loading_anim", "t": 26.3,  "vol": 0.38},
    {"file": "clock_tick",   "t": 27.1,  "vol": 0.42},
    {"file": "clock_tick",   "t": 27.6,  "vol": 0.42},
    {"file": "clock_tick",   "t": 28.2,  "vol": 0.45},
    {"file": "bell_pop",     "t": 30.8,  "vol": 0.42},
    {"file": "pop_c",        "t": 33.9,  "vol": 0.36},
    {"file": "riser_burst",  "t": 35.1,  "vol": 0.42},
    {"file": "transition",   "t": 37.7,  "vol": 0.35},
    {"file": "bell_pop",     "t": 40.9,  "vol": 0.46},
]
(ROOT / "sounds.json").write_text(json.dumps(sounds, indent=1))

total_frames = sum(s["frames"] for s in shots)
print(f"Generated {len(shots)} shots, {total_frames} frames ({total_frames/FPS:.2f}s), {len(ui)} UI items, {len(sounds)} SFX!")
