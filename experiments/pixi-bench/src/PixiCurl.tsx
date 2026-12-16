import React, {useLayoutEffect, useRef} from 'react';
import {useCurrentFrame, AbsoluteFill, delayRender, continueRender} from 'remotion';
import {Application, Graphics, MeshSimple, Texture} from 'pixi.js';
import {W, H, PAGE, PAPER, PAPER_RGB, INK_RGB, stripsAt, shadowAt} from './curlMath';

type Ctx = {app: Application; strips: MeshSimple[]; shadow: Graphics; base: Graphics; seams: Graphics};
let ctxP: Ctx | null = null;
let initP: Promise<Ctx> | null = null;

async function ensure(canvas: HTMLCanvasElement): Promise<Ctx> {
  if (ctxP) return ctxP;
  const app = new Application();
  await app.init({canvas, width: W, height: H, preference: 'webgl', antialias: false, autoDensity: false, resolution: 1, background: PAPER});
  app.stop();
  const base = new Graphics().rect(0, 0, W, H).fill(PAPER);
  const shadow = new Graphics();
  const seams = new Graphics();
  app.stage.addChild(base, shadow, seams);
  const strips: MeshSimple[] = [];
  for (let i = 0; i < 48; i++) {
    const m = new MeshSimple({texture: Texture.WHITE, vertices: new Float32Array(8)});
    strips.push(m); app.stage.addChild(m);
  }
  ctxP = {app, strips, shadow, base, seams};
  return ctxP;
}

export const PixiCurl: React.FC = () => {
  const frame = useCurrentFrame();
  const ref = useRef<HTMLCanvasElement>(null);
  const handle = useRef<number | null>(null);
  if (handle.current === null) handle.current = delayRender(`pixi-init-f${frame}`);
  useLayoutEffect(() => {
    const canvas = ref.current!;
    if (!initP) initP = ensure(canvas);
    initP.then((ctx) => {
      const s = shadowAt(frame);
      ctx.shadow.clear().ellipse(s.cx, s.cy, s.rx, s.ry).fill({color: 0x302b26, alpha: s.alpha});
      const list = stripsAt(frame);
      ctx.seams.clear();
      for (const st of list) {
        const q = st.quad;
        ctx.seams.poly([q[0],q[1],q[2],q[3],q[4],q[5],q[6],q[7]])
          .stroke({width: 1, color: 0x302b26, alpha: 0.16});
      }
      for (let i = 0; i < list.length; i++) {
        const st = list[i]; const m = ctx.strips[i];
        const verts = m.vertices;
        verts.set(st.quad as unknown as number[]);
        m.vertices = verts; // setter + autoUpdate pushes the vertex buffer
        const r = Math.round(PAPER_RGB[0]*st.shade + INK_RGB[0]*(1-st.shade)*0.22);
        const g = Math.round(PAPER_RGB[1]*st.shade + INK_RGB[1]*(1-st.shade)*0.22);
        const b = Math.round(PAPER_RGB[2]*st.shade + INK_RGB[2]*(1-st.shade)*0.22);
        m.tint = (r << 16) | (g << 8) | b;
      }
      ctx.app.renderer.render(ctx.app.stage);
      if (handle.current !== null) {continueRender(handle.current); handle.current = null;}
    }).catch((e) => {console.error(e); if (handle.current !== null) {continueRender(handle.current); handle.current = null;}});
  }, [frame]);
  return <AbsoluteFill><canvas ref={ref} width={W} height={H} style={{width: W, height: H}} /></AbsoluteFill>;
};
