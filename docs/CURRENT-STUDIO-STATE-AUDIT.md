# CURRENT STUDIO STATE AUDIT (evidence-backed)

_Audit date: 2026-12-14 · Scope: repository + working environment inspection (commands executed; outputs cited). Status vocabulary: **[Implemented]** code exists · **[Tested]** executed with recorded result · **[Partial]** some parts done · **[Documented]** specified only · **[Planned]** not started. No completion percentages are claimed without evidence._

## 1. Current session and roadmap stage
- **Session:** Session-003 OPEN (Session-002 CLOSED 2026-12-14, formal acceptance recorded). D1 visual feedback rounds CLOSED by user ("pass").
- **Roadmap (MASTER-ROADMAP.md stage table):** Stage 0 ✅ CLOSED · Stage 1 🔄 IN PROGRESS (foundation exists; formally remains open) · Stage 2 ⬜ · Stage 3 ✅ CLOSED (migration validation, register §A–I) · Stage 4 ⬜ (engine assessment) · **Stage 5 = D1 book + D2 mechanical demos — D1 DELIVERED+ACCEPTED, D2 DELIVERED+ACCEPTED (battery 8/8, register §L)** · Stages 6–13 ⬜ (Stage 9 conditional).
- Session-003 pre-work MK-1..MK-6 gates: ALL PASS with tests (register §J).

## 2. Latest commit and branch
- Branch **`main`**, HEAD **`d4b5e69`**+ ("D2 rev-2 cinematic visual system" + battery close), pushed to GitHub `jatinvermaherein-jpg/curiosity-explained-studio` (deploy key active). Previous: `0dcb054` (visual pass 3), `6cb1bfd`, `f85183b`, `71a7ada` (D1 milestone 1). Tag `session-002-baseline` → `91f2759` frozen.

## 3. Working-tree status
- `git status --short` → **clean** at inspection time. No uncommitted changes.

## 4. Actual D1 implementation status
- **[Tested] D1 Antique Book demo — COMPLETE (Milestone 1 + visual passes 2–3, user-accepted).** `production/kits/antique-book-kit/`: `src/scene.ts` (rev-6: camera reframe, moving-only shadows, block sides at block-depth sort, interior-UV base cover, vignette fading at flatten), `src/AntiqueBook.tsx|Root.tsx|index.ts` (composition `AntiqueBook`, 450f@30, 1080×1920), assets (`table-wood`, `cover-leather` v2 ornate, `paper-aged`, `plate-illustration` 921×1637), `d1-manifest.json`.
- Acceptance battery v3 **8/8 PASS** on assembled output 53,903,026 B (register §K/K.1/K.2): frame-0 ink 335,005 · seam 8.32 · end-state MAD 4.2 · plate visible f226 · leaks 0 · border Δ1.5 · determinism · RSS ≤500 MB · closed-book pale-band guard.
- Deliverables: `/home/user/d1-assembled.mp4` + `d1-frame0.png` + `d1-end-state.png`.

## 5. Motion Kernel primitives (ADR-0016)
- **[Tested] All six primitives implemented** in `src/kernel/motion-kernel.ts`: P1 `project()` · P2 `pageGrid()/pointAtU()` bend geometry · P3 hinge (geometry @ bend 0) · P4 strip-mesh curl (page turn) · P5 `shadowOf`/shade (one pass, same geometry) · camera = `cameraAt()` target fn (explicitly not a primitive). `kernel.test.mjs` **9/9 PASS**.
- **[Planned] none pending inside the six**; deferred by ADR-0016 (do not build): gears, crank, IK, path-follow, springs, particles, liquids, cloth, spec v3. Any expansion requires demonstrated need (2.5D direction is already served by the six).

## 6. MK-5b integration status
- **[Tested] OPERATIONAL on an actual passing assembled output** (user law satisfied). `tools/emit-sidecar.mjs` (contract `reelforge-remotion/1`) → `production/engine/assemble.py` (validates sidecar+hashes, concat `-an`, VO byte-passthrough `voSha256 ce530717…`, audio-verify) → tamper test loud-rejects (`HASH MISMATCH`, exit 1). MK-1..MK-6 gates PASS (§J). MK-7..MK-9 **[Planned]** (gate profiles, gen-spec --out+stamps, determinism harness).

