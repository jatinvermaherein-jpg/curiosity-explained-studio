// journal-kit/src/scene.ts — D5 "How the Mill Works": physical scene ↔ flat illustration
// λ(T) transform: 0 = physical, 1 = flat Victorian explanatory illustration.
// All state = f(T) + seeded constants. No Math.random. Spatial continuity law: objects never move
// between states — only depth(parallax), colour, stroke width and motion amplitude change.

export const PAPER = '#F5EAD4';
export const INK = '#302B26';
export const RED = '#AD4032';
export const SAGE = '#566C5B';
export const TEAL = '#2E6B73';
export const TEAL_DEEP = '#24565E';
export const WOOD = '#6B4A38';
export const WASH = '#C9BFA8'; // illustration two-tone wash

export const PARTS_REGISTER = [
  '1 wheel rotate (amp ×(1−λ))', '2 river flow ticks march', '3 grain-pour stream (×(1−λ))',
  '4 millstone spin (window)', '5 gear spin', '6 splash ticks at wheel', '7 grass sway',
  '8 chimney smoke', '9 clouds drift', '10 flow arrows march (λ)', '11 rotation arrow (λ, RED)',
  '12 label write-on (λ)', '13 border draw-on (λ)', '14 water hatch shimmer (λ)',
];

// ── λ transform (exported for battery) ────────────────────────────────────────
const LKEYS: Array<[number, number]> = [
  [0.00, 0], [0.20, 0], [0.47, 1], [0.60, 1], [0.87, 0], [1.00, 0],
];
export function lambdaAt(T: number): number {
  const t = Math.min(1, Math.max(0, T));
  for (let i = 0; i < LKEYS.length - 1; i++) {
    const [t0, l0] = LKEYS[i];
    const [t1, l1] = LKEYS[i + 1];
    if (t >= t0 && t <= t1) {
      const u = (t - t0) / (t1 - t0);
      return l0 + (l1 - l0) * (0.5 - 0.5 * Math.cos(Math.PI * u));
    }
  }
  return 0;
}

// ── camera (gentle drift; settles during illustration state) ──────────────────
export const CAM_KEYS: Array<[number, number, number]> = [
  // [T, camX(units), zoom]
  [0.00, -0.55, 1.00],
  [0.20, -0.15, 1.04],
  [0.47, 0.15, 1.10],
  [0.60, 0.15, 1.10],
  [0.87, -0.15, 1.03],
  [1.00, -0.55, 0.98],
];
export function cameraAt(T: number): {camX: number; zoom: number} {
  const t = Math.min(1, Math.max(0, T));
  for (let i = 0; i < CAM_KEYS.length - 1; i++) {
    const [t0, x0, z0] = CAM_KEYS[i];
    const [t1, x1, z1] = CAM_KEYS[i + 1];
    if (t >= t0 && t <= t1) {
      const u = (t - t0) / (t1 - t0);
      const s = 0.5 - 0.5 * Math.cos(Math.PI * u);
      return {camX: x0 + (x1 - x0) * s, zoom: z0 + (z1 - z0) * s};
    }
  }
  return {camX: CAM_KEYS[CAM_KEYS.length - 1][1], zoom: CAM_KEYS[CAM_KEYS.length - 2 + 1][2]};
}

const TAU = Math.PI * 2;
const frac = (x: number) => x - Math.floor(x);
const lerp = (a: number, b: number, u: number) => a + (b - a) * u;

function lcg(seed: number): (i: number) => number {
  return (i: number) => {
    let x = (seed * 374761393 + i * 668265263) >>> 0;
    x = (x ^ (x >>> 13)) >>> 0;
    x = (x * 1274126177) >>> 0;
    return ((x ^ (x >>> 16)) >>> 0) / 4294967296;
  };
}

// feature anchors (world-x) — exported for battery continuity probes
export const FEATS = {
  wheelWx: -0.85,   // wheel centre
  houseWx: 0.55,
  hopperWx: 1.55,
  riverBase: 0.78,  // y-fraction of river surface
};

type Ctx = CanvasRenderingContext2D;

