/**
 * depth-audit-diallever.mjs — pattern-compatible harness for scene-diallever.ts (A3p2, claude-b).
 * Geometry predicates (inBox..hits) are copied VERBATIM from tools/depth-audit.mjs rev-C (lines 59-103).
 * Difference from rev-C: the layer table is rebuilt at EVERY sampled θ (moving parts), not once.
 * Rule is unchanged: truly-overlapping layers with disjoint z must paint front-last; same-z overlap needs a declared tie.
 * Usage: node depth-audit-diallever.mjs [--swap "lever 1,lever 2"] [--no-ties]   (flags = negative controls)
 */
import {layersAt, ASSEMBLY_TIES, thetaAt, DURATION} from '../out/diallever.mjs';
const EPS = 1e-9;
const inBox = (cx, cy, bx) => cx >= bx[0] && cx <= bx[1] && cy >= bx[2] && cy <= bx[3];
function segBox(s, bx) {
  const [x1, y1, x2, y2, hw] = s;
  if (inBox(x1, y1, bx) || inBox(x2, y2, bx)) return true;
  const segs = [[x1, y1, x2, y2], [x1 - hw, y1, x2 - hw, y2], [x1 + hw, y1, x2 + hw, y2], [x1, y1 - hw, x2, y2 - hw], [x1, y1 + hw, x2, y2 + hw]];
  for (const [ax, ay, bx2, by2] of segs) {
    const edges = [[bx[0], bx[2], bx[1], bx[2]], [bx[1], bx[2], bx[1], bx[3]], [bx[1], bx[3], bx[0], bx[3]], [bx[0], bx[3], bx[0], bx[2]]];
    for (const [cx, cy, dx, dy] of edges) {
      const d = (bx2 - ax) * (dy - cy) - (by2 - ay) * (dx - cx);
      if (Math.abs(d) < 1e-12) continue;
      const t = ((cx - ax) * (dy - cy) - (cy - ay) * (dx - cx)) / d;
      const u = ((cx - ax) * (by2 - ay) - (cy - ay) * (bx2 - ax)) / d;
      if (t >= 0 && t <= 1 && u >= 0 && u <= 1) return true;
    }
  }
  return false;
}
function segCircle(s, c) {
  const [x1, y1, x2, y2, hw] = s, [cx, cy, r] = c;
  const vx = x2 - x1, vy = y2 - y1;
  const t = Math.max(0, Math.min(1, ((cx - x1) * vx + (cy - y1) * vy) / (vx * vx + vy * vy || 1)));
  return Math.hypot(cx - (x1 + t * vx), cy - (y1 + t * vy)) <= r + hw;
}
function segSeg(a, b) {
  const [ax, ay, bx, by] = a, [cx, cy, dx, dy] = b;
  const o = (px, py, qx, qy, rx, ry) => Math.sign((qx - px) * (ry - py) - (qy - py) * (rx - px));
  const o1 = o(ax, ay, bx, by, cx, cy), o2 = o(ax, ay, bx, by, dx, dy), o3 = o(cx, cy, dx, dy, ax, ay), o4 = o(cx, cy, dx, dy, bx, by);
  return o1 !== o2 && o3 !== o4;
}
function hits(a, b) {
  const [ta, pa] = a, [tb, pb] = b;
  const A = ta === 'seg' ? ['seg', pa] : ta === 'circle' ? ['circle', pa] : ['box', pa];
  const B = tb === 'seg' ? ['seg', pb] : tb === 'circle' ? ['circle', pb] : ['box', pb];
  const pair = [A[0], B[0]].sort().join('+');
  if (pair === 'box+box') return !(pa[1] < pb[0] || pb[1] < pa[0] || pa[3] < pb[2] || pb[3] < pa[2]);
  if (pair === 'circle+circle') return Math.hypot(pa[0] - pb[0], pa[1] - pb[1]) <= pa[2] + pb[2] + EPS;
  if (pair === 'box+circle') {
    const c = A[0] === 'circle' ? pa : pb, bx = A[0] === 'box' ? pa : pb;
    const nx = Math.max(bx[0], Math.min(c[0], bx[1])), ny = Math.max(bx[2], Math.min(c[1], bx[3]));
    return Math.hypot(c[0] - nx, c[1] - ny) <= c[2] + EPS;
  }
  if (pair === 'box+seg') return (A[0] === 'seg' ? segBox(pa, pb) : segBox(pb, pa));
  if (pair === 'circle+seg') return (A[0] === 'seg' ? segCircle(pa, pb) : segCircle(pb, pa));
  return segSeg(pa, pb);
}

const args = process.argv.slice(2);
const swap = args.includes('--swap') ? args[args.indexOf('--swap') + 1].split(',') : null;
const TIES = new Set(args.includes('--no-ties') ? [] : ASSEMBLY_TIES);
let okc = 0, tiec = 0, fail = 0, pairs = 0; const seen = new Set();
const thetas = [];
for (let f = 0; f <= DURATION; f += 5) thetas.push(thetaAt(f));
for (let i = 0; i < 360; i++) thetas.push((i / 360) * 4 * Math.PI);   // 2 full crank turns, 1° steps
for (const th of thetas) {
  const L = layersAt(th).map((l) => [...l]);
  if (swap) { const a = L.find((l) => l[1] === swap[0]), b = L.find((l) => l[1] === swap[1]); [a[0], b[0]] = [b[0], a[0]]; }
  for (let i = 0; i < L.length; i++) for (let j = i + 1; j < L.length; j++) {
    const A = L[i], B = L[j];
    if (!hits([A[4][0], A[4].slice(1)], [B[4][0], B[4].slice(1)])) continue;
    pairs++;
    const key = [A[1], B[1]].sort().join('|');
    const disjoint = A[3] < B[2] - EPS || B[3] < A[2] - EPS;
    if (disjoint) {
      const frontIsA = A[2] > B[3];
      const drawnOK = frontIsA ? A[0] >= B[0] : B[0] >= A[0];
      if (drawnOK) okc++;
      else if (TIES.has(key)) tiec++;
      else { fail++; if (!seen.has('o' + key)) { seen.add('o' + key); console.log(`FAIL  ${A[1]} (draw ${A[0]}, z ${A[2]}-${A[3]}) vs ${B[1]} (draw ${B[0]}, z ${B[2]}-${B[3]}): overlap, order contradicts z  [first at θ=${th.toFixed(3)}]`); } }
    } else {
      if (TIES.has(key)) tiec++;
      else { fail++; if (!seen.has('t' + key)) { seen.add('t' + key); console.log(`FAIL(undeclared tie)  ${key}  zA=${A[2]}-${A[3]} zB=${B[2]}-${B[3]}  [first at θ=${th.toFixed(3)}]`); } }
    }
  }
}
const distinct = new Set(); // distinct overlapping pair keys over all θ
console.log(`\ndepth-audit-diallever: ${thetas.length} θ samples, ${pairs} overlapping pair-instances: ${okc} strict-order OK, ${tiec} declared assembly ties, ${fail} FAIL`);
process.exit(fail ? 1 : 0);
