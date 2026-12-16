/**
 * scene.ts rev-2 — D3 THE WATER CYCLE (cinematic rev-2 visual system, docs/D3-WATER-CYCLE-SPEC.md).
 * Victorian field-journal plate: a tall landscape cross-section relief —
 * sea basin (right) → beach → coastal plain → river valley → hills → mountains (left),
 * sky above, geological strata + aquifer + fossils below. The hydrologic cycle animates
 * continuously. Every animated element = pure function of t + fixed seeds (hydro-kernel).
 * NO Math.random, NO Date — determinism law.
 */
import {project, cameraAt, CamKey, Camera, Vec3} from './kernel/render-kernel';
import {
  hash01, cycleClock, marchPhase, evapParticle, rainStreak, waveY, cloudPuff,
  snowGlitter, meltDrop, seepDot, sunRayLen, shimmerX, tideX, riverDash,
} from './kernel/hydro-kernel';

// ============================== palette (ART-STYLE law) ==============================
const PAPER = '#F5EAD4';
const PAPER_SH = '#E7D6B8';
const INK = '#302B26';
const RED = '#AD4032';          // ONE emphasis: the sun
const SAGE = '#566C5B';
const SAGE_DK = '#3E4F44';
const TEAL = '#2E7D8A';
const TEAL_DEEP = '#1B4E5C';
const OCHRE = '#B98A4F';
const UMBER = '#7A5A38';
const SNOW = '#F7F1E3';
const SKY_HI = '#D8E9E8';
const SKY_LO = '#F2E8D2';

// ============================== world layout ==============================
const SLAB = {x0: -1.50, x1: 1.70, y0: -0.55, y1: 2.55, z0: 0, z1: 0.55};
const FZ = 0.55;
const PZ = 0.60;

// terrain profile keypoints (x, y) — smooth cosine interpolation
const PROF: Array<[number, number]> = [
  [-1.50, 1.42], [-1.38, 1.72], [-1.24, 2.02], [-1.10, 1.86], [-0.96, 2.10],
  [-0.82, 1.88], [-0.68, 1.62], [-0.54, 1.38], [-0.40, 1.18], [-0.26, 0.98],
  [-0.12, 0.80], [0.02, 0.64], [0.16, 0.52], [0.32, 0.42], [0.50, 0.32],
  [0.68, 0.22], [0.84, 0.12], [0.98, 0.04], [1.10, 0.0],
  [1.24, -0.12], [1.42, -0.26], [1.58, -0.32], [1.70, -0.32],
];
function profileY(x: number): number {
  if (x <= PROF[0][0]) return PROF[0][1];
  for (let i = 0; i < PROF.length - 1; i++) {
    const [ax, ay] = PROF[i], [bx, by] = PROF[i + 1];
    if (x >= ax && x <= bx) {
      const u = (x - ax) / (bx - ax || 1);
      return ay + (by - ay) * (0.5 - 0.5 * Math.cos(u * Math.PI));
    }
  }
  return PROF[PROF.length - 1][1];
}

const SEA_X0 = 1.02;           // shoreline
const SEA_Y = 0.0;             // sea level

// river course: mountain valley → plain → estuary (embedded slightly below the surface)
const RIVER: Array<[number, number]> = [
  [-0.92, 1.52], [-0.76, 1.32], [-0.60, 1.12], [-0.46, 0.96], [-0.32, 0.80],
  [-0.18, 0.66], [-0.04, 0.54], [0.12, 0.44], [0.30, 0.345], [0.50, 0.255],
  [0.70, 0.16], [0.88, 0.07], [1.04, 0.005],
];
function riverPoint(u: number): [number, number] {
  const n = RIVER.length - 1;
  const f = Math.max(0, Math.min(1, u)) * n;
  const i = Math.min(n - 1, Math.floor(f));
  const s = f - i, sm = s * s * (3 - 2 * s);
  return [RIVER[i][0] + (RIVER[i + 1][0] - RIVER[i][0]) * sm, RIVER[i][1] + (RIVER[i + 1][1] - RIVER[i][1]) * sm];
}

// ============================== camera (ADR-0016) ==============================
export const CAM_KEYS: CamKey[] = [
  {f: 0,   pos: [0.50, 1.55, 8.40], target: [0.10, 1.05, 0.28], fov: 42},   // establish (whole)
  {f: 60,  pos: [1.66, 0.66, 2.35], target: [1.33, 0.30, 0.30], fov: 43},   // sea + evaporation hero (C1 reframe 2026-12-16: close + frontal, sea/plumes fill portrait)
  {f: 135, pos: [0.60, 2.30, 5.20], target: [-0.85, 1.55, 0.32], fov: 41},  // wind band + peaks hero
  {f: 225, pos: [0.30, 1.75, 7.80], target: [0.10, 1.15, 0.28], fov: 42},   // PULLED BACK — whole cross-section (battery item 4)
  {f: 300, pos: [-2.20, 1.95, 4.20], target: [-0.95, 1.35, 0.32], fov: 43}, // rain + snow line hero
  {f: 380, pos: [-1.00, 1.85, 6.60], target: [0.05, 1.10, 0.28], fov: 41},  // pull back
  {f: 450, pos: [0.50, 1.55, 8.40], target: [0.10, 1.05, 0.28], fov: 42},   // loop close ≈ f0
];

// ============================== grain (LCG, module-cached) ==============================
const GRAIN = 160;
let grainTile: CanvasPattern | null = null;
function grainPattern(ctx: CanvasRenderingContext2D): CanvasPattern | null {
  if (grainTile) return grainTile;
  const c = document.createElement('canvas');
  c.width = GRAIN; c.height = GRAIN;
  const g = c.getContext('2d');
  if (!g) return null;
  const img = g.createImageData(GRAIN, GRAIN);
  let s = 123456789;
  for (let i = 0; i < GRAIN * GRAIN; i++) {
    s = (Math.imul(s, 1664525) + 1013904223) >>> 0;
    const v = 128 + (((s >>> 16) & 255) - 128) * 0.28;
    img.data[i * 4] = v; img.data[i * 4 + 1] = v; img.data[i * 4 + 2] = v; img.data[i * 4 + 3] = 255;
  }
  g.putImageData(img, 0, 0);
  grainTile = ctx.createPattern(c, 'repeat');
  return grainTile;
}

// ============================== projection bridge ==============================
let cam: Camera = {pos: [0, 0, 8], target: [0, 0, 0], fov: 42};
const VW = 1080, VH = 1920;
function px(x: number, y: number, z: number): [number, number] {
  const p = project([x, y, z] as Vec3, cam, VW, VH);
  return [p.x, p.y];
}
function facePath(ctx: CanvasRenderingContext2D, pts: Array<[number, number]>, close = false): void {
  pts.forEach(([x, y], i) => {
    const [sx, sy] = px(x, y, FZ);
    if (i === 0) ctx.moveTo(sx, sy); else ctx.lineTo(sx, sy);
  });
  if (close) ctx.closePath();
}

