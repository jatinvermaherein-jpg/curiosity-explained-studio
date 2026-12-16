import {Config} from '@remotion/cli/config';

// __dirname resolves inside @remotion/cli/dist — process.cwd() paths only (airplane-kit lesson)
Config.setVideoImageFormat('jpeg');
Config.setOverwriteOutput(true);
Config.setConcurrency(1); // SERIAL renders (studio hard limit)
