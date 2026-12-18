// Custom upgraded 3D set: Sunset Festival Plaza & Giant Carnival Square
// Features patterned sandstone plaza, glowing sunset Ferris wheel silhouette,
// striped festival/bakery stalls, curved paper lantern strings, warm lamps,
// and toggleable giant salsa cup + flowerpot hero props for shrink-town.
import * as THREE from "three";

export interface FestivalPlazaParams {
  showFerris?: boolean;
  showStalls?: boolean;
  showSalsaCup?: boolean;
  showFlowerpot?: boolean;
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

const std = (color: string, roughness = 0.86, metalness = 0.05) =>
  new THREE.MeshStandardMaterial({ color, roughness, metalness });

const emissive = (color: string, intensity = 1.0) =>
  new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: intensity, roughness: 0.35 });

export function buildFestivalPlaza(scene: THREE.Scene, params: FestivalPlazaParams = {}) {
  const g = new THREE.Group();
  const { showFerris = true, showStalls = true, showSalsaCup = false, showFlowerpot = false } = params;

  const stoneA = std("#d9c2a3", 0.9);
  const stoneB = std("#bfa482", 0.92);
  const grass = std("#4a7c45", 0.95);
  const wood = std("#87532e", 0.82);
  const darkIron = std("#262229", 0.55, 0.55);
  const cream = std("#fff2db", 0.84);
  const red = std("#cf3c32", 0.78);
  const teal = std("#189180", 0.78);
  const gold = std("#e8b63f", 0.45, 0.55);
  const lanternWarm = emissive("#ffdf82", 1.05);
  const lanternCoral = emissive("#ff9d6e", 0.95);
  const salsaRed = emissive("#d42c24", 0.35);
  const terra = std("#c45c35", 0.82);
  const soil = std("#3d281a", 0.96);
  const leaf = std("#3d8a3f", 0.85);
  const wireMat = std("#231e26", 0.8);

  // --- Ground Grass Apron + Patterned Sandstone Plaza ---
  g.add(box(90, 0.5, 90, grass, 0, -0.32, -8, 0, 0, 0, false));
  g.add(box(32, 0.24, 30, stoneA, 0, -0.14, -4, 0, 0, 0, false));
  // Checker tiles down center plaza
  for (let ix = -3; ix <= 3; ix++) {
    for (let iz = -4; iz <= 2; iz++) {
      if ((ix + iz) % 2 === 0) {
        g.add(box(3.4, 0.04, 3.4, stoneB, ix * 3.4, -0.01, iz * 3.4 - 1, 0, 0, 0, false));
      }
    }
  }
  // Low stone border curb in back
  g.add(box(32, 0.55, 0.8, stoneB, 0, 0.25, -18.5, 0, 0, 0, true));

  // --- Glowing Sunset Ferris Wheel Silhouette ---
  if (showFerris) {
    const fw = new THREE.Group();
    fw.position.set(0, 12.2, -21.5);
    const wheelR = 9.2;
    const rim = new THREE.Mesh(new THREE.TorusGeometry(wheelR, 0.28, 10, 28), darkIron);
    fw.add(rim);
    const innerRim = new THREE.Mesh(new THREE.TorusGeometry(wheelR * 0.65, 0.16, 8, 24), gold);
    fw.add(innerRim);
    // Hub
    fw.add(cyl(1.1, 1.1, 1.2, 16, gold, 0, 0, 0, Math.PI / 2, 0, 0));
    // Spokes + glowing gondolas
    const spokeCount = 12;
    for (let i = 0; i < spokeCount; i++) {
      const a = (i / spokeCount) * Math.PI * 2;
      const sx = Math.cos(a) * wheelR;
      const sy = Math.sin(a) * wheelR;
      const spoke = box(wheelR * 2, 0.14, 0.14, darkIron, 0, 0, 0, 0, 0, a, false);
      if (i < spokeCount / 2) fw.add(spoke);
      // Passenger gondola lantern
      const mat = i % 2 === 0 ? lanternWarm : lanternCoral;
      fw.add(box(1.15, 1.15, 1.15, mat, sx, sy, 0.35, 0, 0, 0, false));
      fw.add(box(1.3, 0.22, 1.3, red, sx, sy + 0.65, 0.35, 0, 0, 0, false));
    }
    // Support A-frame legs
    fw.add(box(0.65, 15.5, 0.65, darkIron, -4.2, -6.5, -0.8, 0, 0, -0.32, false));
    fw.add(box(0.65, 15.5, 0.65, darkIron, 4.2, -6.5, -0.8, 0, 0, 0.32, false));
    g.add(fw);
  }

  // --- Colorful Striped Carnival Stalls ---
  const addStall = (x: number, z: number, ry: number, stripeA: THREE.Material) => {
    const st = new THREE.Group();
    st.position.set(x, 0, z);
    st.rotation.y = ry;
    // Counter base
    st.add(box(5.6, 2.2, 2.6, wood, 0, 1.1, 0));
    st.add(box(6.0, 0.22, 2.95, cream, 0, 2.28, 0));
    // Corner posts
    st.add(box(0.28, 5.2, 0.28, wood, -2.55, 2.6, -1.05));
    st.add(box(0.28, 5.2, 0.28, wood, 2.55, 2.6, -1.05));
    st.add(box(0.28, 4.8, 0.28, wood, -2.55, 2.4, 1.05));
    st.add(box(0.28, 4.8, 0.28, wood, 2.55, 2.4, 1.05));
    // Striped awning
    for (let i = 0; i < 6; i++) {
      const m = i % 2 === 0 ? stripeA : cream;
      st.add(box(0.98, 0.24, 3.6, m, -2.45 + i * 0.98, 5.0, 0.1, 0.18, 0, 0));
    }
    // Warm hanging bulbs under awning
    for (const bx of [-1.8, 0, 1.8]) {
      st.add(box(0.32, 0.38, 0.32, lanternWarm, bx, 4.4, 1.25, 0, 0, 0, false));
    }
    // Back warm lit board
    st.add(box(5.0, 1.6, 0.18, lanternWarm, 0, 3.3, -1.12, 0, 0, 0, false));
    g.add(st);
  };

  if (showStalls) {
    addStall(-8.6, -6.4, 0.42, red);
    addStall(8.6, -6.4, -0.42, teal);
    addStall(-9.2, -13.2, 0.22, gold);
    addStall(9.2, -13.2, -0.22, red);
  }

  // --- Tall Golden Streetlamps ---
  const addLamp = (x: number, z: number) => {
    g.add(cyl(0.16, 0.24, 7.6, 8, darkIron, x, 3.8, z));
    g.add(cyl(0.42, 0.48, 0.25, 8, darkIron, x, 0.12, z));
    g.add(box(0.75, 0.95, 0.75, lanternWarm, x, 8.0, z, 0, 0, 0, false));
    g.add(box(1.0, 0.2, 1.0, darkIron, x, 8.56, z, 0, 0, 0, false));
  };
  addLamp(-5.8, -1.8);
  addLamp(5.8, -1.8);
  addLamp(-6.4, -10.5);
  addLamp(6.4, -10.5);

  // --- Curved Paper Lantern Strings Overhead ---
  const addString = (z: number, yMid: number, yEnd: number) => {
    const pts: THREE.Vector3[] = [];
    for (let i = 0; i <= 10; i++) {
      const t = i / 10;
      const x = -8.5 + t * 17.0;
      const sag = Math.sin(t * Math.PI) * (yEnd - yMid);
      pts.push(new THREE.Vector3(x, yEnd - sag, z));
    }
    const curve = new THREE.CatmullRomCurve3(pts);
    const tube = new THREE.Mesh(new THREE.TubeGeometry(curve, 20, 0.04, 6, false), wireMat);
    g.add(tube);
    for (let i = 1; i <= 7; i++) {
      const p = curve.getPoint(i / 8);
      const lMat = i % 2 === 0 ? lanternCoral : lanternWarm;
      g.add(box(0.62, 0.78, 0.62, lMat, p.x, p.y - 0.42, p.z, 0, 0, 0, false));
      g.add(box(0.42, 0.1, 0.42, darkIron, p.x, p.y - 0.84, p.z, 0, 0, 0, false));
    }
  };
  addString(-3.2, 6.9, 8.2);
  addString(-8.5, 7.6, 8.9);

  // --- Hero Prop 1: Giant Cup of Salsa (Climax!) ---
  if (showSalsaCup) {
    const sc = new THREE.Group();
    sc.position.set(2.4, 0, -2.5);
    sc.add(cyl(1.45, 1.15, 2.0, 20, cream, 0, 1.0, 0));
    sc.add(cyl(1.38, 1.38, 0.18, 20, salsaRed, 0, 1.92, 0, 0, 0, 0, false));
    // Red stripe around cup
    sc.add(cyl(1.36, 1.28, 0.45, 20, red, 0, 1.15, 0));
    // Giant tortilla chip sticking out
    sc.add(box(1.1, 1.5, 0.12, gold, 0.55, 2.35, 0.15, 0.15, 0.3, -0.35));
    g.add(sc);
  }

  // --- Hero Prop 2: Cozy Giant Terracotta Flowerpot (Ending!) ---
  if (showFlowerpot) {
    const fp = new THREE.Group();
    fp.position.set(0, 0, -2.2);
    fp.add(cyl(2.4, 1.65, 2.6, 20, terra, 0, 1.3, 0));
    fp.add(cyl(2.65, 2.45, 0.55, 20, terra, 0, 2.65, 0));
    fp.add(cyl(2.25, 2.25, 0.25, 20, soil, 0, 2.75, 0, 0, 0, 0, false));
    // Cute leafy stems rising behind tiny Bruno
    for (const [lx, lz, rz] of [[-1.3, -0.8, 0.35], [1.3, -0.9, -0.35], [-0.4, -1.2, 0.12]]) {
      fp.add(box(0.55, 2.2, 0.16, leaf, lx, 3.6, lz, -0.2, 0, rz));
    }
    // Tiny cute awning on the rim so it looks like a miniature bakery!
    fp.add(box(2.6, 0.18, 1.1, red, 0, 5.15, -0.45, 0.22, 0, 0));
    fp.add(box(0.14, 2.4, 0.14, wood, -1.15, 3.95, -0.45));
    fp.add(box(0.14, 2.4, 0.14, wood, 1.15, 3.95, -0.45));
    g.add(fp);
  }

  scene.add(g);
}
