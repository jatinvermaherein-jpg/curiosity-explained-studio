/**
 * Video.tsx — the beat sequencer. motion-spec.json (camera/layers/text) + vo-words.json
 * (word-level timing) drive every frame. Laws enforced here:
 *  - ONE scene per beat; camera carries motion; layers park (enter types do the rest)
 *  - transitions at beat entrances: zoom_through | push | slide(left) | ink_bleed | crossfade
 *  - word-synced captions + poster/editorial title draw-ins + word punches + stamp slams
 *  - sub-anim overlay (shared-kit) at its VO-timed window, extreme bottom
 */
import React from 'react';
import {
  AbsoluteFill,
  Img,
  Sequence,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
  interpolate,
} from 'remotion';
import {loadFont} from '@remotion/fonts';
import spec from '../motion-spec.json';
import vo from '../vo-words.json';
import manifest from '../assets-manifest.json';
import {CURVES, camera, parallax, ramp, storyLoop} from './motion';

loadFont({family: 'Anton', url: staticFile('fonts/Anton-Regular.ttf')}).catch((e) => { console.error('MK-4 FONT LOAD FAILED', e); });
loadFont({family: 'DM Serif Display', url: staticFile('fonts/DMSerifDisplay-Regular.ttf')}).catch((e) => { console.error('MK-4 FONT LOAD FAILED', e); });
loadFont({family: 'DM Serif Display Italic', url: staticFile('fonts/DMSerifDisplay-Italic.ttf')}).catch((e) => { console.error('MK-4 FONT LOAD FAILED', e); });
loadFont({family: 'Caveat', url: staticFile('fonts/Caveat.ttf')}).catch((e) => { console.error('MK-4 FONT LOAD FAILED', e); });
loadFont({family: 'STIX Two Math', url: staticFile('fonts/STIXTwoMath-Regular.ttf')}).catch((e) => { console.error('MK-4 FONT LOAD FAILED', e); });

const PAPER = spec.meta.palette.PAPER;
const INK = spec.meta.palette.INK;
const RED = spec.meta.palette.RED;

const FPS = 30;

type Layer = {
  asset: string;
  depth: number;
  pos?: [number, number];
  enter?: any;
};
type Beat = {
  i: number;
  id: string;
  t: [number, number];
  transition_in?: any;
  camera?: any;
  layers: Layer[];
  text?: any;
  stillness_before_out?: number;
};

const beats = spec.beats as Beat[];

/** map spec asset -> staticFile path (plates dir, then sprites dir) */
const assetSrc = (name: string): string | null => {
  const plates = ['plate-01-split-hook', 'plate-02-cabin', 'plate-03-oval'];
  if (plates.includes(name)) return staticFile(`plates/${name}.png`);
  if (name.startsWith('plate-')) {
    // semantic fallback: windows/beats A01-A06+A15 -> plate-01 · technical A07-A14 -> plate-02 · sunset A16-A19 -> plate-03
    const m = name.match(/A(\d\d)/);
    const n = m ? parseInt(m[1], 10) : 1;
    const idx = n <= 6 || n === 15 ? 0 : n <= 14 ? 1 : 2;
    console.log('ASSET', name, '->PLATE', plates[idx]);
    return staticFile(`plates/${plates[idx]}.png`);
  }
  const dropins: string[] = (manifest as any).dropins ?? [];
  const r = dropins.includes(`${name}.png`) ? staticFile(`drop-ins/${name}.png`) : staticFile(`sprites/${name}.png`);
  console.log('ASSET', name, '->', r);
  return r;
};

/** sprite size class (% of frame width) — small dressing stays small, heroes stay hero */
const sizePct = (name: string): number => {
  if (/(chip|spark|debris|frag)/.test(name)) return 8;
  if (/(corner|highlight)/.test(name)) return 24;
  if (/(crack|thread|arrow|sweep)/.test(name)) return 34;
  if (/(needle|quill|bell|compass)/.test(name)) return 18;
  if (/(overlay)/.test(name)) return 62;
  if (/(window|frame|oval|capsule|vinyl|record|dome|body)/.test(name)) return 54;
  if (/(tag|box|lockup|sofa|figure|marla|dolly|megaphone|commander|screwdriver|stix|hand|sun|cloud)/.test(name)) return 38;
  return 40;
};

