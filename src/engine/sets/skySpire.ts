// Custom upgraded 3D set: Sky-High Sunset Lantern Race & Cloud Spire
// Built for maximum warm golden-hour visual impact:
// layered puffy sunset clouds, glowing drifting paper lanterns,
// tall golden-capped finish spire with crimson finish ribbon,
// and cushioned rooftops peeking below the cloud deck.
import * as THREE from "three";

export interface SkySpireParams {
  showRibbon?: boolean;
  showRoofs?: boolean;
}

const box = (w: number, h: number, d: number, mat: THREE.Material, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0, cast = true) => {
  const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat);
  m.position.set(x, y, z);
  m.rotation.set(rx, ry, rz);
  m.castShadow = cast;
  m.receiveShadow = true;
  return m;
};

const cyl = (rt: number, rb: number, h: number, seg: number, mat: THREE.Material, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0, cast = true) => {
  const m = new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, seg), mat);
  m.position.set(x, y, z);
  m.rotation.set(rx, ry, rz);
  m.castShadow = cast;
  m.receiveShadow = true;
  return m;
};

const sph = (r: number, seg: number, mat: THREE.Material, x = 0, y = 0, z = 0, cast = false) => {
  const m = new THREE.Mesh(new THREE.SphereGeometry(r, seg, seg), mat);
  m.position.set(x, y, z);
  m.castShadow = cast;
  m.receiveShadow = true;
  return m;
};

const std = (color: string, roughness = 0.85, metalness = 0.05) =>
  new THREE.MeshStandardMaterial({ color, roughness, metalness });

const emissive = (color: string, intensity = 0.95) =>
  new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: intensity, roughness: 0.35 });

export function buildSkySpire(scene: THREE.Scene, params: SkySpireParams = {}) {
  const g = new THREE.Group();
  const { showRibbon = true, showRoofs = true } = params;

  const cloudCream = std("#ffe8d6", 0.95);
  const cloudPeach = std("#f5be9f", 0.95);
  const cloudLav = std("#c4a6bd", 0.95);
  const spireStone = std("#e8d5bd", 0.84);
  const spireGold = std("#e8b63f", 0.38, 0.65);
  const ribbonRed = emissive("#e03838", 0.65);
  const lanternGold = emissive("#ffdf7a", 1.05);
  const lanternPeach = emissive("#ff9d6b", 1.0);
  const wireMat = std("#262229", 0.8);
  const deckWood = std("#a6673d", 0.78);

  // --- Cloud Deck Floor under Characters (so actors stand cleanly above clouds!) ---
  g.add(box(24, 0.8, 18, cloudCream, 0, -0.45, -3, 0, 0, 0, false));
  // Subtle wooden launch/sky platform plank accents
  for (let i = -4; i <= 4; i++) {
    g.add(box(12, 0.12, 0.92, deckWood, 0, -0.02, -3.5 + i * 1.0, 0, 0, 0, false));
  }

  // --- Layered Puffy Sunset Cloud Banks Framing the Sky ---
  const clouds: [number, number, number, number, THREE.Material][] = [
    [-10, -1.2, -10, 4.4, cloudPeach],
    [-5.5, -1.6, -13, 3.8, cloudCream],
    [6.5, -1.5, -12, 4.2, cloudPeach],
    [11, -1.0, -9, 4.5, cloudCream],
    [-14, 1.8, -20, 5.8, cloudLav],
    [14, 2.2, -22, 6.2, cloudLav],
    [-2, -2.5, -26, 7.2, cloudPeach],
    [4, -2.2, -28, 6.5, cloudCream],
    [-8, 9.2, -24, 4.6, cloudCream],
    [9, 10.0, -26, 4.9, cloudPeach],
  ];
  for (const [cx, cy, cz, r, mat] of clouds) {
    g.add(sph(r, 12, mat, cx, cy, cz));
  }

  // --- Tall Golden Sunset Spire & Finish Ribbon ---
  g.add(cyl(0.8, 1.6, 15.0, 8, spireStone, -6.2, 6.8, -10.5));
  g.add(cyl(0.8, 1.6, 15.0, 8, spireStone, 6.2, 6.8, -10.5));
  g.add(cyl(0.18, 1.65, 3.8, 8, spireGold, -6.2, 16.0, -10.5));
  g.add(cyl(0.18, 1.65, 3.8, 8, spireGold, 6.2, 16.0, -10.5));
  if (showRibbon) {
    g.add(box(12.2, 0.72, 0.16, ribbonRed, 0, 7.6, -10.5, 0, 0, 0, false));
    g.add(box(12.2, 0.18, 0.18, spireGold, 0, 8.05, -10.5, 0, 0, 0, false));
    g.add(box(12.2, 0.18, 0.18, spireGold, 0, 7.15, -10.5, 0, 0, 0, false));
  }

  // --- Glowing Floating Sky Lanterns Drifting Everywhere ---
  const lanterns: [number, number, number, number][] = [
    [-4.2, 6.8, -6.0, 0],
    [4.4, 7.6, -6.5, 1],
    [-1.8, 8.8, -8.5, 0],
    [2.1, 6.4, -7.2, 1],
    [-7.5, 9.6, -14.0, 1],
    [7.2, 8.9, -13.5, 0],
    [0.0, 10.6, -16.0, 1],
    [-4.5, 11.4, -18.0, 0],
    [4.8, 11.8, -18.5, 1],
  ];
  for (const [lx, ly, lz, kind] of lanterns) {
    g.add(cyl(0.28, 0.28, 0.12, 10, wireMat, lx, ly + 0.42, lz, 0, 0, 0, false));
    g.add(cyl(0.36, 0.34, 0.72, 12, kind === 0 ? lanternGold : lanternPeach, lx, ly, lz, 0, 0, 0, false));
    g.add(cyl(0.22, 0.22, 0.1, 10, wireMat, lx, ly - 0.42, lz, 0, 0, 0, false));
  }

  // --- Cushioned Rooftops Peeking Below ---
  if (showRoofs) {
    for (const [rx, rz, col] of [[-11, -18, "#d95b43"], [11, -19, "#3d6b99"], [0, -21, "#e6a83a"]] as [number, number, string][]) {
      g.add(box(5.6, 1.4, 5.6, std(col, 0.9), rx, -1.6, rz));
    }
  }

  scene.add(g);
}
