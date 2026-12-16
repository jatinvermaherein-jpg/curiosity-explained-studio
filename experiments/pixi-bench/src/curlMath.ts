// A1 EXPERIMENT B — shared strip-mesh page-curl task. BOTH lanes draw exactly this.
// Pure functions of frame number. Renderer is the only variable.
export const W = 1080, H = 1920, FPS = 30, FRAMES = 90, N = 48;
export const PAGE = { x: 90, y: 250, w: 900, h: 1420 };
export const PAPER = 0xf5ead4;
export const PAPER_RGB = [245, 234, 212] as const;
export const INK_RGB = [48, 43, 38] as const;

// camera tilt (projection constants — identical both lanes)
const KX = 0.22, KY = 0.50;

export function curlState(frame: number) {
  const t = frame / (FRAMES - 1);            // 0..1
  const front = -0.15 + 1.45 * t;            // curl front sweeps across the page
  const R = 110 + 70 * Math.sin(Math.PI * t); // roll radius breathes
  return { front, R };
}

export type Strip = {
  quad: [number, number, number, number, number, number, number, number]; // TL TR BR BL (x,y ×4)
  shade: number;   // 0..1 multiply
  theta: number;   // wrap angle (0 = flat) — draw order key
};

// Per-strip geometry: a vertical strip of the page either stays flat (right of the front)
// or rolls around a vertical-axis cylinder at the front (classic page curl).
export function stripsAt(frame: number): Strip[] {
  const { front, R } = curlState(frame);
  const fx = PAGE.x + front * PAGE.w;
  const w = PAGE.w / N;
  const out: Strip[] = [];
  for (let i = 0; i < N; i++) {
    const xa = PAGE.x + i * w, xb = xa + w;
    const map = (px: number) => {
      const xc = (xa + xb) / 2;
      if (px >= fx) return { sx: px, z: 0, th: 0 };
      const th = Math.min((fx - px) / R, Math.PI * 1.2);
      const x = fx - Math.sin(th) * R;
      const z = R * (1 - Math.cos(th));
      return { sx: x + z * KX, z, th };
    };
    const A = map(xa), B = map(xb);
    const th = (A.th + B.th) / 2;
    const z = (A.z + B.z) / 2;
    const yTop = PAGE.y - z * KY, yBot = PAGE.y + PAGE.h - z * KY;
    // shading: lambert-ish on the roll + ambient floor; flat = 1.0
    let shade = 1.0;
    if (th > 0) {
      const lam = Math.abs(Math.cos(th - 0.55));
      shade = Math.max(0.38, Math.min(1, 0.45 + 0.55 * lam));
    }
    out.push({ quad: [A.sx, yTop, B.sx, yTop, B.sx, yBot, A.sx, yBot], shade, theta: th });
  }
  // painter order: most-wrapped first (back), flat last (front)
  out.sort((a, b) => b.theta - a.theta);
  return out;
}

// soft contact shadow under the roll — identical both lanes
export function shadowAt(frame: number) {
  const { front, R } = curlState(frame);
  return {
    cx: PAGE.x + front * PAGE.w - R * 0.55 + 30,
    cy: PAGE.y + PAGE.h - 30,
    rx: 150 + R * 0.6,
    ry: 42 + R * 0.12,
    alpha: 0.22,
  };
}