// colour mix toward two-tone illustration
function mixCol(phys: string, ill: string, lam: number): string {
  if (lam <= 0.001) return phys;
  if (lam >= 0.999) return ill;
  const hx = (c: string) => [parseInt(c.slice(1, 3), 16), parseInt(c.slice(3, 5), 16), parseInt(c.slice(5, 7), 16)];
  const [r1, g1, b1] = hx(phys);
  const [r2, g2, b2] = hx(ill);
  const r = Math.round(lerp(r1, r2, lam)), g = Math.round(lerp(g1, g2, lam)), b = Math.round(lerp(b1, b2, lam));
  return `rgb(${r},${g},${b})`;
}

export function drawJournal(ctx: Ctx, frame: number, W: number, H: number) {
  const T = frame / 450;
  const lam = lambdaAt(T);
  const cam = cameraAt(T);
  const scale = 150 * cam.zoom;
  const cx = W / 2;
  const motAmp = 1 - lam;           // physical motion amplitude
  const strokeW = 2.6 + 2.6 * lam;  // contours thicken

  // effective parallax collapses toward 1.0 (flat plate) as λ→1
  const par = (p: number) => p * (1 - lam) + 1.0 * lam;
  const sx = (wx: number, p: number) => cx + (wx - cam.camX * par(p)) * scale;

  // paper sky
  const sky = ctx.createLinearGradient(0, 0, 0, H);
  sky.addColorStop(0, mixCol('#EFE6CF', PAPER, lam));
  sky.addColorStop(1, PAPER);
  ctx.fillStyle = sky;
  ctx.fillRect(0, 0, W, H);

  // ── backdrop: clouds + hills (par 0.30) ──
  {
    const p = par(0.30);
    for (let i = 0; i < 3; i++) {
      const n = lcg(21 + i);
      const wx = -3.4 + frac(n(0) + T * 0.06 + i * 0.33) * 7.5;
      const x = sx(wx, 0.30), y = H * (0.10 + 0.07 * n(1));
      const s = (70 + 26 * n(2)) * cam.zoom;
      const cloudCol = mixCol('#FBF7EC', '#F2EBD8', lam);
      [[-s, 0, s * 0.55], [-s * 0.3, -s * 0.3, s * 0.68], [s * 0.4, -s * 0.2, s * 0.6], [s, s * 0.05, s * 0.46]].forEach(([dx, dy, r]) => {
        ctx.fillStyle = cloudCol;
        ctx.beginPath(); ctx.arc(x + dx, y + dy, r, 0, TAU); ctx.fill();
        ctx.strokeStyle = `rgba(48,43,38,${0.4 + 0.3 * lam})`;
        ctx.lineWidth = strokeW * 0.8;
        ctx.beginPath(); ctx.arc(x + dx, y + dy, r, Math.PI * 0.15, Math.PI * 0.85); ctx.stroke();
      });
    }
    // hills
    const base = H * 0.52;
    const pts: Array<[number, number]> = [
      [sx(-6, 0.30), base + 40], [sx(-3.6, 0.30), H * 0.34], [sx(-1.4, 0.30), H * 0.30],
      [sx(0.9, 0.30), H * 0.35], [sx(3.1, 0.30), H * 0.31], [sx(6, 0.30), base + 40],
    ];
    ctx.fillStyle = mixCol('#9AAE8F', WASH, lam);
    ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)));
    ctx.lineTo(sx(6, 0.30), base + 120); ctx.lineTo(sx(-6, 0.30), base + 120); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = `rgba(48,43,38,${0.55 + 0.35 * lam})`;
    ctx.lineWidth = strokeW;
    ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.stroke();
    // ridge hatch (grows with λ = engraving)
    for (let i = 0; i < 12; i++) {
      const wx = -3 + i * 0.55;
      ctx.strokeStyle = `rgba(48,43,38,${0.18 + 0.3 * lam})`;
      ctx.lineWidth = 1.6 + lam;
      ctx.beginPath();
      ctx.moveTo(sx(wx, 0.30), H * (0.37 + 0.02 * (i % 3)));
      ctx.lineTo(sx(wx + 0.22, 0.30), H * (0.385 + 0.02 * (i % 3)));
      ctx.stroke();
    }
  }

  // ── river band (par 0.80) — teal ↔ paper+hatch as λ→1 ──
  {
    const yTop = H * FEATS.riverBase;
    const waterCol = mixCol(TEAL, PAPER, lam);
    const deepCol = mixCol(TEAL_DEEP, '#EFE7D2', lam);
    const g = ctx.createLinearGradient(0, yTop, 0, H * 0.92);
    g.addColorStop(0, waterCol); g.addColorStop(1, deepCol);
    ctx.fillStyle = g;
    ctx.fillRect(sx(-6, 0.80), yTop, sx(6, 0.80) - sx(-6, 0.80), H * 0.14);
    ctx.strokeStyle = `rgba(48,43,38,${0.5 + 0.4 * lam})`;
    ctx.lineWidth = strokeW;
    ctx.beginPath(); ctx.moveTo(sx(-6, 0.80), yTop); ctx.lineTo(sx(6, 0.80), yTop); ctx.stroke();
    // physical flow ticks (fade out with λ)
    if (motAmp > 0.02) {
      for (let i = 0; i < 10; i++) {
        const u = frac(T * 1.4 + i / 10);
        const x = sx(-3 + u * 6, 0.80);
        const y = yTop + 26 + (i % 4) * 32;
        ctx.strokeStyle = `rgba(247,243,232,${0.55 * motAmp})`;
        ctx.lineWidth = 2.8;
        ctx.beginPath(); ctx.moveTo(x - 26, y); ctx.lineTo(x + 26, y); ctx.stroke();
      }
    }
    // illustration hatch + marching arrows (fade in with λ)
    if (lam > 0.02) {
      for (let i = 0; i < 9; i++) {
        const y = yTop + 22 + i * 16;
        ctx.strokeStyle = `rgba(48,43,38,${0.22 * lam})`;
        ctx.lineWidth = 1.4;
        ctx.beginPath(); ctx.moveTo(sx(-3.2, 0.80), y); ctx.lineTo(sx(3.2, 0.80), y); ctx.stroke();
      }
      for (let i = 0; i < 4; i++) {
        const u = frac(T * 0.55 + i / 4);
        const x = sx(-2.4 + u * 5, 0.80);
        const y = yTop + 54 + (i % 2) * 40;
        drawArrow(ctx, x - 46, y, x + 46, y, `rgba(173,64,50,${0.85 * lam})`, 3.4 + 2 * lam);
      }
    }
  }

  // ── mill house + chimney + smoke (par 0.60) ──
  {
    const x = sx(FEATS.houseWx, 0.60);
    const y = H * 0.78;
    const s = cam.zoom;
    const wall = mixCol('#E8DCC2', '#EDE4CE', lam);
    const roof = mixCol(WOOD, '#8A7259', lam);
    ctx.fillStyle = wall;
    ctx.fillRect(x - 150 * s, y - 210 * s, 300 * s, 210 * s);
    ctx.strokeStyle = `rgba(48,43,38,${0.7 + 0.3 * lam})`;
    ctx.lineWidth = strokeW;
    ctx.strokeRect(x - 150 * s, y - 210 * s, 300 * s, 210 * s);
    ctx.fillStyle = roof;
    ctx.beginPath();
    ctx.moveTo(x - 180 * s, y - 210 * s); ctx.lineTo(x, y - 330 * s); ctx.lineTo(x + 180 * s, y - 210 * s);
    ctx.closePath(); ctx.fill(); ctx.stroke();
    // chimney + smoke
    ctx.fillStyle = mixCol('#8A6B52', '#B5A184', lam);
    ctx.fillRect(x + 80 * s, y - 300 * s, 44 * s, 80 * s);
    ctx.strokeRect(x + 80 * s, y - 300 * s, 44 * s, 80 * s);
    if (motAmp > 0.02) {
      for (let i = 0; i < 3; i++) {
        const u = frac(T * 0.9 + i / 3);
        ctx.fillStyle = `rgba(96,88,78,${0.32 * (1 - u) * motAmp})`;
        ctx.beginPath(); ctx.arc(x + 102 * s + u * 60 * s, y - 320 * s - u * 170 * s, (16 + 22 * u) * s, 0, TAU); ctx.fill();
      }
    }
    // window with millstone + gears
    const wx = x - 40 * s, wy = y - 150 * s;
    ctx.fillStyle = mixCol('#F2E9D2', PAPER, lam);
    ctx.fillRect(wx, wy, 130 * s, 110 * s);
    ctx.strokeRect(wx, wy, 130 * s, 110 * s);
    // millstone (rotating disc)
    const stoneAng = TAU * 2 * T * motAmp + 0.7;
    ctx.save();
    ctx.translate(wx + 52 * s, wy + 55 * s);
    ctx.rotate(stoneAng);
    ctx.fillStyle = mixCol('#9E9384', WASH, lam);
    ctx.beginPath(); ctx.arc(0, 0, 34 * s, 0, TAU); ctx.fill();
    ctx.lineWidth = 2.6; ctx.strokeStyle = INK; ctx.stroke();
    for (let i = 0; i < 6; i++) {
      const a = (i / 6) * TAU;
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(a) * 32 * s, Math.sin(a) * 32 * s); ctx.stroke();
    }
    ctx.restore();
    // gears (two interlocking)
    drawGear(ctx, wx + 104 * s, wy + 30 * s, 20 * s, TAU * 3 * T * motAmp, lam, s);
    drawGear(ctx, wx + 104 * s, wy + 76 * s, 14 * s, -TAU * 4.2 * T * motAmp, lam, s);
  }

  // ── flume (water channel feeding wheel) (par 0.60) ──
  {
    const x0 = sx(-3.2, 0.60), x1 = sx(FEATS.wheelWx + 0.15, 0.60);
    const y0 = H * 0.50, y1 = H * 0.585;
    ctx.fillStyle = mixCol('#7C5B41', '#A99276', lam);
    ctx.beginPath();
    ctx.moveTo(x0, y0 - 26); ctx.lineTo(x1, y1 - 26); ctx.lineTo(x1, y1 + 12); ctx.lineTo(x0, y0 + 12);
    ctx.closePath(); ctx.fill();
    ctx.strokeStyle = `rgba(48,43,38,${0.7 + 0.3 * lam})`;
    ctx.lineWidth = strokeW;
    ctx.beginPath(); ctx.moveTo(x0, y0 - 26); ctx.lineTo(x1, y1 - 26); ctx.moveTo(x0, y0 + 12); ctx.lineTo(x1, y1 + 12); ctx.stroke();
    // water in flume (animated ticks)
    if (motAmp > 0.02) {
      for (let i = 0; i < 5; i++) {
        const u = frac(T * 1.6 + i / 5);
        const x = lerp(x0 + 20, x1 - 20, u), y = lerp(y0 - 10, y1 - 10, u);
        ctx.strokeStyle = `rgba(191,216,214,${0.8 * motAmp})`;
        ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(x - 16, y); ctx.lineTo(x + 16, y); ctx.stroke();
      }
    }
  }

  // ── THE WATER WHEEL (par 0.60) — continuity anchor ──
  {
    const x = sx(FEATS.wheelWx, 0.60), y = H * 0.66;
    const s = cam.zoom;
    const R = 150 * s;
    const ang = TAU * 3 * T * motAmp + 0.35;
    const woodCol = mixCol('#5E4A36', '#8A7259', lam);
    ctx.strokeStyle = woodCol;
    ctx.lineWidth = 10 * s;
    ctx.beginPath(); ctx.arc(x, y, R, 0, TAU); ctx.stroke();
    ctx.beginPath(); ctx.arc(x, y, R * 0.72, 0, TAU); ctx.stroke();
    ctx.lineWidth = 8 * s;
    ctx.beginPath(); ctx.arc(x, y, 16 * s, 0, TAU); ctx.stroke();
    for (let i = 0; i < 8; i++) {
      const a = ang + (i / 8) * TAU;
      ctx.beginPath();
      ctx.moveTo(x + Math.cos(a) * 16 * s, y + Math.sin(a) * 16 * s);
      ctx.lineTo(x + Math.cos(a) * R, y + Math.sin(a) * R);
      ctx.stroke();
      // paddles
      const px = x + Math.cos(a) * R * 0.86, py = y + Math.sin(a) * R * 0.86;
      ctx.save();
      ctx.translate(px, py); ctx.rotate(a);
      ctx.fillStyle = woodCol;
      ctx.fillRect(-10 * s, -26 * s, 20 * s, 52 * s);
      ctx.strokeStyle = INK; ctx.lineWidth = 2.4 * (1 + lam);
      ctx.strokeRect(-10 * s, -26 * s, 20 * s, 52 * s);
      ctx.restore();
    }
    ctx.strokeStyle = INK;
    ctx.lineWidth = 2.6 * (1 + lam);
    ctx.beginPath(); ctx.arc(x, y, R, 0, TAU); ctx.stroke();
    // splash ticks (physical)
    if (motAmp > 0.02) {
      for (let i = 0; i < 4; i++) {
        const u = frac(T * 3 + i / 4);
        ctx.strokeStyle = `rgba(247,243,232,${0.6 * (1 - u) * motAmp})`;
        ctx.lineWidth = 3;
        ctx.beginPath(); ctx.arc(x, y + R * 0.92, 20 + 36 * u, Math.PI * 0.15, Math.PI * 0.85); ctx.stroke();
      }
    }
  }

  // ── hopper + grain stream (par 0.60) ──
  {
    const x = sx(FEATS.hopperWx, 0.60), y = H * 0.78;
    const s = cam.zoom;
    ctx.fillStyle = mixCol('#B79A72', WASH, lam);
    ctx.beginPath();
    ctx.moveTo(x - 80 * s, y - 190 * s); ctx.lineTo(x + 80 * s, y - 190 * s); ctx.lineTo(x + 26 * s, y - 90 * s); ctx.lineTo(x - 26 * s, y - 90 * s);
    ctx.closePath(); ctx.fill();
    ctx.strokeStyle = `rgba(48,43,38,${0.7 + 0.3 * lam})`;
    ctx.lineWidth = strokeW;
    ctx.beginPath();
    ctx.moveTo(x - 80 * s, y - 190 * s); ctx.lineTo(x + 80 * s, y - 190 * s); ctx.lineTo(x + 26 * s, y - 90 * s); ctx.lineTo(x - 26 * s, y - 90 * s);
    ctx.closePath(); ctx.stroke();
    // falling grains (physical only)
    if (motAmp > 0.02) {
      const n = lcg(55);
      for (let i = 0; i < 9; i++) {
        const u = frac(T * 1.7 + i / 9);
        const gx = x + (n(i) - 0.5) * 22 * s;
        const gy = y - 86 * s + u * 86 * s;
        ctx.fillStyle = `rgba(122,95,58,${0.85 * motAmp})`;
        ctx.beginPath(); ctx.arc(gx, gy, 5 * s, 0, TAU); ctx.fill();
      }
    }
  }

  // ── foreground reeds (par 1.10) ──
  {
    const y = H * 0.965;
    const n = lcg(77);
    for (let c = 0; c < 5; c++) {
      const wx = -2.6 + c * 1.3;
      const x = sx(wx, 1.10);
      for (let i = 0; i < 6; i++) {
        const dx = (i - 2.5) * 22 + (n(i + c * 7) - 0.5) * 12;
        const h = (120 + 70 * n(i * 3 + c)) * cam.zoom;
        const sway = 0.06 * Math.sin(TAU * 1.5 * T + i + c * 1.3) * motAmp;
        ctx.strokeStyle = mixCol(i % 2 ? '#3E5245' : '#2E4034', '#4A4638', lam);
        ctx.lineWidth = 5;
        ctx.beginPath();
        ctx.moveTo(x + dx, y);
        ctx.quadraticCurveTo(x + dx + sway * 60, y - h * 0.6, x + dx + sway * 130, y - h);
        ctx.stroke();
      }
    }
  }

  // ── DIAGRAM OVERLAY (λ-gated, screen-space) ──
  if (lam > 0.01) {
    const a = lam;
    // decorative border (draw-on with λ)
    const m = 56;
    const bw = 7 * a + 2;
    ctx.strokeStyle = `rgba(48,43,38,${0.9 * a})`;
    ctx.lineWidth = bw;
    ctx.strokeRect(m, m, W - 2 * m, H - 2 * m);
    ctx.lineWidth = 2 * a;
    ctx.strokeRect(m + 16, m + 16, W - 2 * m - 32, H - 2 * m - 32);
    // corner flourishes
    [[m, m], [W - m, m], [m, H - m], [W - m, H - m]].forEach(([fx, fy]) => {
      ctx.beginPath(); ctx.arc(fx, fy, 22 * a, 0, TAU); ctx.stroke();
    });

    // labels (≤3 words each) — letters/spaces only
    drawLabel(ctx, 'wheel axle', sx(FEATS.wheelWx, 0.60) - 240, H * 0.66 - 200, a);
    drawLabel(ctx, 'water flow', W * 0.20, H * 0.80 - 60, a);
    drawLabel(ctx, 'millstone', sx(FEATS.houseWx, 0.60) + 200, H * 0.78 - 260, a);
    drawLabel(ctx, 'grain hopper', sx(FEATS.hopperWx, 0.60) - 170, H * 0.78 - 330, a);

    // rotation direction arrow (RED emphasis) around wheel
    const wx = sx(FEATS.wheelWx, 0.60), wy = H * 0.66, R = 168 * cam.zoom;
    ctx.strokeStyle = `rgba(173,64,50,${0.92 * a})`;
    ctx.lineWidth = 5 + 2 * a;
    ctx.beginPath(); ctx.arc(wx, wy, R, -Math.PI * 0.72, -Math.PI * 0.18); ctx.stroke();
    const ae = -Math.PI * 0.18;
    const axx = wx + Math.cos(ae) * R, axy = wy + Math.sin(ae) * R;
    drawArrowHead(ctx, axx, axy, ae + Math.PI / 2, 16 * (1 + a), `rgba(173,64,50,${0.92 * a})`);
    // flow arrows from flume to wheel (RED)
    drawArrow(ctx, sx(-2.2, 0.60), H * 0.52, sx(-1.25, 0.60), H * 0.545, `rgba(173,64,50,${0.85 * a})`, 4 + 2 * a);
  }

  // deterministic grain
  {
    const n = lcg(1200 + frame);
    ctx.fillStyle = `rgba(48,43,38,${0.045})`;
    for (let i = 0; i < 240; i++) ctx.fillRect(n(i * 2) * W, n(i * 2 + 1) * H, 2, 2);
  }
}

