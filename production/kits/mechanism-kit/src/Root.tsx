import React from 'react';
import {Composition} from 'remotion';
import {MechanismDemo} from './MechanismDemo';
import {W, H, DURATION} from './scene';

export const RemotionRoot: React.FC = () => (
  <Composition
    id="MechanismDemo"
    component={MechanismDemo}
    durationInFrames={DURATION}
    fps={30}
    width={W}
    height={H}
  />
);
