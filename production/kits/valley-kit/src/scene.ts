// valley-kit/src/scene.ts — D4 "The Valley Traverse" (spatial environment)
// Every animated quantity = pure f(T) + seeded constants. No Math.random anywhere.
// Palette law (ART-STYLE): PAPER #F5EAD4 · INK #302B26 · RED #AD4032 (SUN ONLY) · SAGE #566C5B · marine teal water.

export const PAPER = '#F5EAD4';
export const INK = '#302B26';
export const RED = '#AD4032';
export const SAGE = '#566C5B';
export const TEAL = '#2E6B73';
export const TEAL_DEEP = '#24565E';

export const PARTS_REGISTER = [
  '1 sun halo breathe', '2 clouds drift', '3 birds flap+traverse', '4 waterfall flow ticks',
  '5 mist puffs rise+fade', '6 smoke puffs rise+fade', '7 windmill sails rotate (master θ)',
  '8 water wheel rotate + splash', '9 river flow lines march', '10 boat travel + bob',
  '11 boat flag flutter', '12 tree sway', '13 reed/grass sway', '14 cloud-shadow patches drift',
];

// ── camera model (exported for battery probes) ────────────────────────────────
export const CAM_KEYS: Array<[number, number, number, number]> = [
  // [T, camX, camY, zoom]
  [0.000, -3.4, 0.55, 0.95],
  [0.133, -2.6, 0.35, 1.00],
  [0.333, -1.0, 0.10, 1.12],
  [0.444, -0.3, 0.10, 1.22],
  [0.556, 0.8, 0.15, 1.12],
  [0.778, 2.2, 0.35, 1.00],
  [1.000, 3.3, 0.55, 0.90],
];

export function cameraAt(T: number): {camX: number; camY: number; zoom: number} {
  const t = Math.min(1, Math.max(0, T));
  for (let i = 0; i < CAM_KEYS.length - 1; i++) {
    const [t0, x0, y0, z0] = CAM_KEYS[i];
    const [t1, x1, y1, z1] = CAM_KEYS[i + 1];
    if (t >= t0 && t <= t1) {
      const u = (t - t0) / (t1 - t0);
      const s = 0.5 - 0.5 * Math.cos(Math.PI * u); // cosine smooth
      return {camX: x0 + (x1 - x0) * s, camY: y0 + (y1 - y0) * s, zoom: z0 + (z1 - z0) * s};
    }
  }
  const k = CAM_KEYS[CAM_KEYS.length - 1];
  return {camX: k[1], camY: k[2], zoom: k[3]};
}

// ── helpers (pure) ───────────────────────────────────────────────────────────
const lerp = (a: number, b: number, u: number) => a + (b - a) * u;
const frac = (x: number) => x - Math.floor(x);
const TAU = Math.PI * 2;

function lcg(seed: number): (i: number) => number {
  // closed-form deterministic noise in [0,1)
  return (i: number) => {
    let x = (seed * 374761393 + i * 668265263) >>> 0;
    x = (x ^ (x >>> 13)) >>> 0;
    x = (x * 1274126177) >>> 0;
    return ((x ^ (x >>> 16)) >>> 0) / 4294967296;
  };
}

// feature positions (world-x) — exported for battery probes
export const FEATS = {
  sunWx: 2.2,
  waterfallWx: -4.2,
  cottageWx: -1.5,
  windmillWx: 0.15,
  millWx: -1.2,
  bridgeWx: 1.35,
  boatWx: (T: number) => -2.1 + 9.6 * T,
};

const PAR = {sky: 0.15, mtn: 0.30, hills: 0.55, river: 0.75, fg: 1.15};

// ── drawing primitives ───────────────────────────────────────────────────────
type Ctx = CanvasRenderingContext2D;

function inkLine(ctx: Ctx, pts: Array<[number, number]>, w = 3, color = INK) {
  ctx.strokeStyle = color;
  ctx.lineWidth = w;
  ctx.beginPath();
  pts.forEach(([x, y], i) => (i === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y)));
  ctx.stroke();
}

function wash(ctx: Ctx, pts: Array<[number, number]>, color: string) {
  ctx.fillStyle = color;
  ctx.beginPath();
  pts.forEach(([x, y], i) => (i === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y)));
  ctx.closePath();
  ctx.fill();
}

