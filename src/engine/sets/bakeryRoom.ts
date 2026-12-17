// Custom upgraded 3D set: Warm Artisan Bakery Interior
// Features brick wall, glowing brick oven, wooden bread counter with dough bowl & loaves,
// shelves of baguettes, warm hanging globe lights, and cozy checkerboard tile floor.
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

export function buildBakeryRoom(scene: THREE.Scene) {
  const g = new THREE.Group();
  const tileA = std("#e0d2ba", 0.72);
  const tileB = std("#8f6243", 0.75);
  const brick = std("#9e4e3a", 0.88);
  const cream = std("#ebd9c0", 0.88);
  const wood = std("#7a4d2b", 0.76);
  const woodDark = std("#452b18", 0.82);
  const dough = std("#f5deb3", 0.85);
  const crust = std("#c98636", 0.78);
  const ovenGlow = emissive("#ff9447", 1.1);
  const lampGlow = emissive("#ffe2a1", 1.0);

  // Checkered floor
  for (let ix = -5; ix <= 5; ix++) {
    for (let iz = -5; iz <= 4; iz++) {
      g.add(box(2.1, 0.14, 2.1, (ix + iz) % 2 === 0 ? tileA : tileB, ix * 2.1, -0.05, iz * 2.1, 0, 0, 0, false));
    }
  }

  // Walls
  g.add(box(26, 12, 0.8, brick, 0, 6, -8.5));
  g.add(box(0.8, 12, 22, cream, -10.5, 6, -1));
  g.add(box(0.8, 12, 22, cream, 10.5, 6, -1));

  // Glowing Brick Oven on Back Wall
  g.add(box(5.6, 5.4, 2.2, std("#6e3628", 0.88), -3.2, 2.7, -7.2));
  g.add(box(3.4, 2.2, 0.35, ovenGlow, -3.2, 2.5, -6.08, 0, 0, 0, false));
  g.add(box(4.2, 0.35, 2.6, woodDark, -3.2, 1.35, -6.8));

  // Bread Shelves (right side back wall)
  g.add(box(5.8, 5.2, 1.4, woodDark, 4.2, 2.6, -7.6));
  for (let sy = 1; sy <= 3; sy++) {
    g.add(box(5.2, 0.16, 1.2, wood, 4.2, sy * 1.45, -7.5));
    for (let bx = -1.8; bx <= 1.8; bx += 1.2) {
      g.add(cyl(0.28, 0.34, 0.9, 10, crust, 4.2 + bx, sy * 1.45 + 0.32, -7.45, 0, 0, Math.PI / 2));
    }
  }

  // Front Wood Counter with Fresh Dough Bowl!
  g.add(box(6.8, 2.1, 2.2, wood, 0, 1.05, -2.6));
  g.add(box(7.2, 0.24, 2.5, std("#f5efe6", 0.65), 0, 2.18, -2.6));
  g.add(cyl(0.75, 0.55, 0.52, 14, std("#b8c2cc", 0.35, 0.7), -1.0, 2.52, -2.6));
  g.add(cyl(0.62, 0.58, 0.42, 12, dough, -1.0, 2.75, -2.6)); // giant dough ball to punch!
  g.add(cyl(0.32, 0.38, 1.0, 10, crust, 1.6, 2.55, -2.5, 0, 0.2, Math.PI / 2));

  // Warm hanging pendant lights
  for (const lx of [-3.4, 0, 3.4]) {
    g.add(cyl(0.04, 0.04, 2.4, 6, woodDark, lx, 9.6, -3.5));
    g.add(cyl(0.55, 0.78, 0.48, 12, std("#2b2e36", 0.45, 0.6), lx, 8.2, -3.5));
    g.add(cyl(0.45, 0.45, 0.16, 12, lampGlow, lx, 7.95, -3.5, 0, 0, 0, false));
  }

  scene.add(g);
}
