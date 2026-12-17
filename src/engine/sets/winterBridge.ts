// Custom upgraded 3D set: Snowy Park Bridge & Town Square
// Rich multi-part architecture: snowy deck, stone pier & river, glass & iron railing,
// warm hanging paper lanterns, vintage lamp posts, snow-laden pine trees, houses, and sculpted props.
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

const std = (color: string, roughness = 0.8, metalness = 0.04) =>
  new THREE.MeshStandardMaterial({ color, roughness, metalness });

const emissive = (color: string, intensity = 0.9) =>
  new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: intensity, roughness: 0.35 });

export interface WinterBridgeParams {
  snowy?: boolean;
  lanterns?: boolean;
  showCollar?: boolean;
  showDog?: boolean;
  showCocoa?: boolean;
  showLockers?: boolean;
}

export function buildWinterBridge(scene: THREE.Scene, params: WinterBridgeParams = {}) {
  const snowy = params.snowy ?? true;
  const lanterns = params.lanterns ?? true;
  const g = new THREE.Group();

  // --- Materials ---
  const woodDark = std("#5c3d28", 0.85);
  const woodPlanks = [std("#8a5d3b", 0.82), std("#7d5334", 0.84), std("#946642", 0.8)];
  const stoneLight = std("#a8adba", 0.9);
  const stoneDark = std("#5e6473", 0.92);
  const snowMat = std("#eef3f9", 0.92);
  const snowShade = std("#d5e0ee", 0.92);
  const iron = std("#262b38", 0.45, 0.55);
  const brass = std("#c79b44", 0.38, 0.65);
  const glassRail = new THREE.MeshStandardMaterial({
    color: "#9fd4ef",
    transparent: true,
    opacity: 0.38,
    roughness: 0.15,
    metalness: 0.18,
  });
  const waterMat = new THREE.MeshStandardMaterial({
    color: snowy ? "#234a66" : "#2e6d8a",
    roughness: 0.22,
    metalness: 0.16,
  });
  const groundMat = snowy ? snowMat : std("#4f8052", 0.95);
  const leafA = std("#356142", 0.88);
  const leafB = std("#497a53", 0.86);
  const plaster = [std("#e6d8c5", 0.9), std("#d8d0c8", 0.9), std("#cfbfae", 0.9)];
  const roofRed = std("#9c4438", 0.85);
  const roofBlue = std("#3c5670", 0.85);
  const winGlow = emissive("#ffcb70", 0.8);
  const lampGlow = emissive("#ffd07a", 1.05);
  const lanternWarm = emissive("#ff9d47", 0.88);
  const lanternCoral = emissive("#ff6f59", 0.82);

  // --- River & Distant Hills ---
  const river = new THREE.Mesh(new THREE.PlaneGeometry(260, 240), waterMat);
  river.rotation.x = -Math.PI / 2;
  river.position.set(0, -3.2, -32);
  river.receiveShadow = true;
  g.add(river);

  const rippleMat = std(snowy ? "#8eb8d4" : "#78bbd6", 0.3, 0.1);
  for (let i = 0; i < 22; i++) {
    const rx = ((i * 37) % 86) - 43;
    const rz = -12 - ((i * 19) % 52);
    g.add(box(3.2 + (i % 4), 0.05, 0.3, rippleMat, rx, -3.14, rz, 0, 0.08, 0, false));
  }

  g.add(box(200, 4.5, 70, groundMat, 0, -1.3, -48, 0, 0, 0, false));
  g.add(box(200, 2.2, 6, stoneDark, 0, -2.1, -13.8));
  g.add(box(200, 0.65, 2.2, stoneLight, 0, -0.75, -13.6));

  const hillMat1 = std(snowy ? "#8ca0b8" : "#5c748a", 0.95);
  const hillMat2 = std(snowy ? "#7287a1" : "#496075", 0.95);
  g.add(cyl(0, 40, 28, 7, hillMat1, -48, 12, -100, 0, 0.4, 0, false));
  g.add(cyl(0, 48, 36, 7, hillMat2, 8, 15, -110, 0, 1.1, 0, false));
  g.add(cyl(0, 36, 25, 7, hillMat1, 56, 10, -98, 0, 2.0, 0, false));

  // --- Bridge Deck ---
  g.add(box(30, 0.65, 18, woodDark, 0, -0.45, 2.2));
  for (let i = -9; i <= 9; i++) {
    const mat = woodPlanks[Math.abs(i) % woodPlanks.length];
    g.add(box(28.5, 0.14, 0.88, mat, 0, -0.05, 2.2 + i * 0.95));
  }
  if (snowy) {
    // Soft snowbanks hugging the edges of the bridge
    g.add(box(28.5, 0.28, 1.9, snowMat, 0, 0.12, -4.85, 0, 0, 0, false));
    g.add(box(8.5, 0.22, 1.3, snowShade, -9.0, 0.08, 1.5, 0, 0.15, 0, false));
    g.add(box(7.2, 0.2, 1.2, snowShade, 8.8, 0.08, 2.2, 0, -0.1, 0, false));
  }

  g.add(box(30, 0.55, 1.0, stoneLight, 0, 0.25, -5.8));
  g.add(box(30, 0.55, 1.0, stoneLight, 0, 0.25, 10.6));
  for (const px of [-10, 0, 10]) {
    g.add(box(2.8, 4.2, 2.8, stoneDark, px, -2.0, -5.8));
    g.add(box(3.1, 0.45, 3.1, stoneLight, px, -0.1, -5.8));
  }

  // --- Glass Railings with Iron Posts ---
  for (const x of [-12, -8, -4, 0, 4, 8, 12]) {
    g.add(box(0.32, 3.0, 0.32, iron, x, 1.9, -5.8));
    g.add(box(0.5, 0.18, 0.5, brass, x, 3.45, -5.8));
  }
  g.add(box(24.6, 0.22, 0.36, iron, 0, 3.15, -5.8));
  g.add(box(24.6, 0.16, 0.3, iron, 0, 0.85, -5.8));
  for (const px of [-10, -6, -2, 2, 6, 10]) {
    g.add(box(3.65, 2.15, 0.12, glassRail, px, 2.0, -5.8, 0, 0, 0, false));
  }

  // --- Lamp Posts ---
  for (const lx of [-6.8, 6.8]) {
    const lz = -5.1;
    g.add(cyl(0.45, 0.6, 0.7, 8, iron, lx, 0.35, lz));
    g.add(cyl(0.16, 0.24, 6.6, 8, iron, lx, 3.9, lz));
    g.add(cyl(0.28, 0.28, 0.22, 8, brass, lx, 7.25, lz));
    g.add(box(0.85, 1.15, 0.85, lampGlow, lx, 7.9, lz, 0, 0, 0, false));
    g.add(cyl(0.08, 0.72, 0.48, 4, iron, lx, 8.68, lz, 0, Math.PI / 4, 0));
    g.add(box(1.0, 0.14, 1.0, iron, lx, 7.32, lz));
    if (lanterns) {
      const pl = new THREE.PointLight("#ffbe6b", 12, 24, 1.6);
      pl.position.set(lx, 7.8, lz + 0.5);
      g.add(pl);
    }
  }

  // --- Hanging Paper Lanterns ---
  if (lanterns) {
    const lCount = 7;
    for (let i = 0; i < lCount; i++) {
      const u = i / (lCount - 1);
      const lx = -6.6 + u * 13.2;
      const ly = 7.7 - Math.sin(u * Math.PI) * 1.15;
      const mat = i % 2 === 0 ? lanternWarm : lanternCoral;
      g.add(cyl(0.36, 0.36, 0.62, 10, mat, lx, ly - 0.5, -5.0, 0, 0, 0, false));
      g.add(cyl(0.22, 0.22, 0.12, 8, woodDark, lx, ly - 0.16, -5.0));
      g.add(cyl(0.22, 0.22, 0.12, 8, woodDark, lx, ly - 0.84, -5.0));
    }
    for (let i = 0; i < 12; i++) {
      const u0 = i / 12;
      const u1 = (i + 1) / 12;
      const x0 = -6.6 + u0 * 13.2;
      const x1 = -6.6 + u1 * 13.2;
      const y0 = 7.7 - Math.sin(u0 * Math.PI) * 1.15;
      const y1 = 7.7 - Math.sin(u1 * Math.PI) * 1.15;
      g.add(box(Math.hypot(x1 - x0, y1 - y0), 0.06, 0.06, iron, (x0 + x1) / 2, (y0 + y1) / 2, -5.0, 0, 0, Math.atan2(y1 - y0, x1 - x0), false));
    }
  }

  // --- Bench & Props ---
  g.add(box(3.8, 0.22, 1.35, woodPlanks[0], -5.2, 1.1, -3.5));
  g.add(box(3.8, 1.1, 0.2, woodPlanks[1], -5.2, 1.9, -4.1, -0.15, 0, 0));
  for (const bx of [-6.7, -3.7]) {
    g.add(box(0.24, 1.05, 0.24, iron, bx, 0.55, -3.0));
    g.add(box(0.24, 1.85, 0.24, iron, bx, 0.95, -4.05));
  }
  if (snowy) {
    g.add(box(3.5, 0.14, 1.1, snowMat, -5.2, 1.25, -3.45, 0, 0, 0, false));
  }

  // Optional: School lockers for school scenes
  if (params.showLockers) {
    const lockerMat = std("#496385", 0.55, 0.25);
    const lockerDark = std("#30435c", 0.5, 0.35);
    for (let i = 0; i < 4; i++) {
      const lx = 3.8 + i * 1.85;
      g.add(box(1.75, 6.2, 1.4, lockerMat, lx, 3.1, -3.8));
      g.add(box(1.3, 0.22, 0.08, lockerDark, lx, 5.2, -3.06));
      g.add(box(1.3, 0.22, 0.08, lockerDark, lx, 4.85, -3.06));
      g.add(box(0.14, 0.45, 0.14, brass, lx + 0.58, 3.2, -3.06));
    }
  }

  // Optional: Hot cocoa crate stand
  if (params.showCocoa) {
    g.add(box(2.2, 1.7, 1.7, woodPlanks[2], 6.4, 0.85, -2.5, 0, -0.15, 0));
    g.add(box(2.35, 0.18, 1.85, woodDark, 6.4, 1.65, -2.5, 0, -0.15, 0));
    // Two cocoa mugs with steamy tops
    g.add(cyl(0.24, 0.22, 0.46, 10, std("#c94a4a", 0.5), 5.95, 1.96, -2.4));
    g.add(cyl(0.24, 0.22, 0.46, 10, std("#e8e0d5", 0.5), 6.75, 1.96, -2.5));
    g.add(cyl(0.2, 0.2, 0.06, 10, std("#4a2d1d", 0.3), 5.95, 2.18, -2.4));
    g.add(cyl(0.2, 0.2, 0.06, 10, std("#4a2d1d", 0.3), 6.75, 2.18, -2.5));
  }

  // Optional: Torn red dog collar prop
  if (params.showCollar) {
    const collarMat = std("#c43333", 0.65);
    g.add(box(0.75, 0.18, 0.18, collarMat, 0.2, 0.12, 0.35, 0, 0.35, 0));
    g.add(box(0.18, 0.18, 0.65, collarMat, 0.52, 0.12, 0.62, 0, 0.15, 0));
    g.add(cyl(0.16, 0.16, 0.08, 10, brass, 0.15, 0.14, 0.25));
  }

  // Optional: Sculpted Golden Dog (Biscuit) for warm sunny flashback!
  if (params.showDog) {
    const fur = std("#d99c4c", 0.8);
    const furLight = std("#edd09e", 0.82);
    const collarRed = std("#c43333", 0.6);
    const nose = std("#1c1816", 0.35);
    const dog = new THREE.Group();
    dog.position.set(2.1, 0.02, 0.2);
    dog.rotation.y = -0.35;
    dog.add(box(1.15, 1.05, 1.9, fur, 0, 1.28, -0.1));
    dog.add(box(1.25, 0.95, 0.9, furLight, 0, 1.48, 0.58));
    dog.add(box(0.32, 1.0, 0.32, fur, -0.38, 0.55, 0.62));
    dog.add(box(0.32, 1.0, 0.32, fur, 0.38, 0.55, 0.62));
    dog.add(box(0.32, 1.0, 0.32, fur, -0.38, 0.55, -0.68));
    dog.add(box(0.32, 1.0, 0.32, fur, 0.38, 0.55, -0.68));
    // Head + floppy ears + red collar + wagging tail
    dog.add(box(0.95, 0.85, 0.9, fur, 0, 2.2, 0.92));
    dog.add(box(0.55, 0.38, 0.58, furLight, 0, 2.02, 1.48));
    dog.add(box(0.22, 0.14, 0.16, nose, 0, 2.15, 1.8));
    dog.add(box(0.14, 0.14, 0.08, nose, -0.22, 2.32, 1.38));
    dog.add(box(0.14, 0.14, 0.08, nose, 0.22, 2.32, 1.38));
    dog.add(box(0.24, 0.62, 0.42, std("#b87c35"), -0.54, 2.12, 0.88, 0, 0, 0.2));
    dog.add(box(0.24, 0.62, 0.42, std("#b87c35"), 0.54, 2.12, 0.88, 0, 0, -0.2));
    dog.add(cyl(0.55, 0.55, 0.22, 10, collarRed, 0, 1.82, 0.72));
    dog.add(cyl(0.14, 0.14, 0.08, 10, brass, 0, 1.68, 1.24, Math.PI / 2, 0, 0));
    dog.add(box(0.3, 0.32, 1.05, fur, 0, 1.55, -1.35, 0.45, 0, 0));
    g.add(dog);
  }

  // --- Distant Town Houses ---
  const houses = [
    { x: -16, z: -26, w: 9, h: 10, d: 8, mat: plaster[0], roof: roofRed },
    { x: -5, z: -28, w: 10, h: 13, d: 9, mat: plaster[1], roof: roofBlue },
    { x: 7, z: -25, w: 8.5, h: 9.5, d: 8, mat: plaster[2], roof: roofRed },
    { x: 18, z: -29, w: 11, h: 12, d: 9, mat: plaster[0], roof: roofBlue },
  ];
  for (const h of houses) {
    g.add(box(h.w, h.h, h.d, h.mat, h.x, h.h / 2 + 0.5, h.z));
    const rf = new THREE.Mesh(new THREE.ConeGeometry(h.w * 0.78, 5.2, 4), snowy ? snowMat : h.roof);
    rf.position.set(h.x, h.h + 3.0, h.z);
    rf.rotation.y = Math.PI / 4;
    rf.castShadow = true;
    g.add(rf);
    for (const wx of [-h.w * 0.24, h.w * 0.24]) {
      g.add(box(1.5, 1.9, 0.2, winGlow, h.x + wx, h.h * 0.66 + 0.5, h.z + h.d / 2 + 0.05, 0, 0, 0, false));
      g.add(box(1.5, 1.9, 0.2, winGlow, h.x + wx, h.h * 0.34 + 0.5, h.z + h.d / 2 + 0.05, 0, 0, 0, false));
    }
    g.add(box(1.3, 3.2, 1.3, stoneDark, h.x + h.w * 0.28, h.h + 3.6, h.z - 1.2));
  }

  // --- Pine Trees (with optional snow caps) ---
  for (const t of [
    { x: -11, z: -18, s: 1.15 },
    { x: -1, z: -19, s: 1.0 },
    { x: 12, z: -18.5, s: 1.25 },
    { x: -23, z: -20, s: 1.3 },
    { x: 24, z: -20, s: 1.1 },
  ]) {
    g.add(cyl(0.42 * t.s, 0.62 * t.s, 3.4 * t.s, 7, woodDark, t.x, 1.7 * t.s + 0.4, t.z));
    g.add(cyl(0, 2.5 * t.s, 4.2 * t.s, 7, leafA, t.x, 4.6 * t.s + 0.4, t.z));
    g.add(cyl(0, 1.9 * t.s, 3.4 * t.s, 7, leafB, t.x, 6.8 * t.s + 0.4, t.z));
    if (snowy) {
      g.add(cyl(0, 1.3 * t.s, 1.5 * t.s, 7, snowMat, t.x, 8.0 * t.s + 0.4, t.z));
    }
  }

  scene.add(g);
}
