// Custom bright-daytime Roblox RPG set: Lush Training Forest Clearing
// Rich multi-layered canopy, vibrant emerald/lime foliage, textured forest floor,
// grass tufts, wooden fence, glowing mushrooms, floating sunlit particles,
// a translucent multi-layer JELLY Slime monster (with inner core & stubby feet),
// and a glowing rune Stone Golem target.
import * as THREE from "three";
import type { Vfx } from "../vfx";

export interface TrainingForestParams {
  showSlime?: boolean;
  showBoulder?: boolean;
  slimeX?: number;
  slimeZ?: number;
  slimeColor?: 'green' | 'violet' | 'cyan';
}

const makeCanvasTex = (w: number, h: number, draw: (ctx: CanvasRenderingContext2D, w: number, h: number) => void, repeatX = 1, repeatY = 1) => {
  const c = document.createElement("canvas");
  c.width = w;
  c.height = h;
  const ctx = c.getContext("2d")!;
  draw(ctx, w, h);
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.repeat.set(repeatX, repeatY);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
};

const box = (w: number, h: number, d: number, mat: THREE.Material, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0, cast = true) => {
  const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat);
  m.position.set(x, y, z);
  m.rotation.set(rx, ry, rz);
  m.castShadow = cast;
  m.receiveShadow = true;
  return m;
};

const std = (color: string, roughness = 0.85, metalness = 0.04) =>
  new THREE.MeshStandardMaterial({ color, roughness, metalness });

const emissive = (color: string, intensity = 1.0) =>
  new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: intensity, roughness: 0.2 });

// Deterministic pseudo-random helper so renders are pure functions of the frame
const rng = (seed: number) => {
  let s = seed >>> 0;
  return () => {
    s = (s * 1664525 + 1013904223) >>> 0;
    return s / 4294967296;
  };
};

