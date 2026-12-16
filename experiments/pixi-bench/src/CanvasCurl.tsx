import React, {useLayoutEffect, useRef} from 'react';
import {useCurrentFrame, AbsoluteFill} from 'remotion';
import {W, H, PAGE, PAPER_RGB, INK_RGB, stripsAt, shadowAt} from './curlMath';

export const CanvasCurl: React.FC = () => {
  const frame = useCurrentFrame();
  const ref = useRef<HTMLCanvasElement>(null);
  useLayoutEffect(() => {
    const c = ref.current!; const ctx = c.getContext('2d')!;
    ctx.fillStyle = `rgb(${PAPER_RGB[0]},${PAPER_RGB[1]},${PAPER_RGB[2]})`;
    ctx.fillRect(0, 0, W, H);
    const s = shadowAt(frame);
    ctx.save(); ctx.globalAlpha = s.alpha; ctx.fillStyle = 'rgb(48,43,38)';
    ctx.beginPath(); ctx.ellipse(s.cx, s.cy, s.rx, s.ry, 0, 0, Math.PI * 2); ctx.fill(); ctx.restore();
    for (const st of stripsAt(frame)) {
      const [x0,y0,x1,y1,x2,y2,x3,y3] = st.quad;
      ctx.beginPath(); ctx.moveTo(x0,y0); ctx.lineTo(x1,y1); ctx.lineTo(x2,y2); ctx.lineTo(x3,y3); ctx.closePath();
      ctx.fillStyle = `rgb(${PAPER_RGB.map((v,i)=>Math.round(v*st.shade + INK_RGB[i]*(1-st.shade)*0.22)).join(',')})`;
      ctx.fill();
      ctx.strokeStyle = `rgba(${INK_RGB[0]},${INK_RGB[1]},${INK_RGB[2]},0.16)`;
      ctx.lineWidth = 1; ctx.stroke();
    }
  }, [frame]);
  return <AbsoluteFill><canvas ref={ref} width={W} height={H} style={{width: W, height: H}} /></AbsoluteFill>;
};
