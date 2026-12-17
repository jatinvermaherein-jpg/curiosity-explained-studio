/**
 * fusion/remotion-integrated.tsx — ⑧ integration composition: the engine v2 program
 * with ADOPTED A5 treatments wired in (ADR-0027):
 *   - SplitToneGrade  → chain-grade adoption (eq=saturation=1.07 family)
 *   - DeterministicGrain → D4 LCG grain unified across program + spike
 * Pure f(frame), deterministic; sources untouched (program renders its own id).
 */
import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
// @ts-ignore — engine program (transpile-only bundling)
import {ScienceProgram} from './remotion-program.tsx';
// @ts-ignore — adopted A5 component library (cross-kit import, no copies)
import {SplitToneGrade, DeterministicGrain} from '../../component-spikes/src/lib.tsx';

const W = 1080, H = 1920;

export const ScienceProgramIntegrated: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <SplitToneGrade>
        <ScienceProgram />
        <DeterministicGrain frame={frame} w={W} h={H} count={140} />
      </SplitToneGrade>
    </AbsoluteFill>
  );
};
