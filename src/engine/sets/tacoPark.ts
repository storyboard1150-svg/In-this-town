// Custom upgraded 3D set: Cinematic Town Park Taco Eating Contest Plaza
// Built to match the showcase_upgrade / blue-hair movie standard:
// layered cozy town houses with glowing windows, distant mountain peaks,
// stylized conifer pine trees, curved catenary wire with warm glowing paper lanterns,
// wooden plank/cobblestone festival deck, long checkered picnic tables with tacos/salsa/lemonade,
// tall town clock tower, park restroom building, colorful taco truck & vintage streetlamps.
import * as THREE from "three";

export interface TacoParkParams {
  showTruck?: boolean;
  showRestroom?: boolean;
  showTables?: boolean;
  showClockTower?: boolean;
  clockHour?: number;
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

const cone = (r: number, h: number, seg: number, mat: THREE.Material, x = 0, y = 0, z = 0, ry = 0, cast = true) => {
  const m = new THREE.Mesh(new THREE.ConeGeometry(r, h, seg), mat);
  m.position.set(x, y, z);
  m.rotation.y = ry;
  m.castShadow = cast;
  m.receiveShadow = true;
  return m;
};

const std = (color: string, roughness = 0.78, metalness = 0.05) =>
  new THREE.MeshStandardMaterial({ color, roughness, metalness });

const emissive = (color: string, intensity = 0.9) =>
  new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: intensity, roughness: 0.35 });

function addLanternString(g: THREE.Group, p0: [number, number, number], p1: [number, number, number], sag: number, count: number) {
  const v0 = new THREE.Vector3(...p0);
  const v1 = new THREE.Vector3(...p1);
  const mid = v0.clone().lerp(v1, 0.5);
  mid.y -= sag;
  const curve = new THREE.QuadraticBezierCurve3(v0, mid, v1);
  const wireMat = std("#1f232b", 0.7, 0.3);
  g.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 24, 0.045, 6, false), wireMat));

  const colors = [
    emissive("#ff9e6e", 1.0),
    emissive("#ffd97d", 1.05),
    emissive("#ffb27a", 1.0),
    emissive("#ffe59e", 1.0),
  ];
  for (let i = 1; i <= count; i++) {
    const t = i / (count + 1);
    const pt = curve.getPoint(t);
    const cap = cyl(0.24, 0.24, 0.1, 10, wireMat, pt.x, pt.y - 0.12, pt.z, 0, 0, 0, false);
    const bulb = cyl(0.28, 0.28, 0.56, 12, colors[i % colors.length], pt.x, pt.y - 0.42, pt.z, 0, 0, 0, false);
    const bot = cyl(0.2, 0.2, 0.08, 10, wireMat, pt.x, pt.y - 0.72, pt.z, 0, 0, 0, false);
    g.add(cap, bulb, bot);
  }
}

function addPineTree(g: THREE.Group, x: number, z: number, sc = 1.0) {
  const trunkMat = std("#543822", 0.9);
  const leafDark = std("#2e6132", 0.88);
  const leafMid = std("#3d783d", 0.88);
  const leafTop = std("#4d8c46", 0.88);
  g.add(cyl(0.32 * sc, 0.48 * sc, 3.0 * sc, 8, trunkMat, x, 1.5 * sc, z));
  g.add(cone(2.3 * sc, 3.4 * sc, 8, leafDark, x, 3.8 * sc, z, 0.2));
  g.add(cone(1.85 * sc, 3.0 * sc, 8, leafMid, x, 5.5 * sc, z, 0.5));
  g.add(cone(1.35 * sc, 2.5 * sc, 8, leafTop, x, 7.0 * sc, z, 0.8));
}

function addTownHouse(g: THREE.Group, x: number, z: number, w: number, h: number, d: number, wallCol: string, roofCol: string, ry = 0) {
  const hGroup = new THREE.Group();
  hGroup.position.set(x, 0, z);
  hGroup.rotation.y = ry;
  const wallMat = std(wallCol, 0.86);
  const roofMat = std(roofCol, 0.8);
  const trimMat = std("#3d312a", 0.85);
  const winGlow = emissive("#ffebb0", 0.85);
  hGroup.add(box(w, h, d, wallMat, 0, h / 2, 0));
  hGroup.add(cone(w * 0.78, h * 0.42, 4, roofMat, 0, h + h * 0.2, 0, Math.PI / 4));
  // Chimney
  hGroup.add(box(0.85, 2.2, 0.85, std("#5c483d", 0.85), w * 0.28, h + 1.1, -d * 0.15));
  // Glowing windows (2 rows)
  const rows = h > 9 ? [3.6, 7.4] : [4.0];
  for (const wy of rows) {
    for (const wx of [-w * 0.24, w * 0.24]) {
      hGroup.add(box(1.45, 1.85, 0.16, trimMat, wx, wy, d / 2 + 0.02, 0, 0, 0, false));
      hGroup.add(box(1.2, 1.6, 0.2, winGlow, wx, wy, d / 2 + 0.05, 0, 0, 0, false));
    }
  }
  g.add(hGroup);
}

