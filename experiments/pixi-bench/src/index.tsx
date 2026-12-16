import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {CanvasCurl} from './CanvasCurl';
import {PixiCurl} from './PixiCurl';
import {W, H, FPS, FRAMES} from './curlMath';

const Root = () => (
  <>
    <Composition id="CanvasCurl" component={CanvasCurl} width={W} height={H} fps={FPS} durationInFrames={FRAMES} />
    <Composition id="PixiCurl" component={PixiCurl} width={W} height={H} fps={FPS} durationInFrames={FRAMES} />
  </>
);
registerRoot(Root);