// ============================== grade (cinematic rev-2) ==============================
function applyGrade(ctx: CanvasRenderingContext2D): void {
  const warm = ctx.createLinearGradient(VW * 0.35, 0, VW, VH * 0.55);
  warm.addColorStop(0, 'rgba(255,214,160,0)');
  warm.addColorStop(1, 'rgba(255,214,160,0.10)');
  ctx.fillStyle = warm; ctx.fillRect(0, 0, VW, VH);
  const cool = ctx.createLinearGradient(0, VH, VW * 0.75, VH * 0.35);
  cool.addColorStop(0, 'rgba(38,74,96,0.12)');
  cool.addColorStop(1, 'rgba(38,74,96,0)');
  ctx.fillStyle = cool; ctx.fillRect(0, 0, VW, VH);
  const vg = ctx.createRadialGradient(VW / 2, VH / 2, VH * 0.30, VW / 2, VH / 2, VH * 0.78);
  vg.addColorStop(0, 'rgba(30,22,12,0)');
  vg.addColorStop(1, 'rgba(30,22,12,0.30)');
  ctx.fillStyle = vg; ctx.fillRect(0, 0, VW, VH);
  const gp = grainPattern(ctx);
  if (gp) { ctx.save(); ctx.globalAlpha = 0.055; ctx.fillStyle = gp; ctx.fillRect(0, 0, VW, VH); ctx.restore(); }
}

// ============================== page + slab ==============================
function drawPage(ctx: CanvasRenderingContext2D): void {
  const bg = ctx.createLinearGradient(0, 0, VW, VH);
  bg.addColorStop(0, '#F7EDD9');
  bg.addColorStop(1, PAPER_SH);
  ctx.fillStyle = bg; ctx.fillRect(0, 0, VW, VH);
  ctx.save();
  ctx.strokeStyle = 'rgba(120,96,60,0.055)'; ctx.lineWidth = 1;
  for (let y = 0; y < VH; y += 26) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(VW, y); ctx.stroke(); }
  ctx.restore();
  // double-rule plate border
  const [bx0, by0] = px(SLAB.x0 - 0.10, SLAB.y1 + 0.12, FZ);
  const [bx1, by1] = px(SLAB.x1 + 0.10, SLAB.y0 - 0.12, FZ);
  ctx.strokeStyle = 'rgba(48,43,38,0.55)'; ctx.lineWidth = 3;
  ctx.strokeRect(Math.min(bx0, bx1), Math.min(by0, by1), Math.abs(bx1 - bx0), Math.abs(by1 - by0));
  ctx.lineWidth = 1;
  ctx.strokeRect(Math.min(bx0, bx1) + 9, Math.min(by0, by1) + 9, Math.abs(bx1 - bx0) - 18, Math.abs(by1 - by0) - 18);
}

function drawSlab(ctx: CanvasRenderingContext2D): void {
  // cast shadow on the page (sun up-right → shadow down-left)
  ctx.save();
  ctx.fillStyle = 'rgba(60,44,26,0.16)';
  ctx.beginPath();
  const corners: Array<[number, number]> = [
    [SLAB.x0 - 0.11, SLAB.y0 - 0.17], [SLAB.x1 - 0.11, SLAB.y0 - 0.17],
    [SLAB.x1 - 0.11, SLAB.y1 - 0.17], [SLAB.x0 - 0.11, SLAB.y1 - 0.17],
  ];
  facePath(ctx, corners, true);
  ctx.fill();
  ctx.restore();
  // extruded sides
  const side = (pts: Array<[number, number, number]>, fill: string) => {
    ctx.beginPath();
    pts.forEach(([x, y, z], i) => {
      const [sx, sy] = px(x, y, z);
      if (i === 0) ctx.moveTo(sx, sy); else ctx.lineTo(sx, sy);
    });
    ctx.closePath(); ctx.fillStyle = fill; ctx.fill();
  };
  side([[SLAB.x1, SLAB.y0, SLAB.z0], [SLAB.x1, SLAB.y1, SLAB.z0], [SLAB.x1, SLAB.y1, FZ], [SLAB.x1, SLAB.y0, FZ]], '#D8C29E');
  side([[SLAB.x0, SLAB.y0, SLAB.z0], [SLAB.x1, SLAB.y0, SLAB.z0], [SLAB.x1, SLAB.y0, FZ], [SLAB.x0, SLAB.y0, FZ]], '#C9B28A');
  // sky face
  const sky = ctx.createLinearGradient(0, 60, 0, 1200);
  sky.addColorStop(0, SKY_HI);
  sky.addColorStop(0.62, SKY_LO);
  sky.addColorStop(1, '#EFE2C6');
  ctx.beginPath();
  facePath(ctx, [[SLAB.x0, SLAB.y0], [SLAB.x1, SLAB.y0], [SLAB.x1, SLAB.y1], [SLAB.x0, SLAB.y1]], true);
  ctx.fillStyle = sky; ctx.fill();
}

// ============================== sun (the one RED emphasis) ==============================
function drawSun(ctx: CanvasRenderingContext2D, t: number): void {
  const [sx, sy] = px(1.30, 2.10, PZ);
  const [ex] = px(1.30 + 0.14, 2.10, PZ);
  const r = Math.abs(ex - sx);
  const halo = ctx.createRadialGradient(sx, sy, r * 0.4, sx, sy, r * 3.2);
  halo.addColorStop(0, 'rgba(255,224,170,0.85)');
  halo.addColorStop(0.5, 'rgba(255,214,150,0.26)');
  halo.addColorStop(1, 'rgba(255,214,150,0)');
  ctx.fillStyle = halo;
  ctx.beginPath(); ctx.arc(sx, sy, r * 3.2, 0, Math.PI * 2); ctx.fill();
  // engraved rays — irregular lengths (not clipart)
  ctx.save();
  ctx.translate(sx, sy);
  ctx.rotate(t * 0.0016);
  for (let i = 0; i < 12; i++) {
    const ang = (i / 12) * Math.PI * 2 + hash01(i, 5) * 0.12;
    const L = r * sunRayLen(t, i, 3, 1.35 + 0.55 * ((i * 7) % 3));
    ctx.beginPath();
    ctx.moveTo(Math.cos(ang) * r * 1.18, Math.sin(ang) * r * 1.18);
    ctx.lineTo(Math.cos(ang) * (r * 1.18 + L), Math.sin(ang) * (r * 1.18 + L));
    ctx.strokeStyle = i % 3 === 0 ? 'rgba(196,118,58,0.85)' : 'rgba(204,134,74,0.6)';
    ctx.lineWidth = r * (i % 2 ? 0.055 : 0.10);
    ctx.lineCap = 'round';
    ctx.stroke();
  }
  ctx.restore();
  const disc = ctx.createRadialGradient(sx - r * 0.35, sy - r * 0.35, r * 0.2, sx, sy, r);
  disc.addColorStop(0, '#D9694F');
  disc.addColorStop(1, RED);
  ctx.beginPath(); ctx.arc(sx, sy, r, 0, Math.PI * 2);
  ctx.fillStyle = disc; ctx.fill();
  ctx.lineWidth = Math.max(2, r * 0.055);
  ctx.strokeStyle = 'rgba(48,43,38,0.8)'; ctx.stroke();
  // engraved inner stipple
  ctx.save();
  ctx.clip();
  ctx.fillStyle = 'rgba(120,40,20,0.25)';
  for (let i = 0; i < 26; i++) {
    const a = hash01(i, 9) * Math.PI * 2, rr = r * (0.25 + 0.65 * hash01(i, 15));
    ctx.fillRect(sx + Math.cos(a) * rr, sy + Math.sin(a) * rr, 3, 3);
  }
  ctx.restore();
}

