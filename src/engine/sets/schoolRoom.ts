// Custom upgraded 3D set: Cozy Cinematic Sunlit School Classroom & Hallway Restroom
// Built to match the showcase_upgrade / barberShop movie standard:
// warm wood planks, wainscoting, chalkboard with crisp frame, sunlit glowing windows,
// analog wall clock, colorful bookshelf, framed posters, warm hanging string globes,
// student desks, gym sink with secret rule note, janitor mop & bucket, and restroom door.
import * as THREE from "three";

export interface SchoolRoomParams {
  showMop?: boolean;
  showSink?: boolean;
  showRestroom?: boolean;
  showDesks?: boolean;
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

const std = (color: string, roughness = 0.78, metalness = 0.05) =>
  new THREE.MeshStandardMaterial({ color, roughness, metalness });

const emissive = (color: string, intensity = 0.85) =>
  new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: intensity, roughness: 0.35 });

export function buildSchoolRoom(scene: THREE.Scene, params: SchoolRoomParams = {}) {
  const g = new THREE.Group();
  const { showMop = true, showSink = true, showRestroom = true, showDesks = true, clockHour = 9 } = params;

  const floorA = std("#9e6c42", 0.76);
  const floorB = std("#8a5d37", 0.78);
  const wallCream = std("#e8d6be", 0.88);
  const wainscot = std("#4a6b5c", 0.82);
  const woodDark = std("#4a301d", 0.8);
  const deskWood = std("#c4935a", 0.7);
  const metal = std("#8e99a6", 0.35, 0.7);
  const chalkGreen = std("#1e3d2f", 0.92);
  const chalkWhite = std("#f2efe9", 0.9);
  const windowGlow = emissive("#ffefd1", 0.88);
  const lampGlow = emissive("#ffdf9e", 1.05);
  const lanternPeach = emissive("#ffab76", 0.98);
  const doorBlue = std("#2b6096", 0.65);
  const paperCream = std("#f7f0d2", 0.85);
  const bucketYellow = std("#e0b228", 0.5);
  const tileWhite = std("#dce3e8", 0.55);

  // --- Rich Warm Wood Plank Floor ---
  g.add(box(32, 0.4, 28, woodDark, 0, -0.25, -1, 0, 0, 0, false));
  for (let i = -10; i <= 10; i++) {
    g.add(box(1.42, 0.1, 26, i % 2 === 0 ? floorA : floorB, i * 1.46, -0.02, -1, 0, 0, 0, false));
  }

  // --- Back wall (z = -8.5) & side walls ---
  g.add(box(30, 12, 0.8, wallCream, 0, 6, -8.8));
  g.add(box(30, 3.6, 0.9, wainscot, 0, 1.8, -8.72));
  g.add(box(30, 0.28, 1.0, woodDark, 0, 3.65, -8.68));

  // Left wall with two big warm glowing windows
  g.add(box(0.8, 12, 24, wallCream, -10.5, 6, -1));
  g.add(box(0.9, 3.6, 24, wainscot, -10.42, 1.8, -1));
  for (const wz of [-4.5, 1.5]) {
    g.add(box(0.28, 4.6, 4.4, windowGlow, -10.0, 6.4, wz, 0, 0, 0, false));
    g.add(box(0.45, 0.3, 4.8, woodDark, -9.95, 8.75, wz));
    g.add(box(0.55, 0.32, 4.8, woodDark, -9.92, 4.05, wz));
    g.add(box(0.45, 4.8, 0.28, woodDark, -9.95, 6.4, wz - 2.25));
    g.add(box(0.45, 4.8, 0.28, woodDark, -9.95, 6.4, wz + 2.25));
    g.add(box(0.36, 4.6, 0.16, woodDark, -9.95, 6.4, wz));
    g.add(box(0.36, 0.16, 4.4, woodDark, -9.95, 6.4, wz));
  }

  // Right wall with cozy framed bulletin board
  g.add(box(0.8, 12, 24, wallCream, 10.5, 6, -1));
  g.add(box(0.9, 3.6, 24, wainscot, 10.42, 1.8, -1));
  g.add(box(0.2, 2.8, 3.8, woodDark, 10.0, 6.2, -3.5));
  g.add(box(0.24, 2.4, 3.4, std("#b88c5e", 0.9), 9.96, 6.2, -3.5, 0, 0, 0, false));

  // --- Chalkboard (center-left back wall) ---
  g.add(box(9.2, 4.2, 0.25, woodDark, -1.2, 6.2, -8.32));
  g.add(box(8.6, 3.6, 0.28, chalkGreen, -1.2, 6.2, -8.28, 0, 0, 0, false));
  g.add(box(9.0, 0.22, 0.52, woodDark, -1.2, 4.18, -8.15));
  g.add(box(2.2, 0.12, 0.05, chalkWhite, -3.5, 6.9, -8.12, 0, 0, 0, false));
  g.add(box(3.4, 0.1, 0.05, chalkWhite, -2.9, 6.35, -8.12, 0, 0, 0, false));
  g.add(box(1.8, 0.12, 0.05, chalkWhite, -3.7, 5.75, -8.12, 0, 0, 0, false));
  g.add(box(1.1, 0.12, 0.05, std("#ffe27a", 0.9), 1.3, 6.6, -8.12, 0, 0, 0, false));
  g.add(box(1.4, 0.1, 0.05, std("#ffe27a", 0.9), 1.15, 6.1, -8.12, 0, 0, 0, false));
  g.add(box(0.55, 0.16, 0.25, std("#d9c2a3", 0.9), 0.8, 4.35, -8.05));

  // --- Colorful Bookshelf flanking left side of chalkboard ---
  g.add(box(1.9, 3.8, 1.0, woodDark, -7.2, 1.9, -8.0));
  const bookCols = ["#c43d3d", "#3369a3", "#d9a22e", "#45874c", "#784c8a", "#d67b36"];
  for (let sy = 0; sy < 3; sy++) {
    const yBase = 1.0 + sy * 1.05;
    g.add(box(1.75, 0.12, 0.92, deskWood, -7.2, yBase, -7.95));
    for (let bi = 0; bi < 5; bi++) {
      g.add(box(0.24, 0.62 + (bi % 2) * 0.14, 0.55, std(bookCols[(sy * 3 + bi) % bookCols.length], 0.7), -7.75 + bi * 0.28, yBase + 0.36, -7.85));
    }
  }

  // --- Big Analog Wall Clock above chalkboard ---
  g.add(cyl(1.05, 1.05, 0.28, 24, woodDark, -1.2, 9.6, -8.25, Math.PI / 2, 0, 0));
  g.add(cyl(0.9, 0.9, 0.32, 24, emissive("#fff7e6", 0.4), -1.2, 9.6, -8.22, Math.PI / 2, 0, 0, false));
  for (let h = 0; h < 12; h++) {
    const a = (h / 12) * Math.PI * 2;
    g.add(box(0.08, 0.16, 0.06, std("#22262e", 0.8), -1.2 + Math.sin(a) * 0.72, 9.6 + Math.cos(a) * 0.72, -8.04, 0, 0, -a, false));
  }
  const hourAngle = -(clockHour / 12) * Math.PI * 2;
  const hHand = new THREE.Group();
  hHand.position.set(-1.2, 9.6, -8.0);
  hHand.rotation.z = hourAngle;
  hHand.add(box(0.1, 0.5, 0.06, std("#1b1e24", 0.6), 0, 0.22, 0, 0, 0, 0, false));
  g.add(hHand);
  g.add(box(0.07, 0.68, 0.06, std("#c23434", 0.6), -1.2, 9.92, -7.99, 0, 0, 0, false));
  g.add(cyl(0.09, 0.09, 0.1, 10, metal, -1.2, 9.6, -7.97, Math.PI / 2, 0, 0, false));

  // --- Restroom Door (right back wall) ---
  if (showRestroom) {
    g.add(box(3.2, 6.2, 0.32, woodDark, 6.4, 3.1, -8.32));
    g.add(box(2.75, 5.85, 0.36, doorBlue, 6.4, 2.95, -8.28));
    g.add(box(1.5, 0.65, 0.12, emissive("#f7f4ed", 0.55), 6.4, 4.9, -8.08, 0, 0, 0, false));
    g.add(box(0.32, 0.28, 0.15, doorBlue, 6.1, 4.9, -8.06));
    g.add(box(0.32, 0.28, 0.15, std("#c94664", 0.6), 6.7, 4.9, -8.06));
    g.add(box(0.18, 0.18, 0.25, std("#e0b84c", 0.3, 0.8), 5.38, 2.85, -8.02));
  }

  // --- Gym Sink & Secret Rule Note ---
  if (showSink) {
    g.add(box(2.6, 2.6, 1.5, tileWhite, -7.4, 1.3, -7.65));
    g.add(box(2.2, 0.25, 1.15, std("#b0bcc7", 0.3, 0.7), -7.4, 2.65, -7.65));
    g.add(cyl(0.08, 0.08, 0.7, 8, metal, -7.4, 3.05, -8.05));
    g.add(box(0.12, 0.12, 0.45, metal, -7.4, 3.38, -7.82));
    g.add(box(0.95, 1.15, 0.06, paperCream, -7.4, 4.55, -8.24, 0, 0, 0.08, false));
    g.add(box(0.45, 0.15, 0.08, std("#d4c596", 0.9), -7.4, 5.1, -8.21, 0, 0, -0.06, false));
    g.add(box(0.62, 0.08, 0.08, std("#b83333", 0.8), -7.4, 4.72, -8.21, 0, 0, 0.08, false));
    g.add(box(0.55, 0.08, 0.08, std("#2b323d", 0.8), -7.4, 4.45, -8.21, 0, 0, 0.08, false));
  }

  // --- Janitor Mop & Bucket ---
  if (showMop) {
    g.add(box(1.15, 1.05, 0.9, bucketYellow, 4.1, 0.52, -6.2));
    g.add(box(1.0, 0.15, 0.75, std("#4b8fbf", 0.25), 4.1, 1.0, -6.2));
    g.add(cyl(0.06, 0.06, 3.8, 8, woodDark, 4.35, 2.05, -6.2, 0, 0, 0.18));
    g.add(box(0.65, 0.35, 0.55, std("#e0d8c8", 0.95), 4.02, 0.35, -6.2));
  }

  // --- Student Desks ---
  if (showDesks) {
    const deskCoords: [number, number][] = [
      [-4.2, -3.5],
      [4.2, -3.5],
      [-4.2, -0.2],
      [0.0, -4.6],
    ];
    for (const [dx, dz] of deskCoords) {
      g.add(box(2.3, 0.18, 1.4, deskWood, dx, 2.05, dz));
      g.add(box(2.05, 0.35, 1.15, metal, dx, 1.82, dz));
      for (const lx of [-0.95, 0.95]) {
        for (const lz of [-0.52, 0.52]) {
          g.add(cyl(0.06, 0.06, 1.95, 6, metal, dx + lx, 0.98, dz + lz));
        }
      }
      g.add(box(1.25, 0.14, 1.05, deskWood, dx, 1.18, dz - 0.95));
      g.add(box(1.25, 0.95, 0.12, deskWood, dx, 1.72, dz - 1.42));
      for (const lx of [-0.48, 0.48]) {
        for (const lz of [-0.42, 0.42]) {
          g.add(cyl(0.05, 0.05, 1.15, 6, metal, dx + lx, 0.58, dz - 0.95 + lz));
        }
      }
    }
    g.add(box(0.85, 0.08, 0.65, std("#f7f4ed", 0.85), 0.0, 2.18, -4.45, 0, 0.12, 0));
    g.add(box(0.4, 0.09, 0.65, std("#3568a8", 0.7), -0.2, 2.19, -4.45, 0, 0.12, 0));
  }

  // --- Warm Hanging Globe Lights & Curved String across Ceiling ---
  for (const lx of [-3.6, 3.6]) {
    g.add(cyl(0.04, 0.04, 2.2, 6, woodDark, lx, 10.6, -2.5));
    g.add(cyl(0.7, 0.95, 0.55, 12, std("#3a424d", 0.4, 0.6), lx, 9.3, -2.5));
    g.add(cyl(0.6, 0.6, 0.15, 12, lampGlow, lx, 9.0, -2.5, 0, 0, 0, false));
  }
  const curve = new THREE.QuadraticBezierCurve3(new THREE.Vector3(-9.5, 8.2, -5.8), new THREE.Vector3(0, 7.1, -5.8), new THREE.Vector3(9.5, 8.2, -5.8));
  g.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 24, 0.04, 6, false), std("#24201c", 0.8)));
  for (let i = 1; i <= 5; i++) {
    const pt = curve.getPoint(i / 6);
    g.add(cyl(0.24, 0.24, 0.48, 10, i % 2 === 0 ? lampGlow : lanternPeach, pt.x, pt.y - 0.34, pt.z, 0, 0, 0, false));
  }

  scene.add(g);
}
