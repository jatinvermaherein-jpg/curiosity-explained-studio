import React from 'react';
import {Composition} from 'remotion';
import {AntiqueBook} from './AntiqueBook';
import {W, H} from './scene';

export const RemotionRoot: React.FC = () => (
  <Composition
    id="AntiqueBook"
    component={AntiqueBook}
    durationInFrames={450}
    fps={30}
    width={W}
    height={H}
  />
);
