// task.ts — the ONE page-turn task both renderers execute (identical kernel geometry, camera, order).
import { cameraAt, pageGrid, meanDepth, PageState, CamKey } from '../../../production/kits/antique-book-kit/src/kernel/motion-kernel.ts';
export const W = 1080, H = 1920, N_FRAMES = 90;
export const BW = 0.85, BH = 1.15, BZ0 = -0.075, MX = 0.2108, MZ = 0.12; // same constants as D1 scene.ts
// Fixed camera = D1 CAM_KEYS at f=150 (the pulled-in hero view), held for the whole task.
const KEYS: CamKey[] = [{ f: 0, pos: [0.62, 1.30, 2.02], target: [0.42, 0.08, 0.50], fov: 41 }, { f: 1, pos: [0.62, 1.30, 2.02], target: [0.42, 0.08, 0.50], fov: 41 }];
export const camera = () => cameraAt(KEYS, 0);
const sstep = (x: number) => { const t = Math.min(1, Math.max(0, x)); return t * t * (3 - 2 * t); };
export type Item = { d: number; img: 'paper' | 'plate'; st: PageState; zBase: number;
  opts: { yBase: number; shade: number; shadow: boolean; uFrac?: [number, number]; vFrac?: [number, number]; faceOff?: number } };
/** turn 0→1 over N_FRAMES with D1's bend/lift/lag laws (turn1State shape). */
export function stateAt(i: number): PageState {
  const t = i / (N_FRAMES - 1);
  return { w: BW, h: BH, turn: t, bend: 0.5 * sstep(t / 0.8) * (1 - sstep((t - 0.85) / 0.15)), lift: 0.5 * sstep(t / 0.8) * (1 - sstep((t - 0.8) / 0.2)), rigid: 0 } as PageState;
}
export function itemsAt(i: number): Item[] {
  const cam = camera(); const flat = { w: BW, h: BH, turn: 0, bend: 0, lift: 0, rigid: 1 } as PageState;
  const items: Item[] = [];
  for (let k = 0; k < 3; k++) { const y = 0.012 + k * 0.006;
    items.push({ d: meanDepth([[0, y, BZ0], [BW, y, BZ0 + BH]], cam), img: 'paper', st: flat, zBase: BZ0, opts: { yBase: y, shade: 0.3, shadow: false } }); }
  const hs = stateAt(i), grid = pageGrid(hs, 4, 2).flat(), d = meanDepth(grid, cam);
  items.push({ d, img: 'paper', st: hs, zBase: BZ0, opts: { yBase: 0.032, shade: 0.6, shadow: true } });
  items.push({ d, img: 'plate', st: hs, zBase: BZ0, opts: { yBase: 0.032, faceOff: 0.0016, shade: 0.6, shadow: false, uFrac: [MX, 1 - MX], vFrac: [MZ, 1 - MZ] } });
  items.sort((a, b) => b.d - a.d); // stable → same order as D1
  return items;
}