export function buildTrainingForest(scene: THREE.Scene, params: TrainingForestParams = {}): Vfx[] {
  const g = new THREE.Group();
  const fx: Vfx[] = [];
  const rand = rng(42071);
  const { showSlime = false, showBoulder = false, slimeX = -1.9, slimeZ = -1.8, slimeColor = 'violet' } = params;

  // --- Procedural Ground Textures ---
  const grassTex = makeCanvasTex(256, 256, (ctx, w, h) => {
    ctx.fillStyle = "#3ca836";
    ctx.fillRect(0, 0, w, h);
    for (let i = 0; i < 420; i++) {
      ctx.fillStyle = i % 3 === 0 ? "#4ec23d" : i % 3 === 1 ? "#2f8f2d" : "#62d442";
      ctx.fillRect(Math.random() * w, Math.random() * h, 6 + Math.random() * 14, 6 + Math.random() * 14);
    }
  }, 16, 16);

  const dirtTex = makeCanvasTex(256, 256, (ctx, w, h) => {
    ctx.fillStyle = "#a88258";
    ctx.fillRect(0, 0, w, h);
    for (let i = 0; i < 360; i++) {
      ctx.fillStyle = i % 3 === 0 ? "#ba9266" : i % 3 === 1 ? "#946f49" : "#876340";
      ctx.fillRect(Math.random() * w, Math.random() * h, 8 + Math.random() * 18, 8 + Math.random() * 18);
    }
  }, 3, 3);

  const barkTex = makeCanvasTex(128, 256, (ctx, w, h) => {
    ctx.fillStyle = "#5c3920";
    ctx.fillRect(0, 0, w, h);
    for (let x = 0; x < w; x += 8) {
      ctx.fillStyle = x % 16 === 0 ? "#4a2c17" : "#6d4528";
      ctx.fillRect(x, 0, 5, h);
    }
  }, 1, 2);

  const grassMat = new THREE.MeshStandardMaterial({ map: grassTex, roughness: 0.92 });
  const dirtMat = new THREE.MeshStandardMaterial({ map: dirtTex, roughness: 0.95 });
  const trunkMat = new THREE.MeshStandardMaterial({ map: barkTex, roughness: 0.9 });
  const leafDark = std("#1a7d28", 0.85);
  const leafMid = std("#2eab36", 0.82);
  const leafBright = std("#54cf3e", 0.8);
  const leafLime = std("#7be349", 0.78);
  const wood = std("#754b29", 0.86);
  const stone = std("#6d727d", 0.86);
  const stoneDark = std("#4a4f59", 0.88);
  const runeGold = emissive("#ffd43b", 1.3);
  const redCap = std("#e03131", 0.72);
  const cream = std("#fff3dc", 0.85);

  const leafMats = [leafDark, leafMid, leafBright, leafLime];

  // --- Ground & Curved Battle Clearing Path ---
  g.add(box(140, 0.5, 140, grassMat, 0, -0.32, -10, 0, 0, 0, false));
  const clearing = new THREE.Mesh(new THREE.CylinderGeometry(7.2, 7.6, 0.1, 28), dirtMat);
  clearing.position.set(0, -0.04, -2.0);
  clearing.receiveShadow = true;
  g.add(clearing);

  // Subtle dirt edge moss/stones
  for (let i = 0; i < 14; i++) {
    const a = (i / 14) * Math.PI * 2;
    const rad = 6.6 + rand() * 0.9;
    g.add(box(0.55 + rand() * 0.5, 0.22 + rand() * 0.2, 0.5 + rand() * 0.4, stone, Math.cos(a) * rad, 0.08, -2.0 + Math.sin(a) * rad, 0, rand() * Math.PI, 0));
  }

  // --- Dense Multi-Layered Forest Trees ---
  const addTree = (x: number, z: number, hScale = 1.0, wScale = 1.0) => {
    const tH = (6.8 + rand() * 2.2) * hScale;
    g.add(box(1.15 * wScale, tH, 1.15 * wScale, trunkMat, x, tH / 2, z));
    // Thick layered blocky Roblox/voxel canopy
    g.add(box(4.6 * wScale, 2.2 * hScale, 4.4 * wScale, leafDark, x, tH - 0.5, z));
    g.add(box(5.4 * wScale, 2.0 * hScale, 5.0 * wScale, leafMid, x + (rand() - 0.5) * 0.8, tH + 0.9, z + (rand() - 0.5) * 0.6));
    g.add(box(4.0 * wScale, 1.8 * hScale, 4.0 * wScale, leafBright, x + (rand() - 0.5) * 1.1, tH + 2.2, z + 0.4));
    g.add(box(2.6 * wScale, 1.4 * hScale, 2.6 * wScale, leafLime, x + (rand() - 0.5) * 0.9, tH + 3.2, z));
  };

  // Back wall of trees (rich overlapping emerald backdrop)
  const treePositions: [number, number, number, number][] = [
    [-6.2, -6.2, 1.1, 1.15],
    [-2.4, -7.8, 1.18, 1.2],
    [1.6, -8.2, 1.08, 1.15],
    [5.8, -6.8, 1.12, 1.18],
    [-9.2, -5.0, 1.25, 1.25],
    [9.4, -5.5, 1.2, 1.22],
    [-4.8, -11.8, 1.35, 1.35],
    [-0.5, -13.0, 1.28, 1.3],
    [4.0, -12.2, 1.32, 1.35],
    [8.2, -11.5, 1.25, 1.28],
    [-9.5, -11.0, 1.3, 1.3],
    [-6.8, -1.8, 1.05, 1.1],
    [7.2, -1.5, 1.05, 1.1],
  ];
  for (const [tx, tz, hs, ws] of treePositions) addTree(tx, tz, hs, ws);

  // Foreground overhead leafy boughs peeking into top corners for cinematic depth
  g.add(box(4.8, 2.2, 3.6, leafDark, -4.4, 8.9, -2.5, 0.08, 0.15, -0.1));
  g.add(box(3.6, 1.8, 3.0, leafBright, -2.8, 9.6, -1.8, 0.05, -0.1, 0.06));
  g.add(box(4.2, 2.0, 3.4, leafMid, 4.6, 9.2, -2.8, 0.06, -0.2, 0.1));

  // --- Wooden Fence Along Back Edge ---
  for (let fxPos = -7.2; fxPos <= 7.2; fxPos += 2.4) {
    g.add(box(0.38, 1.8, 0.38, wood, fxPos, 0.9, -6.2));
  }
  g.add(box(15.2, 0.28, 0.22, wood, 0, 1.35, -6.2));
  g.add(box(15.2, 0.28, 0.22, wood, 0, 0.72, -6.2));

  // --- Lush Grass Tufts & Bushes Around Clearing ---
  const addGrassTuft = (x: number, z: number, s = 1) => {
    const m = leafMats[Math.floor(rand() * leafMats.length)];
    for (let i = 0; i < 4; i++) {
      g.add(box(0.14 * s, (0.48 + rand() * 0.42) * s, 0.14 * s, m, x + (rand() - 0.5) * 0.5, 0.22 * s, z + (rand() - 0.5) * 0.5, (rand() - 0.5) * 0.4, rand() * Math.PI, (rand() - 0.5) * 0.4, false));
    }
  };
  for (let i = 0; i < 38; i++) {
    const gx = (rand() - 0.5) * 14.5;
    const gz = -6.0 + rand() * 7.5;
    if (Math.hypot(gx, gz + 2.0) < 3.4) continue; // keep center path clear
    addGrassTuft(gx, gz, 0.9 + rand() * 0.7);
  }
  // Chunky corner bushes
  for (const [bx, bz, bs] of [[-5.0, -4.6, 1.2], [5.2, -4.4, 1.1], [-4.2, -5.6, 1.0], [3.6, -5.5, 1.3], [-0.8, -5.8, 0.9]]) {
    g.add(box(1.8 * bs, 1.25 * bs, 1.5 * bs, leafDark, bx, 0.62 * bs, bz));
    g.add(box(1.25 * bs, 0.95 * bs, 1.15 * bs, leafBright, bx + 0.2, 0.95 * bs, bz + 0.15));
  }

  // --- Cute Spotted Forest Mushrooms ---
  for (const [mx, mz, ms] of [[-4.0, -3.0, 1.0], [4.1, -3.2, 0.85], [-3.2, -5.1, 1.1]]) {
    g.add(box(0.26 * ms, 0.5 * ms, 0.26 * ms, cream, mx, 0.25 * ms, mz));
    g.add(box(0.68 * ms, 0.3 * ms, 0.68 * ms, redCap, mx, 0.58 * ms, mz));
    g.add(box(0.16 * ms, 0.08 * ms, 0.16 * ms, cream, mx + 0.16 * ms, 0.74 * ms, mz + 0.14 * ms));
  }

  // --- Floating Sunlit Forest Sparkles / Pollen ---
  const sparkMat = new THREE.MeshBasicMaterial({ color: "#e8ff9c" });
  const sparks: { m: THREE.Mesh; baseY: number; phase: number }[] = [];
  for (let i = 0; i < 16; i++) {
    const sm = new THREE.Mesh(new THREE.BoxGeometry(0.11, 0.11, 0.11), sparkMat);
    const by = 1.4 + rand() * 5.2;
    sm.position.set((rand() - 0.5) * 9.5, by, -5.5 + rand() * 5.5);
    g.add(sm);
    sparks.push({ m: sm, baseY: by, phase: rand() * Math.PI * 2 });
  }
  fx.push({
    object: g,
    update: (local: number) => {
      for (const sp of sparks) {
        sp.m.position.y = sp.baseY + Math.sin(local * 0.08 + sp.phase) * 0.35;
        sp.m.rotation.y = local * 0.05 + sp.phase;
      }
    },
  });

  // --- Multi-Layer Translucent Emerald JELLY Slime Monster! ---
  if (showSlime) {
    const slime = new THREE.Group();
    slime.position.set(slimeX, 0, slimeZ);
    // Rotate slightly toward the hero on the right
    slime.rotation.y = 0.38;

    const pal = {
      green:  { outer: "#2be343", em: "#16c238", core: "#0e8a25", coreEm: "#0ea32a", eye: "#0b3614", shine: "#e8ffe8" },
      violet: { outer: "#b24bf3", em: "#9333ea", core: "#581c87", coreEm: "#7e22ce", eye: "#24073b", shine: "#fae8ff" },
      cyan:   { outer: "#22d3ee", em: "#06b6d4", core: "#0e7490", coreEm: "#0891b2", eye: "#082f49", shine: "#ecfeff" },
    }[slimeColor];
    const jellyOuter = new THREE.MeshStandardMaterial({
      color: pal.outer,
      emissive: pal.em,
      emissiveIntensity: 0.3,
      roughness: 0.08,
      metalness: 0.08,
      transparent: true,
      opacity: 0.74,
    });
    const jellyCore = new THREE.MeshStandardMaterial({
      color: pal.core,
      emissive: pal.coreEm,
      emissiveIntensity: 0.35,
      roughness: 0.22,
    });
    const eyeMat = new THREE.MeshStandardMaterial({ color: pal.eye, roughness: 0.22 });
    const shineMat = new THREE.MeshBasicMaterial({ color: pal.shine });

    // Inner floating nucleus cube visible INSIDE the translucent jelly!
    const core = box(1.25, 1.0, 1.1, jellyCore, 0, 1.18, 0, 0.12, 0.35, -0.08, false);
    slime.add(core);

    // Outer glossy rounded jelly cube-sphere body (plump, NOT a flat pancake!)
    const body = new THREE.Mesh(new THREE.SphereGeometry(1.42, 24, 20), jellyOuter);
    body.scale.set(1.22, 0.96, 1.08);
    body.position.y = 1.24;
    body.castShadow = true;
    body.receiveShadow = true;
    slime.add(body);

    // Subtle top jelly highlight bubble instead of halo ring
    const hl = new THREE.Mesh(new THREE.SphereGeometry(0.28, 12, 10), shineMat);
    hl.scale.set(1.4, 0.45, 0.8);
    hl.position.set(-0.55, 2.25, 0.65);
    hl.rotation.z = 0.25;
    slime.add(hl);

    // 4 cute stubby little jelly feet / droplets anchoring it to the ground!
    for (const [fxO, fzO] of [[-0.95, 0.72], [0.95, 0.72], [-0.88, -0.68], [0.88, -0.68]]) {
      const foot = new THREE.Mesh(new THREE.SphereGeometry(0.38, 12, 10), jellyOuter);
      foot.scale.set(1.05, 0.8, 1.15);
      foot.position.set(fxO, 0.28, fzO);
      foot.castShadow = true;
      slime.add(foot);
    }

    // Soft cute oval eyes (dark forest green, slightly angled) + tiny gloss highlights
    for (const sx of [-1, 1]) {
      const eye = new THREE.Mesh(new THREE.SphereGeometry(0.24, 12, 10), eyeMat);
      eye.scale.set(1.25, 0.85, 0.55);
      eye.position.set(sx * 0.58, 1.22, 1.44);
      slime.add(eye);
      const gl = new THREE.Mesh(new THREE.SphereGeometry(0.08, 8, 8), shineMat);
      gl.position.set(sx * 0.58 - 0.08, 1.32, 1.56);
      slime.add(gl);
    }

    // Floating tiny jelly droplets beside slime
    const dropA = new THREE.Mesh(new THREE.SphereGeometry(0.2, 10, 10), jellyOuter);
    dropA.position.set(-1.75, 1.7, 0.3);
    const dropB = new THREE.Mesh(new THREE.SphereGeometry(0.15, 10, 10), jellyOuter);
    dropB.position.set(1.65, 2.1, -0.2);
    slime.add(dropA, dropB);

    g.add(slime);

    fx.push({
      object: slime,
      update: (local: number) => {
        const t = local * 0.25;
        const squash = 1.0 + Math.sin(t) * 0.1;
        slime.scale.set(1.0 / Math.sqrt(squash), squash, 1.0 / Math.sqrt(squash));
        slime.position.y = Math.max(0, Math.sin(t) * 0.18);
        core.rotation.y = 0.35 + local * 0.04;
        dropA.position.y = 1.7 + Math.sin(t * 1.3) * 0.25;
        dropB.position.y = 2.1 + Math.cos(t * 1.1) * 0.22;
      },
    });
  }

  // --- Stone Golem / Glowing Rune Boulder Target ---
  if (showBoulder) {
    const golem = new THREE.Group();
    golem.position.set(-1.8, 0, -2.5);
    golem.rotation.y = 0.3;
    golem.add(box(3.4, 3.6, 2.8, stone, 0, 1.8, 0));
    golem.add(box(2.6, 0.85, 2.4, stoneDark, 0, 3.9, 0));
    golem.add(box(0.65, 0.5, 0.22, runeGold, -0.75, 2.7, 1.4, 0, 0, 0.2, false));
    golem.add(box(0.65, 0.5, 0.22, runeGold, 0.75, 2.7, 1.4, 0, 0, -0.2, false));
    golem.add(box(1.6, 0.3, 0.22, runeGold, 0, 1.65, 1.4, 0, 0, 0.15, false));
    golem.add(box(1.0, 2.8, 1.1, stoneDark, -2.1, 1.7, 0.2, 0.15, 0, 0.12));
    golem.add(box(1.0, 2.8, 1.1, stoneDark, 2.1, 1.7, 0.2, -0.15, 0, -0.12));
    g.add(golem);
  }

  scene.add(g);
  return fx;
}
