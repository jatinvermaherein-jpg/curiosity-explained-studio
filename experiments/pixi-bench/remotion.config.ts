import path from 'node:path';
import {Config} from '@remotion/cli/config';

Config.setVideoImageFormat('png');
Config.setConcurrency(1);
Config.overrideWebpackConfig((c) => {
  c.resolve = c.resolve || {};
  c.resolve.alias = {
    ...(c.resolve.alias || {}),
    'pixi.js': path.resolve(process.cwd(), 'vendor/node_modules/pixi.js/lib/index.mjs'),
  };
  return c;
});
