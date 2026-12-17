// Custom upgraded 3D set: Golden-Hour Town Street inspired by @whatifstoriess + showcase_upgrade
// Features long asphalt road with lane stripes, raised sidewalks, parked colorful cars & taxi,
// two-story townhouses + corner shop with striped awning & glowing windows, streetlamps,
// curved paper lantern strings, red fire hydrant, park bench, pine trees & distant mountains.
import * as THREE from "three";

export interface HussStreetParams {
  showBench?: boolean;
  showTaxi?: boolean;
  showCars?: boolean;
  showLanterns?: boolean;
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

function addCar(g: THREE.Group, x: number, z: number, color: string, isTaxi = false, ry = 0) {
  const car = new THREE.Group();
  car.position.set(x, 0, z);
  car.rotation.y = ry;
  const body = std(color, 0.42, 0.25);
  const glass = std("#9cc2e3", 0.15, 0.6);
  const tire = std("#1a1d24", 0.9);
  const rim = std("#cfd6de", 0.3, 0.8);
  const head = emissive("#fff0ba", 1.0);
  const tail = emissive("#ff4d4d", 0.9);

  car.add(box(2.2, 0.95, 4.4, body, 0, 0.82, 0));
  car.add(box(1.9, 0.78, 2.35, body, 0, 1.62, -0.2));
  car.add(box(1.94, 0.56, 2.1, glass, 0, 1.62, -0.2, 0, 0, 0, false));
  // Wheels
  for (const wx of [-1.05, 1.05]) {
    for (const wz of [-1.35, 1.35]) {
      car.add(cyl(0.45, 0.45, 0.32, 12, tire, wx, 0.45, wz, 0, 0, Math.PI / 2));
      car.add(cyl(0.22, 0.22, 0.34, 10, rim, wx, 0.45, wz, 0, 0, Math.PI / 2));
    }
  }
  // Headlights & taillights
  for (const lx of [-0.7, 0.7]) {
    car.add(box(0.45, 0.24, 0.1, head, lx, 0.88, 2.22, 0, 0, 0, false));
    car.add(box(0.45, 0.24, 0.1, tail, lx, 0.88, -2.22, 0, 0, 0, false));
  }
  if (isTaxi) {
    car.add(box(0.95, 0.36, 0.45, emissive("#fff4c4", 0.85), 0, 2.18, -0.2, 0, 0, 0, false));
    car.add(box(2.24, 0.16, 4.42, std("#22262e", 0.6), 0, 0.7, 0));
  }
  g.add(car);
}

function addPine(g: THREE.Group, x: number, z: number, sc = 1.0) {
  g.add(cyl(0.3 * sc, 0.46 * sc, 3.0 * sc, 8, std("#543822", 0.9), x, 1.5 * sc, z));
  g.add(cone(2.1 * sc, 3.2 * sc, 8, std("#2e6132", 0.88), x, 3.7 * sc, z, 0.2));
  g.add(cone(1.65 * sc, 2.8 * sc, 8, std("#3d783d", 0.88), x, 5.3 * sc, z, 0.5));
  g.add(cone(1.2 * sc, 2.2 * sc, 8, std("#4d8c46", 0.88), x, 6.7 * sc, z, 0.8));
}

function addHouse(g: THREE.Group, x: number, z: number, w: number, h: number, d: number, wallCol: string, roofCol: string, ry = 0, awning = false) {
  const hg = new THREE.Group();
  hg.position.set(x, 0, z);
  hg.rotation.y = ry;
  hg.add(box(w, h, d, std(wallCol, 0.85), 0, h / 2, 0));
  hg.add(cone(w * 0.76, h * 0.4, 4, std(roofCol, 0.8), 0, h + h * 0.19, 0, Math.PI / 4));
  const winGlow = emissive("#ffebb0", 0.85);
  const frame = std("#3b2f28", 0.85);
  for (const wy of h > 9 ? [3.6, 7.2] : [3.8]) {
    for (const wx of [-w * 0.25, w * 0.25]) {
      hg.add(box(1.45, 1.8, 0.16, frame, wx, wy, d / 2 + 0.02, 0, 0, 0, false));
      hg.add(box(1.2, 1.55, 0.2, winGlow, wx, wy, d / 2 + 0.05, 0, 0, 0, false));
    }
  }
  if (awning) {
    for (let i = -3; i <= 3; i++) {
      hg.add(box(0.85, 0.16, 1.35, std(Math.abs(i) % 2 === 0 ? "#c43838" : "#f5efe6", 0.7), i * 0.85, 3.25, d / 2 + 0.65, 0.35, 0, 0));
    }
  }
  g.add(hg);
}

export function buildHussStreet(scene: THREE.Scene, params: HussStreetParams = {}) {
  const g = new THREE.Group();
  const { showBench = true, showTaxi = true, showCars = true, showLanterns = true } = params;

  const grass = std("#49753d", 0.92);
  const road = std("#363b45", 0.88);
  const sidewalk = std("#c4bdb0", 0.84);
  const stripe = std("#ebbd38", 0.75);
  const iron = std("#222730", 0.45, 0.65);
  const lampGlow = emissive("#ffdd8f", 1.1);
  const wood = std("#7a4f2d", 0.8);

  // Ground + long vertical road corridor (parallax depth!)
  g.add(box(120, 0.5, 120, grass, 0, -0.32, -16, 0, 0, 0, false));
  g.add(box(12.2, 0.12, 85, road, 0, -0.02, -20, 0, 0, 0, false));
  g.add(box(5.2, 0.24, 85, sidewalk, -8.5, 0.04, -20, 0, 0, 0, false));
  g.add(box(5.2, 0.24, 85, sidewalk, 8.5, 0.04, -20, 0, 0, 0, false));
  // Dashed yellow center lane lines
  for (let z = 12; z >= -52; z -= 4.2) {
    g.add(box(0.28, 0.06, 2.2, stripe, 0, 0.03, z, 0, 0, 0, false));
  }

  // Distant mountain horizon
  g.add(cone(18, 26, 4, std("#695f6e", 0.95), -20, 11, -56, 0.4, false));
  g.add(cone(20, 28, 4, std("#564e5f", 0.95), 18, 12, -58, 0.7, false));
  g.add(cone(15, 22, 4, std("#695f6e", 0.95), 0, 9, -60, 0.2, false));

  // Houses & corner shops lining BOTH sides of the boulevard!
  const houseSpecs: [number, number, number, number, number, string, string, number, boolean][] = [
    [-15.2, -6.5, 8.6, 11.2, 7.6, "#d4c0a5", "#a83c32", Math.PI / 2, true],
    [15.2, -6.5, 8.6, 11.8, 7.6, "#c7b69d", "#2f3d52", -Math.PI / 2, true],
    [-15.4, -18.5, 8.8, 10.6, 7.8, "#b8a894", "#3d4a5c", Math.PI / 2, false],
    [15.4, -18.5, 8.8, 12.2, 7.8, "#d9c2a0", "#a63d33", -Math.PI / 2, false],
    [-15.6, -31.0, 9.0, 11.4, 8.0, "#cfc0ab", "#42634e", Math.PI / 2, false],
    [15.6, -31.0, 9.0, 10.8, 8.0, "#c4b099", "#343e4f", -Math.PI / 2, false],
  ];
  for (const spec of houseSpecs) addHouse(g, ...spec);

  // Stylized pine trees flanking street
  for (const [px, pz, sc] of [[-10.2, -12.5, 1.0], [10.2, -12.5, 1.05], [-10.2, -24.5, 1.15], [10.2, -24.5, 1.1], [-10.4, 0.5, 0.95]]) {
    addPine(g, px, pz, sc);
  }

  // Vintage streetlamps + curved warm lantern strings high overhead
  for (const lz of [-2.5, -13.5, -24.5]) {
    for (const lx of [-6.4, 6.4]) {
      g.add(cyl(0.11, 0.17, 7.4, 8, iron, lx, 3.7, lz));
      g.add(box(0.58, 0.78, 0.58, lampGlow, lx, 7.65, lz, 0, 0, 0, false));
      g.add(cyl(0.1, 0.55, 0.45, 4, iron, lx, 8.22, lz, 0, Math.PI / 4, 0));
    }
    if (showLanterns) {
      const curve = new THREE.QuadraticBezierCurve3(new THREE.Vector3(-6.4, 7.3, lz), new THREE.Vector3(0, 6.2, lz), new THREE.Vector3(6.4, 7.3, lz));
      g.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 20, 0.04, 6, false), iron));
      for (let i = 1; i <= 4; i++) {
        const pt = curve.getPoint(i / 5);
        g.add(cyl(0.24, 0.24, 0.5, 10, i % 2 === 0 ? emissive("#ffd97d", 1.0) : emissive("#ff9e6e", 0.95), pt.x, pt.y - 0.35, pt.z, 0, 0, 0, false));
      }
    }
  }

  // Colorful Traffic Cars & Bright Yellow Taxi!
  if (showTaxi) {
    addCar(g, -2.8, -5.2, "#ebb828", true, 0);
  }
  if (showCars) {
    addCar(g, 2.8, -11.5, "#2b63c4", false, Math.PI);
    addCar(g, -2.8, -18.2, "#c93b32", false, 0);
    addCar(g, 2.8, -24.8, "#339482", false, Math.PI);
    addCar(g, -2.8, -32.0, "#de7b2a", false, 0);
  }

  // Red fire hydrant on right curb
  g.add(cyl(0.22, 0.26, 0.95, 10, std("#c9322c", 0.5), 6.2, 0.62, -4.2));
  g.add(cyl(0.28, 0.28, 0.18, 10, std("#c9322c", 0.5), 6.2, 1.05, -4.2));

  // Park Bench on right sidewalk (for Rick sliding backwards!)
  if (showBench) {
    g.add(box(1.3, 0.18, 3.2, wood, 7.8, 0.95, -5.6));
    g.add(box(0.18, 1.0, 3.2, wood, 8.38, 1.48, -5.6));
    for (const bz of [-6.9, -4.3]) {
      g.add(box(1.2, 0.85, 0.16, iron, 7.8, 0.45, bz));
    }
  }

  scene.add(g);
}
