/**
 * scene.ts — canvas-2D compositor for D1 Antique Book (rev 2: near-plane clipped
 * texture mapping, yBase layering, correct plate inset, pulled-back camera).
 * Painter's algorithm (occlusion), one geometry for shading + shadows (P5).
 * All state = f(frame) → deterministic.
 */
import {
  project, viewOf, pageGrid, pointAtU, curlStrip, shadowOf, quadNormal, lambert, meanDepth,
  cameraAt, CamKey, PageState, Vec3,
} from './kernel/motion-kernel';

export const W = 1080, H = 1920;

export type Imgs = { table: HTMLImageElement; cover: HTMLImageElement; paper: HTMLImageElement; plate: HTMLImageElement };

const sstep = (x: number) => { const t = Math.min(1, Math.max(0, x)); return t * t * (3 - 2 * t); };
const seg = (f: number, a: number, b: number) => sstep((f - a) / (b - a));

export const CAM_KEYS: CamKey[] = [
  {f: 0,   pos: [0.72, 1.62, 2.42], target: [0.42, 0.05, 0.50], fov: 42},
  {f: 60,  pos: [0.70, 1.55, 2.30], target: [0.42, 0.05, 0.50], fov: 41.5},
  {f: 150, pos: [0.62, 1.30, 2.02], target: [0.42, 0.08, 0.50], fov: 41},
  {f: 330, pos: [-0.75, 1.15, 2.15], target: [0.25, 0.22, 0.50], fov: 40},
  {f: 420, pos: [-1.345, 0.425, 0.50], target: [0.0, 0.425, 0.50], fov: 36, up: [0, 0, -1]},
  {f: 450, pos: [-1.345, 0.425, 0.50], target: [0.0, 0.425, 0.50], fov: 36, up: [0, 0, -1]},
];

const BW = 0.85, BH = 1.15, BZ0 = -0.075;
const MX = 0.2108, MZ = 0.12; // plate margins (u,v fractions) — inner rect = 9:16 at end camera

function heroState(f: number): PageState {
  return {
    w: BW, h: BH,
    turn: 0.5 * seg(f, 225, 420),
    bend: 0.55 * seg(f, 225, 320) * (1 - seg(f, 330, 415)),
    lift: 0.8 * seg(f, 225, 330) * (1 - seg(f, 330, 415)),
    rigid: seg(f, 340, 415),
  } as PageState;
}
function turn1State(f: number): PageState {
  return {w: BW, h: BH, turn: seg(f, 225, 320), bend: 0.5 * seg(f, 225, 300) * (1 - seg(f, 305, 320)), lift: 0.5 * seg(f, 225, 310) * (1 - seg(f, 310, 322)), rigid: 0} as PageState;
}
function coverState(f: number): PageState {
  return {w: BW + 0.06, h: BH + 0.06, turn: seg(f, 150, 225), bend: 0.6 * seg(f, 150, 205) * (1 - seg(f, 210, 225)), lift: 0.5 * seg(f, 150, 210) * (1 - seg(f, 212, 226)), rigid: 0} as PageState;
}

/* ---------- near-plane-safe texture mapping ---------- */
type P2 = {x: number; y: number; depth: number};
type T3 = [[number, number], [number, number], [number, number]];