// ── primitives ───────────────────────────────────────────────────────────────
function drawGear(ctx: Ctx, x: number, y: number, r: number, ang: number, lam: number, s: number) {
  ctx.save();
  ctx.translate(x, y); ctx.rotate(ang);
  ctx.fillStyle = mixCol('#8D8069', WASH, lam);
  ctx.beginPath(); ctx.arc(0, 0, r, 0, TAU); ctx.fill();
  ctx.strokeStyle = INK; ctx.lineWidth = 2.4 * (1 + lam); ctx.stroke();
  for (let i = 0; i < 8; i++) {
    const a = (i / 8) * TAU;
    ctx.save(); ctx.rotate(a);
    ctx.fillStyle = mixCol('#8D8069', WASH, lam);
    ctx.fillRect(r - 3, -4 * s, 9 * s, 8 * s);
    ctx.strokeRect(r - 3, -4 * s, 9 * s, 8 * s);
    ctx.restore();
  }
  ctx.restore();
}

function drawArrow(ctx: Ctx, x0: number, y0: number, x1: number, y1: number, col: string, w: number) {
  ctx.strokeStyle = col; ctx.lineWidth = w;
  const ang = Math.atan2(y1 - y0, x1 - x0);
  const bx = x1 - Math.cos(ang) * 14, by = y1 - Math.sin(ang) * 14;
  ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(bx, by); ctx.stroke();
  drawArrowHead(ctx, x1, y1, ang, 13, col);
}

