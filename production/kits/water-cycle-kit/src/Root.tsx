import React from 'react';
import {Composition} from 'remotion';
import {WaterCycleDemo} from './WaterCycleDemo';

export const Root: React.FC = () => (
  <Composition
    id="WaterCycleDemo"
    component={WaterCycleDemo}
    durationInFrames={450}
    fps={30}
    width={1080}
    height={1920}
  />
);
