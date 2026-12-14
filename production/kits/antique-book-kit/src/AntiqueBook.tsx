import React, {useEffect, useRef, useState} from 'react';
import {AbsoluteFill, useCurrentFrame, delayRender, continueRender, staticFile} from 'remotion';
import {drawScene, W, H, Imgs} from './scene';

const SRC: Record<keyof Imgs, string> = {
  table: 'assets/table-wood.jpg',
  cover: 'assets/cover-leather.jpg',
  paper: 'assets/paper-aged.jpg',
  plate: 'assets/plate-illustration.jpg',
};

export const AntiqueBook: React.FC = () => {
  const frame = useCurrentFrame();
  const ref = useRef<HTMLCanvasElement>(null);
  const [imgs, setImgs] = useState<Imgs | null>(null);
  const [handle] = useState(() => delayRender('load assets'));

  useEffect(() => {
    const keys = Object.keys(SRC) as (keyof Imgs)[];
    const out: Partial<Imgs> = {};
    let n = 0;
    for (const k of keys) {
      const im = new Image();
      im.onload = () => {
        out[k] = im;
        if (++n === keys.length) { setImgs(out as Imgs); continueRender(handle); }
      };
      im.onerror = () => { console.error('MK-4 ASSET LOAD FAILED', k); };
      im.src = staticFile(SRC[k]);
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  useEffect(() => {
    const c = ref.current;
    if (!c || !imgs) return;
    const ctx = c.getContext('2d');
    if (!ctx) return;
    ctx.save();
    ctx.fillStyle = '#F5EAD4';
    ctx.fillRect(0, 0, W, H);
    drawScene(ctx, frame, imgs);
    ctx.restore();
  }, [frame, imgs]);

  return (
    <AbsoluteFill style={{backgroundColor: '#F5EAD4'}}>
      <canvas ref={ref} width={W} height={H} style={{width: '100%', height: '100%'}} />
    </AbsoluteFill>
  );
};