// ============================== sky life ==============================
function drawShimmer(ctx: CanvasRenderingContext2D, t: number): void {
  ctx.save();
  ctx.strokeStyle = 'rgba(255,222,170,0.22)';
  ctx.lineWidth = 3; ctx.lineCap = 'round';
  for (let i = 0; i < 12; i++) {
    const x = 1.02 + (i % 6) * 0.11;
    const y = 0.38 + Math.floor(i / 6) * 0.12;
    const dx = shimmerX(t, i, 5, 0.05);
    const [x1, y1] = px(x + dx, y, PZ);
    const [x2, y2] = px(x + dx + 0.11, y, PZ);
    ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
  }
  ctx.restore();
}

function drawWind(ctx: CanvasRenderingContext2D, t: number): void {
  ctx.save();
  ctx.lineCap = 'round';
  for (let i = 0; i < 7; i++) {
    const ph = marchPhase(t, 0.004 + i * 0.0004);
    const y = 1.62 + (i % 3) * 0.22 + 0.04 * Math.sin(t * 0.01 + i);
    const x = -1.35 + ph * 3.0;
    const len = 0.38 + 0.14 * ((i % 2) ? 1 : 0.6);
    const [x1, y1] = px(x, y, PZ + 0.02);
    const [x2, y2] = px(x + len, y + 0.04, PZ + 0.02);
    const g = ctx.createLinearGradient(x1, y1, x2, y2);
    g.addColorStop(0, 'rgba(90,120,120,0)');
    g.addColorStop(0.5, 'rgba(90,120,120,0.42)');
    g.addColorStop(1, 'rgba(90,120,120,0)');
    ctx.strokeStyle = g;
    ctx.lineWidth = 5 + (i % 3) * 2;
    ctx.beginPath(); ctx.moveTo(x1, y1); ctx.quadraticCurveTo((x1 + x2) / 2, Math.min(y1, y2) - 30, x2, y2); ctx.stroke();
  }
  ctx.restore();
}

