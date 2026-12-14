# PRODUCTION DEPARTMENT — code & pipeline home
The functioning video-production system. Workflow law: `docs/WORKFLOWS.md` · status: `PRODUCTION-STATE.md` · gates: `PROJECT-GOVERNANCE.md` §5.

## Layout
```
engine/      owned studio engine code (migrated copies — originals preserved):
             reelforge.py 7.4 (spec renderer) · build_check.py (QC gate) · video-analysis/
             gen-spec.py 4.3 · pipeline.sh (canonical grade recipe)
             sprite-bake.py / cardify.py / blend-kit.py (asset pipelines)
             check_script.py / art_brief.py / keycheck.py / generate.py (doctrine tooling)
kits/        airplane-remotion-kit/ (Remotion data-driven beat engine: Video.tsx, motion.ts,
             tools/spec-tool.mjs, tools/draw-prims.py, motion-spec templates — code only)
pipelines/   end-to-end pipeline scripts per format (Short 9:16, long-form 16:9) — Stage 3+
templates/   production templates (reel spec skeletons, MANIFEST templates)
```

## How a video is built (short form, summary)
1. claim-sheet → 2. frozen script → 3. user VO + word timings → 4. full visual description → 5. assets (Asset Foundry) → 6. spec/scene build (reelforge spec JSON or Remotion composition) → 7. segmented deterministic render → 8. grade (saturation+vignette+unsharp+grain ONLY) + VO mux (pre-resampled 48k stereo, explicit -map, RMS-verify) → 9. build_check gate → 10. cover + Drive archive → 11. user approval.
Commands and proven recipes: `registry/tools.md` + `FAILURE-ARCHIVE/2026-12-14-known-failures.md`.

## Rules
- VO is user-recorded and passes through **untouched** (standing loudness waiver at QC).
- Only **Production Approved** engines/components (registry/engines.md) enter a delivered video.
- Blur = REJECTED (proven root causes and the cure live in the failure archive).
- Media artifacts go to Google Drive (manifest + ID), never into Git.
