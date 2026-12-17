import { drawSheet } from './d1-canvas.ts';
import { PixiRenderer } from './pixi-render.ts';
import { W, H, N_FRAMES, itemsAt as itemsAt0, camera } from './task.ts';
const q = new URLSearchParams(location.search); const R = q.get('r') || 'canvas', MODE = q.get('mode') || 'time';
const load = (src: string) => new Promise<HTMLImageElement>((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(src); i.src = src; });
const hex = async (b: Uint8Array) => [...new Uint8Array(await crypto.subtle.digest('SHA-256', b))].map((x) => x.toString(16).padStart(2, '0')).join('');
const BG = '#2b1d12'; const NS = q.get('noshade') === '1';
const itemsAt = (i: number) => itemsAt0(i).map((it) => NS ? { ...it, opts: { ...it.opts, shade: 0, shadow: false } } : it);
(async () => {
  let imgs: any = { paper: await load('/assets/paper-aged.jpg'), plate: await load('/assets/plate-illustration.jpg') };
  if (q.get('tex') === 'grad') { // calibration texture: R = u, G = v (paper) ; B=255 marks the plate. Used by the UV-accuracy test.
    const mk = (blue: number) => { const c = document.createElement('canvas'); c.width = 1024; c.height = 1024; const g = c.getContext('2d')!; const id = g.createImageData(1024, 1024);
      for (let y = 0; y < 1024; y++) for (let x = 0; x < 1024; x++) { const k = (y * 1024 + x) * 4; id.data[k] = Math.round(x / 1023 * 255); id.data[k + 1] = Math.round(y / 1023 * 255); id.data[k + 2] = blue; id.data[k + 3] = 255; } g.putImageData(id, 0, 0); return c as any; };
    imgs = { paper: mk(0), plate: mk(255) }; }
  const cam = camera(); let frame: (i: number, t?: any) => void, read: () => Uint8Array, canvas: HTMLCanvasElement, force: () => void, info: any = {};
  if (R === 'canvas' || R === 'canvas-rows' || R === 'ref') {
    canvas = document.createElement('canvas'); canvas.width = W; canvas.height = H; document.body.appendChild(canvas); const ctx = canvas.getContext('2d', { willReadFrequently: false })!; const sub = R === 'ref' ? 4 : 1, rows = R !== 'canvas';
    frame = (i) => { ctx.save(); ctx.fillStyle = BG; ctx.fillRect(0, 0, W, H); for (const it of itemsAt(i)) drawSheet(ctx, imgs[it.img], it.st, cam, it.zBase, { ...it.opts, sub, rows } as any); ctx.restore(); };
    force = () => { ctx.getImageData(0, 0, 1, 1); }; read = () => new Uint8Array(ctx.getImageData(0, 0, W, H).data.buffer);
  } else {
    const p = new PixiRenderer(); p.persp = R.startsWith('pixi-persp') ? 1 : 0; p.rows = R.endsWith('-rows'); await p.init(imgs, R !== 'pixi-noaa'); canvas = p.app.canvas as HTMLCanvasElement;
    frame = (i, t) => p.render(itemsAt(i), cam, t); force = () => {}; read = () => p.readFrame();
    const g = p.gl; const dbg = g.getExtension('WEBGL_debug_renderer_info'); info = { glRenderer: dbg ? g.getParameter(dbg.UNMASKED_RENDERER_WEBGL) : g.getParameter(g.RENDERER), glVersion: g.getParameter(g.VERSION), samples: g.getParameter(g.SAMPLES) };
  }
  const res: any = { renderer: R, mode: MODE, frames: N_FRAMES, ua: navigator.userAgent, info };
  if (MODE === 'time') {
    const ms: number[] = [], prep: number[] = [], rnd: number[] = [];
    for (let i = 0; i < 6; i++) { frame(i); force(); } // warm-up (texture upload, shader compile, JIT)
    const T0 = performance.now();
    for (let i = 0; i < N_FRAMES; i++) { const t = { prep: 0, render: 0 }; const a = performance.now(); frame(i, t); force(); ms.push(performance.now() - a); prep.push(t.prep); rnd.push(t.render); }
    res.totalMs = performance.now() - T0; res.frameMs = ms; res.prepMs = prep; res.renderMs = rnd;
  } else if (MODE === 'hash') {
    const pass = async () => { const hs: string[] = []; for (let i = 0; i < N_FRAMES; i++) { frame(i); hs.push(await hex(read())); } return hs; };
    const a = await pass(), b = await pass(); res.hashesA = a; res.hashesB = b; res.sameProcessIdentical = a.every((h, i) => h === b[i]); res.allHash = await hex(new TextEncoder().encode(a.join('')));
  } else if (MODE === 'dump') {
    res.png = {}; for (const i of [0, 10, 20, 30, 40, 50, 60, 70, 80, 89]) { frame(i); res.png[i] = canvas.toDataURL('image/png'); }
  }
  (window as any).__result = res;
})().catch((e) => { (window as any).__result = { error: String(e && e.stack || e) }; });
