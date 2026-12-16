import path from 'path';
import {Config} from '@remotion/cli/config';

// __dirname resolves inside @remotion/cli/dist — use process.cwd() (lesson from airplane kit)
Config.setVideoImageFormat('jpeg');
Config.setOverwriteOutput(true);
Config.setConcurrency(1); // SERIAL renders only (studio hard limit)

Config.overrideWebpackConfig((config) => {
  config.resolve = config.resolve ?? {};
  config.resolve.alias = {
    ...(config.resolve.alias ?? {}),
    // GSAP is a kit-local, in-project dependency only (proprietary / no-charge /
    // never redistributed — docs/EXTERNAL-RESOURCE-REGISTER.md)
    gsap: path.resolve(process.cwd(), '../vendor/gsap-pkg'),
  };
  return config;
});
