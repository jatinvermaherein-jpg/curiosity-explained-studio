/**
 * fusion/remotion-program.tsx — engine v2 program: intro card → 3 manim segments
 * with GSAP-eased camera moves + crossfades → draw-on annotations → outro colophon.
 * All motion = pure samples of engine/spec.json beatmap (fusion/engine/sample.mjs).
 * Audio = self-generated deterministic tick sidecar (VO-day channel proof).
 */
import React from 'react';
import {
  AbsoluteFill, Audio, OffthreadVideo, Sequence, staticFile, useCurrentFrame, useVideoConfig,
} from 'remotion';
// @ts-ignore — engine core (transpile-only bundling)
import {sampleProgram, groupSample} from './engine/sample.mjs';
import spec from './engine/spec.json';
import {
  PAPER, INK, RUST, SAGE, TimecodeChip, GearWatermark, JournalRules, AnnotationCard, SegmentCamera, CaptionChip,
} from './components/journal-kit.tsx';

const segById = (id: string) => spec.segments.find((s) => s.id === id)!;

/** Intro card — journal title page (accepted identity only). */
const IntroCard: React.FC<{op: number; z: number}> = ({op, z}) => (
  <AbsoluteFill style={{background: PAPER, opacity: op, transform: `scale(${z})`, justifyContent: 'center', alignItems: 'center'}}>
    <div style={{border: `3px solid ${INK}`, borderRadius: 14, padding: '56px 72px', textAlign: 'center', background: PAPER}}>
      <div style={{display: 'inline-block', background: SAGE, color: PAPER, borderRadius: 10, padding: '10px 26px', font: '700 28px Manrope, sans-serif', letterSpacing: 2}}>FIELD JOURNAL · PLATE SERIES</div>
      <div style={{font: '400 130px "Lilita One", sans-serif', color: INK, marginTop: 34, lineHeight: 1}}>SCIENCE PLATES</div>
      <div style={{font: '400 46px Caveat, cursive', color: SAGE, marginTop: 18}}>three field notes · one engine</div>
      <svg width={420} height={12} style={{marginTop: 26}}>
        <line x1={0} y1={6} x2={420} y2={6} stroke={RUST} strokeWidth={5} />
      </svg>
      <div style={{font: '600 26px Manrope, sans-serif', color: INK, marginTop: 22, letterSpacing: 3}}>01 — 02 — 03</div>
    </div>
  </AbsoluteFill>
);

/** Outro colophon. */
const OutroCard: React.FC<{op: number; z: number}> = ({op, z}) => (
  <AbsoluteFill style={{background: PAPER, opacity: op, transform: `scale(${z})`, justifyContent: 'center', alignItems: 'center'}}>
    <div style={{textAlign: 'center'}}>
      <div style={{font: '400 110px "Lilita One", sans-serif', color: INK}}>END OF PLATE</div>
      <svg width={520} height={12} style={{marginTop: 20}}>
        <line x1={0} y1={6} x2={520} y2={6} stroke={RUST} strokeWidth={5} />
      </svg>
      <div style={{font: '400 42px Caveat, cursive', color: SAGE, marginTop: 22}}>filed · curiosity explained</div>
      <div style={{font: '600 24px Manrope, sans-serif', color: INK, marginTop: 18, letterSpacing: 2, opacity: 0.7}}>MANIMCE · GSAP · REMOTION — HYBRID ENGINE v2</div>
    </div>
  </AbsoluteFill>
);

export const ScienceProgram: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const g = groupSample(sampleProgram(spec, frame / fps));
  const xf = spec.crossfadeFrames;
  const s1 = segById('s1'), s2 = segById('s2'), s3 = segById('s3');
  const ci = spec.cards.intro, co = spec.cards.outro;

  return (
    <AbsoluteFill style={{background: PAPER}}>
      <Audio src={staticFile('audio/ticks.wav')} />
      <GearWatermark frame={frame} />

      <Sequence from={s1.from} durationInFrames={s1.frames} name="s1">
        <SegmentCamera z={g.cam_s1.z} x={g.cam_s1.x} y={g.cam_s1.y}>
          <OffthreadVideo src={staticFile(s1.file)} style={{width: '100%', height: '100%', objectFit: 'cover'}} muted />
        </SegmentCamera>
        <AnnotationCard draw={g.ann_s1?.draw ?? 1} chip="NOTE 01" text="tooth-phase lock — ratios do the counting" side="right" top={560} />
      </Sequence>

      <Sequence from={s2.from} durationInFrames={s2.frames} name="s2">
        <SegmentCamera z={g.cam_s2.z} x={g.cam_s2.x} y={g.cam_s2.y} opacity={g.fade_s2 ?? 1}>
          <OffthreadVideo src={staticFile(s2.file)} style={{width: '100%', height: '100%', objectFit: 'cover'}} muted />
        </SegmentCamera>
        <AnnotationCard draw={g.ann_s2?.draw ?? 1} chip="NOTE 02" text="two hearts feed the gills, one feeds the body" side="left" top={1150} />
      </Sequence>

      <Sequence from={s3.from} durationInFrames={s3.frames} name="s3">
        <SegmentCamera z={g.cam_s3.z} x={g.cam_s3.x} y={g.cam_s3.y} opacity={g.fade_s3 ?? 1}>
          <OffthreadVideo src={staticFile(s3.file)} style={{width: '100%', height: '100%', objectFit: 'cover'}} muted />
        </SegmentCamera>
        <AnnotationCard draw={g.ann_s3?.draw ?? 1} chip="NOTE 03" text="every t½ the count splits in half" side="right" top={620} />
      </Sequence>

      {/* intro sits ON TOP of s1's opening — page-turn fade-out (45→57) */}
      <Sequence from={ci.from} durationInFrames={ci.frames} name="intro">
        <IntroCard op={g.intro?.op ?? 1} z={g.intro?.z ?? 1} />
      </Sequence>

      <Sequence from={co.from} durationInFrames={co.frames} name="outro">
        <OutroCard op={g.outro?.op ?? 1} z={g.outro?.z ?? 1} />
      </Sequence>

      <JournalRules frame={frame} dur={spec.totalFrames} />
      <TimecodeChip frame={frame} fps={fps} />
    </AbsoluteFill>
  );
};

export const PROGRAM_SPEC = {
  id: 'science-program-v2',
  durationInFrames: spec.totalFrames,
  fps: spec.fps,
  width: spec.width,
  height: spec.height,
};