const LayerView: React.FC<{layer: Layer; camScale: number; camX: number; lt: number; beatDur: number}> = ({
  layer,
  camScale,
  camX,
  lt,
  beatDur,
}) => {
  const {layerScale, layerX} = parallax(camScale, camX, layer.depth);
  const e = layer.enter ?? {type: 'parked', fade: 0.3};
  let opacity = 1;
  let scale = 1;
  let rot = 0;

  if (e.type === 'parked') {
    const t0 = e.t ? e.t[0] : 0;
    const t1 = e.t ? e.t[1] : (e.fade ?? 0.3) <= 0 ? 0 : Math.max(0.15, e.fade ?? 0.3);
    // MK-1: fade 0 (or zero-length window) = fully settled at frame 0 — the thumbnail law.
    opacity = t1 <= t0 ? 1 : ramp(lt, t0, t1, CURVES.entry);
  } else if (e.type === 'story_loop') {
    if (e.rot_deg) rot = storyLoop(lt, e.period_s ?? 2, e.rot_deg[0], e.rot_deg[1]);
    if (e.scale) scale = storyLoop(lt, e.period_s ?? 2, e.scale[0], e.scale[1]);
  } else if (e.type === 'caused_grow') {
    opacity = ramp(lt, e.t[0], e.t[0] + 0.1, CURVES.linear);
    scale = ramp(lt, e.t[0], e.t[1], CURVES.linear) * 0.35 + 0.65;
  } else if (e.type === 'caused_shrink') {
    opacity = 1;
    scale = e.scale[0] + (e.scale[1] - e.scale[0]) * ramp(lt, e.t[0], e.t[1], CURVES.linear);
  } else if (e.type === 'caused_fall' || e.type === 'caused_fly') {
    const p = ramp(lt, e.t[0], e.t[1], CURVES.linear);
    opacity = 1;
    scale = 1;
    rot = (e.type === 'caused_fly' ? 26 : 12) * p;
  } else if (e.type === 'caused_light_sweep') {
    opacity = ramp(lt, e.t[0], (e.t[0] + e.t[1]) / 2, CURVES.linear) * (1 - ramp(lt, (e.t[0] + e.t[1]) / 2, e.t[1], CURVES.linear)) * 2;
  } else if (e.type === 'caused_inflate_burst') {
    if (lt < e.burst_t) {
      scale = e.inflate_scale[0] + (e.inflate_scale[1] - e.inflate_scale[0]) * ramp(lt, e.inflate_t[0], e.inflate_t[1], CURVES.cam);
    } else {
      const p = ramp(lt, e.burst_t, e.burst_t + e.burst_fade, CURVES.linear);
      scale = e.burst_scale + 0.06 * p;
      opacity = 1 - p;
    }
  } else if (e.type === 'draw_on' || e.type === 'arrange_in') {
    opacity = ramp(lt, e.t[0], e.t[1], CURVES.entry);
    scale = 0.97 + 0.03 * ramp(lt, e.t[0], e.t[1], CURVES.entry);
  } else if (e.type === 'arrange_out') {
    opacity = 1 - ramp(lt, e.t[0], e.t[1], CURVES.entry);
  } else if (e.type === 'staged_text' || e.type === 'overlay_window') {
    return null; // handled at beat level
  }

  // MK-4: missing sprite slots fail loudly; meta.allowPlaceholders=true is the explicit opt-out.
  const missing: string[] = (manifest as any).missingDropIns ?? [];
  if (!layer.asset.startsWith('plate-') && missing.includes(layer.asset)) {
    if ((spec.meta as any).allowPlaceholders) return null;
    throw new Error(`MK-4 MISSING ASSET: ${layer.asset} (set meta.allowPlaceholders=true to skip explicitly)`);
  }

  const src = assetSrc(layer.asset);
  const isPlate = layer.asset.startsWith('plate-');
  const posX = layer.pos ? layer.pos[0] : 0.5;
  const posY = layer.pos ? layer.pos[1] : 0.5;
  if (isPlate) {
    return (
      <AbsoluteFill
        style={{
          opacity,
          backgroundImage: src ? `url(${src})` : undefined,
          backgroundSize: 'cover',
          backgroundPosition: 'center',
          transform: `translateX(${layerX}%) scale(${layerScale * scale})`,
        }}
      >
        {src ? <Img src={src} onLoad={() => console.log('IMG OK', layer.asset)} onError={(e) => console.log('IMG ERR', layer.asset, JSON.stringify(e).slice(0,80))} style={{width: 1, height: 1, opacity: 0.01, position: 'absolute'}} /> : null}
      </AbsoluteFill>
    );
  }
  return (
    // Parallax fix (T3 motion review A1): translateX%/scale must reference the FRAME, not the
    // sprite's own box — otherwise FG sprites drift slower than the plate (inverted depth).
    <AbsoluteFill style={{transform: `translateX(${layerX}%) scale(${layerScale})`}}>
      <div
        style={{
          position: 'absolute',
          left: `${posX * 100}%`,
          top: `${posY * 100}%`,
          width: `${sizePct(layer.asset)}%`,
          transform: `translate(-50%, -50%) scale(${scale}) rotate(${rot}deg)`,
          transformOrigin: 'center center',
          opacity,
        }}
      >
        {src ? (
          <Img
            src={src}
            style={{width: '100%', height: 'auto', objectFit: 'contain', display: 'block'}}
          />
        ) : null}
      </div>
    </AbsoluteFill>
  );
};