function drawClouds(ctx: CanvasRenderingContext2D, t: number): void {
  const base: Array<[number, number, number]> = [
    [-1.14, 2.52, 0.30], [-0.86, 2.62, 0.38], [-0.58, 2.50, 0.32],
    [-0.34, 2.56, 0.27], [-0.98, 2.41, 0.27], [-0.68, 2.41, 0.29],
  ];
  for (let i = 0; i < base.length; i++) {
    const [cx, cy, r] = base[i];
    const c = cloudPuff(t, i, 11, cx, cy);
    const [sx, sy] = px(c.x, c.y, PZ + 0.10);
    const [ex] = px(c.x + r * c.s, c.y, PZ + 0.10);
    const R = Math.abs(ex - sx);
    const lobes: Array<[number, number, number]> = [
      [0, 0, 1], [-0.62, 0.12, 0.72], [0.62, 0.14, 0.74], [-0.30, -0.18, 0.62], [0.34, -0.16, 0.60],
    ];
    ctx.save();
    ctx.globalAlpha = Math.min(1, Math.max(0, c.a));
    // shaded underside layer (grey wash)
    for (const [lx, ly, lr] of lobes) {
      const g0 = ctx.createRadialGradient(sx + lx * R, sy + ly * R + R * 0.22, 0, sx + lx * R, sy + ly * R + R * 0.22, R * lr);
      g0.addColorStop(0, 'rgba(158,164,162,0.55)');
      g0.addColorStop(1, 'rgba(158,164,162,0)');
      ctx.fillStyle = g0;
      ctx.beginPath(); ctx.arc(sx + lx * R, sy + ly * R + R * 0.22, R * lr, 0, Math.PI * 2); ctx.fill();
    }
    for (const [lx, ly, lr] of lobes) {
      const g = ctx.createRadialGradient(sx + lx * R, sy + ly * R - R * 0.3, R * lr * 0.15, sx + lx * R, sy + ly * R, R * lr);
      g.addColorStop(0, 'rgba(250,247,238,0.98)');
      g.addColorStop(0.75, 'rgba(238,232,218,0.9)');
      g.addColorStop(1, 'rgba(226,218,200,0.0)');
      ctx.fillStyle = g;
      ctx.beginPath(); ctx.arc(sx + lx * R, sy + ly * R, R * lr, 0, Math.PI * 2); ctx.fill();
    }
    // C4 soft under-shading (2026-12-16): multiply wash beneath the puff
    ctx.save();
    ctx.globalCompositeOperation = 'multiply';
    const gu = ctx.createRadialGradient(sx, sy + R * 0.30, 0, sx, sy + R * 0.30, R * 1.25);
    gu.addColorStop(0, `rgba(120,132,148,${0.10 + 0.05 * hash01(i, 173)})`);
    gu.addColorStop(1, 'rgba(120,132,148,0)');
    ctx.fillStyle = gu;
    ctx.beginPath(); ctx.ellipse(sx, sy + R * 0.30, R * 1.25, R * 0.72, 0, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
    ctx.strokeStyle = 'rgba(48,43,38,0.26)';
    ctx.lineWidth = 2.2;
    ctx.beginPath(); ctx.ellipse(sx, sy + R * 0.28, R * 1.15, R * 0.5, 0, 0.15 * Math.PI, 0.85 * Math.PI); ctx.stroke();
    // C4 engraved swirl lines (2026-12-16): curls following the lobes
    for (let k = 0; k < 3; k++) {
      const [lx, ly] = lobes[(k + i) % lobes.length];
      const cx0 = sx + lx * R * 0.72, cy0 = sy + ly * R * 0.66 - R * 0.12;
      const rr = R * (0.20 + 0.10 * hash01(i * 3 + k, 179));
      ctx.strokeStyle = `rgba(48,43,38,${0.30 + 0.14 * hash01(i * 3 + k, 181)})`;
      ctx.lineWidth = 1.5 + 0.8 * hash01(i * 3 + k, 191);
      ctx.beginPath();
      for (let a = -0.6; a <= Math.PI * 1.45; a += 0.14) {
        const cr = rr * (0.42 + 0.58 * ((a + 0.6) / (Math.PI * 2.05)));
        const xx = cx0 + Math.cos(a + hash01(i, 193) * 2) * cr;
        const yy = cy0 + Math.sin(a + hash01(i, 193) * 2) * cr * 0.82;
        if (a === -0.6) ctx.moveTo(xx, yy); else ctx.lineTo(xx, yy);
      }
      ctx.stroke();
    }
    ctx.restore();
  }
}

function drawMist(ctx: CanvasRenderingContext2D, t: number): void {
  // C4 mist treatment (2026-12-16): feathered bands + engraved grain (no hard rect edges)
  const SL = 14;
  for (let b = 0; b < 3; b++) {
    const breathe = 0.10 + 0.06 * Math.sin(t * 0.012 + b * 2.1);
    const y = 0.22 + b * 0.22;
    const x0 = 0.72 - b * 0.5;
    const [x1, y1] = px(x0, y, PZ);
    const [x2] = px(x0 + 1.05, y, PZ);
    const g = ctx.createLinearGradient(x1, y1 - 34, x1, y1 + 50);
    g.addColorStop(0, 'rgba(244,240,228,0)');
    g.addColorStop(0.5, `rgba(244,240,228,${breathe + 0.10})`);
    g.addColorStop(1, 'rgba(244,240,228,0)');
    for (let sIdx = 0; sIdx < SL; sIdx++) {
      const feather = Math.sin(Math.PI * (sIdx + 0.5) / SL) ** 0.65;
      const xa = x1 + (x2 - x1) * (sIdx / SL), xb = x1 + (x2 - x1) * ((sIdx + 1) / SL) + 1;
      ctx.globalAlpha = feather;
      ctx.fillStyle = g;
      ctx.fillRect(xa, y1 - 34, xb - xa, 84);
    }
    ctx.globalAlpha = 1;
    // stipple grain (C4): feathered engraved dots — no hard edges by construction
    for (let i = 0; i < 90; i++) {
      const fx = hash01(i, 233 + b), fy = hash01(i, 239 + b);
      const hfeather = Math.sin(Math.PI * fx) ** 0.65;
      const vfade = Math.sin(Math.PI * fy) ** 0.8;
      const a = 0.055 * hfeather * vfade;
      if (a < 0.006) continue;
      const xa = x1 + (x2 - x1) * fx, ya = y1 - 34 + 84 * fy;
      ctx.fillStyle = `rgba(62,54,46,${a})`;
      ctx.fillRect(xa, ya, 1.6, 1.6);
    }
  }
}

// ============================== terrain ==============================
function drawFarRidge(ctx: CanvasRenderingContext2D, t: number): void {
  // far ridge — raised above the main peaks for layered aerial perspective
  const far: Array<[number, number]> = [
    [-1.50, 1.90], [-1.34, 2.30], [-1.18, 2.06], [-1.00, 2.40], [-0.84, 2.12],
    [-0.70, 1.72], [-0.56, 1.46], [-0.42, 1.25], [-0.28, 1.05], [-0.12, 0.87],
    [0.02, 0.70], [0.16, 0.57], [0.30, 0.47], [0.44, 0.37], [0.56, 0.29],
  ];
  ctx.beginPath(); facePath(ctx, far);
  // close along the MAIN PROFILE (backwards) — far fill = the peek band only
  for (let i = 80; i >= 0; i--) {
    const x = -1.50 + (0.56 + 1.50) * (i / 80);
    const [sx, sy] = px(x, profileY(x) + 0.002, FZ);
    ctx.lineTo(sx, sy);
  }
  ctx.closePath();
  const farG = ctx.createLinearGradient(0, 120, 0, 900);
  farG.addColorStop(0, '#B3C2B0');
  farG.addColorStop(1, '#8FA092');
  ctx.fillStyle = farG; ctx.fill();
  ctx.strokeStyle = 'rgba(48,43,38,0.22)'; ctx.lineWidth = 2; ctx.stroke();
  // snow glints on the far ridge
  for (let i = 0; i < 6; i++) {
    const gx = -1.36 + i * 0.19, gy = 2.10 + 0.16 * ((i * 5) % 3);
    const [sx, sy] = px(gx, gy, PZ - 0.02);
    ctx.fillStyle = `rgba(250,248,238,${0.35 + 0.3 * Math.sin(t * 0.02 + i)})`;
    ctx.beginPath(); ctx.arc(sx, sy, 5, 0, Math.PI * 2); ctx.fill();
  }
  // valley mist band between the ridges
  const [m1x, m1y] = px(-1.45, 1.62, PZ - 0.02);
  const [m2x] = px(-0.30, 1.62, PZ - 0.02);
  const mg = ctx.createLinearGradient(0, m1y - 44, 0, m1y + 52);
  mg.addColorStop(0, 'rgba(236,236,224,0)');
  mg.addColorStop(0.5, 'rgba(236,236,224,0.38)');
  mg.addColorStop(1, 'rgba(236,236,224,0)');
  ctx.fillStyle = mg;
  ctx.fillRect(m1x, m1y - 44, m2x - m1x, 96);

}

function drawTerrainSkin(ctx: CanvasRenderingContext2D, t: number): void {
  // green terrain SKIN: ribbon hugging the profile (vegetation over the strata)
  const skin = 0.34;
  const topEdge: Array<[number, number]> = [], botEdge: Array<[number, number]> = [];
  for (let i = 0; i <= 110; i++) {
    const x = SLAB.x0 + (SLAB.x1 - SLAB.x0) * (i / 110);
    topEdge.push([x, profileY(x) + 0.004]);
    botEdge.push([x, profileY(x) - skin]);
  }
  ctx.beginPath();
  facePath(ctx, topEdge);
  botEdge.slice().reverse().forEach(([x, y]) => { const [sx, sy] = px(x, y, FZ); ctx.lineTo(sx, sy); });
  ctx.closePath();
  const landG = ctx.createLinearGradient(0, 260, 0, 1100);
  landG.addColorStop(0, '#718872');
  landG.addColorStop(0.45, SAGE);
  landG.addColorStop(1, '#5E6E48');
  ctx.fillStyle = landG; ctx.fill();
  // C3 watercolour wash depth (2026-12-16): layered multiply washes UNDER the ink, seeded
  ctx.save();
  ctx.globalCompositeOperation = 'multiply';
  for (let i = 0; i < 10; i++) {            // cool shadow washes in the troughs
    const wx = -1.30 + hash01(i, 131) * 2.35;
    const wy = profileY(Math.max(-1.5, Math.min(1.6, wx))) - 0.10 - hash01(i, 137) * 0.14;
    const [sx, sy] = px(wx, wy, FZ);
    const [ex] = px(wx + 0.34, wy, FZ);
    const R = Math.abs(ex - sx);
    const g = ctx.createRadialGradient(sx, sy, 0, sx, sy, R);
    g.addColorStop(0, `rgba(88,104,122,${0.10 + 0.06 * hash01(i, 139)})`);
    g.addColorStop(1, 'rgba(88,104,122,0)');
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.ellipse(sx, sy, R, R * 0.62, hash01(i, 149) * 0.7 - 0.35, 0, Math.PI * 2); ctx.fill();
  }
  for (let i = 0; i < 8; i++) {             // warm ridge washes on the sunlit tops
    const wx = -1.36 + hash01(i, 151) * 2.2;
    const wy = profileY(Math.max(-1.5, Math.min(1.6, wx))) - 0.025 - hash01(i, 157) * 0.06;
    const [sx, sy] = px(wx, wy, FZ);
    const [ex] = px(wx + 0.26, wy, FZ);
    const R = Math.abs(ex - sx);
    const g = ctx.createRadialGradient(sx, sy, 0, sx, sy, R);
    g.addColorStop(0, `rgba(196,158,98,${0.09 + 0.05 * hash01(i, 163)})`);
    g.addColorStop(1, 'rgba(196,158,98,0)');
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.ellipse(sx, sy, R, R * 0.5, hash01(i, 167) * 0.6 - 0.3, 0, Math.PI * 2); ctx.fill();
  }
  ctx.restore();
  // skin lower edge engraving
  ctx.beginPath();
  botEdge.forEach(([x, y], i) => { const [sx, sy] = px(x, y, FZ); if (i === 0) ctx.moveTo(sx, sy); else ctx.lineTo(sx, sy); });
  ctx.strokeStyle = 'rgba(48,43,38,0.55)'; ctx.lineWidth = 2.0; ctx.stroke();

  // watercolour wash blobs on the skin
  ctx.save();
  for (let i = 0; i < 16; i++) {
    const wx = -1.4 + hash01(i, 61) * 3.0;
    const wy = profileY(Math.max(-1.5, Math.min(1.6, wx))) - 0.05 - hash01(i, 67) * 0.10;
    const [sx, sy] = px(wx, wy, FZ);
    const [ex] = px(wx + 0.30, wy, FZ);
    const R = Math.abs(ex - sx);
    const g = ctx.createRadialGradient(sx, sy, 0, sx, sy, R);
    const dark = i % 2 === 0;
    g.addColorStop(0, dark ? 'rgba(52,78,50,0.22)' : 'rgba(150,170,120,0.20)');
    g.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.ellipse(sx, sy, R, R * 0.55, hash01(i, 71) * 0.8 - 0.4, 0, Math.PI * 2); ctx.fill();
  }
  ctx.restore();

  // C2 engraved contours (2026-12-16): topographic lines parallel to the profile, varied weight
  for (let k = 0; k < 3; k++) {
    const depth = 0.075 + k * 0.085;
    ctx.beginPath();
    for (let i = 0; i <= 110; i++) {
      const x = SLAB.x0 + (SLAB.x1 - SLAB.x0) * (i / 110);
      const wob = 0.008 * Math.sin(x * (5.2 + k * 1.7) + k * 2.4);
      const [sx, sy] = px(x, profileY(x) - depth + wob, FZ);
      if (i === 0) ctx.moveTo(sx, sy); else ctx.lineTo(sx, sy);
    }
    ctx.strokeStyle = `rgba(48,43,38,${0.40 - k * 0.09})`;
    ctx.lineWidth = 2.2 - k * 0.5;
    ctx.stroke();
  }
  // hachures on slopes (inside the skin)
  ctx.save();
  ctx.beginPath(); facePath(ctx, topEdge);
  botEdge.slice().reverse().forEach(([x, y]) => { const [sx, sy] = px(x, y, FZ); ctx.lineTo(sx, sy); });
  ctx.closePath(); ctx.clip();
  ctx.strokeStyle = 'rgba(48,43,38,0.32)';
  ctx.lineWidth = 1.6;
  for (let x = -1.42; x <= 1.0; x += 0.05) {
    const y = profileY(x);
    const slope = (profileY(x + 0.02) - y) / 0.02;
    if (Math.abs(slope) < 0.18) continue;
    const steep = Math.abs(slope) > 0.55;
    const [x1, y1] = px(x, y - 0.012, FZ);
    const [x2, y2] = px(x + 0.024, y - 0.10, FZ);
    ctx.lineWidth = steep ? 1.9 : 1.3;
    ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
    if (steep) {                          // C2 cross-hatch on the steepest flanks
      const [x3, y3] = px(x + 0.012, y - 0.012, FZ);
      const [x4, y4] = px(x - 0.012, y - 0.088, FZ);
      ctx.lineWidth = 1.1;
      ctx.beginPath(); ctx.moveTo(x3, y3); ctx.lineTo(x4, y4); ctx.stroke();
    }
  }
  ctx.restore();

  // engraved profile edge (the landscape line itself)
  ctx.beginPath(); facePath(ctx, PROF.slice(0, 19));
  ctx.strokeStyle = 'rgba(48,43,38,0.85)'; ctx.lineWidth = 3.4; ctx.stroke();

  // snow caps on the three peaks + glitter
  const caps: Array<Array<[number, number]>> = [
    [[-1.34, 1.86], [-1.24, 2.02], [-1.14, 1.87], [-1.20, 1.82], [-1.29, 1.84]],
    [[-1.06, 1.93], [-0.96, 2.10], [-0.86, 1.94], [-0.92, 1.88], [-1.01, 1.90]],
    [[-0.90, 1.80], [-0.82, 1.88], [-0.74, 1.78], [-0.81, 1.74], [-0.86, 1.77]],
  ];
  for (const cap of caps) {
    ctx.beginPath(); facePath(ctx, cap, true);
    const g = ctx.createLinearGradient(0, 220, 0, 460);
    g.addColorStop(0, SNOW); g.addColorStop(1, '#DDD2BC');
    ctx.fillStyle = g; ctx.fill();
    ctx.strokeStyle = 'rgba(48,43,38,0.55)'; ctx.lineWidth = 1.8; ctx.stroke();
  }
  for (let i = 0; i < 14; i++) {
    const cx = -1.34 + (i % 7) * 0.075;
    const cy = 1.86 + Math.floor(i / 7) * 0.10 + 0.03 * ((i * 7) % 3);
    const [gx, gy] = px(cx, cy, PZ);
    const a = snowGlitter(t, i, 13);
    ctx.fillStyle = `rgba(255,252,240,${a * 0.9})`;
    ctx.beginPath();
    ctx.moveTo(gx, gy - 7); ctx.lineTo(gx + 2.4, gy - 2.4); ctx.lineTo(gx + 7, gy);
    ctx.lineTo(gx + 2.4, gy + 2.4); ctx.lineTo(gx, gy + 7); ctx.lineTo(gx - 2.4, gy + 2.4);
    ctx.lineTo(gx - 7, gy); ctx.lineTo(gx - 2.4, gy - 2.4);
    ctx.closePath(); ctx.fill();
  }

  // engraved pines (11, varied) on the hills with slow sway
  for (let i = 0; i < 11; i++) {
    const tx = -0.56 + i * 0.115 + 0.02 * hash01(i, 73);
    const ty = profileY(tx) - 0.028;
    const h = 0.11 + 0.07 * hash01(i, 79);
    const sway = 0.004 * Math.sin(t * 0.02 + i * 1.3);
    const [x1, y1] = px(tx + sway, ty, FZ);
    const [x2, y2] = px(tx + sway, ty + h, FZ);
    const [xw] = px(tx + 0.045 + 0.02 * hash01(i, 83), ty, FZ);
    const hw = Math.abs(xw - x1);
    ctx.strokeStyle = INK; ctx.lineWidth = 2.4; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
    ctx.fillStyle = i % 2 ? SAGE_DK : '#2F4238';
    for (let k = 0; k < 3; k++) {
      const ky = y1 - (k + 1) * (y1 - y2) * 0.26;
      const kw = hw * (1 - k * 0.22);
      ctx.beginPath();
      ctx.moveTo(x2 + (x1 - x2) * ((k + 1) * 0.26), ky);
      ctx.lineTo(x2 + (x1 - x2) * ((k + 1) * 0.26) - kw, ky + (y1 - y2) * 0.30);
      ctx.lineTo(x2 + (x1 - x2) * ((k + 1) * 0.26) + kw, ky + (y1 - y2) * 0.30);
      ctx.closePath(); ctx.fill();
    }
  }

  // rocks on the high slopes
  for (let i = 0; i < 22; i++) {
    const rx = -1.42 + hash01(i, 89) * 1.45;
    const ry = profileY(rx) - 0.035 - hash01(i, 97) * 0.09;
    const [sx, sy] = px(rx, ry, FZ);
    ctx.fillStyle = 'rgba(48,43,38,0.5)';
    ctx.beginPath(); ctx.ellipse(sx, sy, 4 + 4 * hash01(i, 101), 2.6 + 2 * hash01(i, 103), hash01(i, 107), 0, Math.PI * 2); ctx.fill();
  }
}

function drawUnderground(ctx: CanvasRenderingContext2D, t: number): void {
  ctx.save();
  // clip to the below-surface section
  ctx.beginPath();
  facePath(ctx, PROF);
  const [ex1, ey1] = px(SLAB.x1, SLAB.y0, FZ); ctx.lineTo(ex1, ey1);
  const [ex0] = px(SLAB.x0, SLAB.y0, FZ); ctx.lineTo(ex0, ey1);
  ctx.closePath();
  ctx.clip();
  // sub-horizontal dipping beds: y(x) = level + dip*x + gentle wave
  const stratY = (level: number, x: number): number =>
    level + 0.10 * x + 0.035 * Math.sin(x * 2.6 + level * 9);
  // 1. fill the ENTIRE section with bedrock — guarantees no holes
  ctx.beginPath();
  facePath(ctx, [[SLAB.x0, 2], [SLAB.x1, 2], [SLAB.x1, -2], [SLAB.x0, -2]], true);
  ctx.fillStyle = '#5C452C'; ctx.fill();
  // 2. ribbons bottom-up
  const band = (yTop: number, yBot: number, fill: string) => {
    ctx.beginPath();
    const top: Array<[number, number]> = [], bot: Array<[number, number]> = [];
    for (let i = 0; i <= 60; i++) {
      const x = SLAB.x0 + (SLAB.x1 - SLAB.x0) * (i / 60);
      top.push([x, yTop > 5 ? 3 : stratY(yTop, x)]);
      bot.push([x, stratY(yBot, x)]);
    }
    facePath(ctx, top);
    bot.slice().reverse().forEach(([x, y]) => { const [sx, sy] = px(x, y, FZ); ctx.lineTo(sx, sy); });
    ctx.closePath();
    ctx.fillStyle = fill; ctx.fill();
  };
  band(-0.30, -0.12, '#2A6B74');       // aquifer (teal = water law)
  band(-0.12, 0.30, UMBER);            // rock
  band(0.30, 10, '#8C6A42');           // subsoil — up to the surface (skin covers its top)
  // strata engraving lines
  for (const lv of [-0.42, -0.21, 0.02, 0.19, 0.42, 0.62]) {
    ctx.beginPath();
    for (let i = 0; i <= 60; i++) {
      const x = SLAB.x0 + (SLAB.x1 - SLAB.x0) * (i / 60);
      const [sx, sy] = px(x, stratY(lv, x), FZ);
      if (i === 0) ctx.moveTo(sx, sy); else ctx.lineTo(sx, sy);
    }
    ctx.strokeStyle = `rgba(48,43,38,${lv === -0.21 || lv === 0.30 ? 0.42 : 0.30})`;
    ctx.lineWidth = lv === -0.21 || lv === 0.30 ? 2.1 : 1.3;
    ctx.stroke();
  }
  // C2 flank hatching (2026-12-16): engraved ticks along the band boundaries
  for (let i = 0; i < 46; i++) {
    const hx = -1.46 + i * 0.066;
    for (const lv of [-0.30, 0.30]) {
      const y0 = stratY(lv, hx);
      const [x1, y1] = px(hx, y0 + 0.012, FZ);
      const [x2, y2] = px(hx + 0.018, y0 - 0.042, FZ);
      ctx.strokeStyle = 'rgba(48,43,38,0.34)';
      ctx.lineWidth = 1.2;
      ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
    }
  }
  // rock stipple (bedrock + rock regions)
  ctx.fillStyle = 'rgba(48,43,38,0.22)';
  for (let i = 0; i < 110; i++) {
    const rx = SLAB.x0 + hash01(i, 17) * (SLAB.x1 - SLAB.x0);
    const ry = -0.36 - hash01(i, 19) * 1.1 + 0.10 * rx;
    const [sx, sy] = px(rx, ry, FZ);
    ctx.fillRect(sx, sy, 3, 3);
  }
  // fossils — ammonite spirals in the rock band
  for (let i = 0; i < 3; i++) {
    const fx = -0.85 + i * 0.95;
    const [sx, sy] = px(fx, stratY(0.06, fx), FZ);
    const R = 22;
    ctx.strokeStyle = 'rgba(48,43,38,0.55)'; ctx.lineWidth = 2.2;
    ctx.beginPath();
    for (let a = 0; a < Math.PI * 5.2; a += 0.12) {
      const rr = R * (a / (Math.PI * 5.2)) ** 1.25;
      const x = sx + Math.cos(a) * rr, y = sy + Math.sin(a) * rr * 0.9;
      if (a === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    }
    ctx.stroke();
  }
  // groundwater seep dots marching through the aquifer toward the sea
  for (let i = 0; i < 14; i++) {
    const d = seepDot(t, i, 23, -1.15, 1.45, 0);
    const y = stratY(-0.21, d.x) + d.y;
    const [sx, sy] = px(d.x, y, PZ);
    ctx.fillStyle = `rgba(150,210,215,${d.a * 0.85})`;
    ctx.beginPath(); ctx.arc(sx, sy, 4.2, 0, Math.PI * 2); ctx.fill();
  }
  ctx.restore();
}

// ============================== water bodies ==============================
function drawSea(ctx: CanvasRenderingContext2D, t: number): void {
  // sea body: surface at SEA_Y, bottom follows the basin profile — a true wedge
  ctx.beginPath();
  const top: Array<[number, number]> = [];
  for (let i = 0; i <= 16; i++) {
    const x = SEA_X0 + (SLAB.x1 - SEA_X0) * (i / 16);
    top.push([x, SEA_Y + waveY(x, t, [[0.006, 7, 0.03, 0], [0.003, 12, 0.045, 1.1]])]);
  }
  facePath(ctx, top);
  const bot: Array<[number, number]> = [];
  for (let i = 0; i <= 12; i++) {
    const x = SLAB.x1 - (SLAB.x1 - SEA_X0) * (i / 12);
    bot.push([x, profileY(x)]);
  }
  bot.forEach(([x, y]) => { const [sx, sy] = px(x, y, FZ); ctx.lineTo(sx, sy); });
  ctx.closePath();
  const seaG = ctx.createLinearGradient(0, 560, 0, 1060);
  seaG.addColorStop(0, '#4E9CA6');
  seaG.addColorStop(0.35, TEAL);
  seaG.addColorStop(1, TEAL_DEEP);
  ctx.fillStyle = seaG; ctx.fill();

  // swell highlight lines
  for (let k = 0; k < 3; k++) {
    const yBase = SEA_Y - 0.012 - k * 0.038;
    const harm: Array<[number, number, number, number]> = [
      [0.008, 6.2 + k, 0.028 + k * 0.006, k * 1.7],
      [0.004, 11.0 + k * 2, 0.041, 0.8 + k],
    ];
    ctx.beginPath();
    for (let i = 0; i <= 22; i++) {
      const x = SEA_X0 + (SLAB.x1 - SEA_X0) * (i / 22);
      const y = yBase + waveY(x, t, harm);
      const [sx, sy] = px(x, y, PZ);
      if (i === 0) ctx.moveTo(sx, sy); else ctx.lineTo(sx, sy);
    }
    ctx.strokeStyle = k === 0 ? 'rgba(240,250,250,0.75)' : 'rgba(190,225,228,0.42)';
    ctx.lineWidth = k === 0 ? 3.4 : 2.2;
    ctx.stroke();
  }
  // C5 flow-line engraving (2026-12-16): ink-toned current lines following the swell
  for (let k = 0; k < 7; k++) {
    const yBase = SEA_Y - 0.020 - k * 0.032;
    const harm: Array<[number, number, number, number]> = [
      [0.007 + 0.002 * (k % 3), 5.4 + k * 1.3, 0.030 + k * 0.004, 0.6 + k * 1.1],
      [0.003, 9.6 + k, 0.043, 2.0 + k * 0.7],
    ];
    ctx.beginPath();
    for (let i = 0; i <= 26; i++) {
      const x = SEA_X0 + (SLAB.x1 - SEA_X0) * (i / 26);
      const y = yBase + waveY(x, t, harm);
      const [sx, sy] = px(x, y, PZ);
      if (i === 0) ctx.moveTo(sx, sy); else ctx.lineTo(sx, sy);
    }
    ctx.strokeStyle = `rgba(27,78,92,${0.30 + 0.12 * ((k * 5) % 3) / 2})`;
    ctx.lineWidth = k % 2 ? 1.3 : 2.1;
    ctx.stroke();
  }
  // C5 foam ticks (2026-12-16): engraved chevrons on the crests + shore
  for (let i = 0; i < 18; i++) {
    const fx = SEA_X0 + 0.02 + hash01(i, 211) * 0.62;
    const fy = SEA_Y - 0.012 - 0.028 * ((i * 5) % 4) + waveY(fx, t, [[0.006, 7, 0.03, 0]]);
    const [sx, sy] = px(fx, fy, PZ);
    const w = 4 + 4 * hash01(i, 223);
    ctx.strokeStyle = `rgba(242,250,249,${0.5 + 0.3 * hash01(i, 227)})`;
    ctx.lineWidth = 1.8;
    ctx.beginPath(); ctx.moveTo(sx - w, sy - 2); ctx.lineTo(sx, sy + 2.4); ctx.lineTo(sx + w, sy - 2); ctx.stroke();
  }
  // sun glint path on the water
  for (let i = 0; i < 12; i++) {
    const gy = SEA_Y - 0.012 - 0.02 * (i % 4);
    const gx = 1.24 + 0.16 * Math.sin(t * 0.02 + i * 0.9) + 0.05 * hash01(i, 109);
    const [sx, sy] = px(gx, gy, PZ);
    ctx.fillStyle = `rgba(255,246,214,${0.35 + 0.35 * Math.sin(t * 0.05 + i)})`;
    ctx.fillRect(sx - 7, sy - 1.8, 14, 3.6);
  }
  // foam stipple near the shore
  for (let i = 0; i < 12; i++) {
    const fx = SEA_X0 + 0.03 + hash01(i, 29) * 0.30;
    const fy = SEA_Y - 0.004 - 0.026 * ((i * 5) % 3);
    const [sx, sy] = px(fx, fy, PZ);
    ctx.fillStyle = 'rgba(245,250,248,0.6)';
    ctx.beginPath(); ctx.arc(sx, sy, 2.6 + ((i * 7) % 3), 0, Math.PI * 2); ctx.fill();
  }
  // tide line on the beach
  const tx = tideX(t, 450, 0.05);
  const [x1, y1] = px(0.92 + tx, 0.028, PZ);
  const [x2, y2] = px(1.06 + tx, 0.028, PZ);
  const tg = ctx.createLinearGradient(x1, y1, x2, y2);
  tg.addColorStop(0, 'rgba(240,250,250,0)');
  tg.addColorStop(0.5, 'rgba(240,250,250,0.65)');
  tg.addColorStop(1, 'rgba(240,250,250,0)');
  ctx.strokeStyle = tg; ctx.lineWidth = 5; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
}

function drawRiver(ctx: CanvasRenderingContext2D, t: number): void {
  // river ribbon hugging the surface (width grows downstream)
  const n = 40;
  const left: Array<[number, number]> = [], right: Array<[number, number]> = [];
  for (let i = 0; i <= n; i++) {
    const u = i / n;
    const [x, y] = riverPoint(u);
    const w = 0.016 + 0.032 * u;
    left.push([x, y + w]); right.push([x, y - w]);
  }
  ctx.beginPath();
  facePath(ctx, left);
  right.slice().reverse().forEach(([x, y]) => { const [sx, sy] = px(x, y, FZ); ctx.lineTo(sx, sy); });
  ctx.closePath();
  const rg = ctx.createLinearGradient(0, 240, 0, 900);
  rg.addColorStop(0, '#43828E');
  rg.addColorStop(1, TEAL);
  ctx.fillStyle = rg; ctx.fill();
  ctx.strokeStyle = 'rgba(48,43,38,0.5)'; ctx.lineWidth = 1.5; ctx.stroke();
  // river-bed shadow (sun up-right → bed shadow down-left of the ribbon)
  ctx.save();
  ctx.strokeStyle = 'rgba(30,60,66,0.22)';
  ctx.lineWidth = 6;
  ctx.beginPath();
  for (let i = 0; i <= n; i++) {
    const u = i / n;
    const [x, y] = riverPoint(u);
    const [sx, sy] = px(x + 0.014, y - 0.016, FZ);
    if (i === 0) ctx.moveTo(sx, sy); else ctx.lineTo(sx, sy);
  }
  ctx.stroke();
  ctx.restore();
  // flow dashes (thin, water-like — not road markings)
  for (let d = 0; d < 9; d++) {
    const u0 = ((d / 9 + riverDash(d / 9, t, 0.006, 9)) % 1) * 0.92;
    const u1 = Math.min(0.98, u0 + 0.035);
    const [x1, y1] = riverPoint(u0);
    const [x2, y2] = riverPoint(u1);
    const [sx1, sy1] = px(x1, y1, PZ);
    const [sx2, sy2] = px(x2, y2, PZ);
    ctx.strokeStyle = 'rgba(235,250,250,0.6)';
    ctx.lineWidth = 2.6;
    ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(sx1, sy1); ctx.lineTo(sx2, sy2); ctx.stroke();
  }
  // C5 river flow-line engraving (2026-12-16): ink current lines along the ribbon
  for (let k = 0; k < 3; k++) {
    const off = (k - 1) * 0.42;
    ctx.beginPath();
    for (let i = 0; i <= n; i++) {
      const u = i / n;
      const [x, y] = riverPoint(u);
      const w = 0.016 + 0.032 * u;
      const [sx, sy] = px(x, y + off * w + 0.003 * Math.sin(u * 26 + k * 2.2), PZ);
      if (i === 0) ctx.moveTo(sx, sy); else ctx.lineTo(sx, sy);
    }
    ctx.strokeStyle = `rgba(27,78,92,${0.34 - k * 0.07})`;
    ctx.lineWidth = k === 1 ? 1.6 : 1.1;
    ctx.stroke();
  }
  // C5 foam ticks at the bends (2026-12-16)
  for (const u of [0.18, 0.38, 0.58, 0.78, 0.93]) {
    const [x, y] = riverPoint(u);
    const w = 0.016 + 0.032 * u;
    const [sx, sy] = px(x, y, PZ);
    ctx.strokeStyle = 'rgba(242,250,249,0.72)';
    ctx.lineWidth = 1.8;
    const tw = 3 + 7 * w * 22;
    ctx.beginPath(); ctx.moveTo(sx - tw, sy - 2.5); ctx.lineTo(sx, sy + 2); ctx.lineTo(sx + tw, sy - 2.5); ctx.stroke();
  }
}

// ============================== cycle particles ==============================
function drawEvaporation(ctx: CanvasRenderingContext2D, t: number): void {
  for (let i = 0; i < 24; i++) {
    const srcX = 1.06 + hash01(i, 31) * 0.58;
    const p = evapParticle(t, i, 37, srcX, SEA_Y + 0.01, 1.15, -0.30);
    const [sx, sy] = px(p.x, p.y, PZ);
    const r = 18 * p.s * 2.4;
    const g = ctx.createRadialGradient(sx, sy, 0, sx, sy, r);
    g.addColorStop(0, `rgba(220,238,238,${p.a * 0.72})`);
    g.addColorStop(1, 'rgba(220,238,238,0)');
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.arc(sx, sy, r, 0, Math.PI * 2); ctx.fill();
  }
}

function drawRain(ctx: CanvasRenderingContext2D, t: number): void {
  ctx.save();
  ctx.lineCap = 'round';
  for (let i = 0; i < 26; i++) {
    const x0 = -1.28 + (i / 26) * 0.82 + 0.03 * ((i * 7) % 3);
    const r = rainStreak(t, i, 41, x0, 2.28, 1.18, -0.16);
    const [x1, y1] = px(r.x1, r.y1, PZ);
    const [x2, y2] = px(r.x2, r.y2, PZ);
    ctx.strokeStyle = `rgba(120,170,185,${r.a * 0.92})`;
    ctx.lineWidth = 2.8;
    ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
  }
  ctx.restore();
}

function drawMelt(ctx: CanvasRenderingContext2D, t: number): void {
  for (let i = 0; i < 10; i++) {
    const x0 = -1.32 + (i / 10) * 0.52;
    const y0 = 1.82 + 0.12 * ((i * 3) % 2);
    const d = meltDrop(t, i, 43, x0, y0, 0.42);
    const [sx, sy] = px(d.x, d.y, PZ);
    ctx.fillStyle = `rgba(170,215,220,${d.a * 0.9})`;
    ctx.beginPath();
    ctx.moveTo(sx, sy - 8); ctx.quadraticCurveTo(sx + 5, sy, sx, sy + 8);
    ctx.quadraticCurveTo(sx - 5, sy, sx, sy - 8);
    ctx.fill();
  }
}

function drawCloudShadows(ctx: CanvasRenderingContext2D, t: number): void {
  ctx.save();
  for (let i = 0; i < 3; i++) {
    const ph = marchPhase(t, 0.0018 + i * 0.0004);
    const x = -1.2 + ph * 2.7 - 0.14;
    const y = 1.15 - i * 0.30;
    const [sx, sy] = px(x, y, FZ);
    const [ex] = px(x + 0.5, y, FZ);
    const R = Math.abs(ex - sx) * 0.62;
    const g = ctx.createRadialGradient(sx, sy, R * 0.2, sx, sy, R);
    g.addColorStop(0, 'rgba(40,60,52,0.16)');
    g.addColorStop(1, 'rgba(40,60,52,0)');
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.arc(sx, sy, R, 0, Math.PI * 2); ctx.fill();
  }
  ctx.restore();
}

// ============================== PARTS_REGISTER (battery item 1) ==============================
export const PARTS_REGISTER: string[] = [
  'sun disc + halo', 'sun rays (12)', 'sea swell (3)', 'sea foam + glints', 'evaporation plumes (24)',
  'heat shimmer (12)', 'wind streaks (7)', 'cloud bank (6 puffs)', 'rain streaks (26)',
  'snow glitter (14)', 'melt trickle (10)', 'river body + flow dashes (9)', 'groundwater seep (14)',
  'cloud shadows (3)', 'tide swash', 'mist bands (3)', 'pine sway (11)', 'valley mist breathe',
];
export function partPose(name: string, t: number): number {
  switch (name) {
    case 'sun disc + halo': return 1 + 0.1 * Math.sin(t * 0.01);
    case 'sun rays (12)': return sunRayLen(t, 0, 3, 1);
    case 'sea swell (3)': return waveY(1.2, t, [[0.007, 6, 0.028, 0]]);
    case 'sea foam + glints': return marchPhase(t, 0.02);
    case 'evaporation plumes (24)': return evapParticle(t, 0, 37, 1.1, 0.01, 1.15, -0.3).y;
    case 'heat shimmer (12)': return shimmerX(t, 0, 5, 1);
    case 'wind streaks (7)': return marchPhase(t, 0.004);
    case 'cloud bank (6 puffs)': return cloudPuff(t, 0, 11, -1, 2.1).x;
    case 'rain streaks (26)': return rainStreak(t, 0, 41, -1, 1.9, 1.0, -0.16).y1;
    case 'snow glitter (14)': return snowGlitter(t, 0, 13);
    case 'melt trickle (10)': return meltDrop(t, 0, 43, -1.3, 1.8, 0.42).y;
    case 'river body + flow dashes (9)': return riverDash(0.3, t, 0.006, 9);
    case 'groundwater seep (14)': return seepDot(t, 0, 23, -1.15, 1.35, 0).x;
    case 'cloud shadows (3)': return marchPhase(t, 0.0018);
    case 'tide swash': return tideX(t, 450, 0.05);
    case 'mist bands (3)': return 0.1 + 0.06 * Math.sin(t * 0.012);
    case 'pine sway (11)': return 0.004 * Math.sin(t * 0.02);
    case 'valley mist breathe': return 0.34 + 0.1 * Math.sin(t * 0.012 + 4.2);
    default: return 0;
  }
}

// ============================== main entry ==============================
export function drawWaterCycle(ctx: CanvasRenderingContext2D, frame: number, W: number, H: number): void {
  cam = cameraAt(CAM_KEYS, frame);
  const t = frame;

  drawPage(ctx);
  drawSlab(ctx);
  drawSun(ctx, t);
  drawShimmer(ctx, t);
  drawFarRidge(ctx, t);
  drawUnderground(ctx, t);
  drawTerrainSkin(ctx, t);
  drawSea(ctx, t);
  drawRiver(ctx, t);
  drawCloudShadows(ctx, t);
  drawMist(ctx, t);
  drawEvaporation(ctx, t);
  drawWind(ctx, t);
  drawClouds(ctx, t);
  drawRain(ctx, t);
  drawMelt(ctx, t);

  // DOF page bands (cinematic)
  ctx.save();
  ctx.filter = 'blur(3px)';
  ctx.drawImage(ctx.canvas, 0, 0, W, 120, 0, 0, W, 120);
  ctx.drawImage(ctx.canvas, 0, H - 110, W, 110, 0, H - 110, W, 110);
  ctx.restore();
  ctx.filter = 'none';

  applyGrade(ctx);
}
