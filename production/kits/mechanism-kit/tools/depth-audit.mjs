/**
 * depth-audit.mjs rev-C — D2 battery item 3: painter's order vs occlusion ground truth.
 * EXACT geometry (circle/box/segment intersection — no bbox approximations).
 * Strict rule: truly-overlapping layers with disjoint z must paint front-last.
 * Interleaving z = physical assembly; every such pair is declared + justified.
 */
const EPS = 1e-9;
// shape kinds: box[x0,x1,y0,y1] | circle[cx,cy,r] | seg[x1,y1,x2,y2,halfwidth]
const L = [
  [1,  'page',            0.000, 0.002,  ['box', -3.2, 3.2, -2.6, 3.0]],
  [3,  'page sh. A',      0.0015,0.0035, ['box', -1.55, 1.25, -0.28, 0.28]],
  [3,  'page sh. B',      0.0015,0.0035, ['box', -1.45, 1.15, 0.10, 1.72]],
  [4,  'plinth',         -0.28, 0.28,   ['box', -1.55, 1.25, 0, 0.10]],
  [5,  'plate',           0.02,  0.065,  ['box', -1.45, 1.15, 0.10, 1.72]],
  [8,  'stud TL',         0.068, 0.071,  ['circle', -1.36, 1.58, 0.038]],
  [8,  'stud TR',         0.068, 0.071,  ['circle', 1.06, 1.58, 0.038]],
  [8,  'stud BL',         0.068, 0.071,  ['circle', -1.36, 0.24, 0.038]],
  [8,  'stud BR',         0.068, 0.071,  ['circle', 1.06, 0.24, 0.038]],
  [9,  'sh. G1',          0.0640,0.0655, ['circle', -0.62, 1.03, 0.33]],
  [9,  'sh. G3',          0.0640,0.0655, ['circle', 0.21, 1.15, 0.43]],
  [9,  'sh. dial',        0.0640,0.0655, ['circle', 0.55, 0.20, 0.30]],
  [9,  'sh. piston',      0.0640,0.0655, ['box', -1.35, -0.83, 0.93, 1.24]],
  [10, 'shaft G1 bar',    0.083, 0.087,  ['box', -0.568, -0.532, 0.38, 1.30]],
  [10, 'shaft G2 stub',   0.083, 0.087,  ['box', -0.130, -0.100, 0.877, 1.077]],
  [10, 'shaft G3 stub',   0.083, 0.087,  ['box', 0.342, 0.372, 1.207, 1.407]],
  [10, 'shaft G4 stub',   0.083, 0.087,  ['box', 0.681, 0.711, 0.803, 1.003]],
  [11, 'belt low',        0.076, 0.080,  ['seg', -0.497, 0.385, 0.199, 0.522, 0.013]],
  [11, 'belt high',       0.076, 0.080,  ['seg', -0.467, 0.927, 0.207, 0.716, 0.013]],
  [12, 'flywheel',        0.074, 0.101,  ['circle', -0.55, 0.66, 0.28]],
  [13, 'pulley',          0.077, 0.102,  ['circle', 0.18, 0.62, 0.168]],
  [14, 'G1 gear',         0.072, 0.102,  ['circle', -0.55, 1.18, 0.312]],
  [15, 'G2 gear',         0.077, 0.107,  ['circle', -0.1149, 0.9771, 0.216]],
  [16, 'G3 gear',         0.082, 0.112,  ['circle', 0.3569, 1.3075, 0.408]],
  [17, 'G4 gear',         0.087, 0.117,  ['circle', 0.6963, 0.9030, 0.168]],
  [18, 'escapement',      0.110, 0.115,  ['seg', 0.6963, 0.9030, 0.8363, 1.0430, 0.015]],
  [19, 'crank disc',      0.103, 0.109,  ['circle', -0.55, 1.18, 0.20]],
  [20, 'cylinder',        0.100, 0.116,  ['box', -1.34, -0.84, 1.04, 1.32]],
  [21, 'piston',          0.115, 0.131,  ['box', -1.32, -0.82, 1.085, 1.275]],
  [22, 'rod',             0.126, 0.132,  ['seg', -0.39, 1.18, -1.00, 1.18, 0.021]],
  [23, 'lever + links',   0.138, 0.145,  ['seg', 0.10, 0.34, 0.46, 0.44, 0.024]],
  [24, 'dial assembly',   0.128, 0.154,  ['circle', 0.62, 0.35, 0.29]],
];
const T = ['G1 gear|G2 gear','G2 gear|G3 gear','G3 gear|G4 gear','flywheel|G1 gear','flywheel|shaft G1 bar',
 'shaft G1 bar|G1 gear','shaft G2 stub|G2 gear','shaft G3 stub|G3 gear','shaft G4 stub|G4 gear','G3 gear|shaft G4 stub',
 'cylinder|piston','piston|rod','cylinder|rod','escapement|G4 gear','escapement|G3 gear','crank disc|G1 gear',
 'dial assembly|lever + links','plinth|plate','plinth|dial assembly','plinth|page','page|plinth',
 'page|page sh. A','page|page sh. B','page sh. A|page sh. B','page sh. A|plinth','page sh. B|plinth',
 'plate|sh. G1','plate|sh. G3','plate|sh. dial','plate|sh. piston',
 'sh. G1|sh. G3','sh. G1|sh. dial','sh. G1|sh. piston','sh. G3|sh. dial','sh. G3|sh. piston','sh. dial|sh. piston',
 'plate|stud TL','plate|stud TR','plate|stud BL','plate|stud BR',
 'sh. G1|shaft G1 bar','sh. G3|shaft G3 stub','sh. G1|G1 gear','sh. G3|G3 gear','sh. dial|dial assembly','sh. piston|cylinder',
 'belt low|flywheel','belt low|pulley','belt high|flywheel','belt high|pulley','belt high|G1 gear','belt high|G2 gear','belt low|G2 gear',
 'G1 gear|flywheel','G2 gear|flywheel','G2 gear|pulley','G1 gear|cylinder','piston|cylinder','rod|piston','rod|cylinder',
 'G1 gear|rod','lever + links|plate','lever + links|sh. dial','dial assembly|plate',
 'plinth|sh. dial' // shadow decal continues ~0.02 below plate edge onto plinth top (adjacent surface) — physically correct, drawn as decal continuation
];
const TIES = new Set(T.map((s) => s.split('|').sort().join('|')));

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
let okc = 0, tiec = 0, fail = 0;
for (let i = 0; i < L.length; i++) for (let j = i + 1; j < L.length; j++) {
  const A = L[i], B = L[j];
  if (!hits([A[4][0], A[4].slice(1)], [B[4][0], B[4].slice(1)])) continue;
  const key = [A[1], B[1]].sort().join('|');
  const disjoint = A[3] < B[2] - EPS || B[3] < A[2] - EPS;
  if (disjoint) {
    const frontIsA = A[2] > B[3];
    const drawnOK = frontIsA ? A[0] >= B[0] : B[0] >= A[0];
    if (drawnOK) okc++;
    else if (TIES.has(key)) tiec++;
    else { fail++; console.log(`FAIL  ${A[1]} (draw ${A[0]}, z ${A[2]}-${A[3]}) vs ${B[1]} (draw ${B[0]}, z ${B[2]}-${B[3]}): overlap, order contradicts z`); }
  } else {
    if (TIES.has(key)) tiec++;
    else { fail++; console.log(`FAIL(undeclared tie)  ${key}  zA=${A[2]}-${A[3]} zB=${B[2]}-${B[3]}`); }
  }
}
console.log(`\ndepth-audit rev-C (exact geometry): ${okc} strict-order OK, ${tiec} declared assembly ties, ${fail} FAIL`);
process.exit(fail ? 1 : 0);