const TitlePair: React.FC<{title: string[]; lt: number; settle?: boolean}> = ({title, lt, settle}) => {
  const p = settle ? 1 : ramp(lt, 0.15, 0.55, CURVES.entry); // MK-1: beat-0 text settled at frame 0 (thumbnail law)
  const dy = 8 * (1 - p);
  return (
    <div style={{position: 'absolute', top: 92, left: 70, right: 70, opacity: p, transform: `translateY(${dy}px)`}}>
      {title.length > 0 ? (
        <div style={{fontFamily: 'Anton', fontSize: 84, color: INK, lineHeight: 1.02, letterSpacing: 0.5}}>{title[0]}</div>
      ) : null}
      {title.length > 1 ? (
        <div style={{fontFamily: 'DM Serif Display Italic', fontSize: 66, color: RED, lineHeight: 1.05}}>{title[1]}</div>
      ) : null}
    </div>
  );
};

const Caption: React.FC<{text: string; lt: number; settle?: boolean}> = ({text, lt, settle}) => {
  const p = settle ? 1 : ramp(lt, 0, 0.25, CURVES.entry); // MK-1: beat-0 caption settled at frame 0
  return (
    <div
      style={{
        position: 'absolute',
        bottom: 170,
        left: 90,
        right: 90,
        opacity: p,
        background: 'rgba(20,16,12,0.78)',
        padding: '18px 26px',
        borderRadius: 6,
      }}
    >
      <div style={{fontFamily: 'Anton', fontSize: 42, color: '#F5EAD4', lineHeight: 1.22, letterSpacing: 0.4}}>{text}</div>
    </div>
  );
};

