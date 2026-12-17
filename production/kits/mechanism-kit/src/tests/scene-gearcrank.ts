/**
 * scene-gearcrank.ts — A3 (Claude 1) test scene: compound gear train + crank-slider, driven by ONE master crank angle θ.
 * Uses ONLY the ADR-0021 kernel (gearAngle, gearTeeth, crankSliderPos) + render-kernel projection (ADR-0016).
 * Law: every animated quantity is a pure function of θ. No frame number, no time, no state, no randomness in this file.
 * Frame→θ mapping belongs to the host scene (scene.ts), never here.
 *
 * Layout (plate coords, +x right, +y up; z toward viewer; module M = 0.024):
 *   G1  N20  drive gear on the crank shaft at the origin (angle = θ)
 *   G2  N30  meshes G1         ┐ compound: same shaft, same angle
 *   G2b N12  meshes G3         ┘
 *   G3  N24  meshes G2b
 *   G4  N18  meshes G3 (output; carries a tick mark)
 *   crank disc + pin on the G1 shaft (front layer), rod, piston sliding in a cylinder to the left.
 *
 * Crank-slider convention: crankSliderPos(φ) puts the slider on the SAME side as the pin at φ=0 (slider at +x).
 * To slide LEFT while the pin turns with G1 at angle θ, rotate the whole linkage by π: φ = θ + π, pin = r(cosθ, sinθ),
 * piston centre = (−x(φ), 0). This keeps the rod length exactly l for all θ (a mirrored piston with an un-mirrored pin does not).
 */
import { gearAngle, gearTeeth, crankSliderPos } from '../kernel/mech-kernel';
import { project, Camera, Vec3 } from '../kernel/render-kernel';

export const M = 0.024;
export const CRANK_R = 0.16, ROD_L = 0.55;
const deg = (d: number) => (d * Math.PI) / 180;

/* ---------- geometry constants (NOT animation state) ---------- */
export const GEARS = [
  { id: 'G1',  N: 20, c: [0, 0] as [number, number], z: [0.070, 0.090] as [number, number] },
  { id: 'G2',  N: 30, c: [0, 0] as [number, number], z: [0.070, 0.090] as [number, number] },
  { id: 'G2b', N: 12, c: [0, 0] as [number, number], z: [0.095, 0.115] as [number, number] },
  { id: 'G3',  N: 24, c: [0, 0] as [number, number], z: [0.100, 0.120] as [number, number] },
  { id: 'G4',  N: 18, c: [0, 0] as [number, number], z: [0.100, 0.120] as [number, number] },
];
// centre-line directions of each mesh (driver centre → driven centre)
const MU = { G1G2: deg(-20), G2bG3: deg(25), G3G4: deg(-35) };
const place = (a: [number, number], mu: number, Ni: number, Nj: number): [number, number] =>
  [a[0] + Math.cos(mu) * ((Ni + Nj) * M) / 2, a[1] + Math.sin(mu) * ((Ni + Nj) * M) / 2];
GEARS[2].c = GEARS[1].c = place(GEARS[0].c, MU.G1G2, 20, 30);
GEARS[3].c = place(GEARS[2].c, MU.G2bG3, 12, 24);
GEARS[4].c = place(GEARS[3].c, MU.G3G4, 24, 18);

/** Assembly phase φ for gearAngle(D, Ni/Nj, φ) so the teeth interleave at the line of centres.
 *  Driver tooth 0 sits at local angle 0 when D=0 (gearTeeth law). Derivation: a driver tooth on the centre line
 *  (world angle μ) must face a driven GAP (world angle μ+π):  φ = μ·(1+Ni/Nj) + π − π/Nj  (mod 2π/Nj). */
export const meshPhase = (mu: number, Ni: number, Nj: number) => mu * (1 + Ni / Nj) + Math.PI - Math.PI / Nj;
export const PH = { G2: meshPhase(MU.G1G2, 20, 30), G3: meshPhase(MU.G2bG3, 12, 24), G4: meshPhase(MU.G3G4, 24, 18) };

