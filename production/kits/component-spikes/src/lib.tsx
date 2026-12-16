/**
 * A5 2.5D visual-component library — extracted from accepted D1/D3/D4/D5 demos.
 * Determinism law: pure f(frame), no Math.random/Date/network/external assets.
 * Provenance per component in CONTRACT.md + docs/reports/A5-COMPONENT-LIBRARY-REPORT.md.
 */
import React from 'react';

export const PAPER = '#F5EAD4';
export const INK = '#302B26';
export const RUST = '#AD4032';
export const SAGE = '#566C5B';

// ── 1. CastShadow — D1 antique-book shadowOf: layered offset alpha silhouettes (hard shadow) ──
export const CastShadow: React.FC<{
  w: number; h: number; r?: number; angle: number; dist: number; opacity?: number;
}> = ({w, h, r = 18, angle, dist, opacity = 0.20}) => {
  const layers = [1, 0.72, 0.46];
  return (
    <>
      {layers.map((k, i) => {
        const d = dist * (1 - i * 0.3);
        const dx = Math.cos(angle) * d;
        const dy = Math.sin(angle) * d;
        return (
          <div key={i} style={{
            position: 'absolute', left: dx, top: dy, width: w, height: h, borderRadius: r,
            background: `rgba(48,43,38,${(opacity * k).toFixed(3)})`,
          }} />
        );
      })}
    </>
  );
};

// ── 2. MaterialGradient — D1 lambert + D4 gradient stops: material fill + light band ──
export const MaterialGradient: React.FC<{
  w: number; h: number; r?: number; stops: Array<[number, string]>; lightBand?: boolean; angleDeg?: number;
}> = ({w, h, r = 18, stops, lightBand = true, angleDeg = 105}) => {
  const id = `mg${w}_${h}_${Math.round(angleDeg)}`;
  const rad = (angleDeg * Math.PI) / 180;
  return (
    <svg width={w} height={h} style={{display: 'block'}}>
      <defs>
        <linearGradient id={id} x1="0" y1="0" x2={Math.cos(rad)} y2={Math.sin(rad)}>
          {stops.map(([o, c]) => <stop key={o} offset={o} stopColor={c} />)}
        </linearGradient>
        <linearGradient id={`${id}_b`} x1="0" y1="0" x2="1" y2="0">
          <stop offset={0} stopColor="#FFFFFF" stopOpacity="0" />
          <stop offset={0.32} stopColor="#FFFFFF" stopOpacity="0.28" />
          <stop offset={0.62} stopColor="#FFFFFF" stopOpacity="0" />
        </linearGradient>
      </defs>
      <rect width={w} height={h} rx={r} fill={`url(#${id})`} />
      {lightBand ? <rect width={w} height={h} rx={r} fill={`url(#${id}_b)`} /> : null}
    </svg>
  );
};

// ── 3. DofEdge — D4 PAR depth stack + horizon blend: depth-haze wash ──
export const DofEdge: React.FC<{
  depth: number; horizon: string; band: {x: number; y: number; w: number; h: number}; children: React.ReactNode;
}> = ({depth, horizon, band, children}) => (
  <div style={{position: 'absolute', left: band.x, top: band.y, width: band.w, height: band.h, overflow: 'hidden'}}>
    {children}
    <div style={{
      position: 'absolute', inset: 0, background: horizon,
      opacity: Math.max(0, (1 - depth) * 0.55),
    }} />
  </div>
);

// ── 4. DeterministicGrain — D4 LCG (EXACT port of valley-kit scene.ts:51-59) ──
export function lcg(seed: number): (i: number) => number {
  return (i: number) => {
    let x = (seed * 374761393 + i * 668265263) >>> 0;
    x = (x ^ (x >>> 13)) >>> 0;
    x = (x * 1274126177) >>> 0;
    return ((x ^ (x >>> 16)) >>> 0) / 4294967296;
  };
}
export const DeterministicGrain: React.FC<{frame: number; w: number; h: number; count?: number}> = ({
  frame, w, h, count = 260,
}) => {
  const n = lcg(1000 + frame);
  return (
    <svg width={w} height={h} style={{position: 'absolute', left: 0, top: 0}}>
      {Array.from({length: count}, (_, i) => (
        <rect key={i} x={n(i * 2) * w} y={n(i * 2 + 1) * h} width={2} height={2}
              fill="rgba(48,43,38,0.05)" />
      ))}
    </svg>
  );
};

// ── 5. SplitToneGrade — D2/D3 chain grade (saturation 1.07 + unsharp stand-in) + tone split ──
export const SplitToneGrade: React.FC<{children: React.ReactNode}> = ({children}) => (
  <div style={{position: 'absolute', inset: 0, filter: 'saturate(1.07) contrast(1.03)'}}>
    {children}
    <div style={{position: 'absolute', inset: 0, background: '#2E4A66', mixBlendMode: 'screen', opacity: 0.06}} />
    <div style={{position: 'absolute', inset: 0, background: '#F3C98B', mixBlendMode: 'multiply', opacity: 0.07}} />
  </div>
);

// ── 6. PaperTexture — D5 journal paper sky + plate motifs ──
export const PaperTexture: React.FC<{w: number; h: number}> = ({w, h}) => (
  <svg width={w} height={h} style={{position: 'absolute', left: 0, top: 0}}>
    <rect width={w} height={h} fill={PAPER} />
    <rect x={30} y={30} width={w - 60} height={h - 60} fill="none" stroke={INK} strokeOpacity={0.35} strokeWidth={3} />
    <rect x={42} y={42} width={w - 84} height={h - 84} fill="none" stroke={INK} strokeOpacity={0.18} strokeWidth={1.5} />
    {Array.from({length: 14}, (_, i) => (
      <line key={i} x1={54 + i * ((w - 108) / 13)} y1={h - 52} x2={54 + i * ((w - 108) / 13)} y2={h - 38}
            stroke={RUST} strokeOpacity={0.5} strokeWidth={2} />
    ))}
  </svg>
);
