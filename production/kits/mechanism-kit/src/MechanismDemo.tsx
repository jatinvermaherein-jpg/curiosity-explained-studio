import React, {useEffect, useRef} from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {drawScene, W, H} from './scene';

export const MechanismDemo: React.FC = () => {
  const frame = useCurrentFrame();
  const ref = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const c = ref.current;
    if (!c) return;
    const ctx = c.getContext('2d');
    if (!ctx) return;
    ctx.save();
    ctx.fillStyle = '#F5EAD4';
    ctx.fillRect(0, 0, W, H);
    drawScene(ctx, frame);
    ctx.restore();
  }, [frame]);

  return (
    <AbsoluteFill style={{backgroundColor: '#F5EAD4'}}>
      <canvas ref={ref} width={W} height={H} style={{width: '100%', height: '100%'}} />
    </AbsoluteFill>
  );
};
