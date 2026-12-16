/**
 * fusion/remotion-journal-dressing.tsx — Remotion layer of the hybrid engine.
 * Journal dressing around a deterministic ManimCE science segment
 * (OffthreadVideo handoff — A4 segment contract: 1080x1920/30, h264 yuv420p, -an).
 *
 * GSAP is an in-project dependency only (kit-local vendor/ + webpack alias,
 * proprietary / no-charge / never redistributed — EXTERNAL-RESOURCE-REGISTER).
 * Skills canon drives timing (see fusion/gsap-choreo.mjs + SKILL-FUSION.md).
 */
import React from 'react';
import {
  AbsoluteFill, OffthreadVideo, staticFile, useCurrentFrame, useVideoConfig, interpolate,
} from 'remotion';
import { CANON, S1_GEAR_BEATS, framePlan } from './gsap-choreo.mjs';

const PAPER = '#F5EAD4';
const INK = '#302B26';
const RUST = '#AD4032';
const SAGE = '#566C5B';

/** Studio-identity caption chip (journal caption, bottom — never collides with in-video badge). */
const Badge: React.FC<{title: string; p: number}> = ({title, p}) => (
  <div style={{
    position: 'absolute', bottom: 86, left: 0, right: 0, display: 'flex', justifyContent: 'center',
    opacity: p, transform: `translateY(${(1 - p) * 18}px)`,
  }}>
    <div style={{
      background: INK, color: PAPER, borderRadius: 10, padding: '10px 26px',
      font: '700 30px Manrope, sans-serif', letterSpacing: 2,
      boxShadow: `4px 4px 0 ${RUST}`,
    }}>{title}</div>
  </div>
);

/** Film-journal side rules + frame ticks (journal dressing, 3 layers law). */
const JournalRules: React.FC<{frame: number; dur: number}> = ({frame, dur}) => (
  <>
    <div style={{position: 'absolute', left: 30, top: 0, bottom: 0, width: 3, background: INK, opacity: 0.18}} />
    <div style={{position: 'absolute', right: 30, top: 0, bottom: 0, width: 3, background: INK, opacity: 0.18}} />
    <div style={{position: 'absolute', left: 30, bottom: 42, height: 6, width: `${(frame / dur) * 100}%`, background: RUST, opacity: 0.85}} />
  </>
);

/** Grain-lite texture (deterministic CSS noise approximation, no external assets). */
const Grain: React.FC = () => (
  <AbsoluteFill style={{
    opacity: 0.05, mixBlendMode: 'multiply',
    backgroundImage:
      'repeating-linear-gradient(0deg, #302B26 0, #302B26 1px, transparent 1px, transparent 3px)',
  }} />
);

export const JournalDressing: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const t = frame / fps;
  const plan = framePlan(S1_GEAR_BEATS, t);

  return (
    <AbsoluteFill style={{background: PAPER}}>
      {/* layer 1–2: deterministic science segment (handoff source) */}
      <OffthreadVideo
        src={staticFile('segments/s1-gears.mp4')}
        style={{width: '100%', height: '100%', objectFit: 'cover'}}
        muted
      />
      {/* layer 3: journal dressing, GSAP-eased */}
      <JournalRules frame={frame} dur={durationInFrames} />
      <Badge title="ANTIKYTHERA · JOURNAL" p={plan.plate?.op ?? 1} />
      <Grain />
    </AbsoluteFill>
  );
};

export const FUSION_REMOTION_SPEC = {
  id: 'journal-dressing-s1',
  durationInFrames: 240,      // ≈ segment length (7.93 s @ 30 fps + dress tail)
  fps: 30,
  width: 1080,
  height: 1920,
};