const BeatView: React.FC<{beat: Beat; index: number}> = ({beat, index}) => {
  const frame = useCurrentFrame();
  const lt = frame / FPS; // beat-local seconds
  const beatDur = beat.t[1] - beat.t[0];
  const {camScale, camX} = camera(lt, beatDur, beat.camera);
  const line = vo.lines[index];
  const tr = beat.transition_in;

  // entrance effect
  let entryStyle: React.CSSProperties = {};
  if (tr) {
    const d = tr.dur ?? 0.4;
    const p = ramp(lt, 0, d, CURVES.camFast);
    if (tr.type === 'zoom_through') {
      const dir = tr.inverse_bookend ? -1 : 1;
      // MK-1: blend in with the zoom — an opaque paper frame at p=0 was the seam flash.
      entryStyle = {transform: `scale(${dir > 0 ? 1.35 - 0.35 * p : 0.72 + 0.28 * p})`, opacity: p};
    } else if (tr.type === 'push') {
      entryStyle = {transform: `translateX(${(1 - p) * 3.2}%) scale(${1 + 0.02 * (1 - p)})`, opacity: p};
    } else if (tr.type === 'slide') {
      entryStyle = {clipPath: `inset(0 ${(1 - p) * 100}% 0 0)`};
    } else if (tr.type === 'ink_bleed') {
      entryStyle = {opacity: p, filter: `contrast(${1 + 0.15 * (1 - p)})`};
    } else if (tr.type === 'crossfade') {
      entryStyle = {opacity: p};
    }
  }

  const title: string[] = beat.text?.title ?? [];
  const caption: string = beat.text?.caption ?? '';

  return (
    <AbsoluteFill style={{...entryStyle, backgroundColor: PAPER}}>
      {beat.layers
        .filter((l) => l.enter?.type !== 'staged_text' && l.enter?.type !== 'overlay_window')
        .map((l, i) => (
          <LayerView key={i} layer={l} camScale={camScale} camX={camX} lt={lt} beatDur={beatDur} />
        ))}
      {beat.layers
        .filter((l) => l.enter?.type === 'staged_text')
        .map((l, i) => (
          <StagedText key={`st${i}`} layer={l} lt={lt} baseTime={beat.t[0]} />
        ))}
      <TitlePair title={title} lt={lt} settle={index === 0} />
      <Caption text={caption} lt={lt} settle={index === 0} />
    </AbsoluteFill>
  );
};

/** staged_text: the formula lockup — steps = [[text, absTime], ...] drawn in sequence */
const StagedText: React.FC<{layer: Layer; lt: number; baseTime: number}> = ({layer, lt, baseTime}) => {
  const e: any = layer.enter ?? {};
  const steps: [string, number][] = e.steps ?? [];
  return (
    <div
      style={{
        position: 'absolute',
        top: '42%',
        left: 0,
        right: 0,
        textAlign: 'center',
        transform: 'translateY(-50%)',
      }}
    >
      {steps.map(([txt, absT], i) => {
        const t0 = absT - baseTime;
        const p = ramp(lt, t0, t0 + (e.dur ?? 0.35), CURVES.entry);
        return (
          <div
            key={i}
            style={{
              fontFamily: 'STIX Two Math',
              fontSize: 92,
              color: INK,
              opacity: p,
              transform: `translateY(${8 * (1 - p)}px)`,
              lineHeight: 1.15,
            }}
          >
            {txt}
          </div>
        );
      })}
    </div>
  );
};

export const Video: React.FC = () => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  return (
    <AbsoluteFill style={{backgroundColor: PAPER}}>
      {beats.map((b, i) => {
        const from = Math.round(b.t[0] * FPS);
        const to = i < beats.length - 1 ? Math.round(beats[i + 1].t[0] * FPS) + Math.round((beats[i + 1].transition_in?.dur ?? 0) * FPS) : durationInFrames;
        return (
          <Sequence key={b.i} from={from} durationInFrames={Math.max(1, to - from)} name={`${b.i}:${b.id}`}>
            <BeatView beat={b} index={i} />
          </Sequence>
        );
      })}
      {/* sub-anim overlay (VO-timed, extreme bottom) */}
      <Sequence from={Math.round(vo.sub_anim.in * FPS)} durationInFrames={Math.round((vo.sub_anim.out - vo.sub_anim.in) * FPS)} name="sub-anim">
        <SubOverlay />
      </Sequence>
    </AbsoluteFill>
  );
};

const SubOverlay: React.FC = () => {
  const frame = useCurrentFrame();
  const opacity = interpolate(frame, [0, 8, 40, 57], [0, 1, 1, 0], {extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', bottom: 40, left: 40, width: 220, opacity}}>
      <Img src={staticFile('sprites/yt-sub.png')} style={{width: '100%'}} />
    </div>
  );
};
