import React, {useEffect, useRef} from 'react';
import {useCurrentFrame, useVideoConfig, AbsoluteFill} from 'remotion';
import {drawValley} from './scene';

export const ValleyDemo: React.FC = () => {
  const frame = useCurrentFrame();
  const {width, height} = useVideoConfig();
  const ref = useRef<HTMLCanvasElement | null>(null);
  useEffect(() => {
    const c = ref.current;
    if (!c) return;
    const ctx = c.getContext('2d');
    if (!ctx) return;
    ctx.save();
    ctx.clearRect(0, 0, width, height);
    drawValley(ctx, frame, width, height);
    ctx.restore();
  });
  return (
    <AbsoluteFill style={{backgroundColor: '#F5EAD4'}}>
      <canvas ref={ref} width={width} height={height} style={{width: '100%', height: '100%'}} />
    </AbsoluteFill>
  );
};
