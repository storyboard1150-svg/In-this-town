// Custom upgraded 3D set: Cozy Winter Barber Shop
// Features warm wood flooring, checkered rug, glowing window with falling snow view,
// barber chair, wall mirror, counter with bottles/tools, and vintage barber pole.
import * as THREE from "three";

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

const emissive = (color: string, intensity = 0.9) =>
  new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: intensity, roughness: 0.35 });

export function buildBarberShop(scene: THREE.Scene) {
  const g = new THREE.Group();

  const floorA = std("#8c6244", 0.8);
  const floorB = std("#7a5439", 0.82);
  const wallCream = std("#dfd0bc", 0.9);
  const wallWainscot = std("#6b4a34", 0.84);
  const trimDark = std("#422d1f", 0.82);
  const brass = std("#cfa04a", 0.35, 0.7);
  const chrome = std("#cbd2db", 0.25, 0.82);
  const leather = std("#8f2c2c", 0.65, 0.08);
  const towelWhite = std("#f0ede6", 0.9);
  const windowGlow = emissive("#d8e8f8", 0.85);
  const lampGlow = emissive("#ffd48a", 1.15);
  const poleRed = std("#c43333", 0.5);
  const poleBlue = std("#2653a8", 0.5);
  const bottleA = std("#4b8fbf", 0.4);
  const bottleB = std("#69a87a", 0.4);
  const bottleC = std("#d99c4c", 0.4);

  // --- Floor planks ---
  g.add(box(28, 0.4, 24, trimDark, 0, -0.25, -2, 0, 0, 0, false));
  for (let i = -9; i <= 9; i++) {
    g.add(box(1.38, 0.12, 22, i % 2 === 0 ? floorA : floorB, i * 1.42, -0.02, -2, 0, 0, 0, false));
  }

  // --- Back wall (z = -8.5) & left wall (x = -10.5) ---
  g.add(box(26, 12, 0.8, wallCream, 0, 6, -8.8));
  g.add(box(26, 3.8, 0.9, wallWainscot, 0, 1.9, -8.72));
  g.add(box(26, 0.32, 1.0, trimDark, 0, 3.85, -8.68));

  g.add(box(0.8, 12, 22, wallCream, -10.5, 6, -1));
  g.add(box(0.9, 3.8, 22, wallWainscot, -10.42, 1.9, -1));
  g.add(box(1.0, 0.32, 22, trimDark, -10.38, 3.85, -1));

  // Right wall (subtle edge)
  g.add(box(0.8, 12, 22, wallCream, 10.5, 6, -1));

  // --- Big Warm Window on Back Wall (right side) showing snowy blue outside ---
  g.add(box(6.4, 5.2, 0.3, windowGlow, 4.2, 6.2, -8.35, 0, 0, 0, false));
  g.add(box(6.9, 0.38, 0.55, trimDark, 4.2, 8.9, -8.25));
  g.add(box(6.9, 0.42, 0.65, trimDark, 4.2, 3.5, -8.2));
  g.add(box(0.35, 5.5, 0.5, trimDark, 1.0, 6.2, -8.25));
  g.add(box(0.35, 5.5, 0.5, trimDark, 7.4, 6.2, -8.25));
  g.add(box(0.2, 5.2, 0.42, trimDark, 4.2, 6.2, -8.25));
  g.add(box(6.4, 0.2, 0.42, trimDark, 4.2, 6.2, -8.25));

  // Snow pile on window sill
  g.add(box(6.2, 0.35, 0.4, std("#f2f6fb", 0.95), 4.2, 3.78, -8.45, 0, 0, 0, false));

  // --- Vintage Mirror & Shelf Counter (left-center) ---
  g.add(box(5.6, 4.8, 0.25, brass, -3.5, 6.5, -8.28));
  g.add(box(5.0, 4.2, 0.28, std("#c2d4e3", 0.12, 0.85), -3.5, 6.5, -8.25, 0, 0, 0, false));
  // Counter shelf
  g.add(box(6.6, 0.45, 2.1, trimDark, -3.5, 3.1, -7.35));
  g.add(box(6.2, 2.9, 1.85, wallWainscot, -3.5, 1.45, -7.45));
  // Bottles & folded towels on counter
  g.add(cyl(0.22, 0.22, 0.72, 8, bottleA, -5.4, 3.68, -7.2));
  g.add(cyl(0.18, 0.2, 0.62, 8, bottleB, -4.85, 3.63, -7.1));
  g.add(cyl(0.24, 0.24, 0.82, 8, bottleC, -4.2, 3.73, -7.25));
  g.add(box(1.1, 0.32, 0.75, towelWhite, -1.6, 3.48, -7.2));
  g.add(box(1.05, 0.3, 0.72, towelWhite, -1.6, 3.78, -7.2));

  // --- Classic Red Leather Barber Chair ---
  const chair = new THREE.Group();
  chair.position.set(-2.6, 0, -4.2);
  chair.add(cyl(1.15, 1.25, 0.22, 12, chrome, 0, 0.12, 0));
  chair.add(cyl(0.28, 0.34, 1.45, 10, chrome, 0, 0.85, 0));
  chair.add(box(2.05, 0.48, 2.0, leather, 0, 1.65, 0));
  chair.add(box(2.05, 2.25, 0.42, leather, 0, 2.75, -0.82, -0.1, 0, 0));
  chair.add(box(0.32, 0.28, 1.65, chrome, -1.08, 2.35, -0.05));
  chair.add(box(0.32, 0.28, 1.65, chrome, 1.08, 2.35, -0.05));
  chair.add(box(1.5, 0.16, 0.52, chrome, 0, 0.95, 1.15));
  g.add(chair);

  // --- Classic Barber Pole near window ---
  const px = -0.35;
  const pz = -7.8;
  g.add(cyl(0.42, 0.42, 0.25, 10, brass, px, 7.6, pz));
  g.add(cyl(0.42, 0.42, 0.25, 10, brass, px, 4.7, pz));
  g.add(cyl(0.34, 0.34, 2.65, 10, towelWhite, px, 6.15, pz));
  for (let i = 0; i < 4; i++) {
    const yy = 5.2 + i * 0.65;
    g.add(cyl(0.36, 0.36, 0.22, 10, i % 2 === 0 ? poleRed : poleBlue, px, yy, pz, 0.15, 0, 0.22));
  }

  // --- Hanging Pendant Lamps ---
  for (const lx of [-3.2, 3.8]) {
    g.add(cyl(0.05, 0.05, 2.8, 6, trimDark, lx, 10.6, -3.5, 0, 0, 0, false));
    g.add(cyl(0.35, 0.92, 0.65, 10, brass, lx, 9.0, -3.5));
    g.add(cyl(0.32, 0.32, 0.35, 8, lampGlow, lx, 8.65, -3.5, 0, 0, 0, false));
    const pl = new THREE.PointLight("#ffd696", 14, 22, 1.5);
    pl.position.set(lx, 8.2, -3.0);
    g.add(pl);
  }

  // --- Potted plant near corner ---
  g.add(cyl(0.65, 0.5, 1.15, 8, std("#9e5a3e", 0.85), 6.8, 0.58, -6.5));
  g.add(cyl(0.14, 0.18, 1.4, 6, std("#5c3d28"), 6.8, 1.5, -6.5));
  g.add(cyl(0.05, 1.05, 1.9, 7, std("#3f7349"), 6.8, 2.5, -6.5));

  scene.add(g);
}
