import React from 'react';
import {Composition} from 'remotion';
// @ts-ignore — cross-package imports of the fusion layer (transpile-only bundling)
import {JournalDressing, FUSION_REMOTION_SPEC} from '../../remotion-journal-dressing.tsx';
// @ts-ignore
import {ScienceProgram, PROGRAM_SPEC} from '../../remotion-program.tsx';
// @ts-ignore — ⑧ integration composition (program + adopted A5 treatments)
import {ScienceProgramIntegrated} from '../../remotion-integrated.tsx';

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id={FUSION_REMOTION_SPEC.id}
        component={JournalDressing}
        durationInFrames={FUSION_REMOTION_SPEC.durationInFrames}
        fps={FUSION_REMOTION_SPEC.fps}
        width={FUSION_REMOTION_SPEC.width}
        height={FUSION_REMOTION_SPEC.height}
      />
      <Composition
        id={PROGRAM_SPEC.id}
        component={ScienceProgram}
        durationInFrames={PROGRAM_SPEC.durationInFrames}
        fps={PROGRAM_SPEC.fps}
        width={PROGRAM_SPEC.width}
        height={PROGRAM_SPEC.height}
      />
      <Composition
        id="science-program-v2-1"
        component={ScienceProgramIntegrated}
        durationInFrames={PROGRAM_SPEC.durationInFrames}
        fps={PROGRAM_SPEC.fps}
        width={PROGRAM_SPEC.width}
        height={PROGRAM_SPEC.height}
      />
    </>
  );
};
