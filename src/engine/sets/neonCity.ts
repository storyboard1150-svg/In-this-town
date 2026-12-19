// Custom futuristic Roblox RPG set: Battery Town ("neonCity")
// Supports two atmospheric modes:
//   - "plaza": bright-to-twilight main street with textured asphalt, glowing LED curbs,
//              skyscrapers with lit window grids, Solar Charging Station kiosk,
//              and a giant rooftop Battery Billboard Tower.
//   - "deadZone": narrow ominous alley with hazard stripes, wet concrete puddles,
//                 flickering streetlamp, floating red warning sparks, and glowing DEAD ZONE sign.
import * as THREE from "three";
import type { Vfx } from "../vfx";

export interface NeonCityParams {
  mode?: "plaza" | "deadZone";
}

const makeCanvasTex = (
  w: number,
  h: number,
  draw: (ctx: CanvasRenderingContext2D, w: number, h: number) => void,
  rx = 1,
  ry = 1,
) => {
  const c = document.createElement("canvas");
  c.width = w;
  c.height = h;
  const ctx = c.getContext("2d")!;
  draw(ctx, w, h);
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.repeat.set(rx, ry);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
};

const box = (
  w: number, h: number, d: number,
  mat: THREE.Material,
  x = 0, y = 0, z = 0,
  rx = 0, ry = 0, rz = 0,
  cast = true,
) => {
  const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat);
  m.position.set(x, y, z);
  m.rotation.set(rx, ry, rz);
  m.castShadow = cast;
  m.receiveShadow = true;
  return m;
};

const std = (color: string, roughness = 0.8, metalness = 0.15) =>
  new THREE.MeshStandardMaterial({ color, roughness, metalness });

const em = (color: string, intensity = 1.2) =>
  new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: intensity, roughness: 0.2 });

const rng = (seed: number) => {
  let s = seed >>> 0;
  return () => {
    s = (s * 1664525 + 1013904223) >>> 0;
    return s / 4294967296;
  };
};

