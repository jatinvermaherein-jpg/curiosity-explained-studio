// d1-canvas.js — VERBATIM copy of the D1 canvas-2D renderer functions from
// production/kits/antique-book-kit/src/scene.ts (texTri, clipNear, viewTri, texQuadW, poly, drawSheet).
// Only bench-time edits: (1) types stripped by esbuild, (2) drawSheet takes an optional `sub` subdivision factor
// (default 1 = D1 behaviour) used ONLY to render the high-subdivision reference frames.
import { project, viewOf, pointAtU, shadowOf, quadNormal, lambert } from '../../../production/kits/antique-book-kit/src/kernel/motion-kernel.ts';
export const W = 1080, H = 1920;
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
  opts: {yBase: number; shade: number; shadow: boolean; uFrac?: [number, number]; vFrac?: [number, number]; uv?: [number, number, number, number]; faceOff?: number; sub?: number; rows?: boolean}) {
  const [uf0, uf1] = opts.uFrac ?? [0, 1];
  const [vf0, vf1] = opts.vFrac ?? [0, 1];
  const [uv0, vv0, uv1, vv1] = opts.uv ?? [0, 0, 1, 1];
  const SUB = opts.sub ?? 1; const nu = Math.max(2, Math.round(22 * (uf1 - uf0))) * SUB, nv = 6 * SUB;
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
  // BENCH VARIANT (opts.rows): texture every row of the grid (nu x nv quads) instead of one full-height quad per strip.
  // D1 as shipped (rows=false) is the original loop below, unchanged.
  if (opts.rows) {
    for (let i = 0; i < nu; i++) for (let j = 0; j < nv; j++) {
      const quad: [Vec3, Vec3, Vec3, Vec3] = [world[i][j], world[i + 1][j], world[i + 1][j + 1], world[i][j + 1]];
      const lam = lambert(quadNormal(quad[0], quad[1], quad[2]));
      const uA = uv0 + (uv1 - uv0) * (i / nu), uB = uv0 + (uv1 - uv0) * ((i + 1) / nu);
      const vA = vv0 + (vv1 - vv0) * (j / nv), vB = vv0 + (vv1 - vv0) * ((j + 1) / nv);
      texQuadW(ctx, img, quad, uA, vA, uB, vB, cam);
      const sh = 1 - (1 - lam) * opts.shade;
      if (sh < 0.999) { const pr = quad.map((p) => project(p, cam, W, H)) as P2[]; poly(ctx, pr, `rgba(30,18,10,${((1 - sh) * 0.55).toFixed(3)})`); }
    }
    return;
  }
  for (let i = 0; i < nu; i++) {
    const quad: [Vec3, Vec3, Vec3, Vec3] = [world[i][0], world[i + 1][0], world[i + 1][nv], world[i][nv]];
    const nrm = quadNormal(quad[0], quad[1], quad[2]);
    const lam = lambert(nrm);
    const uA = uv0 + (uv1 - uv0) * (i / nu), uB = uv0 + (uv1 - uv0) * ((i + 1) / nu);
    texQuadW(ctx, img, quad, uA, vv0, uB, vv1, cam);
    const sh = 1 - (1 - lam) * opts.shade;
    if (sh < 0.999) {
      const pr = quad.map((p) => project(p, cam, W, H)) as P2[];
      poly(ctx, pr, `rgba(30,18,10,${((1 - sh) * 0.55).toFixed(3)})`);
    }
  }
}


export { drawSheet, poly, clipNear, viewTri };