export function buildTacoPark(scene: THREE.Scene, params: TacoParkParams = {}) {
  const g = new THREE.Group();
  const { showTruck = true, showRestroom = true, showTables = true, showClockTower = true, clockHour = 10.92 } = params;

  const grassA = std("#49753d", 0.92);
  const deckA = std("#9e5d34", 0.76);
  const deckB = std("#8c512c", 0.78);
  const wood = std("#7a4f2d", 0.8);
  const woodDark = std("#452b17", 0.85);
  const brick = std("#9c493a", 0.86);
  const cream = std("#ebd9c0", 0.86);
  const roofSlate = std("#343e4f", 0.8);
  const tacoShell = std("#e3b046", 0.72);
  const salsaRed = std("#c92c22", 0.42);
  const lettuceGreen = std("#45a13d", 0.7);
  const lemonadeYellow = emissive("#ffdf63", 0.5);
  const clothRed = std("#b83737", 0.84);
  const clothWhite = std("#f2eadc", 0.84);
  const truckTeal = std("#268280", 0.5);
  const doorBlue = std("#2b5e94", 0.65);
  const iron = std("#252a33", 0.42, 0.65);
  const lampGlow = emissive("#ffdd8f", 1.1);

  // --- Rich Warm Wooden Festival Deck Foreground + Lush Park Lawn ---
  g.add(box(110, 0.6, 110, grassA, 0, -0.35, -14, 0, 0, 0, false));
  // Foreground planked festival plaza (like showcase_upgrade!)
  for (let i = -14; i <= 14; i++) {
    g.add(box(24, 0.12, 0.95, i % 2 === 0 ? deckA : deckB, 0, -0.02, -5.5 + i * 1.0, 0, 0, 0, false));
  }
  // Low wooden/iron railing framing midground edge
  g.add(box(26, 0.2, 0.24, woodDark, 0, 1.9, -12.6));
  for (let rx = -12; rx <= 12; rx += 3) {
    g.add(box(0.28, 2.1, 0.28, iron, rx, 1.05, -12.6));
    g.add(box(0.42, 0.18, 0.42, std("#b08646", 0.5, 0.4), rx, 2.12, -12.6));
  }

  // --- Distant Mountain Silhouettes (fills the horizon richly!) ---
  const mtnA = std("#6b626e", 0.95);
  const mtnB = std("#585061", 0.95);
  g.add(cone(15, 22, 4, mtnA, -18, 9.5, -42, 0.3, false));
  g.add(cone(18, 25, 4, mtnB, 14, 10.5, -44, 0.7, false));
  g.add(cone(13, 18, 4, mtnA, -2, 8.0, -45, 0.5, false));

  // --- Cozy Two-Story Town Houses Flanking the Clock Tower ---
  addTownHouse(g, -11.5, -24.5, 8.5, 11.5, 7.2, "#c9b396", "#333945", 0.12);
  addTownHouse(g, 11.5, -24.0, 8.8, 12.2, 7.4, "#d4c1a7", "#a63d33", -0.1);
  addTownHouse(g, -20.5, -18.5, 7.6, 10.0, 6.8, "#b8a084", "#9e3b32", 0.3);
  addTownHouse(g, 20.5, -18.0, 7.8, 10.5, 6.8, "#c7b296", "#2f3d4f", -0.28);

  // --- Tall Town Clock Tower (center background) ---
  if (showClockTower) {
    g.add(box(5.8, 17.5, 5.8, brick, 0, 8.75, -22.5));
    g.add(box(6.3, 1.0, 6.3, cream, 0, 11.4, -22.5));
    g.add(box(6.3, 1.0, 6.3, cream, 0, 17.2, -22.5));
    g.add(cyl(0.25, 4.6, 5.4, 4, roofSlate, 0, 20.2, -22.5, 0, Math.PI / 4, 0));
    g.add(cyl(2.2, 2.2, 0.38, 24, woodDark, 0, 14.3, -19.55, Math.PI / 2, 0, 0));
    g.add(cyl(1.92, 1.92, 0.42, 24, emissive("#fff5dc", 0.42), 0, 14.3, -19.5, Math.PI / 2, 0, 0, false));
    for (let h = 0; h < 12; h++) {
      const a = (h / 12) * Math.PI * 2;
      g.add(box(0.14, 0.32, 0.08, std("#1b1e24", 0.7), Math.sin(a) * 1.52, 14.3 + Math.cos(a) * 1.52, -19.26, 0, 0, -a, false));
    }
    const hHand = new THREE.Group();
    hHand.position.set(0, 14.3, -19.21);
    hHand.rotation.z = -(clockHour / 12) * Math.PI * 2;
    hHand.add(box(0.2, 1.05, 0.08, std("#1a1c22", 0.6), 0, 0.45, 0, 0, 0, 0, false));
    g.add(hHand);
    const mHand = new THREE.Group();
    mHand.position.set(0, 14.3, -19.17);
    mHand.rotation.z = ((1 - (clockHour % 1)) * 2 * Math.PI) * (clockHour % 1 === 0 ? 0 : 1);
    mHand.add(box(0.14, 1.48, 0.08, std("#c42d2d", 0.6), 0, 0.68, 0, 0, 0, 0, false));
    g.add(mHand);
    g.add(cyl(0.16, 0.16, 0.14, 10, iron, 0, 14.3, -19.14, Math.PI / 2, 0, 0, false));
    g.add(box(2.2, 3.6, 0.4, woodDark, 0, 1.8, -19.55));
  }

  // --- Park Restroom Building (right side) ---
  if (showRestroom) {
    g.add(box(6.4, 5.2, 5.2, cream, 10.2, 2.6, -9.2));
    g.add(box(7.1, 0.75, 5.9, roofSlate, 10.2, 5.55, -9.2));
    g.add(box(5.2, 0.55, 5.0, roofSlate, 10.2, 6.15, -9.2));
    g.add(box(2.4, 4.0, 0.3, woodDark, 9.2, 2.0, -6.58));
    g.add(box(2.05, 3.7, 0.34, doorBlue, 9.2, 1.88, -6.55));
    g.add(box(0.16, 0.16, 0.22, std("#e6c25b", 0.3, 0.8), 8.45, 1.85, -6.32));
    g.add(box(2.6, 0.85, 0.18, emissive("#dcefff", 0.75), 9.2, 4.55, -6.45, 0, 0, 0, false));
    g.add(box(0.42, 0.42, 0.2, doorBlue, 8.65, 4.55, -6.42));
    g.add(box(0.42, 0.42, 0.2, std("#c94664", 0.6), 9.75, 4.55, -6.42));
  }

  // --- Colorful Taco Truck (left side) ---
  if (showTruck) {
    const tx = -9.6;
    const tz = -8.4;
    g.add(box(6.2, 4.4, 3.2, truckTeal, tx, 2.7, tz));
    g.add(box(6.35, 0.85, 3.3, std("#ebad38", 0.55), tx, 1.2, tz));
    g.add(box(3.4, 1.65, 0.2, emissive("#ffe2a8", 0.65), tx + 0.3, 3.05, tz + 1.56, 0, 0, 0, false));
    g.add(box(3.6, 0.18, 0.75, clothWhite, tx + 0.3, 2.18, tz + 1.82));
    for (let i = 0; i < 6; i++) {
      g.add(box(0.62, 0.14, 1.2, i % 2 === 0 ? clothRed : clothWhite, tx - 1.25 + i * 0.62, 3.95, tz + 2.0, 0.35, 0, 0));
    }
    g.add(cyl(0.65, 0.65, 0.45, 16, std("#1b1e24", 0.9), tx - 1.9, 0.65, tz + 1.48, Math.PI / 2, 0, 0));
    g.add(cyl(0.65, 0.65, 0.45, 16, std("#1b1e24", 0.9), tx + 1.9, 0.65, tz + 1.48, Math.PI / 2, 0, 0));
    g.add(cyl(0.32, 0.32, 0.48, 12, std("#cfd6de", 0.3, 0.8), tx - 1.9, 0.65, tz + 1.48, Math.PI / 2, 0, 0));
    g.add(cyl(0.32, 0.32, 0.48, 12, std("#cfd6de", 0.3, 0.8), tx + 1.9, 0.65, tz + 1.48, Math.PI / 2, 0, 0));
    g.add(box(2.6, 1.1, 0.25, tacoShell, tx, 5.45, tz + 0.8));
    g.add(box(2.3, 0.28, 0.28, lettuceGreen, tx, 5.75, tz + 0.8));
    g.add(box(2.3, 0.24, 0.28, salsaRed, tx, 5.5, tz + 0.8));
  }

  // --- Long Picnic Tables with Checkered Cloths, Tacos, Salsa & Lemonade Jugs ---
  if (showTables) {
    const tableSpots: [number, number][] = [
      [-3.1, -5.2],
      [3.1, -5.2],
    ];
    for (const [px, pz] of tableSpots) {
      g.add(box(4.6, 0.22, 1.8, wood, px, 1.95, pz));
      g.add(box(4.6, 0.16, 0.65, wood, px, 1.1, pz + 1.38));
      g.add(box(4.6, 0.16, 0.65, wood, px, 1.1, pz - 1.38));
      for (let i = -3; i <= 3; i++) {
        g.add(box(0.62, 0.04, 1.86, Math.abs(i) % 2 === 0 ? clothRed : clothWhite, px + i * 0.62, 2.08, pz));
      }
      for (const lx of [-1.85, 1.85]) {
        g.add(box(0.18, 1.95, 0.18, woodDark, px + lx, 0.98, pz + 0.68));
        g.add(box(0.18, 1.95, 0.18, woodDark, px + lx, 0.98, pz - 0.68));
        g.add(box(0.16, 0.16, 2.9, woodDark, px + lx, 0.65, pz));
      }
      g.add(box(1.5, 0.08, 0.9, std("#d9dfe6", 0.3, 0.7), px - 1.1, 2.13, pz));
      for (const ox of [-1.45, -1.1, -0.75]) {
        g.add(box(0.24, 0.42, 0.65, tacoShell, px + ox, 2.34, pz, 0, 0.15, 0));
        g.add(box(0.16, 0.18, 0.62, lettuceGreen, px + ox, 2.52, pz, 0, 0.15, 0));
        g.add(box(0.14, 0.12, 0.6, salsaRed, px + ox, 2.48, pz, 0, 0.15, 0));
      }
      g.add(cyl(0.46, 0.3, 0.38, 12, std("#2b323b", 0.6), px + 0.25, 2.28, pz + 0.15));
      g.add(cyl(0.4, 0.4, 0.08, 12, salsaRed, px + 0.25, 2.46, pz + 0.15));
      g.add(cyl(0.38, 0.42, 1.05, 14, lemonadeYellow, px + 1.45, 2.6, pz - 0.1, 0, 0, 0, false));
      g.add(cyl(0.4, 0.4, 0.12, 14, std("#d4dde6", 0.2, 0.6), px + 1.45, 3.16, pz - 0.1));
    }
  }

  // --- Stylized Conifer Pine Trees (matches showcase_upgrade!) ---
  const pines: [number, number, number][] = [
    [-7.8, -14.8, 1.1],
    [-4.2, -16.2, 0.95],
    [4.4, -16.4, 1.0],
    [8.2, -15.0, 1.15],
    [-14.8, -13.0, 1.25],
    [14.8, -13.0, 1.2],
    [-13.8, -3.0, 1.1],
    [14.2, -2.5, 1.1],
  ];
  for (const [px, pz, sc] of pines) {
    addPineTree(g, px, pz, sc);
  }

  // --- Vintage Lamp Posts ---
  for (const [lx, lz] of [[-6.8, -5.8], [6.8, -5.8], [-6.8, -12.4], [6.8, -12.4]]) {
    g.add(cyl(0.11, 0.18, 7.6, 8, iron, lx, 3.8, lz));
    g.add(box(0.62, 0.85, 0.62, lampGlow, lx, 7.9, lz, 0, 0, 0, false));
    g.add(cyl(0.1, 0.58, 0.48, 4, iron, lx, 8.5, lz, 0, Math.PI / 4, 0));
  }

  // --- Curved Paper Lantern Strings arcing cleanly ABOVE characters' heads! ---
  addLanternString(g, [-6.8, 7.6, -5.8], [6.8, 7.6, -5.8], 1.15, 5);
  addLanternString(g, [-6.8, 7.6, -12.4], [6.8, 7.6, -12.4], 1.25, 5);

  scene.add(g);
}