/* ---------- coupling registry: part → pose = f(θ) and NOTHING else ---------- */
export type PoseFn = (th: number) => number;
export const angleG1 = (th: number) => th;
export const angleG2 = (th: number) => gearAngle(th, 20 / 30, PH.G2);          // G2 and G2b share this shaft angle
export const angleG3 = (th: number) => gearAngle(angleG2(th), 12 / 24, PH.G3);  // driven by G2b
export const angleG4 = (th: number) => gearAngle(angleG3(th), 24 / 18, PH.G4);
export const PARTS_REGISTER: { id: string; name: string; law: string; pose: PoseFn }[] = [
  { id: '01', name: 'gear G1 (N20, drive)',      law: 'θ',                                   pose: angleG1 },
  { id: '02', name: 'crank disc',                law: 'θ (same shaft as G1)',                pose: (th) => th },
  { id: '03', name: 'crank pin angle',           law: 'θ (on crank disc)',                   pose: (th) => th },
  { id: '04', name: 'connecting rod angle (world, pin→piston)', law: 'π − crankSliderPos(θ+π).rodAngle', pose: (th) => Math.PI - crankSliderPos(th + Math.PI, CRANK_R, ROD_L).rodAngle },
  { id: '05', name: 'piston x (distance from G1 axis, leftwards)', law: 'crankSliderPos(θ+π).x', pose: (th) => crankSliderPos(th + Math.PI, CRANK_R, ROD_L).x },
  { id: '06', name: 'gear G2 (N30)',             law: 'gearAngle(θ, 20/30, φ2)',             pose: angleG2 },
  { id: '07', name: 'gear G2b (N12, compound)',  law: '= G2 angle (same shaft)',             pose: angleG2 },
  { id: '08', name: 'gear G3 (N24)',             law: 'gearAngle(G2b, 12/24, φ3)',           pose: angleG3 },
  { id: '09', name: 'gear G4 (N18)',             law: 'gearAngle(G3, 24/18, φ4)',            pose: angleG4 },
  { id: '10', name: 'G4 output tick',            law: '= G4 angle',                          pose: angleG4 },
];
/** parts that are static scene geometry (no pose at all) */
export const STATIC_PARTS = ['plate', 'cylinder', 'cap G1', 'cap G2', 'cap G3', 'cap G4'];

/* ---------- full world pose at θ ---------- */
export function poseAt(th: number) {
  const cs = crankSliderPos(th + Math.PI, CRANK_R, ROD_L); // slider side flipped by π (see header)
  const pin: [number, number] = [CRANK_R * Math.cos(th), CRANK_R * Math.sin(th)];
  const pistonC: [number, number] = [-cs.x, 0];
  return {
    theta: th,
    gears: { G1: angleG1(th), G2: angleG2(th), G2b: angleG2(th), G3: angleG3(th), G4: angleG4(th) } as Record<string, number>,
    crank: { angle: th, pin },
    rod: { from: pin, to: pistonC, angle: Math.PI - cs.rodAngle },
    piston: { c: pistonC, x: cs.x },
  };
}
/** stable text form of the pose (snapshot test) */
export const poseSnapshot = (th: number) => JSON.stringify(poseAt(th), (_k, v) => (typeof v === 'number' ? Number(v.toFixed(9)) : v));

/* ---------- world polygons (gear outline at its pose) ---------- */
export function gearPolygon(id: string, th: number): [number, number][] {
  const g = GEARS.find((q) => q.id === id)!; const a = poseAt(th).gears[id];
  const c = Math.cos(a), s = Math.sin(a);
  return gearTeeth(g.N, M).points.map((p) => [g.c[0] + p.x * c - p.y * s, g.c[1] + p.x * s + p.y * c] as [number, number]);
}

