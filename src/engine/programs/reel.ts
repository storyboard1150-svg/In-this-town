// The reel program: renders a list of shots (shots.json) back to back. Each shot gets its own stage (scene, camera,
// post chain), built the first time one of its frames is requested. Everything is a pure function of the frame.
import * as THREE from "three";
import cast from "../../../data/cast.json";
import { castFile } from "../../schema/cast";
import { shotsFile, type ShotSpec } from "../../schema/shots";
import { evalClip, clips, type Pose } from "../anim/clips";
import { Avatar } from "../avatar/build";
import { EXPRESSIONS } from "../avatar/faces";
import { cameraSpeed, evalCamera } from "../camera/eval";
import { evalStep } from "../core/ease";
import { programs, type Engine, type Stage } from "../Engine";
import { applyLook, contactShadow, looks } from "../looks";
import { sets } from "../sets";
import { buildCrowd } from "../avatar/crowd";
import { vfx } from "../vfx";
import { hash01 } from "../core/rng";
import type { Mouth } from "../avatar/faces";

const STRIDE: Record<string, number> = { walk: 4.6, runLeaning: 6.5 }; // studs covered by one loop of the clip
const TALK: Mouth[] = ["bigD", "smallD", "o", "smallD"];                 // mouth shapes cycled while a word is spoken, 3 frames each

const SAMPLES = 8; // the reference smears into about 8 discrete ghost copies
const BLUR_DEG = 0.45, BLUR_MOVE = 0.35; // per-frame camera turn (deg) / travel (studs) above which a frame is blurred

type Built = { stage: Stage; spec: ShotSpec; start: number; update: (local: number) => void; seed: number };