function texTri(ctx: CanvasRenderingContext2D, img: HTMLImageElement, s: [P2, P2, P2], t: T3) {
  const [s0, s1, s2] = s, [t0, t1, t2] = t;
  const den = t0[0] * (t1[1] - t2[1]) + t1[0] * (t2[1] - t0[1]) + t2[0] * (t0[1] - t1[1]);
  if (!den) return;
  const a = (s0.x * (t1[1] - t2[1]) + s1.x * (t2[1] - t0[1]) + s2.x * (t0[1] - t1[1])) / den;
  const b = (s0.y * (t1[1] - t2[1]) + s1.y * (t2[1] - t0[1]) + s2.y * (t0[1] - t1[1])) / den;
  const c = (s0.x * (t2[0] - t1[0]) + s1.x * (t0[0] - t2[0]) + s2.x * (t1[0] - t0[0])) / den;
  const d = (s0.y * (t2[0] - t1[0]) + s1.y * (t0[0] - t2[0]) + s2.y * (t1[0] - t0[0])) / den;
  const e = s0.x - a * t0[0] - c * t0[1];
  const f = s0.y - b * t0[0] - d * t0[1];
  // seam-kill: expand clip triangle slightly from its centroid
  const cx = (s0.x + s1.x + s2.x) / 3, cy = (s0.y + s1.y + s2.y) / 3;
  const k = 1.004;
  ctx.save();
  ctx.beginPath();
  ctx.moveTo(cx + (s0.x - cx) * k, cy + (s0.y - cy) * k);
  ctx.lineTo(cx + (s1.x - cx) * k, cy + (s1.y - cy) * k);
  ctx.lineTo(cx + (s2.x - cx) * k, cy + (s2.y - cy) * k);
  ctx.closePath();
  ctx.clip();
  ctx.transform(a, b, c, d, e, f);
  ctx.drawImage(img, 0, 0);
  ctx.restore();
}

const NEAR = 0.06;
type V3 = {x: number; y: number; u: number; v: number; vz: number};

function clipNear(tri: V3[]): V3[][] {
  const inside = (p: V3) => p.vz > NEAR;
  const out: V3[] = [];
  const inter = (p: V3, q: V3): V3 => {
    const t = (NEAR - p.vz) / (q.vz - p.vz);
    return {x: p.x + (q.x - p.x) * t, y: p.y + (q.y - p.y) * t, u: p.u + (q.u - p.u) * t, v: p.v + (q.v - p.v) * t, vz: NEAR};
  };
  for (let i = 0; i < 3; i++) {
    const p = tri[i], q = tri[(i + 1) % 3];
    if (inside(p)) {
      out.push(p);
      if (!inside(q)) out.push(inter(p, q));
    } else if (inside(q)) out.push(inter(p, q));
  }
  if (out.length < 3) return [];
  const res: V3[][] = [];
  for (let i = 1; i < out.length - 1; i++) res.push([out[0], out[i], out[i + 1]]);
  return res;
}

function viewTri(ctx: CanvasRenderingContext2D, img: HTMLImageElement,
  pts: [Vec3, Vec3, Vec3], uv: T3, cam: ReturnType<typeof cameraAt>) {
  const vs = pts.map((p, i) => {
    const v = viewOf(p, cam);
    return {x: v.vx, y: v.vy, u: uv[i][0], v: uv[i][1], vz: v.vz};
  }) as [V3, V3, V3];
  const f = (H / 2) / Math.tan((cam.fov * Math.PI) / 360);
  for (const t of clipNear([...vs])) {
    const s = t.map((p) => ({x: W / 2 + (p.x / p.vz) * f, y: H / 2 - (p.y / p.vz) * f, depth: p.vz})) as [P2, P2, P2];
    const uvs: T3 = [ [t[0].u * img.width, t[0].v * img.height], [t[1].u * img.width, t[1].v * img.height], [t[2].u * img.width, t[2].v * img.height] ];
    texTri(ctx, img, s, uvs);
  }
}

/** Quad in world space with uv rect → 2 clipped textured triangles. */
function texQuadW(ctx: CanvasRenderingContext2D, img: HTMLImageElement,
  q: [Vec3, Vec3, Vec3, Vec3], u0: number, v0: number, u1: number, v1: number,
  cam: ReturnType<typeof cameraAt>) {
  viewTri(ctx, img, [q[0], q[1], q[2]], [[u0, v0], [u1, v0], [u1, v1]], cam);
  viewTri(ctx, img, [q[0], q[2], q[3]], [[u0, v0], [u1, v1], [u0, v1]], cam);
}

function poly(ctx: CanvasRenderingContext2D, pts: P2[], fill: string) {
  if (pts.length < 3) return;
  ctx.beginPath();
  ctx.moveTo(pts[0].x, pts[0].y);
  for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i].x, pts[i].y);
  ctx.closePath();
  ctx.fillStyle = fill;
  ctx.fill();
}

