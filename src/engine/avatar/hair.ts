// Hair and hats: separate faceted low-poly meshes sitting on the head (head: radius 0.6, height 1.2, origin at the chin).
import * as THREE from "three";

export type HairStyle = "sidePart" | "bob" | "long" | "ponytail" | "tufts" | "bun" | "curly" | "spikyTop" | "bald" | "beanie" | "rainHat" | "crown" | "knightHelm";

const cap = (r: number, h: number, seg = 9) => {
  // faceted dome covering the top of the head
  const g = new THREE.SphereGeometry(r, seg, 4, 0, Math.PI * 2, 0, Math.PI / 2);
  g.scale(1, h / r, 1);
  return g;
};
const add = (grp: THREE.Group, geo: THREE.BufferGeometry, mat: THREE.Material, p: [number, number, number], rot: [number, number, number] = [0, 0, 0], s: [number, number, number] = [1, 1, 1]) => {
  const m = new THREE.Mesh(geo, mat);
  m.position.set(...p); m.rotation.set(...rot); m.scale.set(...s);
  m.castShadow = true;
  grp.add(m);
  return m;
};

export const buildHair = (style: HairStyle, color: string) => {
  const grp = new THREE.Group();
  if (style === "bald") return grp;
  const mat = new THREE.MeshStandardMaterial({ color, roughness: 0.75, flatShading: true });
  const R = 0.66;
  const spike = new THREE.ConeGeometry(0.16, 0.42, 4);
  const box = new THREE.BoxGeometry(1, 1, 1);
  switch (style) {
    case "sidePart": { // H01: smooth swept cap sitting low on the forehead, lower on one side, short pointed sideburns
      const smooth = new THREE.MeshStandardMaterial({ color, roughness: 0.75 });
      // hairline: high over the forehead (tilted back), lower at the back; tilted sideways so one side sits lower
      const dome = new THREE.SphereGeometry(0.71, 16, 8, 0, Math.PI * 2, 0, Math.PI * 0.5);
      add(grp, dome, smooth, [0, 0.8, -0.05], [-0.3, 0, -0.14], [1, 0.86, 1.03]);
      add(grp, new THREE.SphereGeometry(0.3, 10, 6), smooth, [0.22, 1.0, 0.34], [0, 0, -0.3], [1.25, 0.5, 1]); // the swept fringe bulge
      for (const sx of [-1, 1]) add(grp, spike, smooth, [sx * 0.59, 0.72, 0.1], [Math.PI, 0, 0], [0.3, 0.6, 0.8]);
      break;
    }
    case "bob": // H02: shoulder-length straight bob with a straight fringe
      add(grp, cap(R, 0.4), mat, [0, 0.9, 0]);
      add(grp, box, mat, [0, 0.42, -0.34], [0, 0, 0], [1.34, 1.05, 0.66]);
      for (const sx of [-1, 1]) add(grp, box, mat, [sx * 0.6, 0.45, 0], [0, 0, 0], [0.16, 1.0, 0.9]);
      add(grp, box, mat, [0, 0.98, 0.52], [0, 0, 0], [1.1, 0.2, 0.16]);
      break;
    case "long": // H03: long layered hair, one thick lock in front of the shoulder
      add(grp, cap(R + 0.04, 0.48), mat, [0, 0.9, 0]);
      add(grp, box, mat, [0, 0.1, -0.4], [0.08, 0, 0], [1.4, 1.9, 0.6]);
      add(grp, box, mat, [0.62, 0.0, 0.2], [0, 0, 0.08], [0.34, 1.8, 0.4]);
      add(grp, box, mat, [-0.62, 0.45, 0.05], [0, 0, 0], [0.18, 1.0, 0.8]);
      add(grp, spike, mat, [0.2, 0.98, 0.5], [1.75, 0, 0.9], [1.1, 1.1, 0.6]);
      break;
    case "ponytail": // H04
      add(grp, cap(R + 0.02, 0.46), mat, [0, 0.9, 0]);
      add(grp, box, mat, [0, 0.65, -0.3], [0, 0, 0], [1.3, 0.6, 0.7]);
      add(grp, box, mat, [0.5, -0.1, -0.2], [0, 0, 0.12], [0.36, 1.7, 0.36]);
      break;
    case "tufts": // H05
      add(grp, cap(R, 0.36), mat, [0, 0.92, 0]);
      for (let i = 0; i < 6; i++) add(grp, spike, mat, [Math.cos(i * 1.05) * 0.36, 1.2, Math.sin(i * 1.05) * 0.36], [Math.sin(i) * 0.5, 0, Math.cos(i * 2) * 0.5], [0.8, 0.7, 0.8]);
      break;
    case "bun": // H06
      add(grp, cap(R, 0.4), mat, [0, 0.9, 0]);
      add(grp, new THREE.IcosahedronGeometry(0.26, 0), mat, [0, 1.42, -0.1]);
      break;
    case "curly": { // H07: rich fluffy rounded Roblox-style curly hair cluster
      const baseC = new THREE.Color(color);
      const darkC = baseC.clone().multiplyScalar(0.8);
      const lightC = baseC.clone().multiplyScalar(1.18);
      const mMain = new THREE.MeshStandardMaterial({ color: baseC, roughness: 0.72 });
      const mDark = new THREE.MeshStandardMaterial({ color: darkC, roughness: 0.78 });
      const mLight = new THREE.MeshStandardMaterial({ color: lightC, roughness: 0.68 });
      const mats = [mMain, mDark, mLight];
      // Solid rounded inner cap so no bald gaps peek through from any angle
      add(grp, cap(R + 0.03, 0.54, 16), mDark, [0, 0.8, -0.04]);
      for (const bx of [-0.36, 0, 0.36]) add(grp, new THREE.SphereGeometry(0.26, 10, 8), mDark, [bx, 0.68, -0.48]);
      for (const bx of [-0.28, 0.28]) add(grp, new THREE.SphereGeometry(0.23, 10, 8), mMain, [bx, 0.46, -0.46]);
      const puffGeo = new THREE.SphereGeometry(0.24, 10, 8);
      // Outer ring of fluffy curls wrapping forehead, sides & back
      for (let i = 0; i < 12; i++) {
        const a = (i / 12) * Math.PI * 2;
        const rad = 0.54 + (i % 2) * 0.05;
        const py = 0.98 + (i % 3) * 0.07;
        add(grp, puffGeo, mats[i % 3], [Math.cos(a) * rad, py, Math.sin(a) * rad - 0.04], [0, 0, 0], [1.05, 0.95, 1.05]);
      }
      // Mid-top fluffy crown curls
      for (let i = 0; i < 8; i++) {
        const a = (i / 8) * Math.PI * 2 + 0.25;
        add(grp, puffGeo, mats[(i + 1) % 3], [Math.cos(a) * 0.34, 1.24 + (i % 2) * 0.08, Math.sin(a) * 0.34 - 0.03], [0, 0, 0], [1.1, 0.95, 1.05]);
      }
      // Top center + chunky fringe curls dipping over forehead
      add(grp, puffGeo, mLight, [0, 1.38, -0.02], [0, 0, 0], [1.25, 0.95, 1.15]);
      for (const fx of [-0.36, -0.1, 0.18, 0.42]) {
        add(grp, puffGeo, fx > 0 ? mLight : mMain, [fx, 1.03 + (Math.abs(fx) < 0.2 ? 0.04 : 0), 0.54], [0, 0, 0], [0.92, 0.78, 0.78]);
      }
      break;
    }
    case "spikyTop": { // H08: sculpted anime-style spiky Roblox hair with layered bangs & smooth volume
      const baseC = new THREE.Color(color);
      const hiC = baseC.clone().lerp(new THREE.Color("#4f5d75"), 0.25);
      const mMain = new THREE.MeshStandardMaterial({ color: baseC, roughness: 0.62 });
      const mHi = new THREE.MeshStandardMaterial({ color: hiC, roughness: 0.56 });
      // Full rounded base cap + soft back/side volume so zero gaps show from any angle
      add(grp, cap(R + 0.05, 0.56, 16), mMain, [0, 0.8, -0.04]);
      for (const bx of [-0.36, 0, 0.36]) add(grp, new THREE.SphereGeometry(0.28, 10, 8), mMain, [bx, 0.64, -0.44]);
      for (const sx of [-1, 1]) add(grp, new THREE.SphereGeometry(0.24, 10, 8), mMain, [sx * 0.58, 0.72, -0.05], [0, 0, 0], [0.85, 1.1, 1.2]);
      const spGeo = new THREE.ConeGeometry(0.22, 0.72, 5);
      // Outer crown spikes tilted outward dynamically
      for (let i = 0; i < 9; i++) {
        const a = (i / 9) * Math.PI * 2;
        const m = i % 2 === 0 ? mHi : mMain;
        add(grp, spGeo, m, [Math.cos(a) * 0.42, 1.28, Math.sin(a) * 0.4 - 0.04], [Math.sin(a) * 0.55, a, -Math.cos(a) * 0.55], [1.05, 1.15, 0.95]);
      }
      // Tall hero top crest spikes
      add(grp, spGeo, mHi, [0.0, 1.48, -0.02], [-0.25, 0.4, -0.15], [1.2, 1.25, 1.1]);
      add(grp, spGeo, mMain, [-0.22, 1.42, -0.12], [-0.3, 0.8, 0.25], [1.0, 1.15, 1.0]);
      // Sculpted forward forehead bangs
      for (const [fx, fz, rz] of [[-0.36, 0.52, 0.25], [-0.08, 0.58, -0.08], [0.22, 0.56, -0.22], [0.44, 0.46, -0.35]]) {
        add(grp, spGeo, fx === -0.08 ? mHi : mMain, [fx, 1.02, fz], [2.45, 0, rz], [0.82, 0.72, 0.65]);
      }
      break;
    }
    case "rainHat": // a domed hat with a wide brim, lower at the back
      mat.flatShading = false;
      add(grp, cap(R + 0.04, 0.6, 20), mat, [0, 0.8, 0]);
      add(grp, new THREE.CylinderGeometry(R + 0.42, R + 0.5, 0.09, 24), mat, [0, 0.82, -0.06], [-0.12, 0, 0]);
      break;
    case "beanie": // H11
      mat.flatShading = false;
      add(grp, cap(R + 0.03, 0.62, 20), mat, [0, 0.78, 0]);
      add(grp, new THREE.CylinderGeometry(R + 0.06, R + 0.06, 0.2, 20), mat, [0, 0.82, 0]);
      break;
    case "crown": { // Royal golden crown with glowing jewels and white king hair
      const white = new THREE.MeshStandardMaterial({ color: "#f5f5f5", roughness: 0.8 });
      const goldM = new THREE.MeshStandardMaterial({ color: "#ffd43b", emissive: "#f59f00", emissiveIntensity: 0.25, roughness: 0.25, metalness: 0.72 });
      const gemR = new THREE.MeshStandardMaterial({ color: "#ff3b30", emissive: "#ff3b30", emissiveIntensity: 0.75 });
      const gemB = new THREE.MeshStandardMaterial({ color: "#38d9ff", emissive: "#38d9ff", emissiveIntensity: 0.75 });
      add(grp, cap(R, 0.36, 16), white, [0, 0.82, -0.05]);
      for (const sx of [-1, 1]) add(grp, box, white, [sx * 0.58, 0.52, -0.1], [0, 0, 0], [0.22, 0.75, 0.78]);
      // Crown band
      add(grp, new THREE.CylinderGeometry(0.72, 0.68, 0.34, 16), goldM, [0, 1.15, 0]);
      // 6 pointed golden tips
      for (let i = 0; i < 6; i++) {
        const a = (i / 6) * Math.PI * 2;
        add(grp, new THREE.ConeGeometry(0.16, 0.48, 4), goldM, [Math.cos(a) * 0.58, 1.5, Math.sin(a) * 0.58]);
      }
      // Front gems
      add(grp, box, gemR, [0, 1.15, 0.68], [0, 0, Math.PI / 4], [0.18, 0.18, 0.1]);
      add(grp, box, gemB, [-0.36, 1.15, 0.58], [0, -0.5, Math.PI / 4], [0.14, 0.14, 0.1]);
      add(grp, box, gemB, [0.36, 1.15, 0.58], [0, 0.5, Math.PI / 4], [0.14, 0.14, 0.1]);
      break;
    }
    case "knightHelm": { // Sleek knight helmet with golden brow trim and royal blue plume
      const steel = new THREE.MeshStandardMaterial({ color: "#b8c2d1", roughness: 0.32, metalness: 0.68 });
      const goldM = new THREE.MeshStandardMaterial({ color: "#ffd43b", roughness: 0.28, metalness: 0.72 });
      const plume = new THREE.MeshStandardMaterial({ color: "#2256bd", roughness: 0.72 });
      add(grp, cap(R + 0.08, 0.66, 16), steel, [0, 0.82, -0.02]);
      add(grp, box, steel, [0, 0.55, -0.45], [0, 0, 0], [1.38, 0.75, 0.58]);
      // Golden visor brow bar
      add(grp, box, goldM, [0, 0.92, 0.56], [0, 0, 0], [1.22, 0.18, 0.28]);
      // Plume crest
      add(grp, box, goldM, [0, 1.48, -0.05], [0, 0, 0], [0.18, 0.22, 1.15]);
      add(grp, box, plume, [0, 1.72, -0.22], [0.22, 0, 0], [0.24, 0.42, 1.05]);
      break;
    }
  }
  return grp;
};
