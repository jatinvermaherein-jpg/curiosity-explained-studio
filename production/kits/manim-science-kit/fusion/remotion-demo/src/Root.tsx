import React from 'react';
import {Composition} from 'remotion';
// @ts-ignore — cross-package import of the fusion layer (transpile-only bundling)
import {JournalDressing, FUSION_REMOTION_SPEC} from '../../remotion-journal-dressing.tsx';

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id={FUSION_REMOTION_SPEC.id}
      component={JournalDressing}
      durationInFrames={FUSION_REMOTION_SPEC.durationInFrames}
      fps={FUSION_REMOTION_SPEC.fps}
      width={FUSION_REMOTION_SPEC.width}
      height={FUSION_REMOTION_SPEC.height}
    />
  );
};
