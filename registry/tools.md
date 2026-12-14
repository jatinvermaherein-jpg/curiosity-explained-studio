# TOOL REGISTRY — owned studio tools
All paths relative to repo after migration (legacy originals preserved). Status per provenance labels.

| Tool | What it does | Repo path | Legacy path | Deps | Status |
|---|---|---|---|---|---|
| reelforge.py 7.4 | spec-driven video builder (JSON spec + VO-as-clock, transitions, staged swaps) | `production/engine/reelforge.py` | hinglish-channel-pack-v2/tools/ | python, ffmpeg | [Verified] (Reels 01–08) |
| build_check.py | QC gate: 11 hard / 7 soft checks (res, fps, loudness, holds, motion runs, bitrate, sharpness…) | `production/engine/build_check.py` | same | python, ffmpeg | [Verified] |
| video-analysis/ | motion/caption/scene analyzers (6 modules) | `production/engine/video-analysis/` | hinglish-channel-pack-v2/video-analysis/ | python, cv2 | [Verified] |
| gen-spec.py 4.3 | wrinkly-fingers build-spec generator (combined-2.5D choreography law encoded) | `production/engine/gen-spec.py` | productions/wrinkly-fingers/ | python | [Verified] |
| pipeline.sh | canonical grade+mux recipe (sat+vignette+unsharp+grain; crf20/16M; VO proof via AAC MD5) | `production/engine/pipeline.sh` | productions/wrinkly-fingers/ | ffmpeg | [Verified] |
| sprite-bake.py / cardify.py / blend-kit.py | white-key alpha, staged-swap cards, sub-anim blending | `production/engine/` | productions/wrinkly-fingers/ | PIL | [Verified] |
| check_script.py / art_brief.py / keycheck.py / generate.py | script lint, asset contracts, key pre-flight, concept engine | `production/engine/` | CONTENT-SEA/ | python | [Verified] |
| spec-tool.mjs | motion-spec validator/emitter (0-error gate, drop-in slots) | `production/kits/airplane-remotion-kit/tools/` | productions/airplane-remotion-kit/tools/ | node | [Verified] |
| draw-prims.py | paper-cut primitive sprite generator | same | same | PIL | [Verified] |
| Remotion kit (Video.tsx, motion.ts) | data-driven beat engine (camera rigs, depth parallax, enters, transitions) | `production/kits/airplane-remotion-kit/src/` | productions/airplane-remotion-kit/src/ | remotion 4 | [Verified] (2,133-frame render) |
| environment_doctor.py | validates execution environment; emits capability labels | `tools/` | — (new) | python stdlib | [Verified] runs |
| smoke_test.py | non-destructive structure + doctor tests | `tests/` | — (new) | python stdlib | [Verified] runs |

## Proven workflow recipes (from `FAILURE-ARCHIVE/2026-12-14-known-failures.md`)
VO mux = pre-resample wav→48k stereo THEN mux with explicit `-map 0:v:0 -map 1:a:0` + `-t` + `+faststart`; ALWAYS RMS-verify decoded audio. Concat = absolute paths in the list file. Remotion plates = `backgroundImage:url()` + hidden `<Img>` gate (compositor drop bug). Long renders = foreground, segmented (`--frames=a-b`). Purge zombie render processes by PID (never `pkill -f` with the pattern in the same command line).
