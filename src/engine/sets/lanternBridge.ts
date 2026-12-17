// Custom showcase set: Lantern River Bridge at golden dusk
// Demonstrates richer Three.js architecture, sculpted multi-part props, stylized foliage, and an articulated shadow wolf + paper moth.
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

const emissive = (color: string, intensity = 1.6) =>
  new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: intensity, roughness: 0.35 });

export function buildLanternBridge(scene: THREE.Scene) {
  const g = new THREE.Group();

  // --- Materials ---
  const woodDark = std("#5c3d28", 0.85);
  const woodPlanks = [std("#8a5d3b", 0.82), std("#7d5334", 0.84), std("#946642", 0.8)];
  const stoneLight = std("#9b9aa3", 0.9);
  const stoneDark = std("#626573", 0.92);
  const iron = std("#262b38", 0.45, 0.55);
  const brass = std("#c79b44", 0.38, 0.65);
  const glassRail = new THREE.MeshStandardMaterial({
    color: "#89c9e8",
    transparent: true,
    opacity: 0.42,
    roughness: 0.15,
    metalness: 0.2,
  });
  const waterMat = new THREE.MeshStandardMaterial({
    color: "#2b5d7a",
    roughness: 0.22,
    metalness: 0.18,
  });
  const grass = std("#4d7c4f", 0.95);
  const grassDark = std("#3c6440", 0.95);
  const leafA = std("#3f7349", 0.88);
  const leafB = std("#599155", 0.85);
  const flowerPink = std("#e87aa4", 0.7);
  const flowerGold = std("#f5c249", 0.7);
  const plaster = [std("#e6d5bf", 0.9), std("#d9cfc3", 0.9), std("#cfbda6", 0.9)];
  const roofRed = std("#9c4438", 0.85);
  const roofBlue = std("#3c5670", 0.85);
  const winGlow = emissive("#ffcb70", 0.78);
  const lampGlow = emissive("#ffd07a", 1.05);
  const lanternWarm = emissive("#ff9d47", 0.88);
  const lanternCoral = emissive("#ff6f59", 0.82);
  const furDark = std("#1a1e2b", 0.75, 0.08);
  const furMid = std("#272e42", 0.7, 0.1);
  const furEye = emissive("#ffd166", 1.35);
  const mothWing = new THREE.MeshStandardMaterial({
    color: "#fff8eb",
    emissive: "#ffe4b3",
    emissiveIntensity: 0.35,
    roughness: 0.45,
    side: THREE.DoubleSide,
  });
  const mothTrim = emissive("#ffd27a", 0.65);

  // --- River & Distant Terrain ---
  const river = new THREE.Mesh(new THREE.PlaneGeometry(240, 220), waterMat);
  river.rotation.x = -Math.PI / 2;
  river.position.set(0, -3.2, -30);
  river.receiveShadow = true;
  g.add(river);

  // Subtle shimmering water ripples
  const rippleMat = std("#6da9c7", 0.3, 0.1);
  for (let i = 0; i < 24; i++) {
    const rx = ((i * 37) % 90) - 45;
    const rz = -12 - ((i * 19) % 55);
    g.add(box(3.5 + (i % 4), 0.05, 0.32, rippleMat, rx, -3.14, rz, 0, 0.1, 0, false));
  }

  // Far riverbank
  g.add(box(180, 4.5, 65, grass, 0, -1.3, -46, 0, 0, 0, false));
  g.add(box(180, 2.2, 6, stoneDark, 0, -2.1, -13.8));
  g.add(box(180, 0.65, 2.2, stoneLight, 0, -0.75, -13.6));

  // Rolling hills / silhouette mountains far back
  const hillMat1 = std("#5c748a", 0.95);
  const hillMat2 = std("#496075", 0.95);
  g.add(cyl(0, 38, 28, 7, hillMat1, -48, 12, -98, 0, 0.4, 0, false));
  g.add(cyl(0, 46, 36, 7, hillMat2, 8, 15, -108, 0, 1.1, 0, false));
  g.add(cyl(0, 34, 24, 7, hillMat1, 56, 10, -96, 0, 2.0, 0, false));

  // --- Bridge Deck (planked wood with stone curbs) ---
  g.add(box(28, 0.65, 16.5, woodDark, 0, -0.45, 2));
  for (let i = -8; i <= 8; i++) {
    const mat = woodPlanks[Math.abs(i) % woodPlanks.length];
    g.add(box(26.8, 0.14, 0.88, mat, 0, -0.05, 2 + i * 0.95));
  }
  // Stone curb rails front & back
  g.add(box(28, 0.55, 1.0, stoneLight, 0, 0.25, -5.8));
  g.add(box(28, 0.55, 1.0, stoneLight, 0, 0.25, 9.8));
  // Stone bridge arch piers below deck
  for (const px of [-10, 0, 10]) {
    g.add(box(2.6, 4.2, 2.6, stoneDark, px, -2.0, -5.8));
    g.add(box(2.9, 0.45, 2.9, stoneLight, px, -0.1, -5.8));
  }

  // --- Glass Bridge Railings with Iron Posts ---
  for (const x of [-12, -8, -4, 0, 4, 8, 12]) {
    g.add(box(0.32, 3.0, 0.32, iron, x, 1.9, -5.8));
    g.add(box(0.5, 0.18, 0.5, brass, x, 3.45, -5.8));
  }
  g.add(box(24.6, 0.22, 0.36, iron, 0, 3.15, -5.8));
  g.add(box(24.6, 0.16, 0.3, iron, 0, 0.85, -5.8));
  for (const px of [-10, -6, -2, 2, 6, 10]) {
    g.add(box(3.65, 2.15, 0.12, glassRail, px, 2.0, -5.8, 0, 0, 0, false));
  }

  // --- Ornate Vintage Lamp Posts ---
  for (const lx of [-6.8, 6.8]) {
    const lz = -5.1;
    g.add(cyl(0.45, 0.6, 0.7, 8, iron, lx, 0.35, lz));
    g.add(cyl(0.16, 0.24, 6.6, 8, iron, lx, 3.9, lz));
    g.add(cyl(0.28, 0.28, 0.22, 8, brass, lx, 7.25, lz));
    // Glass lantern head
    g.add(box(0.85, 1.15, 0.85, lampGlow, lx, 7.9, lz, 0, 0, 0, false));
    g.add(cyl(0.08, 0.72, 0.48, 4, iron, lx, 8.68, lz, 0, Math.PI / 4, 0));
    g.add(box(1.0, 0.14, 1.0, iron, lx, 7.32, lz));
    // Real warm point light for hero rim/fill
    const pl = new THREE.PointLight("#ffbe6b", 12, 24, 1.6);
    pl.position.set(lx, 7.8, lz + 0.5);
    g.add(pl);
  }

  // --- Overhead String Lanterns ---
  const lCount = 7;
  for (let i = 0; i < lCount; i++) {
    const u = i / (lCount - 1);
    const lx = -6.6 + u * 13.2;
    const sag = Math.sin(u * Math.PI) * 1.15;
    const ly = 7.7 - sag;
    const mat = i % 2 === 0 ? lanternWarm : lanternCoral;
    g.add(cyl(0.36, 0.36, 0.62, 10, mat, lx, ly - 0.5, -5.0, 0, 0, 0, false));
    g.add(cyl(0.22, 0.22, 0.12, 8, woodDark, lx, ly - 0.16, -5.0));
    g.add(cyl(0.22, 0.22, 0.12, 8, woodDark, lx, ly - 0.84, -5.0));
  }
  // Cable segments
  for (let i = 0; i < 12; i++) {
    const u0 = i / 12;
    const u1 = (i + 1) / 12;
    const x0 = -6.6 + u0 * 13.2;
    const x1 = -6.6 + u1 * 13.2;
    const y0 = 7.7 - Math.sin(u0 * Math.PI) * 1.15;
    const y1 = 7.7 - Math.sin(u1 * Math.PI) * 1.15;
    const midX = (x0 + x1) / 2;
    const midY = (y0 + y1) / 2;
    const len = Math.hypot(x1 - x0, y1 - y0);
    const ang = Math.atan2(y1 - y0, x1 - x0);
    g.add(box(len, 0.06, 0.06, iron, midX, midY, -5.0, 0, 0, ang, false));
  }

  // --- Foreground Detailed Props ---
  // Wooden bench left
  g.add(box(3.8, 0.22, 1.35, woodPlanks[0], -5.2, 1.1, -3.5));
  g.add(box(3.8, 1.1, 0.2, woodPlanks[1], -5.2, 1.9, -4.1, -0.15, 0, 0));
  for (const bx of [-6.7, -3.7]) {
    g.add(box(0.24, 1.05, 0.24, iron, bx, 0.55, -3.0));
    g.add(box(0.24, 1.85, 0.24, iron, bx, 0.95, -4.05));
  }

  // Planter boxes with greenery & flowers
  for (const fx of [-9.4, 5.4]) {
    const fz = -4.2;
    g.add(box(2.2, 1.0, 1.35, woodDark, fx, 0.5, fz));
    g.add(box(2.4, 0.16, 1.55, woodPlanks[0], fx, 1.02, fz));
    g.add(box(1.9, 0.55, 1.05, grassDark, fx, 1.25, fz));
    // Clusters of leaves & flowers
    g.add(cyl(0.55, 0.45, 0.65, 7, leafA, fx - 0.5, 1.65, fz));
    g.add(cyl(0.6, 0.45, 0.72, 7, leafB, fx + 0.45, 1.72, fz + 0.1));
    g.add(box(0.24, 0.24, 0.24, flowerPink, fx - 0.55, 2.02, fz + 0.2));
    g.add(box(0.22, 0.22, 0.22, flowerGold, fx + 0.35, 2.1, fz + 0.25));
    g.add(box(0.2, 0.2, 0.2, flowerPink, fx + 0.65, 1.98, fz - 0.1));
  }

  // Wooden crates + lantern resting on crate (right side)
  g.add(box(1.7, 1.7, 1.7, woodPlanks[2], 7.4, 0.85, -2.5, 0, 0.22, 0));
  g.add(box(1.82, 0.18, 1.82, woodDark, 7.4, 1.62, -2.5, 0, 0.22, 0));
  g.add(box(1.82, 0.18, 1.82, woodDark, 7.4, 0.18, -2.5, 0, 0.22, 0));
  // Small portable brass lantern sitting on top of the crate
  g.add(cyl(0.32, 0.38, 0.16, 8, brass, 7.4, 1.78, -2.5));
  g.add(box(0.46, 0.62, 0.46, lampGlow, 7.4, 2.15, -2.5, 0, 0.22, 0, false));
  g.add(cyl(0.06, 0.42, 0.3, 6, brass, 7.4, 2.58, -2.5));

  // --- Distant Town Houses on Far Bank ---
  const houses = [
    { x: -16, z: -26, w: 9, h: 10, d: 8, mat: plaster[0], roof: roofRed },
    { x: -5, z: -28, w: 10, h: 13, d: 9, mat: plaster[1], roof: roofBlue },
    { x: 7, z: -25, w: 8.5, h: 9.5, d: 8, mat: plaster[2], roof: roofRed },
    { x: 18, z: -29, w: 11, h: 12, d: 9, mat: plaster[0], roof: roofBlue },
  ];
  for (const h of houses) {
    g.add(box(h.w, h.h, h.d, h.mat, h.x, h.h / 2 + 0.5, h.z));
    // Pitched roof
    const rf = new THREE.Mesh(new THREE.ConeGeometry(h.w * 0.78, 5.2, 4), h.roof);
    rf.position.set(h.x, h.h + 3.0, h.z);
    rf.rotation.y = Math.PI / 4;
    rf.castShadow = true;
    g.add(rf);
    // Warm lit windows
    for (const wx of [-h.w * 0.24, h.w * 0.24]) {
      g.add(box(1.5, 1.9, 0.2, winGlow, h.x + wx, h.h * 0.66 + 0.5, h.z + h.d / 2 + 0.05, 0, 0, 0, false));
      g.add(box(1.5, 1.9, 0.2, winGlow, h.x + wx, h.h * 0.34 + 0.5, h.z + h.d / 2 + 0.05, 0, 0, 0, false));
    }
    // Chimney
    g.add(box(1.3, 3.2, 1.3, stoneDark, h.x + h.w * 0.28, h.h + 3.6, h.z - 1.2));
  }

  // Stylized low-poly trees along riverbank
  const treeSpots = [
    { x: -11, z: -18, s: 1.15 },
    { x: -1, z: -19, s: 1.0 },
    { x: 12, z: -18.5, s: 1.25 },
    { x: -23, z: -20, s: 1.3 },
    { x: 24, z: -20, s: 1.1 },
  ];
  for (const t of treeSpots) {
    g.add(cyl(0.42 * t.s, 0.62 * t.s, 3.4 * t.s, 7, woodDark, t.x, 1.7 * t.s + 0.4, t.z));
    g.add(cyl(0, 2.5 * t.s, 4.2 * t.s, 7, leafA, t.x, 4.6 * t.s + 0.4, t.z));
    g.add(cyl(0, 1.9 * t.s, 3.4 * t.s, 7, leafB, t.x, 6.8 * t.s + 0.4, t.z));
  }

  // --- Sculpted Animal: Articulated Shadow Wolf (sitting left of Jude) ---
  const wolf = new THREE.Group();
  wolf.position.set(2.35, 0.02, -0.35);
  wolf.rotation.y = -0.38;

  // Body & chest ruff
  wolf.add(box(1.35, 1.25, 2.1, furDark, 0, 1.55, -0.15, -0.22, 0, 0));
  wolf.add(box(1.55, 1.15, 1.05, furMid, 0, 1.95, 0.65, -0.08, 0, 0));
  // 4 legs + paws
  wolf.add(box(0.38, 1.5, 0.38, furDark, -0.45, 0.85, 0.72));
  wolf.add(box(0.38, 1.5, 0.38, furDark, 0.45, 0.85, 0.72));
  wolf.add(box(0.44, 0.24, 0.56, furMid, -0.45, 0.14, 0.82));
  wolf.add(box(0.44, 0.24, 0.56, furMid, 0.45, 0.14, 0.82));
  // Seated back haunches
  wolf.add(box(0.55, 0.95, 0.9, furDark, -0.52, 0.65, -0.75, 0.25, 0, 0));
  wolf.add(box(0.55, 0.95, 0.9, furDark, 0.52, 0.65, -0.75, 0.25, 0, 0));
  // Head, snout, ears, eyes
  wolf.add(box(1.05, 0.92, 0.98, furDark, 0, 2.75, 0.95));
  wolf.add(box(0.58, 0.42, 0.68, furMid, 0, 2.58, 1.58));
  wolf.add(box(0.24, 0.16, 0.18, std("#0c0e14", 0.3), 0, 2.72, 1.94));
  // Pointed triangular ears
  const earGeo = new THREE.ConeGeometry(0.2, 0.58, 4);
  const earL = new THREE.Mesh(earGeo, furDark);
  earL.position.set(-0.34, 3.38, 0.88);
  earL.rotation.set(0.15, Math.PI / 4, 0.14);
  const earR = new THREE.Mesh(earGeo, furDark);
  earR.position.set(0.34, 3.38, 0.88);
  earR.rotation.set(0.15, Math.PI / 4, -0.14);
  wolf.add(earL, earR);
  // Glowing amber eyes
  wolf.add(box(0.2, 0.12, 0.08, furEye, -0.27, 2.86, 1.44, 0, 0, 0.12, false));
  wolf.add(box(0.2, 0.12, 0.08, furEye, 0.27, 2.86, 1.44, 0, 0, -0.12, false));
  // Bushy curled tail
  wolf.add(box(0.46, 0.48, 1.35, furMid, 0.25, 0.95, -1.65, 0.45, -0.35, 0));
  wolf.add(box(0.38, 0.4, 0.95, furDark, 0.52, 1.5, -2.15, 0.72, -0.45, 0));
  g.add(wolf);

  // --- Sculpted Magical Object: Glowing Paper Moth hovering near Jude ---
  const moth = new THREE.Group();
  moth.position.set(1.25, 5.55, 0.85);
  moth.rotation.set(0.22, 0.32, -0.12);
  // Body
  moth.add(cyl(0.08, 0.05, 0.78, 6, mothTrim, 0, 0, 0, Math.PI / 2, 0, 0, false));
  // Upper layered wings
  const wL1 = new THREE.Mesh(new THREE.PlaneGeometry(0.95, 0.65), mothWing);
  wL1.position.set(-0.48, 0.18, 0.08);
  wL1.rotation.set(-0.65, 0.12, 0.38);
  const wR1 = new THREE.Mesh(new THREE.PlaneGeometry(0.95, 0.65), mothWing);
  wR1.position.set(0.48, 0.18, 0.08);
  wR1.rotation.set(-0.65, -0.12, -0.38);
  // Lower angled wings
  const wL2 = new THREE.Mesh(new THREE.PlaneGeometry(0.62, 0.48), mothWing);
  wL2.position.set(-0.34, -0.05, -0.26);
  wL2.rotation.set(-0.85, 0.08, 0.25);
  const wR2 = new THREE.Mesh(new THREE.PlaneGeometry(0.62, 0.48), mothWing);
  wR2.position.set(0.34, -0.05, -0.26);
  wR2.rotation.set(-0.85, -0.08, -0.25);
  moth.add(wL1, wR1, wL2, wR2);
  // Soft local light from the moth
  const mothLight = new THREE.PointLight("#ffe2a8", 2.5, 8, 1.8);
  moth.add(mothLight);
  moth.scale.set(0.88, 0.88, 0.88);
  g.add(moth);

  scene.add(g);
}
