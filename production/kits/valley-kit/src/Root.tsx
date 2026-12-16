import React from 'react';
import {Composition} from 'remotion';
import {ValleyDemo} from './ValleyDemo';

export const Root: React.FC = () => (
  <Composition
    id="ValleyDemo"
    component={ValleyDemo}
    durationInFrames={450}
    fps={30}
    width={1080}
    height={1920}
  />
);