const buildShot = (e: Engine, spec: ShotSpec, start: number, index: number, CAST: ReturnType<typeof castFile.parse>): Built => {
  const scene = new THREE.Scene();
  const camera = e.makeCamera(spec.camera.fov ?? 47);
  const look = { ...looks.get(spec.look), ...(spec.lookOverrides as object | undefined) } as ReturnType<typeof looks.get>;
  const focus = spec.actors[0] ? new THREE.Vector3(spec.actors[0].pos[0], 2, spec.actors[0].pos[1]) : new THREE.Vector3(0, 2, 0);
  applyLook(scene, look, spec.shadow ? new THREE.Vector3(...spec.shadow.focus) : focus, spec.shadow?.extent ?? 14);
  const setFx = sets.get(spec.set)(scene, spec.setParams ?? {}, index * 7919 + 13) ?? [];
  const actors = spec.actors.map((a) => {
    const def = CAST[a.character];
    if (!def) throw new Error(`shot ${spec.id}: unknown character "${a.character}". Known: ${Object.keys(CAST).join(", ")}`);
    for (const c of a.clips ?? []) clips.get(c.clip); // fail early on unknown clips
    for (const f of a.faces ?? []) if (!EXPRESSIONS[f.v]) throw new Error(`shot ${spec.id}: unknown expression "${f.v}"`);
    const av = new Avatar(def, a.faces?.[0]?.v ?? "neutralTalk");
    const initScale = a.scales?.length ? a.scales[0].v : (a.scale ?? 1);
    const y0 = a.yOffset ?? 0;
    av.root.position.set(a.pos[0], y0, a.pos[1]);
    av.root.scale.setScalar(initScale);
    av.root.rotation.y = THREE.MathUtils.degToRad(a.yaw ?? 0);
    scene.add(av.root);
    if (a.prop === "spear") {
      // a pole standing on the ground beside the hand, with a small square flag (the arm stays down in the reference)
      const hand = av.handAnchor("R"), g = new THREE.Group();
      const wood = new THREE.MeshStandardMaterial({ color: "#6a4a32", roughness: 0.8 });
      const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.15, 9, 8), wood);
      pole.position.y = 2.5;
      const tip = new THREE.Mesh(new THREE.ConeGeometry(0.22, 0.9, 6), new THREE.MeshStandardMaterial({ color: "#2a2422", roughness: 0.5 }));
      tip.position.y = 7.45;
      const flag = new THREE.Mesh(new THREE.BoxGeometry(0.45, 1.2, 0.05), new THREE.MeshStandardMaterial({ color: a.propColor ?? "#c8201c", roughness: 0.8 }));
      flag.position.set(-0.38, 5.4, 0); // small narrow flag below the tip, as on f01779
      g.add(pole, tip, flag);
      g.position.set(-0.05, 0, 0.66); // measured on f01779: the pole stands 1.55 studs from the body centre, in front of the arm
      g.traverse((o) => { o.castShadow = true; });
      hand.add(g);
    } else if (a.prop === "swordGold" || a.prop === "swordBlue" || a.prop === "swordRusty" || a.prop === "swordWood") {
      const hand = av.handAnchor("R"), g = new THREE.Group();
      const palette = {
        swordGold: { blade: "#ffd43b", edge: "#b56900", core: "#fff7bf", rust: false, emissive: "#ffb703", ei: 0.72, guard: "#c98600", hilt: "#4a2e14", ring: "#ffd43b", len: 5.4, wid: 0.92 },
        swordBlue: { blade: "#5ce1ff", edge: "#0f6e96", core: "#e6fcff", rust: false, emissive: "#00b4d8", ei: 0.78, guard: "#263c6e", hilt: "#1b2436", ring: "#5ce1ff", len: 4.8, wid: 0.78 },
        swordRusty: { blade: "#8f949c", edge: "#464a52", core: "#38d9ff", rust: true, emissive: "#000000", ei: 0.0, guard: "#3d342d", hilt: "#2e241d", ring: "#59483b", len: 3.35, wid: 0.72 },
        swordWood: { blade: "#a67746", edge: "#6b4722", core: "#c99b68", rust: false, emissive: "#000000", ei: 0.0, guard: "#6e4b28", hilt: "#472f19", ring: "#8f6134", len: 3.9, wid: 0.66 },
      }[a.prop];

      // Procedural blade CanvasTexture: beveled dark edge, metallic body, rust patches (if rusty), glowing rune core!
      const cv = document.createElement("canvas");
      cv.width = 128; cv.height = 512;
      const ctx = cv.getContext("2d")!;
      ctx.fillStyle = palette.edge;
      ctx.fillRect(0, 0, 128, 512);
      ctx.fillStyle = palette.blade;
      ctx.fillRect(16, 12, 96, 492);
      // Glowing rune / fuller center strip
      ctx.fillStyle = palette.core;
      ctx.fillRect(54, 48, 20, 380);
      if (palette.rust) {
        // Chunky pixel-style rust orange-brown patches along blade edges
        const rustSpots = [[14, 90, 34, 46], [78, 160, 36, 52], [18, 270, 42, 38], [66, 340, 46, 56], [26, 410, 30, 42], [80, 70, 30, 34]];
        for (const [rx, ry, rw, rh] of rustSpots) {
          ctx.fillStyle = "#9c5222";
          ctx.fillRect(rx, ry, rw, rh);
          ctx.fillStyle = "#6e3413";
          ctx.fillRect(rx + 6, ry + 8, rw - 12, rh - 16);
        }
      }
      const bTex = new THREE.CanvasTexture(cv);
      bTex.colorSpace = THREE.SRGBColorSpace;
      const bladeMat = new THREE.MeshStandardMaterial({
        map: bTex,
        emissive: palette.rust ? "#0d3d4a" : palette.emissive,
        emissiveIntensity: palette.rust ? 0.35 : palette.ei,
        roughness: palette.rust ? 0.55 : 0.22,
        metalness: palette.rust ? 0.52 : 0.65,
      });
      const guardMat = new THREE.MeshStandardMaterial({ color: palette.guard, roughness: 0.38, metalness: 0.55 });
      const hiltMat = new THREE.MeshStandardMaterial({ color: palette.hilt, roughness: 0.85 });
      const ringMat = new THREE.MeshStandardMaterial({ color: palette.ring, roughness: 0.45, metalness: 0.4 });
      const coreGlowMat = new THREE.MeshStandardMaterial({ color: palette.core, emissive: palette.core, emissiveIntensity: 0.9, roughness: 0.2 });

      // Chunky segmented handle + tilted diamond pommel
      const handle = new THREE.Mesh(new THREE.BoxGeometry(0.28, 0.28, 1.35), hiltMat);
      handle.position.set(0, 0, 0.05);
      for (const rz of [-0.36, 0.0, 0.36]) {
        const ring = new THREE.Mesh(new THREE.BoxGeometry(0.36, 0.36, 0.14), ringMat);
        ring.position.set(0, 0, rz);
        g.add(ring);
      }
      const pommel = new THREE.Mesh(new THREE.BoxGeometry(0.42, 0.42, 0.42), guardMat);
      pommel.position.set(0, 0, -0.74);
      pommel.rotation.x = Math.PI / 4;
      const pommelGem = new THREE.Mesh(new THREE.BoxGeometry(0.26, 0.26, 0.26), coreGlowMat);
      pommelGem.position.set(0, 0, -0.74);
      pommelGem.rotation.x = Math.PI / 4;

      // Chunky thick crossguard with side caps
      const guard = new THREE.Mesh(new THREE.BoxGeometry(palette.wid * 2.25, 0.42, 0.46), guardMat);
      guard.position.set(0, 0, 0.88);
      for (const sx of [-1, 1]) {
        const capM = new THREE.Mesh(new THREE.BoxGeometry(0.26, 0.54, 0.54), guardMat);
        capM.position.set(sx * palette.wid * 1.15, 0, 0.88);
        g.add(capM);
      }

      // Broad chunky voxel blade + glowing fuller center strip + sharp tip
      const blade = new THREE.Mesh(new THREE.BoxGeometry(palette.wid, 0.26, palette.len), bladeMat);
      blade.position.set(0, 0, 1.1 + palette.len / 2);
      const fuller = new THREE.Mesh(new THREE.BoxGeometry(palette.wid * 0.24, 0.31, palette.len * 0.65), coreGlowMat);
      fuller.position.set(0, 0, 1.1 + palette.len * 0.38);
      const tip = new THREE.Mesh(new THREE.ConeGeometry(palette.wid * 0.58, 0.95, 4), bladeMat);
      tip.position.set(0, 0, 1.1 + palette.len + 0.46);
      tip.rotation.x = Math.PI / 2; tip.rotation.y = Math.PI / 4;
      tip.scale.set(1.0, 1.0, 0.45);

      g.add(handle, pommel, pommelGem, guard, blade, fuller, tip);
      // Extend straight FORWARD out of the fist (toward enemy when shoulderPitch ~ 88)
      g.position.set(0, -0.58, 0.12);
      g.rotation.set(Math.PI / 2, 0, 0);
      g.traverse((o) => { o.castShadow = true; });
      hand.add(g);
    } else if (a.prop === "cableGold" || a.prop === "cableBlue") {
      const hand = av.handAnchor("R"), g = new THREE.Group();
      const isGold = a.prop === "cableGold";
      const glowHex = isGold ? "#ffd43b" : "#38bdf8";
      const bodyHex = isGold ? "#f59e0b" : "#0284c7";
      const wireMat = new THREE.MeshStandardMaterial({ color: bodyHex, emissive: glowHex, emissiveIntensity: 1.05, roughness: 0.25, metalness: 0.4 });
      const headMat = new THREE.MeshStandardMaterial({ color: "#e2e8f0", roughness: 0.28, metalness: 0.7 });
      const ringMat = new THREE.MeshStandardMaterial({ color: glowHex, emissive: glowHex, emissiveIntensity: 1.4, roughness: 0.15 });
      // Coiled glowing cable emerging from hand
      const coil = new THREE.Mesh(new THREE.TorusGeometry(0.45, 0.1, 10, 20), wireMat);
      coil.position.set(0, -0.35, 0.35);
      coil.rotation.y = Math.PI / 2;
      // Straight lead into glowing plug head
      const lead = new THREE.Mesh(new THREE.CylinderGeometry(0.09, 0.09, 1.45, 10), wireMat);
      lead.position.set(0, -0.95, 0.05);
      const plugBody = new THREE.Mesh(new THREE.BoxGeometry(0.46, 0.62, 0.36), headMat);
      plugBody.position.set(0, -1.78, 0.05);
      const plugRing = new THREE.Mesh(new THREE.BoxGeometry(0.52, 0.16, 0.42), ringMat);
      plugRing.position.set(0, -1.52, 0.05);
      const prongL = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.34, 0.1), headMat);
      prongL.position.set(-0.12, -2.22, 0.05);
      const prongR = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.34, 0.1), headMat);
      prongR.position.set(0.12, -2.22, 0.05);
      g.add(coil, lead, plugBody, plugRing, prongL, prongR);
      g.position.set(0, -0.15, 0.25);
      hand.add(g);
    }
    const blob = contactShadow(3.4, a.contactShadow ?? 0.7);
    blob.position.set(a.pos[0], 0.02, a.pos[1]);
    scene.add(blob);
    // where the actor is at local frame f, and how far they have travelled by then
    const path = a.path && a.path.length > 1 ? a.path : null;
    const at = (f: number): [number, number, number, number] => {   // x, z, distance so far, heading (radians)
      if (!path) return [a.pos[0], a.pos[1], 0, THREE.MathUtils.degToRad(a.yaw ?? 0)];
      let dist = 0, x = path[0].pos[0], z = path[0].pos[1], head = THREE.MathUtils.degToRad(a.yaw ?? 0);
      for (let i = 1; i < path.length; i++) {
        const p = path[i - 1], q = path[i], dx = q.pos[0] - p.pos[0], dz = q.pos[1] - p.pos[1], len = Math.hypot(dx, dz);
        const u = q.f === p.f ? 1 : Math.min(1, Math.max(0, (f - p.f) / (q.f - p.f)));
        if (len > 0.001 && (u > 0 || i === 1)) head = Math.atan2(dx, dz);
        x = p.pos[0] + dx * u; z = p.pos[1] + dz * u; dist += len * u;
        if (u < 1) break;
      }
      return [x, z, dist, a.yaw !== undefined ? THREE.MathUtils.degToRad(a.yaw) : head];
    };
    // Optional floating 3D battery percentage hologram above head
    let battObj: { mesh: THREE.Mesh; draw: (pct: number, local: number) => void } | null = null;
    if (a.battery !== undefined || (a.batteries && a.batteries.length > 0)) {
      const bCanvas = document.createElement("canvas");
      bCanvas.width = 256; bCanvas.height = 112;
      const bCtx = bCanvas.getContext("2d")!;
      const bTex = new THREE.CanvasTexture(bCanvas);
      bTex.colorSpace = THREE.SRGBColorSpace;
      const bMat = new THREE.MeshBasicMaterial({ map: bTex, transparent: true, depthWrite: false, side: THREE.DoubleSide });
      const bMesh = new THREE.Mesh(new THREE.PlaneGeometry(2.65, 1.16), bMat);
      scene.add(bMesh);
      let lastKey = "";
      const draw = (pct: number, local: number) => {
        const p = Math.max(0, Math.min(100, Math.round(pct)));
        const blinkOff = p <= 4 && Math.floor(local / 6) % 2 === 1;
        const key = `${p}_${blinkOff ? 1 : 0}`;
        if (key === lastKey) return;
        lastKey = key;
        const col = p >= 50 ? "#22c55e" : p > 10 ? "#facc15" : "#ef4444";
        const glow = p >= 50 ? "rgba(34,197,94,0.45)" : p > 10 ? "rgba(250,204,21,0.45)" : "rgba(239,68,68,0.65)";
        bCtx.clearRect(0, 0, 256, 112);
        // Dark rounded pill background
        bCtx.fillStyle = "rgba(10,14,24,0.88)";
        bCtx.strokeStyle = blinkOff ? "#7f1d1d" : col;
        bCtx.lineWidth = 6;
        bCtx.beginPath();
        bCtx.roundRect(8, 12, 224, 88, 18);
        bCtx.fill();
        bCtx.stroke();
        // Battery cap nub
        bCtx.fillStyle = blinkOff ? "#7f1d1d" : col;
        bCtx.fillRect(234, 38, 14, 36);
        // Fill bar
        const fillW = Math.max(10, Math.round((p / 100) * 196));
        bCtx.fillStyle = blinkOff ? "rgba(239,68,68,0.22)" : glow;
        bCtx.fillRect(22, 26, 196, 60);
        bCtx.fillStyle = blinkOff ? "#991b1b" : col;
        bCtx.fillRect(22, 26, fillW, 60);
        // Crisp bold percentage text
        bCtx.font = "900 44px sans-serif";
        bCtx.textAlign = "center";
        bCtx.textBaseline = "middle";
        bCtx.lineWidth = 7;
        bCtx.strokeStyle = "rgba(0,0,0,0.85)";
        bCtx.strokeText(`${p}%`, 120, 58);
        bCtx.fillStyle = "#ffffff";
        bCtx.fillText(`${p}%`, 120, 58);
        bTex.needsUpdate = true;
      };
      battObj = { mesh: bMesh, draw };
    }
    return { av, a, at, blob, path, battObj };
  });
  const seed = index * 7919 + 13;
  const fx = (spec.vfx ?? []).map((v, k) => {
    const built = vfx.get(v.type)(v as Record<string, any>, seed + k * 101);
    scene.add(built.object);
    const q = v as Record<string, any>;   // "follow": index of the actor this effect travels with, "lag": frames it trails behind
    return { ...built, follow: typeof q.follow === "number" ? (q.follow as number) : -1, lag: (q.lag as number) ?? 0 };
  });
  const crowds = (spec.crowds ?? []).map((c, k) => {
    const built = buildCrowd({ ...c, seed: c.seed ?? seed + k });
    scene.add(built.object);
    return built;
  });
  const update = (local: number) => {
    actors.forEach(({ av, a, at, blob, path, battObj }, ai) => {
      const [x, z, dist, heading] = at(local);
      let sc = a.scale ?? 1;
      if (a.scales && a.scales.length > 0) {
        const ks = a.scales;
        if (local <= ks[0].f) sc = ks[0].v;
        else if (local >= ks[ks.length - 1].f) sc = ks[ks.length - 1].v;
        else {
          for (let i = 1; i < ks.length; i++) {
            if (local <= ks[i].f) {
              const p = ks[i - 1], q = ks[i];
              const u = q.f === p.f ? 1 : (local - p.f) / (q.f - p.f);
              sc = p.v + (q.v - p.v) * u;
              break;
            }
          }
        }
      }
      const yo = a.yOffset ?? 0;
      av.root.position.set(x, yo, z); av.root.scale.setScalar(sc); av.root.rotation.y = heading;
      blob.position.set(x, yo + 0.02, z); blob.scale.setScalar(sc);
      const pose: Pose = {};
      for (const c of [...(a.clips ?? [])].sort((p, q) => p.at - q.at)) if (local >= c.at) {
        // a walker's steps follow the ground: the loop advances with the distance covered, not with time
        const t = path && STRIDE[c.clip] ? (dist / STRIDE[c.clip]) * (clips.get(c.clip).period ?? 20) : local - c.at;
        Object.assign(pose, evalClip(c.clip, t));
      }
      const k = Math.ceil(local);                                   // faces change on whole frames
      const word = (a.talk ?? []).find(([f0, f1]) => k >= f0 && k < f1);
      const mouth = word ? TALK[(Math.floor((k - word[0]) / 3) + (word[1] - word[0] > 9 ? 0 : 1)) % TALK.length] : undefined;
      if (word && k - word[0] < 3) pose.headPitch = (pose.headPitch ?? 0) + 4;   // a small nod on each word
      const period = 78 + Math.floor(hash01(ai * 17 + 3, seed) * 44), off = Math.floor(hash01(ai * 29 + 11, seed) * period);
      const blink = a.blink !== false && ((k + off) % period) < 3;
      av.setPose(pose);
      if (battObj) {
        let pct = a.battery ?? 100;
        if (a.batteries && a.batteries.length > 0) {
          const ks = a.batteries;
          if (local <= ks[0].f) pct = ks[0].v;
          else if (local >= ks[ks.length - 1].f) pct = ks[ks.length - 1].v;
          else {
            for (let i = 1; i < ks.length; i++) {
              if (local <= ks[i].f) {
                const p = ks[i - 1], q = ks[i];
                const u = q.f === p.f ? 1 : (local - p.f) / (q.f - p.f);
                pct = p.v + (q.v - p.v) * u;
                break;
              }
            }
          }
        }
        battObj.draw(pct, local);
        battObj.mesh.position.set(x, yo + 6.95 * sc + Math.sin(local * 0.1 + ai) * 0.08, z);
        battObj.mesh.lookAt(camera.position);
      }
      av.setExpression(a.faces?.length ? evalStep(a.faces, k) : "neutralTalk", mouth || blink || a.look ? { mouth, blink, look: a.look } : undefined);
    });
    evalCamera(camera, spec.camera, local, seed);
    for (const c of crowds) c.update(local);
    for (const v of fx) {
      if (v.follow >= 0 && actors[v.follow]) {
        const who = actors[v.follow], [x, z] = who.at(local - v.lag);
        v.object.position.set(x - who.a.pos[0], 0, z - who.a.pos[1]);
      }
      v.update(local, camera);
    }
    for (const v of setFx) v.update(local, camera);
  };
  return { stage: { scene, camera, post: look.post }, spec, start, update, seed };
};

