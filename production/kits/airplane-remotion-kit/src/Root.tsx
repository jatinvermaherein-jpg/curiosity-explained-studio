import React from 'react';
import {Composition} from 'remotion';
import {Video} from './Video';

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="AeroplaneKit"
      component={Video}
      durationInFrames={2133}
      fps={30}
      width={1080}
      height={1920}
    />
  );
};