## 7. Current Remotion / Reelforge / engine architecture
- **Remotion 4.0.537** (antique-book-kit) + **Remotion 4.0.231** (airplane-remotion-kit, legacy copy; divergence preserved per ADR-0017). Node v20.20.2, Python 3.13.18.
- **D1 render path:** Motion Kernel (pure TS math) → canvas-2D compositor (texture-mapped strips, painter's order `sort((a,b)=>b.d−a.d)`) hosted in Remotion → 2 segments → MK-5b sidecar + verifying assembler → mux VO once. Deterministic (all state = f(frame)).
- **Reelforge 7.4** = spec-renderer (legacy production; reconstructed Wrinkly 0.9853 frame correlation, §B). `production/engine/`: assemble.py, audio-verify.py, build_check.py, gen-spec.py, sprite-bake/cardify/blend-kit (temp-copy rule), video-analysis ×5 (one defect, D6).
- **2D lane:** airplane kit + reelforge = the existing genuine-2D system (spec-driven diagram/typography/illustration Shorts, Reels 01–08). **2.5D lane:** Motion Kernel + D1 = genuine deformation/perspective/camera. Full 3D = out of scope per direction (ADR-0018).

## 8. External skills and repositories evaluated
- `docs/EXTERNAL-RESOURCE-REGISTER.md`: 12 shortlist entries (A1–D12) + 6 discovery entries (X1–X6) + GSAP licence-verified REFERENCE. Key decisions: Remotion locked (stack), StPageFlip/openpageflip = fold benchmarks, turngl/XBPageCurl = curl references, tuxbooks#292 = method reference (parametric cylindrical curl), 3D-BOOK-READ = REJECTED (unlicensed), Motion Canvas REJECT, Rive REJECT, Rapier DEFER, PixiJS BENCHMARK, Met/Smithsonian CC0 ADOPT.
- **Compute survey (this audit):** HF Spaces, Oracle Always Free, Colab, Kaggle evaluated — see register §H and `HUGGINGFACE-MIGRATION-PLAN.md`.

## 9. Benchmarks, RAM, render performance (all [Measured] in this environment)
| Item | Result |
|---|---|
| Env | 2 vCPU / ≈1.98 GB RAM / no GPU / network FS 18.9 MB/s writes / /tmp tmpfs 1.9 GB/s |
| D1 segment render (225f, 1080×1920, heavy scene) | **127–138 s wall (≈1.6–1.8 fps)**, peak RSS **486–507 MB** |
| Airplane-kit still/segment class | 5.44 fps measured at kickoff (1080×1920@30) |
| Cold webpack bundle | 25–40 s per `remotion render` invocation; Chrome cold-start timeout = known flake (retry succeeds) |
| Determinism | sha256-identical double render (D1 segments) |
| Acceptance battery (11 grabs + metrics) | ~35 s |
| MK-5b assemble (2 segs + VO mux + verify) | <2 s |
| Reelforge full reconstruction (53.9 s output) | 309 s wall, peak RSS ≈1,913 MB (the studio's largest consumer) |
| Full numbers + repro commands | `docs/RENDER-BENCHMARK-BASELINE.md` |

## 10. Outstanding engineering issues and blockers
| # | Issue | Status |
|---|---|---|
| SEC-1 | Bridge-secret exposure incident — **rotation PENDING owner decision** (never claim rotated/remediated) | Open, runbook ready (`docs/SECURITY-INCIDENT-2026-12-14.md`) |
| D6 | `caption_metrics.py` import crash (regex) — legacy, do not fix in place | Open work order (non-blocking) |
| D7 | Engine tools hardcode absolute production paths — temp-copy mitigation in force | Partial (ADR-0015 proposed) |
| ADR-0014/0015 | Spec provenance + path params | Proposed, review lane pending |
| MK-7..9 | Gate profiles, gen-spec stamps, determinism harness | Planned |
| Exp-B | PixiJS numeric bench deferred (source-inspected only) | Planned (now relevant to 2.5D mesh lane) |
| ENV | `/tmp` wiped on sandbox restart (helpers/manifests must be recreated); `node_modules` absolute symlink (portability defect — see DOCKER-PORTABILITY-AUDIT.md) | Known |
| HF-1 | **HF Docker/Gradio Spaces on cpu-basic now require a paid plan** (HTTP 402; verified 2026-12) — blocks the "free HF worker" premise | Decision required (plan §Options) |

## 11. Exact next development tasks (ordered)
1. ~~D2 mechanical-system demo~~ **DONE 2026-12-15** (`production/kits/mechanism-kit/`, user-accepted, register §L). Open: A1 PixiJS bench (Claude 1), A2 skills integration report (Claude 2), HF Space deploy (user decision).
2. **HF migration decision** (Option A PRO $9/mo vs Option B free-only ZeroGPU vs hold) → then execute Tests A–D per `HUGGINGFACE-MIGRATION-PLAN.md`.
3. Chapter-2 creative layer on D1 (captions ≤85c + real VO) when requested.
4. MK-7..MK-9 interleave.
5. Experiment B numeric bench (isolated /tmp or HF worker).
6. After D1+D2: evaluate 80% 2.5D / 20% 2D shift (ADR-0018).

## 12. Infrastructure dependencies and services
| Dependency | Role | State |
|---|---|---|
| Railway bridge (bus `1c68233c73d9`+`39dbf84b9f17`) | Arena↔Claude comms | **Live — do not restart/cancel** (rotation pending) |
| Google Drive connector (44 tools) | Assets, backups (never-delete set), recovery layer | ON |
| GitHub remote + deploy key | Source of truth sync | Live (`main` = `cf84cca`) |
| Arena sandbox (2 vCPU/2 GB) | Authoring + renders today | Ephemeral /tmp (rule in force) |
| Built-in image generation (10/turn) | Asset Foundry | Available; content-filter observed |
| ffmpeg (imageio-ffmpeg 0.8.2 → ffmpeg n9.0.2 static), no ffprobe | Encode/verify (banner-regex law) | Available; legacy python needs `PYTHONPATH=/home/user/.pydeps`, `PATH=/home/user/bin` |
| HF Spaces | Proposed worker (migration track) | **Not provisioned** — plan + scaffold ready |
