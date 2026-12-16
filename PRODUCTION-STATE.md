# PRODUCTION STATE — Curiosity Explained (production department)
**Update after every production event.** Publishing = user only, manual, currently PAUSED (studio development; checkpoint-only).

## Pipeline status
| Stage | System | Status |
|---|---|---|
| Ideas → script → claim-sheet | doctrine engine (`docs/doctrine/`) + `production/engine/check_script.py` | [Verified] working |
| User VO + breakdown (word timings) | faster-whisper 1.2.1 (proven f32le-16k-numpy pattern) | [Verified] working |
| Visual description → assets | binding doc law + image generation + keying pipelines (`production/engine/`) | [Verified] working |
| Build (spec → render) | reelforge 7.4 (spec JSON + VO-as-clock) / Remotion kit (`production/kits/`) | [Verified] working |
| Grade + mux + gate | FFmpeg grade recipe (sat+vignette+unsharp+grain ONLY) + `build_check.py` (11 hard / 7 soft) | [Verified] working |
| Cover + delivery + archive | Drive Reel Packs (private), MANIFEST zips | [Verified] working |
| Publishing | YouTube Studio, manual by user | PAUSED during development |

## Reel archive (cite by NAME + ID)
| Reel | Drive ID | Notes |
|---|---|---|
| Reel 08 "Ungliyan kyun sikdeti hain?" FINAL | `1x5jCoBRfnFlUBL-wMPpnQfglG7xksttP` | user-passed 2026-12-14 · 74,096,464 B · gate 16p/0w/1f (loudness waiver) · AAC MD5 92916370558415019d41807d0c9a3de5 = VO untouched |
| Reel 07 Mary Celeste long-form pack | `18Ro1Amc7Jk7axug3MINXF2RYiFPY1use` | READY-FOR-VO (queue: after WW1) |
| Reel 06 Flamingo | (see `memory/legacy/` + Drive Reel Packs) | FINAL · VO swap-law asset `12cpzyFI_ApM6Pe3QUq8CAvD3840X8DoE` = FLAMINGO VO only |
| Reel 05 Aeroplane | reelpack `1pNvqDB9UR45SjESnYBRPuOG7ToxWiRao` | FINAL · T3 kit built from it |
| Reel 04 Fridge | (`tmpl/fridge/fridge-heat/`) | new-era template build |
| Reels 01–03 + old era (Circle, Wombat, Recorded voice, Microwave, Mona Lisa, Octopus) | Drive | history; MOTION.md baseline reels |

## In flight / next production work
- **WW1 long-form v2.4** (script frozen in legacy `productions/ww1-start/`): claim-verdict merge → `claim-sheet-longform-v2.csv` → script review (8:30–9:00 pacing) → user VO. Long-form pipeline components = Stage 10.
- **T3 Remotion kit** shipped (kit `1Lg6MIRfGMvFnK7lCXXnrZ93AGbfXnZcn` · demo `1azTrUfEwff8JfYcLDc9K39IQgcAbJKAV`); Claude motion review **RECEIVED** (`docs/reports/REMOTION-KIT-V1-MOTION-REVIEW.md`, answers bus `1c68233c73d9`).
- Next NEW video in the new system = Stage 8 (after Motion Kernel release v1).

## Binding production laws (pointers)
VO = user-recorded ONLY (never synthesized/resampled/loudnormed) · claim-sheet before VO · frozen scripts · full visual description before generation · style/caption/motion/BORE/humour laws in `docs/doctrine/` · QC gate before delivery · quality law ("no bad video") · BLUR = REJECTED · Shorts <60s law · comment CTA hand-tagged · cite by NAME + ID.

## Production events log
- 2026-12-14 · Reel 08 FINAL shipped & approved. Studio kickoff: production pauses (checkpoint-only).
- (full history: `memory/legacy/MEMORY-2026-12-06-to-14.md`)

## Future operating model (approved 2026-12-16 — NOT YET ACTIVE)
After initial studio acceptance a separate YouTube Production Agent (new conversation) will operate this pipeline from tagged stable releases only (`docs/FUTURE-ORGANISATIONAL-TRANSITION.md`). It never uses experimental Animation Lab code. Publishing remains owner-only in all scenarios. Release system: `docs/RELEASE-MANAGEMENT.md`; current version `pre-1.0.0` (no releases yet).