function cloud(ctx: Ctx, x: number, y: number, s: number, shade = true) {
  // paper puff + under-shading + engraved swirls (doctrine: engraved contours)
  const puffs: Array<[number, number, number]> = [[-s, 0, s * 0.55], [-s * 0.35, -s * 0.28, s * 0.7], [s * 0.35, -s * 0.22, s * 0.62], [s, s * 0.02, s * 0.5]];
  if (shade) {
    ctx.fillStyle = 'rgba(120,130,125,0.16)';
    puffs.forEach(([dx, dy, r]) => { ctx.beginPath(); ctx.arc(x + dx, y + dy + s * 0.16, r, 0, TAU); ctx.fill(); });
  }
  ctx.fillStyle = '#FBF7EC';
  puffs.forEach(([dx, dy, r]) => { ctx.beginPath(); ctx.arc(x + dx, y + dy, r, 0, TAU); ctx.fill(); });
  ctx.strokeStyle = 'rgba(48,43,38,0.55)';
  ctx.lineWidth = 2.2;
  puffs.forEach(([dx, dy, r]) => { ctx.beginPath(); ctx.arc(x + dx, y + dy, r, Math.PI * 0.15, Math.PI * 0.85); ctx.stroke(); });
  // swirl
  ctx.lineWidth = 1.6;
  ctx.beginPath(); ctx.arc(x - s * 0.25, y - s * 0.18, s * 0.22, 0.3, 4.2); ctx.stroke();
}

function tree(ctx: Ctx, x: number, y: number, s: number, sway: number) {
  ctx.save();
  ctx.translate(x, y);
  ctx.rotate(sway);
  ctx.fillStyle = '#4A3B2E';
  ctx.fillRect(-s * 0.06, -s * 0.28, s * 0.12, s * 0.3);
  const tiers: Array<[number, number, number]> = [[0, -s * 0.42, s * 0.34], [0, -s * 0.68, s * 0.28], [0, -s * 0.9, s * 0.2]];
  tiers.forEach(([tx, ty, r]) => {
    ctx.fillStyle = SAGE;
    ctx.beginPath(); ctx.moveTo(tx, ty - r * 1.15); ctx.lineTo(tx - r, ty + r * 0.75); ctx.lineTo(tx + r, ty + r * 0.75); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(48,43,38,0.5)'; ctx.lineWidth = 1.8; ctx.stroke();
  });
  ctx.restore();
}

function reedClump(ctx: Ctx, x: number, y: number, s: number, sway: number) {
  for (let i = 0; i < 9; i++) {
    const dx = (i - 4) * s * 0.055 + Math.sin(i * 12.9) * s * 0.02;
    const h = s * (0.72 + 0.3 * Math.abs(Math.sin(i * 2.1 + 0.7)));
    const bend = sway * (0.5 + i * 0.14) + Math.sin(i * 3.3) * 0.05;
    ctx.strokeStyle = i % 2 ? '#3E5245' : '#2E4034';
    ctx.lineWidth = 4.2 - i * 0.25;
    ctx.beginPath();
    ctx.moveTo(x + dx, y);
    ctx.quadraticCurveTo(x + dx + bend * s * 0.8, y - h * 0.55, x + dx + bend * s * 1.7, y - h);
    ctx.stroke();
    // seed head tick
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(x + dx + bend * s * 1.7, y - h);
    ctx.lineTo(x + dx + bend * s * 1.7 + 6, y - h - 14);
    ctx.stroke();
  }
}

