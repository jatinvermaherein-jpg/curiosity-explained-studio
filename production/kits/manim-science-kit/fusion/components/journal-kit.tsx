/**
 * fusion/components/journal-kit.tsx — reusable journal-dressing component set
 * (A5 seed: kit components built to spec, engine v2). Deterministic only:
 * no Math.random, no external assets; fonts = system (Manrope/Lilita One/Caveat).
 */
import React from 'react';
import {interpolate} from 'remotion';

export const PAPER = '#F5EAD4';
export const INK = '#302B26';
export const RUST = '#AD4032';
export const SAGE = '#566C5B';

/** Bottom-right timecode chip: frame counter + mm:ss. */
export const TimecodeChip: React.FC<{frame: number; fps: number}> = ({frame, fps}) => {
  const s = Math.floor(frame / fps);
  const mm = String(Math.floor(s / 60)).padStart(2, '0');
  const ss = String(s % 60).padStart(2, '0');
  return (
    <div style={{
      position: 'absolute', right: 46, bottom: 118,
      background: PAPER, border: `2px solid ${INK}`, borderRadius: 6,
      padding: '5px 14px', font: '600 24px Manrope, sans-serif', color: INK,
      letterSpacing: 1, opacity: 0.85,
    }}>{mm}:{ss} · F{String(frame).padStart(3, '0')}</div>
  );
};

/** Slow-rotating gear watermark (inline SVG, same tooth math as the manim kit). */
function gearPath(rOut: number, rIn: number, teeth: number): string {
  const pts: string[] = [];
  const n = teeth * 4;
  for (let i = 0; i < n; i++) {
    const frac = i / n;
    const ang = frac * Math.PI * 2 - Math.PI / 2;
    const slot = i % 4;
    const r = slot === 1 || slot === 2 ? rOut : rIn;
    pts.push(`${(Math.cos(ang) * r).toFixed(2)},${(Math.sin(ang) * r).toFixed(2)}`);
  }
  return `M${pts.join('L')}Z`;
}
export const GearWatermark: React.FC<{frame: number}> = ({frame}) => (
  <svg width={300} height={300} viewBox="-150 -150 300 300" style={{
    position: 'absolute', right: -70, top: -70, opacity: 0.055,
    transform: `rotate(${(frame * 0.22).toFixed(2)}deg)`,
  }}>
    <path d={gearPath(132, 112, 18)} fill={INK} />
    <circle r={44} fill={PAPER} />
  </svg>
);

/** Side rules + rust progress bar (v1 identity, extracted as a component). */
export const JournalRules: React.FC<{frame: number; dur: number}> = ({frame, dur}) => (
  <>
    <div style={{position: 'absolute', left: 30, top: 0, bottom: 0, width: 3, background: INK, opacity: 0.18}} />
    <div style={{position: 'absolute', right: 30, top: 0, bottom: 0, width: 3, background: INK, opacity: 0.18}} />
    <div style={{position: 'absolute', left: 30, bottom: 42, height: 6, width: `${(frame / dur) * 100}%`, background: RUST, opacity: 0.85}} />
  </>
);

/** Margin annotation card that draws on (draw: 0→1). */
export const AnnotationCard: React.FC<{
  draw: number; chip: string; text: string; side: 'left' | 'right'; top: number;
}> = ({draw, chip, text, side, top}) => {
  const o = interpolate(draw, [0, 1], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const dy = interpolate(draw, [0, 1], [26, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <div style={{
      position: 'absolute', top, [side]: 62, width: 330,
      background: PAPER, border: `2.5px solid ${INK}`, borderRadius: 10,
      boxShadow: `5px 5px 0 ${INK}22`, padding: '16px 20px 18px',
      opacity: o, transform: `translateY(${dy}px)`,
    }}>
      <div style={{
        display: 'inline-block', background: SAGE, color: PAPER, borderRadius: 6,
        padding: '3px 12px', font: '700 21px Manrope, sans-serif', letterSpacing: 1.5,
      }}>{chip}</div>
      <div style={{font: '400 34px Caveat, cursive', color: INK, marginTop: 10, lineHeight: 1.15}}>{text}</div>
      <svg width="100%" height={10} style={{marginTop: 6}}>
        <line x1={0} y1={5} x2={290 * draw} y2={5} stroke={RUST} strokeWidth={4} strokeLinecap="round" />
      </svg>
    </div>
  );
};

/** GSAP-eased camera wrapper around a segment video. */
export const SegmentCamera: React.FC<{
  z: number; x: number; y: number; opacity?: number; children: React.ReactNode;
}> = ({z, x, y, opacity = 1, children}) => (
  <div style={{
    position: 'absolute', inset: 0, opacity,
    transform: `scale(${z}) translate(${x}px, ${y}px)`, transformOrigin: '50% 50%',
  }}>{children}</div>
);

/** Badge chip (v1 identity). */
export const CaptionChip: React.FC<{title: string; p?: number}> = ({title, p = 1}) => (
  <div style={{
    position: 'absolute', bottom: 86, left: 0, right: 0, display: 'flex', justifyContent: 'center',
    opacity: p,
  }}>
    <div style={{
      background: INK, color: PAPER, borderRadius: 10, padding: '10px 26px',
      font: '700 30px Manrope, sans-serif', letterSpacing: 2,
      boxShadow: `4px 4px 0 ${RUST}`,
    }}>{title}</div>
  </div>
);
