// pixi-render.ts — PixiJS 8 textured-mesh renderer for the same items. One interleaved vertex buffer
// per draw (aPosition, aUV, aShade), custom shader (shade = mix toward D1's overlay colour, same formula as
// D1's rgba(30,18,10,a) overlay), fixed-capacity buffers padded with degenerate triangles.
import { Application, Buffer, BufferUsage, Geometry, Graphics, Mesh, Shader, Texture } from 'pixi.js';
import { project, viewOf, pointAtU, shadowOf, quadNormal, lambert, Vec3 } from '../../../production/kits/antique-book-kit/src/kernel/motion-kernel.ts';
import { W, H, Item } from './task.ts';
const CAP = 2048; // triangles per draw
const NEAR = 0.06, STRIDE = 6;
const VS = `#version 300 es
in vec2 aPosition; in vec2 aUV; in float aShade; in float aDepth; uniform vec2 uRes; uniform float uPersp; out vec2 vUV; out float vShade;
void main(){ vUV=aUV; vShade=aShade; vec2 p=aPosition/uRes*2.0-1.0; float w=mix(1.0,aDepth,uPersp); gl_Position=vec4(p.x*w,-p.y*w,0.0,w); }`;
const FS = `#version 300 es
precision highp float; in vec2 vUV; in float vShade; uniform sampler2D uTexture; out vec4 outColor;
void main(){ vec4 t=texture(uTexture,vUV); outColor=vec4(mix(t.rgb, vec3(30.0,18.0,10.0)/255.0, vShade),1.0); }`;
type VT = { x: number; y: number; u: number; v: number; vz: number };
function clipNear(tri: VT[]): VT[][] {
  const out: VT[] = []; const inside = (p: VT) => p.vz > NEAR;
  const inter = (p: VT, q: VT): VT => { const t = (NEAR - p.vz) / (q.vz - p.vz); return { x: p.x + (q.x - p.x) * t, y: p.y + (q.y - p.y) * t, u: p.u + (q.u - p.u) * t, v: p.v + (q.v - p.v) * t, vz: NEAR }; };
  for (let i = 0; i < 3; i++) { const p = tri[i], q = tri[(i + 1) % 3]; if (inside(p)) { out.push(p); if (!inside(q)) out.push(inter(p, q)); } else if (inside(q)) out.push(inter(p, q)); }
  if (out.length < 3) return []; const r: VT[][] = []; for (let i = 1; i < out.length - 1; i++) r.push([out[0], out[i], out[i + 1]]); return r;
}
export class PixiRenderer {
  app!: Application; gl!: WebGL2RenderingContext; tex: Record<string, Texture> = {}; draws: { mesh: Mesh; verts: Float32Array; buf: Buffer; img: string }[] = [];
  shadow = new Graphics(); res = new Float32Array([W, H]); persp = 0; rows = false;
  async init(imgs: Record<string, HTMLImageElement>, antialias: boolean) {
    this.app = new Application();
    await this.app.init({ width: W, height: H, preference: 'webgl', antialias, backgroundColor: 0x2b1d12, backgroundAlpha: 1, autoStart: false, resolution: 1, autoDensity: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
    document.body.appendChild(this.app.canvas as HTMLCanvasElement); this.gl = (this.app.renderer as any).gl;
    for (const k of Object.keys(imgs)) this.tex[k] = Texture.from(imgs[k]);
  }
  private makeDraw(img: string) {
    const verts = new Float32Array(CAP * 3 * STRIDE);
    const buf = new Buffer({ data: verts, usage: BufferUsage.VERTEX | BufferUsage.COPY_DST });
    const idx = new Uint32Array(CAP * 3); for (let i = 0; i < idx.length; i++) idx[i] = i;
    const geometry = new Geometry({ attributes: { aPosition: { buffer: buf, format: 'float32x2', stride: STRIDE * 4, offset: 0 }, aUV: { buffer: buf, format: 'float32x2', stride: STRIDE * 4, offset: 8 }, aShade: { buffer: buf, format: 'float32', stride: STRIDE * 4, offset: 16 }, aDepth: { buffer: buf, format: 'float32', stride: STRIDE * 4, offset: 20 } }, indexBuffer: idx });
    const shader = Shader.from({ gl: { vertex: VS, fragment: FS }, resources: { uTexture: this.tex[img].source, uniforms: { uRes: { value: this.res, type: 'vec2<f32>' }, uPersp: { value: this.persp, type: 'f32' } } } });
    return { mesh: new Mesh({ geometry, shader }), verts, buf, img };
  }
  /** Build triangles for one sheet — mirrors D1 drawSheet geometry/shading exactly; returns triangle count. */
  private emit(it: Item, cam: any, out: Float32Array): { n: number; shadowRing: Vec3[] | null } {
    const o = it.opts, st = it.st; const [uf0, uf1] = o.uFrac ?? [0, 1], [vf0, vf1] = o.vFrac ?? [0, 1];
    const nu = Math.max(2, Math.round(22 * (uf1 - uf0))), nv = 6; const world: Vec3[][] = [];
    for (let i = 0; i <= nu; i++) { const u = st.w * (uf0 + (uf1 - uf0) * (i / nu)); const col: Vec3[] = [];
      for (let j = 0; j <= nv; j++) { const v = st.h * (vf0 + (vf1 - vf0) * (j / nv)); const p = pointAtU(u, v, st); col.push([p[0], p[1] + o.yBase, p[2] + it.zBase]); } world.push(col); }
    if (o.faceOff) for (let i = 0; i <= nu; i++) for (let j = 0; j <= nv; j++) {
      const a = world[Math.max(0, i - 1)][j], b = world[Math.min(nu, i + 1)][j], d = world[i][Math.min(nv, j + 1)]; const n = quadNormal(a, b, d); const p = world[i][j];
      world[i][j] = [p[0] + n[0] * o.faceOff, p[1] + n[1] * o.faceOff, p[2] + n[2] * o.faceOff]; }
    let ring: Vec3[] | null = null;
    if (o.shadow && (st.turn > 0.02 || st.bend > 0.02 || st.lift > 0.02)) { ring = [];
      for (let i = 0; i <= nu; i++) ring.push(world[i][nv]); for (let j = nv - 1; j >= 0; j--) ring.push(world[nu][j]);
      for (let i = nu - 1; i >= 0; i--) ring.push(world[i][0]); for (let j = 1; j <= nv; j++) ring.push(world[0][j]); }
    const f = (H / 2) / Math.tan((cam.fov * Math.PI) / 360); let n = 0;
    const push = (t: VT[], a: number, ) => { if (n >= CAP) return; let k = n * 3 * STRIDE;
      for (const p of t) { out[k++] = W / 2 + (p.x / p.vz) * f; out[k++] = H / 2 - (p.y / p.vz) * f; out[k++] = p.u; out[k++] = p.v; out[k++] = a; out[k++] = p.vz; } n++; };
    const rowsN = this.rows ? nv : 1;
    for (let i = 0; i < nu; i++) for (let jr = 0; jr < rowsN; jr++) {
      const j0 = this.rows ? jr : 0, j1 = this.rows ? jr + 1 : nv;
      const q: [Vec3, Vec3, Vec3, Vec3] = [world[i][j0], world[i + 1][j0], world[i + 1][j1], world[i][j1]];
      const lam = lambert(quadNormal(q[0], q[1], q[2])); const sh = 1 - (1 - lam) * o.shade; const a = sh < 0.999 ? (1 - sh) * 0.55 : 0;
      const uA = i / nu, uB = (i + 1) / nu, vA = j0 / nv, vB = j1 / nv;
      const vv = (p: Vec3, ui: number, vi: number): VT => { const v = viewOf(p, cam); return { x: v.vx, y: v.vy, u: ui, v: vi, vz: v.vz }; };
      for (const [P, UV] of [[[q[0], q[1], q[2]], [[uA, vA], [uB, vA], [uB, vB]]], [[q[0], q[2], q[3]], [[uA, vA], [uB, vB], [uA, vB]]]] as [Vec3[], number[][]][])
        for (const t of clipNear(P.map((pp, k) => vv(pp, UV[k][0], UV[k][1])))) push(t, a);
    }
    for (let k = n * 3 * STRIDE; k < out.length; k++) out[k] = 0; // degenerate padding
    return { n, shadowRing: ring };
  }
  render(items: Item[], cam: any, timing?: { prep: number; render: number }) {
    const t0 = performance.now(); const stage = this.app.stage; stage.removeChildren(); let di = 0;
    for (const it of items) {
      if (di >= this.draws.length) this.draws.push(this.makeDraw(it.img));
      let d = this.draws[di]; if (d.img !== it.img) { this.draws[di] = d = this.makeDraw(it.img); }
      const { shadowRing } = this.emit(it, cam, d.verts); d.buf.data = d.verts; d.buf.update();
      if (shadowRing) { const g = this.shadow; g.clear();
        for (const [alpha, scale] of [[0.10, 1.0], [0.12, 0.985]] as [number, number][]) { const pts = shadowRing.map((p) => project(shadowOf(p), cam, W, H));
          const cx = pts.reduce((a, q) => a + q.x, 0) / pts.length, cy = pts.reduce((a, q) => a + q.y, 0) / pts.length; const flat: number[] = [];
          for (const q of pts) flat.push(cx + (q.x - cx) * scale, cy + (q.y - cy) * scale); g.poly(flat).fill({ color: 0x261a12, alpha }); }
        stage.addChild(g); }
      stage.addChild(d.mesh); di++;
    }
    const t1 = performance.now(); this.app.renderer.render({ container: stage }); const px = new Uint8Array(4); this.gl.readPixels(0, 0, 1, 1, this.gl.RGBA, this.gl.UNSIGNED_BYTE, px); // force completion
    if (timing) { timing.prep = t1 - t0; timing.render = performance.now() - t1; }
  }
  readFrame(): Uint8Array { const gl = this.gl, buf = new Uint8Array(W * H * 4); gl.readPixels(0, 0, W, H, gl.RGBA, gl.UNSIGNED_BYTE, buf);
    const row = W * 4, out = new Uint8Array(buf.length); for (let y = 0; y < H; y++) out.set(buf.subarray((H - 1 - y) * row, (H - y) * row), y * row); return out; }
}