// ── main draw ────────────────────────────────────────────────────────────────
export function drawValley(ctx: Ctx, frame: number, W: number, H: number) {
  const T = frame / 450;
  const cam = cameraAt(T);
  const scale = 118 * cam.zoom;
  const cx = W / 2;
  const yPush = cam.camY * scale * 0.42;

  const sx = (wx: number, par: number) => cx + (wx - cam.camX * par) * scale;
  const sy = (baseFrac: number, par: number) => H * baseFrac + yPush * par;

  // sky
  const sky = ctx.createLinearGradient(0, 0, 0, H * 0.62);
  sky.addColorStop(0, '#EFE6CF');
  sky.addColorStop(1, '#F5EAD4');
  ctx.fillStyle = sky;
  ctx.fillRect(0, 0, W, H);


  // ── CLOUDS (drift + engraved) ──
  for (let i = 0; i < 5; i++) {
    const n = lcg(11 + i);
    const span = 21;
    const wx = -10 + frac(n(0) + T * 0.075 + i * 0.19) * span;
    const x = sx(wx, PAR.sky);
    const y = sy(0.12 + 0.11 * n(1) + (i % 2) * 0.06, PAR.sky);
    cloud(ctx, x, y, (66 + 30 * n(2)) * cam.zoom);
  }

  // ── BIRDS (2 flocks × 3, flap + traverse) ──
  for (let f = 0; f < 2; f++) {
    const n = lcg(31 + f);
    const wx = -9 + frac(n(0) + T * 1.35 + f * 0.47) * 18;
    const yBase = sy(0.12 + 0.07 * n(1) + f * 0.05, PAR.sky);
    for (let b = 0; b < 3; b++) {
      const x = sx(wx + b * 0.34 - 0.34, PAR.sky);
      const y = yBase + Math.sin(TAU * 1.2 * T + b * 1.3 + f) * 9 - b * 12;
      const flap = 0.55 + 0.45 * Math.sin(TAU * 2.4 * T + b * 0.9 + f * 2);
      ctx.strokeStyle = INK;
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(x - 13, y - 7 * flap);
      ctx.lineTo(x, y + 2);
      ctx.lineTo(x + 13, y - 7 * flap);
      ctx.stroke();
    }
  }

  // ── SUN (the one RED emphasis) + halo breathe ──
  {
    const x = sx(FEATS.sunWx, PAR.sky);
    const y = sy(0.16, PAR.sky);
    const breathe = 1 + 0.05 * Math.sin(TAU * 3 * T);
    const r = 52 * cam.zoom;
    const halo = ctx.createRadialGradient(x, y, r * 0.6, x, y, r * 2.6 * breathe);
    halo.addColorStop(0, 'rgba(255,214,140,0.55)');
    halo.addColorStop(1, 'rgba(255,214,140,0)');
    ctx.fillStyle = halo;
    ctx.beginPath(); ctx.arc(x, y, r * 2.6 * breathe, 0, TAU); ctx.fill();
    ctx.fillStyle = RED;
    ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
    // rays (length shimmer)
    ctx.strokeStyle = 'rgba(173,64,50,0.8)';
    for (let i = 0; i < 12; i++) {
      const a = (i / 12) * TAU + T * 0.35;
      const len = r * (1.55 + 0.12 * Math.sin(TAU * 2 * T + i));
      ctx.lineWidth = 3.4;
      ctx.beginPath();
      ctx.moveTo(x + Math.cos(a) * r * 1.18, y + Math.sin(a) * r * 1.18);
      ctx.lineTo(x + Math.cos(a) * len, y + Math.sin(a) * len);
      ctx.stroke();
    }
  }

  // ── MOUNTAINS (wash + hatch + snow) ──
  {
    const base = sy(0.60, PAR.mtn);
    const peak = (wx: number, hFrac: number): [number, number] => [sx(wx, PAR.mtn), sy(hFrac, PAR.mtn)];
    const pts: Array<[number, number]> = [
      [sx(-11, PAR.mtn), base],
      peak(-7.6, 0.42), peak(-6.2, 0.335), peak(-4.9, 0.295),
      peak(-3.4, 0.36), peak(-1.9, 0.315), peak(-0.2, 0.375),
      peak(1.6, 0.335), peak(3.4, 0.40), peak(5.6, 0.37),
      [sx(11, PAR.mtn), base],
    ];
    wash(ctx, [...pts, [sx(11, PAR.mtn), base + 40], [sx(-11, PAR.mtn), base + 40]], '#8C9E93');
    // contour + hatch
    inkLine(ctx, pts, 3.2);
    // ridge hatch (short strokes clustered near ridge line = engraving, not scratches)
    for (let i = 0; i < 16; i++) {
      const wx = -7 + i * 0.95;
      const y0 = 0.355 + 0.028 * ((i * 5) % 3);
      for (let k = 0; k < 3; k++) {
        const yy = y0 + k * 0.022;
        inkLine(ctx, [[sx(wx, PAR.mtn), sy(yy, PAR.mtn)], [sx(wx + 0.22, PAR.mtn), sy(yy + 0.012, PAR.mtn)]], 1.5, 'rgba(48,43,38,0.26)');
      }
    }
    // snow caps on the three tallest peaks
    [[-6.2, 0.335], [-4.9, 0.295], [-1.9, 0.315]].forEach(([wx, h], i) => {
      const x = sx(wx, PAR.mtn); const y = sy(h, PAR.mtn); const s = 46 * cam.zoom;
      wash(ctx, [[x, y - 6], [x - s, y + s * 1.05], [x + s, y + s * 1.05]], '#F7F3E8');
      inkLine(ctx, [[x, y - 6], [x - s, y + s * 1.05]], 2.2);
      inkLine(ctx, [[x, y - 6], [x + s, y + s * 1.05]], 2.2);
      inkLine(ctx, [[x - s * 0.45, y + s * 0.5], [x - s * 0.15, y + s * 0.62], [x + s * 0.2, y + s * 0.48]], 1.8, 'rgba(48,43,38,0.4)');
    });

    // WATERFALL at waterfallWx (flow ticks march + mist)
    const wfx = sx(FEATS.waterfallWx, PAR.mtn);
    const wfTop = sy(0.335, PAR.mtn), wfBot = sy(0.585, PAR.mtn);
    ctx.fillStyle = '#BFD8D6';
    ctx.beginPath();
    ctx.moveTo(wfx - 15, wfTop);
    ctx.lineTo(wfx + 15, wfTop);
    ctx.lineTo(wfx + 24, wfBot);
    ctx.lineTo(wfx - 24, wfBot);
    ctx.closePath();
    ctx.fill();
    for (let i = 0; i < 9; i++) {
      const u = frac(T * 1.9 + i / 9);
      const y = lerp(wfTop + 10, wfBot - 8, u);
      const w = lerp(10, 22, u);
      inkLine(ctx, [[wfx - w, y], [wfx + w, y]], 2.4, 'rgba(255,255,255,0.85)');
    }
    // mist puffs (rise + fade)
    for (let i = 0; i < 5; i++) {
      const u = frac(T * 0.85 + i / 5);
      const y = wfBot - u * 120;
      const a = 0.4 * (1 - u);
      ctx.fillStyle = `rgba(247,243,232,${a})`;
      ctx.beginPath(); ctx.arc(wfx + (i - 2) * 30 + u * 24, y, 26 + 18 * u, 0, TAU); ctx.fill();
    }
  }

  // ── CLOUD SHADOWS (drift over hills/valley floor) ──
  for (let i = 0; i < 3; i++) {
    const n = lcg(51 + i);
    const wx = -8 + frac(n(0) + T * 0.16 + i * 0.31) * 17;
    const x = sx(wx, PAR.hills);
    const y = sy(0.585 + 0.05 * n(1), PAR.hills);
    ctx.fillStyle = 'rgba(48,43,38,0.10)';
    ctx.beginPath(); ctx.ellipse(x, y, 190 * cam.zoom, 52 * cam.zoom, 0, 0, TAU); ctx.fill();
  }

  // ── HILLS (wash + trees + cottage + windmill) ──
  {
    const base = sy(0.715, PAR.hills);
    const pts: Array<[number, number]> = [
      [sx(-11, PAR.hills), base + 30],
      [sx(-8, PAR.hills), sy(0.555, PAR.hills)],
      [sx(-5, PAR.hills), sy(0.575, PAR.hills)],
      [sx(-2, PAR.hills), sy(0.545, PAR.hills)],
      [sx(1, PAR.hills), sy(0.575, PAR.hills)],
      [sx(4, PAR.hills), sy(0.555, PAR.hills)],
      [sx(7, PAR.hills), sy(0.585, PAR.hills)],
      [sx(11, PAR.hills), base + 30],
    ];
    wash(ctx, [...pts, [sx(11, PAR.hills), base + 60], [sx(-11, PAR.hills), base + 60]], '#9AAE8F');
    inkLine(ctx, pts, 2.8);
    // ridge hatch
    for (let i = 0; i < 18; i++) {
      const wx = -7 + i * 0.85;
      inkLine(ctx, [[sx(wx, PAR.hills), sy(0.60 + 0.012 * (i % 3), PAR.hills)], [sx(wx + 0.32, PAR.hills), sy(0.615 + 0.012 * (i % 3), PAR.hills)]], 1.5, 'rgba(48,43,38,0.28)');
    }

    // trees (sway)
    const treeWx = [-6.6, -5.2, -3.6, -2.6, -0.9, 1.9, 2.7, 4.4, 5.4, 6.6];
    treeWx.forEach((wx, i) => {
      const sway = 0.021 * Math.sin(TAU * 2 * T + i * 1.7);
      tree(ctx, sx(wx, PAR.hills), sy(0.60 + 0.018 * ((i * 7) % 3), PAR.hills), 64 * cam.zoom, sway);
    });

    // COTTAGE + chimney smoke (cottageWx) — occludes hills/mountains behind (battery probe C)
    {
      const x = sx(FEATS.cottageWx, PAR.hills);
      const y = sy(0.578, PAR.hills);
      const s = cam.zoom;
      ctx.fillStyle = '#E8DCC2';
      ctx.fillRect(x - 52 * s, y - 52 * s, 104 * s, 52 * s);
      inkLine(ctx, [[x - 52 * s, y - 52 * s], [x - 52 * s, y], [x + 52 * s, y], [x + 52 * s, y - 52 * s]], 3);
      wash(ctx, [[x - 64 * s, y - 52 * s], [x, y - 104 * s], [x + 64 * s, y - 52 * s]], '#6B4A38');
      inkLine(ctx, [[x - 64 * s, y - 52 * s], [x, y - 104 * s], [x + 64 * s, y - 52 * s]], 3);
      ctx.fillStyle = '#5A4632';
      ctx.fillRect(x + 18 * s, y - 92 * s, 16 * s, 34 * s);
      // window + door (ink)
      ctx.fillStyle = INK;
      ctx.fillRect(x - 30 * s, y - 38 * s, 22 * s, 20 * s);
      ctx.fillRect(x + 6 * s, y - 30 * s, 18 * s, 30 * s);
      // smoke puffs
      for (let i = 0; i < 4; i++) {
        const u = frac(T * 0.8 + i / 4);
        const a = 0.34 * (1 - u);
        ctx.fillStyle = `rgba(90,84,76,${a})`;
        ctx.beginPath();
        ctx.arc(x + 26 * s + u * 42 * s, y - 108 * s - u * 130 * s, (12 + 16 * u) * s, 0, TAU);
        ctx.fill();
      }
    }

    // WINDMILL (sails rotate = master θ = 3 rotations / loop) — hills layer
    {
      const x = sx(FEATS.windmillWx, PAR.hills);
      const y = sy(0.565, PAR.hills);
      const s = cam.zoom;
      wash(ctx, [[x - 34 * s, y], [x - 22 * s, y - 118 * s], [x + 22 * s, y - 118 * s], [x + 34 * s, y]], '#C9B896');
      inkLine(ctx, [[x - 34 * s, y], [x - 22 * s, y - 118 * s], [x + 22 * s, y - 118 * s], [x + 34 * s, y], [x - 34 * s, y]], 3);
      const ang = TAU * 3 * T;
      ctx.save();
      ctx.translate(x, y - 118 * s);
      for (let i = 0; i < 4; i++) {
        ctx.rotate(Math.PI / 2);
        ctx.save();
        ctx.rotate(ang);
        ctx.fillStyle = '#F2E9D2';
        ctx.fillRect(-6 * s, -96 * s, 12 * s, 96 * s);
        inkLine(ctx, [[-6 * s, -96 * s], [6 * s, -96 * s], [6 * s, 0], [-6 * s, 0], [-6 * s, -96 * s]], 2.4);
        ctx.restore();
      }
      ctx.restore();
      ctx.fillStyle = INK;
      ctx.beginPath(); ctx.arc(x, y - 118 * s, 8 * s, 0, TAU); ctx.fill();
    }
  }

  // ── RIVER BAND (banks + water + flow lines + sea) ──
  {
    const top = sy(0.715, PAR.river);
    const bot = sy(0.865, PAR.river);
    // banks
    wash(ctx, [[sx(-11, PAR.river), top - 14], [sx(11, PAR.river), top - 14], [sx(11, PAR.river), bot + 60], [sx(-11, PAR.river), bot + 60]], '#B7A88B');
    // water: river widening to the sea (right)
    const grad = ctx.createLinearGradient(0, top, 0, bot);
    grad.addColorStop(0, TEAL);
    grad.addColorStop(1, TEAL_DEEP);
    ctx.fillStyle = grad;
    ctx.beginPath();
    ctx.moveTo(sx(-11, PAR.river), top + 46);
    for (let i = 0; i <= 22; i++) {
      const wx = -11 + i;
      const wTop = top + 46 - Math.max(0, (wx - 2.2)) * 26; // widens toward sea
      ctx.lineTo(sx(wx, PAR.river), wTop);
    }
    ctx.lineTo(sx(11, PAR.river), bot + 40);
    ctx.lineTo(sx(-11, PAR.river), bot + 40);
    ctx.closePath();
    ctx.fill();

    // flow lines (marching dashes) + foam ticks
    for (let i = 0; i < 14; i++) {
      const u = frac(T * 1.25 + i / 14);
      const wx = -10 + u * 21;
      const y = top + 78 + (i % 5) * 34;
      const x = sx(wx, PAR.river);
      inkLine(ctx, [[x - 30, y], [x + 30, y]], 2.6, 'rgba(247,243,232,0.5)');
    }
    // sea swell ticks (right side)
    for (let i = 0; i < 6; i++) {
      const y = top + 30 + i * 36 + 6 * Math.sin(TAU * 1.5 * T + i);
      const x0 = sx(3.6, PAR.river);
      inkLine(ctx, [[x0, y], [x0 + 280 + i * 30, y]], 2.2, 'rgba(247,243,232,0.45)');
    }

    // MILL HOUSE + WATER WHEEL (millWx)
    {
      const x = sx(FEATS.millWx, PAR.river);
      const y = top + 8;
      const s = cam.zoom;
      ctx.fillStyle = '#D9C9A9';
      ctx.fillRect(x - 58 * s, y - 84 * s, 116 * s, 84 * s);
      inkLine(ctx, [[x - 58 * s, y - 84 * s], [x - 58 * s, y], [x + 58 * s, y], [x + 58 * s, y - 84 * s]], 3);
      wash(ctx, [[x - 70 * s, y - 84 * s], [x, y - 128 * s], [x + 70 * s, y - 84 * s]], '#6B4A38');
      inkLine(ctx, [[x - 70 * s, y - 84 * s], [x, y - 128 * s], [x + 70 * s, y - 84 * s]], 3);
      // wheel
      const wx0 = x + 88 * s, wy0 = y + 12 * s;
      const ang = TAU * 3 * T;
      ctx.strokeStyle = '#4A3B2E';
      ctx.lineWidth = 7 * s;
      ctx.beginPath(); ctx.arc(wx0, wy0, 52 * s, 0, TAU); ctx.stroke();
      ctx.beginPath(); ctx.arc(wx0, wy0, 12 * s, 0, TAU); ctx.stroke();
      for (let i = 0; i < 8; i++) {
        const a = ang + (i / 8) * TAU;
        inkLine(ctx, [[wx0, wy0], [wx0 + Math.cos(a) * 52 * s, wy0 + Math.sin(a) * 52 * s]], 5 * s, '#4A3B2E');
        // paddle
        const px = wx0 + Math.cos(a) * 58 * s, py = wy0 + Math.sin(a) * 58 * s;
        ctx.fillStyle = '#5E4A36';
        ctx.fillRect(px - 8 * s, py - 12 * s, 16 * s, 24 * s);
      }
      // splash ticks at wheel bottom
      for (let i = 0; i < 4; i++) {
        const u = frac(T * 3 + i / 4);
        const a = 0.65 * (1 - u);
        ctx.strokeStyle = `rgba(247,243,232,${a})`;
        ctx.lineWidth = 3;
        ctx.beginPath();
        ctx.arc(wx0, wy0 + 58 * s, 16 + 26 * u, Math.PI * 0.15, Math.PI * 0.85);
        ctx.stroke();
      }
    }

    // BOAT (travel + bob + flag) — river layer
    {
      const bx = sx(FEATS.boatWx(T), PAR.river);
      const by = top + 120 + 9 * Math.sin(TAU * 2 * T);
      const s = cam.zoom;
      wash(ctx, [[bx - 62 * s, by], [bx - 44 * s, by + 26 * s], [bx + 44 * s, by + 26 * s], [bx + 62 * s, by]], '#4A3B2E');
      inkLine(ctx, [[bx - 62 * s, by], [bx - 44 * s, by + 26 * s], [bx + 44 * s, by + 26 * s], [bx + 62 * s, by], [bx - 62 * s, by]], 3);
      inkLine(ctx, [[bx, by], [bx, by - 74 * s]], 4); // mast
      // flag (SAGE — RED is sun-only)
      const fl = 10 * Math.sin(TAU * 2.2 * T);
      wash(ctx, [[bx, by - 74 * s], [bx + 40 * s + fl, by - 66 * s], [bx, by - 52 * s]], SAGE);
      // wake
      inkLine(ctx, [[bx - 78 * s, by + 22 * s], [bx - 118 * s, by + 26 * s]], 2.6, 'rgba(247,243,232,0.55)');
    }

    // BRIDGE (arch, drawn AFTER boat = occlusion anchor — battery probe A)
    {
      const x = sx(FEATS.bridgeWx, PAR.river);
      const y = top + 26;
      const s = cam.zoom;
      const span = 150 * s, hgt = 108 * s;
      ctx.fillStyle = '#C7B694';
      ctx.beginPath();
      ctx.moveTo(x - span, y + 130 * s);
      ctx.lineTo(x - span, y - hgt * 0.2);
      ctx.quadraticCurveTo(x, y - hgt * 1.15, x + span, y - hgt * 0.2);
      ctx.lineTo(x + span, y + 130 * s);
      ctx.lineTo(x + span * 0.62, y + 130 * s);
      ctx.lineTo(x + span * 0.62, y + 22 * s);
      ctx.quadraticCurveTo(x, y - hgt * 0.52, x - span * 0.62, y + 22 * s);
      ctx.lineTo(x - span * 0.62, y + 130 * s);
      ctx.closePath();
      ctx.fill();
      ctx.strokeStyle = INK; ctx.lineWidth = 3.2; ctx.stroke();
      // masonry lines
      for (let i = 0; i < 5; i++) {
        inkLine(ctx, [[x - span, y - hgt * 0.16 + i * 26 * s], [x + span, y - hgt * 0.16 + i * 26 * s]], 1.8, 'rgba(48,43,38,0.35)');
      }
      // parapet
      ctx.fillStyle = '#B7A47F';
      ctx.fillRect(x - span - 6 * s, y - hgt * 0.34, 2 * span + 12 * s, 16 * s);
    }
  }

  // ── FOREGROUND (reeds + rocks — drawn LAST = occlusion over river band; battery probe B) ──
  {
    const y = sy(0.925, PAR.fg);
    // ground strip
    wash(ctx, [[sx(-11, PAR.fg), y - 60], [sx(11, PAR.fg), y - 60], [W + 200, H + 40], [-200, H + 40]], '#7C6B4F');
    inkLine(ctx, [[sx(-11, PAR.fg), y - 60], [sx(-4, PAR.fg), y - 44], [sx(3, PAR.fg), y - 58], [sx(11, PAR.fg), y - 46]], 3.2);
    const n = lcg(91);
    const clumps = [-3.3, -1.15, 0.35, 2.15, 3.55];
    clumps.forEach((wx, i) => {
      const sway = 0.06 * Math.sin(TAU * 1.6 * T + i * 2.2);
      reedClump(ctx, sx(wx, PAR.fg), y - 40, 190 * cam.zoom, sway);
    });
    // rocks
    [-1.8, 0.4, 1.7, 2.8].forEach((wx, i) => {
      const x = sx(wx, PAR.fg); const yy = y - 20 + (i % 2) * 36;
      const s = (54 + 14 * n(i)) * cam.zoom;
      wash(ctx, [[x - s, yy], [x - s * 0.6, yy - s * 0.72], [x + s * 0.5, yy - s * 0.8], [x + s, yy]], '#8D8069');
      inkLine(ctx, [[x - s, yy], [x - s * 0.6, yy - s * 0.72], [x + s * 0.5, yy - s * 0.8], [x + s, yy], [x - s, yy]], 3);
      inkLine(ctx, [[x - s * 0.4, yy - s * 0.3], [x + s * 0.1, yy - s * 0.46]], 1.8, 'rgba(48,43,38,0.4)');
    });
  }

  // deterministic grain (LCG, per-frame seeded)
  {
    const n = lcg(1000 + frame);
    ctx.fillStyle = 'rgba(48,43,38,0.05)';
    for (let i = 0; i < 260; i++) {
      const x = n(i * 2) * W, y = n(i * 2 + 1) * H;
      ctx.fillRect(x, y, 2, 2);
    }
  }
}