/* ---------- depth table (draw order = array order; audited by the depth-audit tool) ---------- */
export type Shape = ['box', number, number, number, number] | ['circle', number, number, number] | ['seg', number, number, number, number, number];
export type DepthEntry = { draw: number; name: string; z0: number; z1: number; shape: Shape; color: string };
const outer = (id: string) => gearTeeth(GEARS.find((g) => g.id === id)!.N, M).outerR;
export function depthTable(th: number): DepthEntry[] {
  const P = poseAt(th); const tick = outer('G4') * 0.9;
  const t4 = P.gears.G4, g4 = GEARS[4].c;
  const rows: Omit<DepthEntry, 'draw'>[] = [
    { name: 'plate',     z0: 0.000, z1: 0.020, shape: ['box', -1.10, 1.70, -0.85, 0.60], color: '#2B2A2F' },
    { name: 'cylinder',  z0: 0.030, z1: 0.060, shape: ['box', -0.92, -0.26, -0.10, 0.10], color: '#4A4036' },
    { name: 'G1',        z0: 0.070, z1: 0.090, shape: ['circle', GEARS[0].c[0], GEARS[0].c[1], outer('G1')], color: '#B8893A' },
    { name: 'G2',        z0: 0.070, z1: 0.090, shape: ['circle', GEARS[1].c[0], GEARS[1].c[1], outer('G2')], color: '#A67C34' },
    { name: 'piston',    z0: 0.075, z1: 0.095, shape: ['box', P.piston.c[0] - 0.08, P.piston.c[0] + 0.08, -0.07, 0.07], color: '#8A8F96' },
    { name: 'crank disc',z0: 0.095, z1: 0.105, shape: ['circle', 0, 0, 0.20], color: '#7A5A22' },
    { name: 'G2b',       z0: 0.095, z1: 0.115, shape: ['circle', GEARS[2].c[0], GEARS[2].c[1], outer('G2b')], color: '#C79A45' },
    { name: 'G3',        z0: 0.100, z1: 0.120, shape: ['circle', GEARS[3].c[0], GEARS[3].c[1], outer('G3')], color: '#B8893A' },
    { name: 'G4',        z0: 0.100, z1: 0.120, shape: ['circle', GEARS[4].c[0], GEARS[4].c[1], outer('G4')], color: '#A67C34' },
    { name: 'rod',       z0: 0.125, z1: 0.130, shape: ['seg', P.rod.from[0], P.rod.from[1], P.rod.to[0], P.rod.to[1], 0.020], color: '#6E6A62' },
    { name: 'G4 tick',   z0: 0.125, z1: 0.130, shape: ['seg', g4[0], g4[1], g4[0] + Math.cos(t4) * tick, g4[1] + Math.sin(t4) * tick, 0.008], color: '#8E3B2B' },
    { name: 'crank pin', z0: 0.135, z1: 0.145, shape: ['circle', P.crank.pin[0], P.crank.pin[1], 0.030], color: '#CFCFCF' },
    { name: 'cap G1',    z0: 0.150, z1: 0.160, shape: ['circle', GEARS[0].c[0], GEARS[0].c[1], 0.035], color: '#CFCFCF' },
    { name: 'cap G2',    z0: 0.150, z1: 0.160, shape: ['circle', GEARS[1].c[0], GEARS[1].c[1], 0.035], color: '#CFCFCF' },
    { name: 'cap G3',    z0: 0.150, z1: 0.160, shape: ['circle', GEARS[3].c[0], GEARS[3].c[1], 0.035], color: '#CFCFCF' },
    { name: 'cap G4',    z0: 0.150, z1: 0.160, shape: ['circle', GEARS[4].c[0], GEARS[4].c[1], 0.035], color: '#CFCFCF' },
  ];
  return rows.map((r, i) => ({ draw: i + 1, ...r }));
}
/** assembly ties: pairs that legitimately share z (meshing teeth / shared shaft). Declared + justified. */
export const DECLARED_TIES: [string, string, string][] = [
  ['G1', 'G2', 'meshing pair (same plane)'],
  ['G3', 'G4', 'meshing pair (same plane)'],
  ['G2b', 'G3', 'meshing pair (same plane)'],
];

/* ---------- minimal canvas draw (visual check only) ---------- */
export const CAMERA: Camera = { pos: [0.30, -0.12, 3.35], target: [0.30, -0.12, 0.0], fov: 34 };
export function drawGearCrank(ctx: CanvasRenderingContext2D, th: number, W = 1920, H = 1080, cam: Camera = CAMERA) {
  const pr = (x: number, y: number, z: number) => project([x, y, z] as Vec3, cam, W, H);
  const path = (pts: [number, number][], z: number) => { pts.forEach(([x, y], i) => { const p = pr(x, y, z); i ? ctx.lineTo(p.x, p.y) : ctx.moveTo(p.x, p.y); }); ctx.closePath(); };
  ctx.fillStyle = '#F5EAD4'; ctx.fillRect(0, 0, W, H);
  const px = Math.abs(pr(1, 0, 0).x - pr(0, 0, 0).x);
  for (const e of depthTable(th)) {
    ctx.fillStyle = e.color; ctx.strokeStyle = '#1D1710'; ctx.lineWidth = 2; ctx.beginPath();
    const z = e.z1, s = e.shape;
    if (e.name.match(/^G\d|^G2b$/) && !e.name.includes('tick')) { path(gearPolygon(e.name, th), z); }
    else if (s[0] === 'box') path([[s[1], s[3]], [s[2], s[3]], [s[2], s[4]], [s[1], s[4]]], z);
    else if (s[0] === 'circle') { const p = pr(s[1], s[2], z); ctx.arc(p.x, p.y, s[3] * px, 0, Math.PI * 2); }
    else { const a = pr(s[1], s[2], z), b = pr(s[3], s[4], z); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.lineWidth = s[5] * 2 * px; ctx.lineCap = 'round'; ctx.strokeStyle = e.color; ctx.stroke(); continue; }
    ctx.fill(); ctx.stroke();
  }
}
