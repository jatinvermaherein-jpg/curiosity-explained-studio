/**
 * A5 spike composition — all six extracted systems in one deterministic scene.
 * Motion = pure f(frame). Identity palette only. 1080x1920 @30.
 */
import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {
  PAPER, INK, RUST, SAGE, CastShadow, MaterialGradient, DofEdge, DeterministicGrain, SplitToneGrade, PaperTexture,
} from './lib.tsx';

const W = 1080, H = 1920;

/** Mesa silhouette band (deterministic polygon — pure frame math, local band coords). */
const MesaBand: React.FC<{w: number; h: number; baseY: number; peaks: number[]; fill: string}> = ({w, h, baseY, peaks, fill}) => {
  const pts: string[] = [`0,${h}`];
  const step = w / (peaks.length - 1);
  peaks.forEach((p, i) => {
    const x = i * step;
    pts.push(`${(x - step * 0.35).toFixed(1)},${(baseY + p * 0.35).toFixed(1)}`);
    pts.push(`${x.toFixed(1)},${(baseY - p).toFixed(1)}`);
    pts.push(`${(x + step * 0.35).toFixed(1)},${(baseY + p * 0.35).toFixed(1)}`);
  });
  pts.push(`${w},${h}`);
  return (
    <svg width={w} height={h} style={{display: 'block'}}>
      <polygon points={pts.join(' ')} fill={fill} />
    </svg>
  );
};

export const A5Spike: React.FC = () => {
  const frame = useCurrentFrame();
  const t = frame / 30;

  // parallax drift (D4 law) — pure
  const dxFar = -t * 4, dxMid = -t * 9, dxNear = -t * 16;
  const shadowAngle = -1.05 + 0.1 * Math.sin(t * 1.1);
  const shadowDist = 30 + 5 * Math.sin(t * 1.1);

  return (
    <AbsoluteFill style={{background: PAPER}}>
      <SplitToneGrade>
        <PaperTexture w={W} h={H} />

        {/* three depth bands — DofEdge haze (far → near) */}
        <DofEdge depth={0.22} horizon={PAPER} band={{x: 0, y: 700, w: W, h: 420}}>
          <div style={{transform: `translateX(${dxFar}px)`}}>
            <MesaBand w={W} h={420} baseY={300} peaks={[120, 190, 140, 210, 130]} fill="#B9A88A" />
          </div>
        </DofEdge>
        <DofEdge depth={0.55} horizon={PAPER} band={{x: 0, y: 860, w: W, h: 460}}>
          <div style={{transform: `translateX(${dxMid}px)`}}>
            <MesaBand w={W} h={460} baseY={330} peaks={[170, 110, 230, 150, 190]} fill="#9A8468" />
          </div>
        </DofEdge>
        <DofEdge depth={0.88} horizon={PAPER} band={{x: 0, y: 1050, w: W, h: 500}}>
          <div style={{transform: `translateX(${dxNear}px)`}}>
            <MesaBand w={W} h={500} baseY={360} peaks={[120, 240, 150, 210, 160]} fill="#6E5B47" />
          </div>
        </DofEdge>

        {/* plate card — MaterialGradient + CastShadow */}
        <div style={{position: 'absolute', left: 190, top: 300, width: 700, height: 340}}>
          <CastShadow w={700} h={340} r={22} angle={shadowAngle} dist={shadowDist} />
          <div style={{position: 'absolute', transform: 'rotate(-1.5deg)'}}>
            <MaterialGradient w={700} h={340} r={22}
              stops={[[0, '#EFE2C4'], [0.55, '#E2CFA6'], [1, '#CDB488']]} />
            <div style={{
              position: 'absolute', left: 40, top: 42, font: '700 56px Manrope, sans-serif',
              color: INK, letterSpacing: 2,
            }}>A5 · SPIKE</div>
            <div style={{
              position: 'absolute', left: 42, top: 122, font: '400 44px Caveat, cursive', color: SAGE,
            }}>six proven systems · one plate</div>
            <div style={{
              position: 'absolute', left: 42, top: 216, width: 380, height: 6, background: RUST, opacity: 0.8,
            }} />
            <div style={{
              position: 'absolute', left: 42, top: 246, font: '600 26px Manrope, sans-serif', color: INK,
              letterSpacing: 2, opacity: 0.75,
            }}>D1 · D2 · D3 · D4 · D5</div>
          </div>
        </div>

        {/* deterministic grain — exact D4 LCG port, reseeded per frame */}
        <DeterministicGrain frame={frame} w={W} h={H} />
      </SplitToneGrade>
    </AbsoluteFill>
  );
};
