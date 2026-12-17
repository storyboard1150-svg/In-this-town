// Custom upgraded 3D set: Moody Neon-Lit Basement Gym
// Features rubber mat floor, brick/concrete walls, cyan & gold LED light strips,
// squat rack with heavy barbell, dumbbell rack, red punching bag, mirror & big speakers.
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
  new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: intensity, roughness: 0.3 });

export function buildBasementGym(scene: THREE.Scene) {
  const g = new THREE.Group();
  const matDark = std("#22262e", 0.9);
  const matEdge = std("#2e333d", 0.88);
  const concrete = std("#454b57", 0.9);
  const steel = std("#8e99a6", 0.3, 0.8);
  const weightBlack = std("#17191f", 0.75);
  const bagRed = std("#bf2c2c", 0.5);
  const neonCyan = emissive("#47d9ff", 1.15);
  const neonGold = emissive("#ffbe47", 1.05);

  // Rubber gym floor mats
  g.add(box(28, 0.3, 24, matDark, 0, -0.15, -2, 0, 0, 0, false));
  for (let i = -3; i <= 3; i++) {
    g.add(box(3.4, 0.06, 16, i % 2 === 0 ? matDark : matEdge, i * 3.5, 0.01, -2, 0, 0, 0, false));
  }

  // Concrete basement walls + glowing neon strips!
  g.add(box(28, 11, 0.8, concrete, 0, 5.5, -8.5));
  g.add(box(0.8, 11, 22, concrete, -10.5, 5.5, -1));
  g.add(box(0.8, 11, 22, concrete, 10.5, 5.5, -1));
  g.add(box(18, 0.24, 0.16, neonCyan, 0, 7.6, -8.0, 0, 0, 0, false));
  g.add(box(18, 0.24, 0.16, neonGold, 0, 2.2, -8.0, 0, 0, 0, false));

  // Center Mirror behind squat rack
  g.add(box(6.6, 4.4, 0.22, steel, 0, 4.8, -8.08));
  g.add(box(6.1, 3.9, 0.26, std("#8ba4bd", 0.1, 0.85), 0, 4.8, -8.05, 0, 0, 0, false));

  // Squat Rack + Heavy Barbell
  for (const rx of [-2.2, 2.2]) {
    g.add(box(0.28, 6.2, 0.28, steel, rx, 3.1, -5.6));
    g.add(box(0.28, 0.24, 3.2, steel, rx, 0.15, -5.6));
  }
  g.add(box(4.6, 0.24, 0.24, steel, 0, 6.1, -5.6));
  // Barbell resting at shoulder height
  g.add(cyl(0.08, 0.08, 6.4, 10, steel, 0, 4.2, -5.3, 0, 0, Math.PI / 2));
  for (const wx of [-2.85, -2.55, 2.55, 2.85]) {
    g.add(cyl(0.75, 0.75, 0.22, 16, weightBlack, wx, 4.2, -5.3, 0, 0, Math.PI / 2));
  }

  // Heavy Red Punching Bag (left side)
  g.add(cyl(0.05, 0.05, 2.4, 6, steel, -6.2, 7.6, -4.6));
  g.add(cyl(0.88, 0.88, 3.8, 16, bagRed, -6.2, 4.6, -4.6));

  // Big Party/Workout Speakers (right side)
  g.add(box(2.2, 4.2, 1.8, weightBlack, 6.2, 2.1, -6.6));
  g.add(cyl(0.68, 0.68, 0.2, 14, std("#3b424d", 0.4), 6.2, 3.0, -5.65, Math.PI / 2, 0, 0));
  g.add(cyl(0.75, 0.75, 0.2, 14, std("#3b424d", 0.4), 6.2, 1.35, -5.65, Math.PI / 2, 0, 0));
  g.add(box(2.3, 0.14, 1.85, neonCyan, 6.2, 4.22, -6.6, 0, 0, 0, false));

  // Dumbbell rack (foreground right)
  g.add(box(3.8, 0.22, 1.1, steel, 4.5, 1.2, -2.8));
  for (const dx of [3.2, 4.0, 4.8, 5.6]) {
    g.add(cyl(0.28, 0.28, 0.62, 10, weightBlack, dx, 1.48, -2.8, 0, 0, Math.PI / 2));
  }

  scene.add(g);
}
