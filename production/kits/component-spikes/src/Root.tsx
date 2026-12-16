import React from 'react';
import {Composition} from 'remotion';
import {A5Spike} from './Spike';

export const SpikeRoot: React.FC = () => (
  <Composition
    id="a5-spike"
    component={A5Spike}
    durationInFrames={180}
    fps={30}
    width={1080}
    height={1920}
  />
);
