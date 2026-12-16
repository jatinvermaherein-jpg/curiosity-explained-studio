import React from 'react';
import {Composition} from 'remotion';
import {JournalDemo} from './JournalDemo';

export const Root: React.FC = () => (
  <Composition id="JournalDemo" component={JournalDemo} durationInFrames={450} fps={30} width={1080} height={1920} />
);