/** Draw a deformed sheet slice [uFrac,vFrac] with texture uv rect, shading, optional shadow.
 *  Geometry = pointAtU at ABSOLUTE (u,v) so every slice shares one deformation law. */
function drawSheet(ctx: CanvasRenderingContext2D, img: HTMLImageElement, st: PageState,
  cam: ReturnType<typeof cameraAt>, zBase: number,
  opts: {yBase: number; shade: number; shadow: boolean; uFrac?: [number, number]; vFrac?: [number, number]; uv?: [number, number, number, number]; faceOff?: number}) {
  const [uf0, uf1] = opts.uFrac ?? [0, 1];
  const [vf0, vf1] = opts.vFrac ?? [0, 1];
  const [uv0, vv0, uv1, vv1] = opts.uv ?? [0, 0, 1, 1];
  const nu = Math.max(2, Math.round(22 * (uf1 - uf0))), nv = 6;
  const world: Vec3[][] = [];
  for (let i = 0; i <= nu; i++) {
    const u = st.w * (uf0 + (uf1 - uf0) * (i / nu));
    const col: Vec3[] = [];
    for (let j = 0; j <= nv; j++) {
      const v = st.h * (vf0 + (vf1 - vf0) * (j / nv));
      const p = pointAtU(u, v, st);
      col.push([p[0], p[1] + opts.yBase, p[2] + zBase]);
    }
    world.push(col);
  }
  // face-normal offset (printed layer sits slightly off the sheet along its own normal)
  if (opts.faceOff) {
    for (let i = 0; i <= nu; i++) {
      for (let j = 0; j <= nv; j++) {
        const a = world[Math.max(0, i - 1)][j], b = world[Math.min(nu, i + 1)][j];
        const c = world[i][Math.max(0, j - 1)], d = world[i][Math.min(nv, j + 1)];
        const n = quadNormal(a, b, d);
        const p = world[i][j];
        world[i][j] = [p[0] + n[0] * opts.faceOff, p[1] + n[1] * opts.faceOff, p[2] + n[2] * opts.faceOff];
      }
    }
  }
  if (opts.shadow && (st.turn > 0.02 || st.bend > 0.02 || st.lift > 0.02)) {
    // continuous silhouette shadow (moving sheets only — static sheets use the contact shadow) (perimeter polygon — no per-strip comb artifacts)
    const ring: Vec3[] = [];
    for (let i = 0; i <= nu; i++) ring.push(world[i][nv]);
    for (let j = nv - 1; j >= 0; j--) ring.push(world[nu][j]);
    for (let i = nu - 1; i >= 0; i--) ring.push(world[i][0]);
    for (let j = 1; j <= nv; j++) ring.push(world[0][j]);
    for (const [alpha, scale] of [[0.10, 1.0], [0.12, 0.985]] as [number, number][]) {
      const pts = ring.map((p) => project(shadowOf(p), cam, W, H));
      const cx = pts.reduce((a, q) => a + q.x, 0) / pts.length, cy = pts.reduce((a, q) => a + q.y, 0) / pts.length;
      poly(ctx, pts.map((q) => ({x: cx + (q.x - cx) * scale, y: cy + (q.y - cy) * scale, depth: q.depth})), `rgba(38,26,18,${alpha})`);
    }
  }
  for (let i = 0; i < nu; i++) {
    // A1-delivery fix 2026-12-17 (F-A3-2): texture EVERY (i,j) cell of the 22×6 grid (was one full-height
    // quad per strip → affine UV error ≈70 texels mid-sequence). Shading stays per-strip so the accepted
    // look is unchanged; measured cost −6 % fps, UV error 70→2.6 texels (experiments/pixi-bench §4).
    for (let j = 0; j < nv; j++) {
      const quad: [Vec3, Vec3, Vec3, Vec3] = [world[i][j], world[i + 1][j], world[i + 1][j + 1], world[i][j + 1]];
      const uA = uv0 + (uv1 - uv0) * (i / nu), uB = uv0 + (uv1 - uv0) * ((i + 1) / nu);
      const vA = vv0 + (vv1 - vv0) * (j / nv), vB = vv0 + (vv1 - vv0) * ((j + 1) / nv);
      texQuadW(ctx, img, quad, uA, vA, uB, vB, cam);
    }
    const strip: [Vec3, Vec3, Vec3, Vec3] = [world[i][0], world[i + 1][0], world[i + 1][nv], world[i][nv]];
    const nrm = quadNormal(strip[0], strip[1], strip[2]);
    const lam = lambert(nrm);
    const sh = 1 - (1 - lam) * opts.shade;
    if (sh < 0.999) {
      const pr = strip.map((p) => project(p, cam, W, H)) as P2[];
      poly(ctx, pr, `rgba(30,18,10,${((1 - sh) * 0.55).toFixed(3)})`);
    }
  }
}

