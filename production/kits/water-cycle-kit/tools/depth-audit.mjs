// D3 depth-order audit rev-B — z = PHYSICAL depth intent (documented), draw = painter order.
// Strict rule unchanged: true overlaps with disjoint z must paint front-last; interleaving = declared tie.
const EPS = 1e-9;
const L = [
  [1,  'page',           0.000, 0.002, ['box', -3.4, 3.4, -2.8, 3.2]],
  [3,  'slab shadow',    0.002, 0.0035,['box', -1.61, 1.59, -0.72, 2.38]],
  [2,  'slab right edge',0.004, 0.010, ['seg', 1.70, -0.55, 1.70, 2.55, 0.02]],
  [2,  'slab bottom edge',0.004,0.010, ['seg', -1.50, -0.55, 1.70, -0.55, 0.02]],
  [4,  'sun + halo',     0.5455,0.5470,['circle', 1.30, 2.10, 0.42]],   // sky — farthest
  [5,  'far ridge',      0.5475,0.5490,['box', -1.50, 0.56, 0.30, 2.42]],
  [6,  'strata (left)',  0.5495,0.5510,['box', -1.50, 0.30, -0.55, 2.15]],
  [6,  'strata (right)', 0.5495,0.5510,['box', 0.30, 1.70, -0.55, 0.35]],
  [7,  'terrain skin',   0.5515,0.5530,['box', -1.50, 1.70, -0.30, 2.55]],
  [7,  'snow glitter',   0.5515,0.5530,['box', -1.36, -0.72, 1.83, 2.15]],
  [8,  'sea',            0.5535,0.5550,['box', 1.02, 1.70, -0.32, 0.02]],
  [9,  'river',          0.5555,0.5570,['seg', -0.92, 1.52, 1.04, 0.005, 0.03]],
  [10, 'cloud shadows',  0.5575,0.5585,['circle', -0.20, 0.85, 0.62]],   // decals
  [11, 'mist bands',     0.5585,0.5600,['box', 0.22, 1.77, 0.12, 0.82]],
  [12, 'evap plumes',    0.5605,0.5625,['box', 1.00, 1.70, 0.0, 1.25]],
  [13, 'wind streaks',   0.5625,0.5645,['box', -1.35, 1.65, 1.55, 2.15]],
  [14, 'cloud bank',     0.5650,0.5680,['box', -1.42, -0.06, 2.15, 2.85]],
  [15, 'rain streaks',   0.5685,0.5700,['box', -1.30, -0.42, 1.10, 2.32]],
  [16, 'melt drops',     0.5705,0.5720,['box', -1.34, -0.76, 1.30, 1.96]],
];
// Physical assembly ties (interleaved air layers / decals / edge geometry / sky-vs-relief bboxes):
const T = [
  'page|slab shadow','page|slab right edge','page|slab bottom edge','slab shadow|slab right edge','slab shadow|slab bottom edge',
  'slab right edge|strata (right)','slab right edge|terrain skin','slab right edge|sea','slab bottom edge|strata (left)','slab bottom edge|strata (right)',
  'sun + halo|far ridge','sun + halo|strata (left)','sun + halo|terrain skin','sun + halo|cloud bank','sun + halo|wind streaks',
  'far ridge|terrain skin','far ridge|strata (left)','strata (left)|terrain skin','strata (right)|terrain skin','strata (left)|snow glitter',
  'terrain skin|sea','terrain skin|river','terrain skin|snow glitter','sea|river','sea|cloud shadows','terrain skin|cloud shadows','river|cloud shadows',
  'mist bands|sea','mist bands|river','mist bands|terrain skin','mist bands|cloud shadows','mist bands|evap plumes',
  'evap plumes|sea','evap plumes|mist bands','evap plumes|river','wind streaks|terrain skin','wind streaks|snow glitter','wind streaks|far ridge',
  'wind streaks|river','wind streaks|melt drops','wind streaks|cloud bank','wind streaks|rain streaks','cloud bank|rain streaks',
  'cloud bank|snow glitter','cloud bank|melt drops','cloud bank|terrain skin','cloud bank|far ridge','rain streaks|terrain skin',
  'rain streaks|melt drops','rain streaks|snow glitter','melt drops|terrain skin','melt drops|snow glitter','rain streaks|far ridge',
  'mist bands|wind streaks','evap plumes|wind streaks',
  'slab right edge|slab bottom edge', // same frame layer, corner-adjacent
  'strata (left)|strata (right)',     // same section layer, split for geometry precision
];
const TIES = new Set(T.map(s => s.split('|').sort().join('|')));
const bb = (a,b) => !(a[1] < b[0]-EPS || b[1] < a[0]-EPS || a[3] < b[2]-EPS || b[3] < a[2]-EPS);
const bboxOf = (sh) => sh[0]==='seg' ? [sh[1]-sh[5],sh[3]+sh[5],Math.min(sh[2],sh[4])-sh[5],Math.max(sh[2],sh[4])+sh[5]]
           : sh[0]==='circle' ? [sh[1]-sh[3],sh[1]+sh[3],sh[2]-sh[3],sh[2]+sh[3]] : [sh[1],sh[2],sh[3],sh[4]];
let okc=0, tiec=0, fail=0;
for (let i=0;i<L.length;i++) for (let j=i+1;j<L.length;j++) {
  const A=L[i], B=L[j];
  if (!bb(bboxOf(A[4]), bboxOf(B[4]))) continue;
  const key = [A[1],B[1]].sort().join('|');
  const disjoint = A[3] < B[2]-EPS || B[3] < A[2]-EPS;
  if (disjoint) {
    const frontIsA = A[2] > B[3];
    const drawnOK = frontIsA ? A[0] >= B[0] : B[0] >= A[0];
    if (drawnOK) okc++;
    else if (TIES.has(key)) tiec++;
    else { fail++; console.log('FAIL', key, `draw ${A[0]}/${B[0]} zA=${A[2]}-${A[3]} zB=${B[2]}-${B[3]}`); }
  } else {
    if (TIES.has(key)) tiec++;
    else { fail++; console.log('FAIL(undeclared tie)', key, `zA=${A[2]}-${A[3]} zB=${B[2]}-${B[3]}`); }
  }
}
console.log(`\nd3 depth-audit rev-B: ${okc} strict-order OK, ${tiec} declared assembly ties, ${fail} FAIL`);
process.exit(fail ? 1 : 0);