programs.add("reel", (e, props) => {
  const file = shotsFile.parse(props);
  const CAST = castFile.parse(file.cast ?? cast); // a video brings its own characters; data/cast.json is only the fallback
  const starts: number[] = [];
  let total = 0;
  for (const s of file.shots) { starts.push(total); total += s.frames; }
  const built = new Map<number, Built>();
  // a time t in (n-1, n] belongs to whole frame n, so sub-frame samples never cross a cut
  const at = (t: number) => {
    const n = Math.min(total - 1, Math.max(0, Math.ceil(t)));
    let i = starts.length - 1;
    while (i > 0 && starts[i] > n) i--;
    let b = built.get(i);
    if (!b) {
      // keep at most two shots alive (the one being drawn and its neighbour); a 100-shot video would otherwise exhaust the GPU
      for (const [k, old] of built) if (built.size >= 2 && k !== i) { e.release(old.stage); built.delete(k); }
      built.set(i, (b = buildShot(e, file.shots[i], starts[i], i, CAST)));
    }
    return b;
  };
  return {
    update: (t) => {
      const b = at(t);
      b.update(t - b.start + (b.spec.startAt ?? 0));
      e.setStage(b.stage);
    },
    samples: (frame) => {
      const b = at(frame), mb = b.spec.motionBlur ?? "auto", local = frame - b.start + (b.spec.startAt ?? 0);
      if (mb === "off") return 1;
      if (Array.isArray(mb)) return mb.some(([a, z]) => local >= a && local <= z) ? SAMPLES : 1;
      const sp = cameraSpeed(b.stage.camera, b.spec.camera, local, b.seed);
      return sp.deg > BLUR_DEG || sp.move > BLUR_MOVE ? SAMPLES : 1;
    },
  };
});