export function buildNeonCity(scene: THREE.Scene, params: NeonCityParams = {}): Vfx[] {
  const g = new THREE.Group();
  const fx: Vfx[] = [];
  const rand = rng(90125);
  const mode = params.mode ?? "plaza";

  // Shared road & sidewalk textures
  const asphaltTex = makeCanvasTex(256, 256, (ctx, w, h) => {
    ctx.fillStyle = mode === "deadZone" ? "#1e222b" : "#2b303c";
    ctx.fillRect(0, 0, w, h);
    for (let i = 0; i < 650; i++) {
      ctx.fillStyle = i % 2 === 0 ? "rgba(255,255,255,0.03)" : "rgba(0,0,0,0.08)";
      ctx.fillRect(Math.random() * w, Math.random() * h, 4 + Math.random() * 6, 4 + Math.random() * 6);
    }
  }, 6, 10);

  const windowTex = (tint: string, base: string) =>
    makeCanvasTex(256, 512, (ctx, w, h) => {
      ctx.fillStyle = base;
      ctx.fillRect(0, 0, w, h);
      for (let y = 18; y < h - 18; y += 34) {
        for (let x = 16; x < w - 16; x += 36) {
          const lit = Math.random() > 0.34;
          ctx.fillStyle = lit ? tint : "#111622";
          ctx.fillRect(x, y, 22, 18);
        }
      }
    }, 1, 1);

  const roadMat = new THREE.MeshStandardMaterial({ map: asphaltTex, roughness: mode === "deadZone" ? 0.55 : 0.85, metalness: mode === "deadZone" ? 0.25 : 0.08 });
  const walkMat = std(mode === "deadZone" ? "#343946" : "#6a7285", 0.78, 0.1);
  const cyanGlow = em("#38bdf8", 1.35);
  const greenGlow = em("#22c55e", 1.45);
  const redGlow = em("#ef4444", 1.55);
  const amberGlow = em("#fbbf24", 1.25);

  if (mode === "plaza") {
    // --- Main Futuristic Boulevard ---
    g.add(box(120, 0.5, 120, walkMat, 0, -0.35, -14, 0, 0, 0, false));
    // Center road strip
    g.add(box(11.5, 0.08, 42, roadMat, 0, -0.06, -12, 0, 0, 0, false));
    // Glowing cyan lane curb lines
    for (const sx of [-5.85, 5.85]) {
      g.add(box(0.24, 0.14, 42, cyanGlow, sx, 0.02, -12, 0, 0, 0, false));
    }
    // Crisp white crosswalk stripes
    const whiteMat = std("#e2e8f0", 0.7);
    for (let i = -4.2; i <= 4.2; i += 1.4) {
      g.add(box(0.8, 0.09, 2.2, whiteMat, i, -0.04, -1.2, 0, 0, 0, false));
    }

    // --- Flanking Skyscrapers with Lit Window Grids ---
    const bConfigs: [number, number, number, number, number, string, string][] = [
      [-10.2, -9.5, 7.2, 22, 7.5, "#bae6fd", "#1e293b"],
      [10.2, -9.5, 7.2, 20, 7.5, "#fef08a", "#263147"],
      [-11.0, -18.5, 8.2, 28, 8.0, "#a7f3d0", "#172033"],
      [11.0, -18.5, 8.2, 26, 8.0, "#7dd3fc", "#1c273b"],
      [-5.5, -26.5, 7.0, 24, 6.5, "#fde68a", "#1e293b"],
      [5.5, -26.5, 7.0, 25, 6.5, "#bae6fd", "#1f2937"],
    ];
    for (const [bx, bz, bw, bh, bd, tint, base] of bConfigs) {
      const m = new THREE.MeshStandardMaterial({ map: windowTex(tint, base), roughness: 0.45, metalness: 0.35 });
      g.add(box(bw, bh, bd, m, bx, bh / 2, bz, 0, 0, 0, false));
      // Glowing roof trim bar
      g.add(box(bw + 0.3, 0.38, bd + 0.3, cyanGlow, bx, bh + 0.1, bz, 0, 0, 0, false));
    }

    // --- Giant Central Rooftop Battery Billboard Tower (100% GREEN!) ---
    const tower = new THREE.Group();
    tower.position.set(0, 0, -24.5);
    tower.add(box(8.5, 19.5, 6.5, std("#1e293b", 0.5, 0.35), 0, 9.75, 0, 0, 0, 0, false));
    const bbTex = makeCanvasTex(512, 256, (ctx, w, h) => {
      ctx.fillStyle = "#0b1120";
      ctx.fillRect(0, 0, w, h);
      ctx.strokeStyle = "#22c55e";
      ctx.lineWidth = 10;
      ctx.strokeRect(12, 12, w - 24, h - 24);
      // Battery outline
      ctx.strokeStyle = "#ffffff";
      ctx.lineWidth = 12;
      ctx.strokeRect(64, 68, 220, 120);
      ctx.fillStyle = "#ffffff";
      ctx.fillRect(286, 102, 22, 52);
      ctx.fillStyle = "#22c55e";
      for (let i = 0; i < 4; i++) ctx.fillRect(82 + i * 48, 86, 38, 84);
      ctx.fillStyle = "#4ade80";
      ctx.font = "900 72px sans-serif";
      ctx.fillText("100%", 320, 154);
    });
    const bbMat = new THREE.MeshBasicMaterial({ map: bbTex });
    tower.add(box(9.6, 4.8, 0.4, bbMat, 0, 14.5, 3.45, 0, 0, 0, false));
    g.add(tower);

    // --- Sleek Solar Charging Kiosk (RIGHT Sidewalk) ---
    const kiosk = new THREE.Group();
    kiosk.position.set(4.5, 0, -5.8);
    kiosk.rotation.y = -0.35;
    kiosk.add(box(2.4, 0.25, 2.0, std("#e2e8f0", 0.3, 0.4), 0, 0.12, 0));
    kiosk.add(box(0.32, 4.2, 0.32, std("#cbd5e1", 0.3, 0.5), -0.95, 2.1, -0.6));
    kiosk.add(box(0.32, 4.2, 0.32, std("#cbd5e1", 0.3, 0.5), 0.95, 2.1, -0.6));
    kiosk.add(box(2.6, 0.32, 2.1, std("#f8fafc", 0.3, 0.4), 0, 4.2, 0));
    kiosk.add(box(2.0, 0.22, 0.22, greenGlow, 0, 4.05, 0.95, 0, 0, 0, false));
    // Glowing charging pad beam
    const beamMat = new THREE.MeshBasicMaterial({ color: "#22c55e", transparent: true, opacity: 0.22, side: THREE.DoubleSide });
    const beam = new THREE.Mesh(new THREE.CylinderGeometry(0.9, 1.1, 3.8, 16, 1, true), beamMat);
    beam.position.set(0, 2.1, 0);
    kiosk.add(beam);
    g.add(kiosk);

    // --- Story-Bridge Neon Sign: DEAD ZONE -> Alley Entrance (left sidewalk) ---
    const dzDirTex = makeCanvasTex(384, 112, (ctx, w, h) => {
      ctx.fillStyle = "#180a0e";
      ctx.fillRect(0, 0, w, h);
      ctx.strokeStyle = "#ef4444";
      ctx.lineWidth = 8;
      ctx.strokeRect(8, 8, w - 16, h - 16);
      ctx.fillStyle = "#ff4d4f";
      ctx.font = "900 40px sans-serif";
      ctx.textAlign = "center";
      ctx.fillText("← DEAD ZONE", w / 2, 70);
    });
    g.add(box(0.18, 4.2, 0.18, std("#334155", 0.4, 0.6), -4.6, 2.1, -6.2));
    g.add(box(3.0, 0.9, 0.16, new THREE.MeshBasicMaterial({ map: dzDirTex }), -4.6, 3.85, -6.1, 0, 0.25, 0, false));

    // --- Street Benches & Charging Bollards for lived-in city depth ---
    for (const [bx, bz] of [[-4.8, -1.8], [4.9, -10.5]]) {
      g.add(box(1.1, 0.45, 2.8, std("#334155", 0.6, 0.35), bx, 0.25, bz));
      g.add(box(1.1, 0.08, 2.6, cyanGlow, bx, 0.5, bz, 0, 0, 0, false));
    }
    for (const [px, pz] of [[-4.4, -9.8], [4.4, -1.8]]) {
      g.add(box(0.45, 1.35, 0.45, std("#1e293b", 0.4, 0.5), px, 0.68, pz));
      g.add(box(0.48, 0.2, 0.48, greenGlow, px, 1.28, pz, 0, 0, 0, false));
    }

    // --- Sleek Futuristic Streetlamps ---
    for (const [lx, lz] of [[-5.6, -3.5], [5.6, -12.0], [-5.6, -12.0]]) {
      g.add(box(0.2, 6.2, 0.2, std("#334155", 0.4, 0.6), lx, 3.1, lz));
      const armDir = lx < 0 ? 1 : -1;
      g.add(box(1.5, 0.18, 0.18, std("#334155", 0.4, 0.6), lx + armDir * 0.75, 6.1, lz));
      g.add(box(0.75, 0.14, 0.28, cyanGlow, lx + armDir * 1.1, 5.95, lz, 0, 0, 0, false));
    }

    // Floating city light particles / drones
    const drones: { m: THREE.Mesh; speed: number; baseX: number; baseY: number; baseZ: number }[] = [];
    for (let i = 0; i < 8; i++) {
      const dm = new THREE.Mesh(
        new THREE.BoxGeometry(0.65, 0.24, 0.35),
        i % 2 === 0 ? cyanGlow : amberGlow,
      );
      const bx = (rand() - 0.5) * 18;
      const by = 8.5 + rand() * 8.0;
      const bz = -10 - rand() * 12;
      dm.position.set(bx, by, bz);
      g.add(dm);
      drones.push({ m: dm, speed: (i % 2 === 0 ? 1 : -1) * (0.04 + rand() * 0.04), baseX: bx, baseY: by, baseZ: bz });
    }
    fx.push({
      object: g,
      update: (local: number) => {
        for (const d of drones) {
          d.m.position.x = ((d.baseX + local * d.speed * 4 + 14) % 28) - 14;
          d.m.position.y = d.baseY + Math.sin(local * 0.08 + d.baseZ) * 0.25;
        }
        beamMat.opacity = 0.18 + Math.sin(local * 0.15) * 0.08;
      },
    });
  } else {
    // --- DEAD ZONE DARK ALLEY (3x Drain!) ---
    g.add(box(60, 0.5, 60, roadMat, 0, -0.35, -10, 0, 0, 0, false));

    // Procedural grunge concrete alley wall texture
    const alleyWallTex = makeCanvasTex(256, 256, (ctx, w, h) => {
      ctx.fillStyle = "#2b303a";
      ctx.fillRect(0, 0, w, h);
      for (let y = 0; y < h; y += 32) {
        const off = (y / 32) % 2 === 0 ? 0 : 32;
        for (let x = -32; x < w; x += 64) {
          ctx.fillStyle = (x + y) % 128 === 0 ? "#333945" : "#252932";
          ctx.fillRect(x + off + 2, y + 2, 60, 28);
        }
      }
      // Subtle damp grime streaks
      ctx.fillStyle = "rgba(0,0,0,0.22)";
      ctx.fillRect(40, 0, 28, h);
      ctx.fillRect(180, 0, 34, h);
    }, 2, 2);
    const wallMat = new THREE.MeshStandardMaterial({ map: alleyWallTex, roughness: 0.92, metalness: 0.08 });

    // Flanking tight alley walls
    g.add(box(2.2, 16, 24, wallMat, -5.8, 8, -8, 0, 0, 0, false));
    g.add(box(2.2, 16, 24, wallMat, 5.8, 8, -8, 0, 0, 0, false));
    // Distant city wall / exit
    g.add(box(12, 14, 1.5, wallMat, 0, 7, -19, 0, 0, 0, false));

    // Yellow-black hazard stripe curb along both alley walls!
    const hazardTex = makeCanvasTex(256, 64, (ctx, w, h) => {
      ctx.fillStyle = "#facc15";
      ctx.fillRect(0, 0, w, h);
      ctx.fillStyle = "#18181b";
      for (let x = -64; x < w + 64; x += 48) {
        ctx.beginPath();
        ctx.moveTo(x, 0);
        ctx.lineTo(x + 24, 0);
        ctx.lineTo(x + 48, h);
        ctx.lineTo(x + 24, h);
        ctx.closePath();
        ctx.fill();
      }
    }, 5, 1);
    const hazMat = new THREE.MeshStandardMaterial({ map: hazardTex, roughness: 0.65 });
    g.add(box(0.32, 0.72, 20, hazMat, -4.6, 0.36, -7));
    g.add(box(0.32, 0.72, 20, hazMat, 4.6, 0.36, -7));

    // Glowing red DEAD ZONE neon sign on back-left wall!
    const dzTex = makeCanvasTex(512, 160, (ctx, w, h) => {
      ctx.fillStyle = "#11090c";
      ctx.fillRect(0, 0, w, h);
      ctx.strokeStyle = "#ef4444";
      ctx.lineWidth = 10;
      ctx.strokeRect(10, 10, w - 20, h - 20);
      ctx.fillStyle = "#ff4d4f";
      ctx.font = "900 72px sans-serif";
      ctx.textAlign = "center";
      ctx.fillText("DEAD ZONE", w / 2, 104);
    });
    const dzMat = new THREE.MeshBasicMaterial({ map: dzTex });
    g.add(box(5.4, 1.75, 0.28, dzMat, 0, 7.6, -18.0, 0, 0, 0, false));

    // Red emergency alley siren strip
    const siren = box(9.4, 0.22, 0.22, redGlow, 0, 8.8, -17.8, 0, 0, 0, false);
    g.add(siren);

    // --- Gritty Alley Details: Metal Pipes, Exhaust Vents & Stacked Crates ---
    const pipeMat = std("#475569", 0.45, 0.68);
    for (const sy of [3.2, 5.4]) {
      g.add(box(0.28, 0.28, 18, pipeMat, -4.55, sy, -7.5));
      g.add(box(0.28, 0.28, 18, pipeMat, 4.55, sy, -7.5));
    }
    for (const [cx, cz, cw, ch] of [[-3.8, -4.6, 1.2, 1.0], [-3.6, -5.8, 1.0, 1.5], [3.8, -6.2, 1.3, 1.1]]) {
      g.add(box(cw, ch, cw, std("#3f3a36", 0.85, 0.15), cx, ch / 2, cz));
    }
    // Overhead broken flickering alley lamp
    g.add(box(0.18, 0.6, 0.18, pipeMat, 0, 10.6, -6.5));
    g.add(box(2.2, 0.2, 0.65, std("#1f2937", 0.5, 0.5), 0, 10.25, -6.5));
    g.add(box(1.8, 0.14, 0.45, em("#fca5a5", 1.1), 0, 10.12, -6.5, 0, 0, 0, false));

    // Wet reflective puddles on concrete
    const puddleMat = new THREE.MeshStandardMaterial({ color: "#1c2a3a", roughness: 0.08, metalness: 0.85, transparent: true, opacity: 0.65 });
    for (const [px, pz, pr] of [[-1.6, -1.8, 1.3], [1.8, -4.2, 1.5], [-0.4, -7.5, 1.2]]) {
      const p = new THREE.Mesh(new THREE.CylinderGeometry(pr, pr, 0.04, 18), puddleMat);
      p.position.set(px, -0.07, pz);
      g.add(p);
    }

    // Floating red draining danger sparks
    const sparks: { m: THREE.Mesh; baseY: number; phase: number }[] = [];
    for (let i = 0; i < 14; i++) {
      const sm = new THREE.Mesh(new THREE.BoxGeometry(0.14, 0.14, 0.14), redGlow);
      const by = 1.0 + rand() * 5.8;
      sm.position.set((rand() - 0.5) * 7.8, by, -1.5 - rand() * 10);
      g.add(sm);
      sparks.push({ m: sm, baseY: by, phase: rand() * Math.PI * 2 });
    }

    fx.push({
      object: g,
      update: (local: number) => {
        const pulse = (Math.sin(local * 0.45) + 1) * 0.5;
        redGlow.emissiveIntensity = 0.8 + pulse * 1.4;
        for (const sp of sparks) {
          sp.m.position.y = sp.baseY + Math.sin(local * 0.12 + sp.phase) * 0.4;
        }
      },
    });
  }

  scene.add(g);
  return fx;
}