function drawArrowHead(ctx: Ctx, x: number, y: number, ang: number, size: number, col: string) {
  ctx.fillStyle = col;
  ctx.beginPath();
  ctx.moveTo(x, y);
  ctx.lineTo(x - Math.cos(ang - 0.42) * size, y - Math.sin(ang - 0.42) * size);
  ctx.lineTo(x - Math.cos(ang + 0.42) * size, y - Math.sin(ang + 0.42) * size);
  ctx.closePath(); ctx.fill();
}

function drawLabel(ctx: Ctx, text: string, x: number, y: number, a: number) {
  ctx.font = `600 ${Math.round(30 + 6 * a)}px Georgia, serif`;
  const w = ctx.measureText(text).width;
  // paper chip backing (journal annotation style — always legible over hatch)
  ctx.fillStyle = `rgba(245,234,212,${0.92 * a})`;
  ctx.fillRect(x - 10, y - 30, w * a + 24, 46);
  ctx.strokeStyle = `rgba(48,43,38,${0.7 * a})`;
  ctx.lineWidth = 1.6;
  ctx.strokeRect(x - 10, y - 30, w * a + 24, 46);
  ctx.fillStyle = `rgba(48,43,38,${0.92 * a})`;
  ctx.fillText(text, x, y);
  // underline rule (journal annotation style)
  ctx.strokeStyle = `rgba(48,43,38,${0.8 * a})`;
  ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(x - 6, y + 8); ctx.lineTo(x + w * a + 6, y + 8); ctx.stroke();
}