/* procedural page-edge texture (fore-edge/tail striations) */
let edgeTex: HTMLCanvasElement | null = null;
function pageEdge(): HTMLCanvasElement {
  if (edgeTex) return edgeTex;
  const c = document.createElement('canvas');
  c.width = 256; c.height = 256;
  const g = c.getContext('2d')!;
  g.fillStyle = '#E4D6B8'; g.fillRect(0, 0, 256, 256);
  for (let y = 0; y < 256; y += 3) {
    g.fillStyle = `rgba(118,92,58,${(0.10 + 0.12 * Math.abs(Math.sin(y * 0.13))).toFixed(3)})`;
    g.fillRect(0, y, 256, 1.5);
  }
  for (let y = 0; y < 256; y += 47) {
    g.fillStyle = 'rgba(96,74,46,0.22)'; g.fillRect(0, y, 256, 3);
  }
  edgeTex = c;
  return c;
}

/* ---------- main draw ---------- */
export function drawScene(ctx: CanvasRenderingContext2D, f: number, imgs: Imgs) {
  const cam = cameraAt(CAM_KEYS, f);
  const flat = seg(f, 340, 420);

  // 1. table — tiled + near-clipped (always covers; no leaks)
  const TX = 8, TZ = 8;
  for (let ix = 0; ix < TX; ix++) {
    for (let iz = 0; iz < TZ; iz++) {
      const x0 = -7 + (14 * ix) / TX, x1 = -7 + (14 * (ix + 1)) / TX;
      const z0 = -3.5 + (5.8 * iz) / TZ, z1 = -3.5 + (5.8 * (iz + 1)) / TZ;
      texQuadW(ctx, imgs.table, [[x0, 0, z0], [x1, 0, z0], [x1, 0, z1], [x0, 0, z1]],
        ix / TX, iz / TZ, (ix + 1) / TX, (iz + 1) / TZ, cam);
    }
  }
  // contact shadow under the book
  poly(ctx, [[-0.1, 0.001, -0.2], [1.15, 0.001, -0.2], [1.15, 0.001, 1.25], [-0.1, 0.001, 1.25]]
    .map((p) => project(p as Vec3, cam, W, H)) as P2[], 'rgba(30,20,12,0.28)');

  type Item = {d: number; draw: () => void};
  const items: Item[] = [];
  const flatState = {w: BW, h: BH, turn: 0, bend: 0, lift: 0, rigid: 1} as PageState;

  // base cover (closed back) — slightly smaller, plain leather interior (no double border)
  items.push({
    d: meanDepth([[0, 0.002, BZ0], [BW, 0.002, BZ0 + BH]], cam),
    draw: () => drawSheet(ctx, imgs.cover, {...flatState, w: BW + 0.02, h: BH + 0.02} as PageState, cam, BZ0 - 0.012,
      {yBase: 0.002, shade: 0.35, shadow: false, uFrac: [0.12, 0.88], vFrac: [0.12, 0.88], uv: [0.12, 0.12, 0.88, 0.88]}),
  });

  // page-block sides (fore-edge, tail, spine) — give the book real thickness.
  // Sort depth = the BLOCK's footprint depth, not the quad centroid: the sides are faces OF the
  // block, so a cover lying over the block must occlude them. (Centroid depth put the near side
  // faces ON TOP of the cover = the pale "page sticking out" band across the opening.)
  // Point order = perimeter with texture-x ALONG the edge so page striations run edge-parallel.
  {
    const ylo = 0.006, yhi = 0.041;
    const blockD = meanDepth([[0, ylo, BZ0], [BW, ylo, BZ0 + BH]], cam) - 0.002;
    const sides: [string, [Vec3, Vec3, Vec3, Vec3], number][] = [
      ['fore', [[BW, ylo, BZ0], [BW, ylo, BZ0 + BH], [BW, yhi, BZ0 + BH], [BW, yhi, BZ0]], 0.34],
      ['tail', [[0, ylo, BZ0 + BH], [BW, ylo, BZ0 + BH], [BW, yhi, BZ0 + BH], [0, yhi, BZ0 + BH]], 0.38],
      ['spine', [[0, ylo, BZ0], [0, ylo, BZ0 + BH], [0, yhi, BZ0 + BH], [0, yhi, BZ0]], 0.42],
    ];
    for (const [name, quad, dark] of sides) {
      items.push({
        d: blockD,
        draw: () => {
          const tex = name === 'spine' ? imgs.cover : pageEdge();
          texQuadW(ctx, tex as HTMLImageElement, quad, 0, 0, 1, 1, cam);
          const pr = quad.map((q) => project(q, cam, W, H)) as P2[];
          poly(ctx, pr, `rgba(28,18,10,${dark})`);
        },
      });
    }
  }
  // static page stack
  for (let k = 0; k < 3; k++) {
    const y = 0.012 + k * 0.006;
    items.push({
      d: meanDepth([[0, y, BZ0], [BW, y, BZ0 + BH]], cam),
      draw: () => drawSheet(ctx, imgs.paper, flatState, cam, BZ0, {yBase: y, shade: 0.3, shadow: false}),
    });
  }
  // first turning page
  if (f >= 222 && f <= 332) {
    const st1 = turn1State(f);
    items.push({
      d: meanDepth(pageGrid(st1, 4, 2).flat(), cam),
      draw: () => drawSheet(ctx, imgs.paper, st1, cam, BZ0, {yBase: 0.026, shade: 0.5, shadow: true}),
    });
  }
  // hero page + plate printed on it. yBase stack offsets fade with `flat`: at the
  // end state the plate must EXACTLY fill the frame (pixel-match acceptance).
  const hs = heroState(f);
  const yStack = 0.032 * (1 - flat);
  items.push({
    d: meanDepth(pageGrid(hs, 4, 2).flat(), cam),
    draw: () => drawSheet(ctx, imgs.paper, hs, cam, BZ0, {yBase: yStack, shade: 0.6 * (1 - flat), shadow: true}),
  });
  items.push({
    d: meanDepth(pageGrid(hs, 4, 2).flat(), cam),
    draw: () => drawSheet(ctx, imgs.plate, hs, cam, BZ0,
      {yBase: yStack, faceOff: 0.0016 * (1 - flat), shade: 0.6 * (1 - flat), shadow: false, uFrac: [MX, 1 - MX], vFrac: [MZ, 1 - MZ]}),
  });
  // front cover — opens first; stays visible once open (no pop-out)
  {
    const cs = coverState(f);
    items.push({
      d: meanDepth(pageGrid(cs, 4, 2).flat(), cam),
      draw: () => drawSheet(ctx, imgs.cover, cs, cam, BZ0 - 0.028, {yBase: 0.042, shade: 0.6, shadow: true}),
    });
  }

  items.sort((a, b) => b.d - a.d);
  for (const it of items) it.draw();

  // subtle warm vignette (presentation finish)
  const vg = ctx.createRadialGradient(W * 0.46, H * 0.42, H * 0.22, W * 0.5, H * 0.5, H * 0.72);
  vg.addColorStop(0, 'rgba(24,14,8,0)');
  vg.addColorStop(1, `rgba(24,14,8,${(0.16 * (1 - flat)).toFixed(3)})`); // fade out for exact end-state match
  ctx.fillStyle = vg;
  ctx.fillRect(0, 0, W, H);
}
