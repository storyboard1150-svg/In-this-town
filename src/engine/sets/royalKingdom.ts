// Custom bright-daytime Roblox RPG set: Royal Castle Town & Rune Altar Square (Detail Showcase v2)
// Features procedural brick/cobblestone CanvasTextures, tiered castle with portcullis gatehouse,
// glowing arched windows, flickering wall torches, flanking medieval market stalls, crates/barrels,
// stepped rune altar with 4 glowing crystal pillars, flower hedges, iron lamps, and distant mountains.
import * as THREE from "three";

export interface RoyalKingdomParams {
  showAltar?: boolean;
  showMonument?: boolean;
  showTower?: boolean;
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

const std = (color: string, roughness = 0.84, metalness = 0.05) =>
  new THREE.MeshStandardMaterial({ color, roughness, metalness });

const emissive = (color: string, intensity = 1.0) =>
  new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: intensity, roughness: 0.25 });

/** Generates a crisp repeating stone brick CanvasTexture for castle walls */
function makeBrickTexture(base: string, mortar: string, alt: string, repeatX = 4, repeatY = 2): THREE.CanvasTexture {
  const c = document.createElement("canvas");
  c.width = 256;
  c.height = 256;
  const ctx = c.getContext("2d")!;
  ctx.fillStyle = mortar;
  ctx.fillRect(0, 0, 256, 256);
  const rows = 4;
  const cols = 4;
  const bh = 256 / rows;
  const bw = 256 / cols;
  for (let r = 0; r < rows; r++) {
    const off = (r % 2) * (bw / 2);
    for (let col = -1; col <= cols; col++) {
      ctx.fillStyle = (r * 3 + col * 5) % 3 === 0 ? alt : base;
      ctx.fillRect(col * bw + off + 3, r * bh + 3, bw - 6, bh - 6);
    }
  }
  const tex = new THREE.CanvasTexture(c);
  tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
  tex.repeat.set(repeatX, repeatY);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

/** Generates a warm cobblestone courtyard texture */
function makeCobbleTexture(repeatX = 6, repeatY = 6): THREE.CanvasTexture {
  const c = document.createElement("canvas");
  c.width = 256;
  c.height = 256;
  const ctx = c.getContext("2d")!;
  ctx.fillStyle = "#b5a68e";
  ctx.fillRect(0, 0, 256, 256);
  const colors = ["#e6dbc6", "#ddd0b7", "#d4c5ab", "#ece2cf"];
  const s = 64;
  for (let y = 0; y < 4; y++) {
    for (let x = 0; x < 4; x++) {
      const off = (y % 2) * 18;
      ctx.fillStyle = colors[(x * 7 + y * 3) % colors.length];
      ctx.beginPath();
      ctx.roundRect(((x * s + off) % 256) + 3, y * s + 3, s - 8, s - 8, 8);
      ctx.fill();
    }
  }
  const tex = new THREE.CanvasTexture(c);
  tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
  tex.repeat.set(repeatX, repeatY);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

export function buildRoyalKingdom(scene: THREE.Scene, params: RoyalKingdomParams = {}) {
  const g = new THREE.Group();
  const { showAltar = true, showMonument = true, showTower = false } = params;

  const brickWallTex = makeBrickTexture("#ede5d6", "#c4b7a0", "#e2d7c3", 5, 2.5);
  const brickTowerTex = makeBrickTexture("#efe8da", "#bfb29b", "#e3d9c5", 2, 4);
  const cobbleTex = makeCobbleTexture(5, 6);

  const grass = std("#56b849", 0.9);
  const grassDark = std("#429639", 0.92);
  const stoneWall = new THREE.MeshStandardMaterial({ map: brickWallTex, roughness: 0.85 });
  const stoneTower = new THREE.MeshStandardMaterial({ map: brickTowerTex, roughness: 0.84 });
  const cobble = new THREE.MeshStandardMaterial({ map: cobbleTex, roughness: 0.86 });
  const stoneTrim = std("#bfb39d", 0.82);
  const stoneDark = std("#8c8376", 0.88);
  const gold = std("#f2c230", 0.34, 0.58);
  const goldGlow = emissive("#ffd43b", 0.85);
  const amberGlow = emissive("#ffbe5c", 1.1);
  const royalBlue = std("#2256bd", 0.72);
  const roofTeal = std("#1c6e87", 0.72);
  const roofNavy = std("#184e73", 0.74);
  const bannerRed = std("#d93832", 0.74);
  const cream = std("#fff6e6", 0.85);
  const wood = std("#8a542d", 0.82);
  const woodDark = std("#5c361c", 0.86);
  const darkIron = std("#282c36", 0.55, 0.55);
  const leaf = std("#38963e", 0.88);
  const leafBright = std("#52c458", 0.86);
  const altarDark = std("#2a3245", 0.62, 0.3);
  const cyanGlow = emissive("#38d9ff", 1.25);
  const whiteCloud = std("#ffffff", 0.95);
  const mountainA = std("#7a9ab8", 0.95);
  const mountainB = std("#6081a3", 0.95);

  // --- Ground Lawn + Textured Cobblestone Courtyard + Curbs ---
  g.add(box(140, 0.5, 140, grass, 0, -0.32, -12, 0, 0, 0, false));
  g.add(box(20, 0.16, 27, cobble, 0, -0.06, -4.5, 0, 0, 0, false));
  // Raised stone side curbs
  g.add(box(0.85, 0.34, 27, stoneTrim, -10.2, 0.1, -4.5));
  g.add(box(0.85, 0.34, 27, stoneTrim, 10.2, 0.1, -4.5));
  // Center red royal carpet runner leading up to the castle gate
  g.add(box(4.2, 0.04, 15.5, bannerRed, 0, 0.03, -10.2, 0, 0, 0, false));
  g.add(box(0.32, 0.05, 15.5, gold, -2.0, 0.035, -10.2, 0, 0, 0, false));
  g.add(box(0.32, 0.05, 15.5, gold, 2.0, 0.035, -10.2, 0, 0, 0, false));

  // --- Distant Layered Mountain Range Behind Castle ---
  const addMtn = (x: number, z: number, r: number, h: number, m: THREE.Material) => {
    const cone = new THREE.Mesh(new THREE.ConeGeometry(r, h, 5), m);
    cone.position.set(x, h * 0.5 - 0.5, z);
    cone.rotation.y = x * 0.17;
    g.add(cone);
  };
  addMtn(-28, -42, 18, 28, mountainB);
  addMtn(-14, -46, 16, 24, mountainA);
  addMtn(16, -45, 17, 26, mountainA);
  addMtn(30, -41, 19, 30, mountainB);

  // --- Royal Castle: Gatehouse + Battlements + 4 Tiered Towers ---
  const castle = new THREE.Group();
  castle.position.set(0, 0, -18.5);
  // Curtain walls
  castle.add(box(28, 8.8, 3.8, stoneWall, 0, 4.4, 0));
  castle.add(box(28.4, 0.55, 4.2, stoneTrim, 0, 8.9, 0));
  // Battlement crenellations + golden caps
  for (let x = -12.6; x <= 12.6; x += 2.8) {
    castle.add(box(1.45, 1.35, 4.25, stoneTrim, x, 9.75, 0));
    castle.add(box(1.55, 0.3, 4.35, gold, x, 10.52, 0));
  }
  // Recessed Gatehouse Arch with Iron Portcullis Bars
  castle.add(box(7.8, 7.8, 4.8, stoneTrim, 0, 3.9, 0.45));
  castle.add(box(5.6, 5.8, 4.9, darkIron, 0, 2.9, 0.5));
  // Vertical portcullis bars
  for (let bx = -2.0; bx <= 2.0; bx += 0.8) {
    castle.add(box(0.18, 5.6, 0.18, stoneDark, bx, 2.9, 3.0));
  }
  // Golden gate arch crown trim
  castle.add(box(6.6, 0.65, 5.2, gold, 0, 6.0, 0.5));
  castle.add(box(1.6, 1.6, 0.4, goldGlow, 0, 7.1, 2.95, 0, 0, Math.PI / 4, false));

  // Wall torches flanking the gate
  for (const tx of [-4.4, 4.4]) {
    castle.add(box(0.28, 1.1, 0.28, darkIron, tx, 4.2, 2.65));
    castle.add(box(0.58, 0.72, 0.58, amberGlow, tx, 5.05, 2.65, 0, 0, 0, false));
  }

  // Twin Main Front Towers (left/right)
  const addTower = (tx: number, tz: number, tw: number, th: number, roofMat: THREE.Material) => {
    castle.add(box(tw, th, tw, stoneTower, tx, th / 2, tz));
    // Stone base plinth
    castle.add(box(tw + 0.6, 1.5, tw + 0.6, stoneDark, tx, 0.75, tz));
    // Mid cornice band
    castle.add(box(tw + 0.45, 0.45, tw + 0.45, gold, tx, th * 0.52, tz));
    // Upper corbel lip
    castle.add(box(tw + 0.8, 0.7, tw + 0.8, stoneTrim, tx, th + 0.25, tz));
    castle.add(box(tw + 0.9, 0.3, tw + 0.9, gold, tx, th + 0.72, tz));
    // Tall pyramidal shingled roof
    const roof = new THREE.Mesh(new THREE.ConeGeometry(tw * 0.78, 5.6, 4), roofMat);
    roof.position.set(tx, th + 3.55, tz);
    roof.rotation.y = Math.PI / 4;
    roof.castShadow = true;
    castle.add(roof);
    // Golden spire + fluttering banner
    castle.add(cyl(0.11, 0.14, 2.6, 8, gold, tx, th + 6.9, tz));
    castle.add(box(2.3, 1.05, 0.14, bannerRed, tx + 1.15, th + 7.5, tz));
    // Glowing arched window on tower front
    castle.add(box(1.15, 2.2, 0.22, darkIron, tx, th * 0.72, tz + tw / 2 + 0.05));
    castle.add(box(0.85, 1.85, 0.26, goldGlow, tx, th * 0.72, tz + tw / 2 + 0.08, 0, 0, 0, false));
    // Plus emblem mid-tower
    castle.add(box(0.75, 2.4, 0.24, goldGlow, tx, th * 0.34, tz + tw / 2 + 0.06, 0, 0, 0, false));
    castle.add(box(2.0, 0.75, 0.24, goldGlow, tx, th * 0.34, tz + tw / 2 + 0.06, 0, 0, 0, false));
  };

  addTower(-9.4, 0.4, 5.8, 13.5, roofTeal);
  addTower(9.4, 0.4, 5.8, 13.5, roofTeal);
  // Rear corner turrets for depth
  addTower(-14.6, -2.5, 4.6, 11.2, roofNavy);
  addTower(14.6, -2.5, 4.6, 11.2, roofNavy);

  // Center Grand Keep
  castle.add(box(9.8, 15.8, 6.4, stoneTower, 0, 7.9, -2.8));
  castle.add(box(10.6, 0.75, 7.0, gold, 0, 15.9, -2.8));
  castle.add(box(1.6, 3.0, 0.25, goldGlow, 0, 11.8, 0.48, 0, 0, 0, false));
  // Hanging royal blue wall banners
  for (const bx of [-5.8, 5.8]) {
    castle.add(box(1.9, 5.0, 0.2, royalBlue, bx, 5.6, 1.98));
    castle.add(box(1.98, 0.45, 0.24, gold, bx, 3.15, 2.0));
    castle.add(box(0.7, 1.4, 0.25, goldGlow, bx, 6.2, 2.0, 0, 0, 0, false));
  }
  g.add(castle);

  // --- Giant Sculpted Golden Boot Monument ---
  if (showMonument) {
    const mon = new THREE.Group();
    mon.position.set(0, 19.6, -21.2);
    // Pedestal crown base
    mon.add(box(5.8, 1.4, 2.4, stoneTrim, 0.8, -3.5, 0));
    mon.add(box(3.4, 8.2, 1.35, gold, 0, 1.4, 0));
    mon.add(box(6.5, 2.8, 1.45, gold, 1.5, -1.7, 0));
    mon.add(box(2.2, 2.0, 1.55, goldGlow, 0, 4.4, 0.08, 0, 0, 0, false));
    mon.add(box(5.8, 0.75, 1.55, cyanGlow, 1.3, -2.9, 0.08, 0, 0, 0, false));
    // Side wing fins
    mon.add(box(2.2, 0.85, 0.45, cream, -2.3, 3.4, 0, 0, 0, 0.45));
    mon.add(box(2.2, 0.85, 0.45, cream, -2.5, 2.2, 0, 0, 0, 0.28));
    g.add(mon);
  }

  // --- Flanking Medieval Market Stalls (Left & Right Courtyard!) ---
  const addStall = (x: number, z: number, ry: number, stripeA: THREE.Material) => {
    const st = new THREE.Group();
    st.position.set(x, 0, z);
    st.rotation.y = ry;
    st.add(box(5.2, 2.1, 2.4, wood, 0, 1.05, 0));
    st.add(box(5.6, 0.24, 2.75, woodDark, 0, 2.18, 0));
    // Posts
    for (const [px, pz] of [[-2.35, -0.95], [2.35, -0.95], [-2.35, 0.95], [2.35, 0.95]]) {
      st.add(box(0.24, 4.8, 0.24, woodDark, px, 2.4, pz));
    }
    // Striped awning
    for (let i = 0; i < 6; i++) {
      st.add(box(0.92, 0.22, 3.4, i % 2 === 0 ? stripeA : cream, -2.3 + i * 0.92, 4.65, 0.1, 0.18, 0, 0));
    }
    // Hanging glowing lantern
    st.add(box(0.42, 0.52, 0.42, amberGlow, 0, 4.1, 1.25, 0, 0, 0, false));
    // Counter display boxes (mini boots / potions)
    st.add(box(0.7, 0.7, 0.7, goldGlow, -1.2, 2.65, 0.1, 0, 0.2, 0, false));
    st.add(box(0.65, 0.85, 0.65, cyanGlow, 0.0, 2.7, 0.0, 0, -0.2, 0, false));
    st.add(box(0.75, 0.55, 0.75, bannerRed, 1.2, 2.58, 0.1, 0, 0.1, 0));
    g.add(st);
  };
  addStall(-8.4, -7.8, 0.35, royalBlue);
  addStall(8.4, -7.8, -0.35, bannerRed);

  // Wooden crates & barrels near stalls
  const addCrate = (x: number, z: number, s = 1.0) => {
    g.add(box(1.1 * s, 1.1 * s, 1.1 * s, wood, x, 0.55 * s, z, 0, x * 0.4, 0));
    g.add(box(1.16 * s, 0.14 * s, 1.16 * s, woodDark, x, 0.55 * s, z, 0, x * 0.4, 0));
  };
  addCrate(-6.2, -9.8, 1.0);
  addCrate(-5.3, -10.2, 0.75);
  addCrate(6.4, -9.6, 0.95);
  g.add(cyl(0.55, 0.5, 1.35, 10, wood, 5.5, 0.68, -10.1));
  g.add(cyl(0.57, 0.57, 0.12, 10, darkIron, 5.5, 0.95, -10.1));

  // --- Iron Streetlamps with Warm Glowing Globes ---
  const addLamp = (x: number, z: number) => {
    g.add(cyl(0.14, 0.22, 6.2, 8, darkIron, x, 3.1, z));
    g.add(cyl(0.4, 0.46, 0.25, 8, stoneDark, x, 0.12, z));
    g.add(box(0.66, 0.85, 0.66, amberGlow, x, 6.55, z, 0, 0, 0, false));
    g.add(box(0.9, 0.18, 0.9, darkIron, x, 7.05, z, 0, 0, 0, false));
  };
  addLamp(-5.4, -1.8);
  addLamp(5.4, -1.8);
  addLamp(-5.6, -13.2);
  addLamp(5.6, -13.2);

  // --- Layered Flower Hedges & Stylized Trees ---
  const addHedge = (x: number, z: number, len: number) => {
    g.add(box(1.5, 1.35, len, leaf, x, 0.68, z));
    g.add(box(1.15, 0.55, len - 0.3, leafBright, x, 1.5, z));
    // Colorful flower dots
    for (let f = -len / 2 + 0.8; f <= len / 2 - 0.8; f += 1.4) {
      g.add(box(0.32, 0.28, 0.32, f > 0 ? goldGlow : bannerRed, x + 0.42, 1.35, z + f, 0, 0, 0, false));
    }
  };
  addHedge(-10.8, -3.5, 6.5);
  addHedge(10.8, -3.5, 6.5);

  const addTree = (x: number, z: number, s = 1.0) => {
    g.add(cyl(0.4 * s, 0.5 * s, 3.2 * s, 8, woodDark, x, 1.6 * s, z));
    g.add(box(3.0 * s, 2.5 * s, 3.0 * s, leaf, x, 4.1 * s, z));
    g.add(box(2.1 * s, 1.8 * s, 2.1 * s, leafBright, x, 5.8 * s, z));
  };
  addTree(-12.2, -11.5, 1.25);
  addTree(12.2, -11.5, 1.25);
  addTree(-13.4, -2.2, 1.05);
  addTree(13.4, -2.2, 1.05);

  // --- Upgraded Stepped Summoning Altar with 4 Glowing Crystal Pillars ---
  if (showAltar) {
    const al = new THREE.Group();
    al.position.set(0, 0, -4.6);
    // Stepped octagonal dais
    al.add(cyl(3.25, 3.55, 0.32, 8, stoneTrim, 0, 0.16, 0));
    al.add(cyl(2.65, 2.9, 0.36, 8, altarDark, 0, 0.44, 0));
    al.add(cyl(2.35, 2.35, 0.08, 24, cyanGlow, 0, 0.64, 0, 0, 0, 0, false));
    const ring = new THREE.Mesh(new THREE.TorusGeometry(2.0, 0.09, 10, 32), cyanGlow);
    ring.rotation.x = Math.PI / 2;
    ring.position.y = 0.7;
    al.add(ring);
    const outerRing = new THREE.Mesh(new THREE.TorusGeometry(2.55, 0.06, 8, 32), gold);
    outerRing.rotation.x = Math.PI / 2;
    outerRing.position.y = 0.65;
    al.add(outerRing);
    // 4 Corner rune pillars with floating cyan crystal diamonds
    for (const [px, pz] of [[-2.6, -2.0], [2.6, -2.0], [-2.6, 2.0], [2.6, 2.0]]) {
      al.add(box(0.55, 1.85, 0.55, stoneDark, px, 0.92, pz));
      al.add(box(0.7, 0.2, 0.7, gold, px, 1.9, pz));
      al.add(box(0.45, 0.45, 0.45, cyanGlow, px, 2.42, pz, Math.PI / 4, Math.PI / 4, 0, false));
    }
    // Soft translucent energy pillar
    const beam = new THREE.Mesh(
      new THREE.CylinderGeometry(1.1, 1.5, 14, 20, 1, true),
      new THREE.MeshBasicMaterial({ color: "#38d9ff", transparent: true, opacity: 0.16, side: THREE.DoubleSide }),
    );
    beam.position.y = 7.5;
    al.add(beam);
    g.add(al);
  }

  // --- Optional 1,000-Step Sky Tower ---
  if (showTower) {
    const tw = new THREE.Group();
    tw.position.set(0, 0, -10);
    for (let i = 0; i < 12; i++) {
      tw.add(box(6.0, 0.6, 2.2, i % 2 === 0 ? stoneTower : gold, 0, i * 1.15 + 0.3, -i * 1.0));
    }
    g.add(tw);
  }

  // --- Floating Puffy White Daytime Clouds ---
  for (const [cx, cy, cz, cs] of [
    [-13, 21, -30, 3.3],
    [12, 23, -32, 3.7],
    [0, 29, -35, 3.6],
  ]) {
    g.add(box(cs * 2.5, cs * 0.9, cs * 1.0, whiteCloud, cx, cy, cz, 0, 0, 0, false));
    g.add(box(cs * 1.4, cs * 0.7, cs * 0.9, whiteCloud, cx - cs * 0.4, cy + cs * 0.55, cz, 0, 0, 0, false));
  }

  scene.add(g);
}
