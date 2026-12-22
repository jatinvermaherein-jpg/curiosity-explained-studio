# VALIDATION REGISTER — Session 002 (2026-12-14)

_Discrepancy + measurement register for the migration validation gate. Rule: discrepancies are RECORDED here, never silently corrected. Every claim carries a provenance label. "Runtime-validated" = the code was executed and its outputs checked; "source-inspected" = code was read only._

## A. Source integrity

| # | Check | Result | Label |
|---|-------|--------|-------|
| A1 | SHA-256 migrated vs originals (22 pairs: engine ×13 incl. video-analysis ×5, kit src ×2, spec-tool, draw-prims, motion-spec, STRUCTURE.md) | **22/22 byte-identical** | [Verified] |
| A2 | Doctrine docs: repo `docs/doctrine/` vs authoritative `hinglish-channel-pack-v2/CONTENT-SEA/` | **31/31 identical**; 85-char caption law, VO law, publishing law present in repo copies | [Verified] |
| A3 | Wrinkly-fingers top-level files (build-spec.json, gen-spec.py, pipeline.sh, sprite-bake.py, cardify.py, blend-kit.py, claim-sheet.csv, MANIFEST.md, VISUAL-DESCRIPTION.md, script.txt, vo-words.json) | present and byte-identical to Drive source-zip contents (re-extracted 2026-12-14) | [Verified] |
| A4 | `productions/wrinkly-fingers/qc/`, `qc2/`, `qc3/`, `qc4/` local QC-still sets | **LOST** — see I1. Not present in any of the three Drive backup zips. Rebuildable by frame extraction from FINAL (method demonstrated). | [Verified loss] |
| A5 | Sibling productions untouched by I1: airplane-remotion-kit 7,677 files · reference 2,502 · ww1-start 22 · compute-manager 1 | intact | [Verified] |

## B. Engine runtime validation (compilation ≠ validation — all rows below were EXECUTED)

| Engine | Test | Result | Label |
|--------|------|--------|-------|
| reelforge 7.4.0 | Full 53.9 s Wrinkly reconstruction render from shipped build-spec.json + restored artwork/plates + staged fonts | exit 0, 309 s wall, 31,641,746 B mp4 | [Measured] |
| reelforge RAM | /proc sampler, 614 samples | **peak ≈ 1,913 MB of 1,982 MB (68 MB headroom)** — the largest measured consumer in the studio; multi-pass governor justified | [Measured] |
| build_check | Gate run on reconstruction | **16 pass · 0 warn · 1 fail (loudness −21.9 LUFS = standing VO waiver)** — matches shipped gate record 16p/0w/1f exactly | [Measured] |
| build_check sharpness | ungraded recon | 1686 (shipped graded final recorded 1569 — same class) | [Measured] |
| Canonical grade | pipeline v4.2 recipe re-applied to recon (`eq=saturation=1.07,vignette=0.6545,unsharp=5:5:0.7,noise=alls=3.5:allf=t`, crf 20) | exit 0, 71,507,674 B vs shipped FINAL 74,096,464 B | [Measured] |
| Frame comparison | 5 timestamps (8/20/34.5/45/50 s) graded-recon vs shipped FINAL, gray-plane | **mean correlation 0.9853**, MAE 2.6–4.2/255. Byte-exactness impossible across encode generations; equivalence established at frame level | [Measured] |
| Audio integrity | AAC MD5: recon == FINAL == wrinkle-short-v4 = `e0cf63e6c26cf0838dae48d72c09457d` | **reconstruction audio byte-identical to both shipped archives** | [Measured] |
| vo.wav | sha256 pre/post render `ce5307173fd71e789…` unchanged; 24 kHz mono, 53.9 s, RMS 2581, PEAK 25387 | user VO untouched, healthy | [Measured] |
| Remotion 4.0.231 | `npx remotion still src/index.ts AeroplaneKit --frame=300` from MIGRATED sources (Root/Video/motion) + spec-tool-generated assets-manifest + public/ + fonts | exit 0, 4.86 MB still; visual check = correct on-style frame (1954 jet-age beat, caption ≤85c) | [Measured] |
| sprite-bake.py | temp-copy with redirected paths, on restored artwork | exit 0 (BAKE DONE) | [Measured] |
| sprite-bake determinism | 38 regenerated SP-*.png vs shipped | **38/38 byte-identical** | [Measured] |
| cardify.py | temp-copy run | exit 0 (CARDIFY DONE) | [Measured] |
| blend-kit.py | temp-copy run | exit 0 (props copied, elara pinned) | [Measured] |
| gen-spec.py | CLI regen run | runs; output differs from shipped spec — see D1 | [Measured] |
| spec-tool.mjs | bare run in kit root with motion-spec.json + vo-words.json present | **0 errors, 0 warnings** (19 beats/2133 frames/173 VO words) | [Measured] |
| check_script.py / art_brief.py / keycheck.py | CLI smoke (昨日 engine battery) | OK (keycheck silent-OK) | [Measured, Session-002 battery] |
| draw-prims.py | sprite generation | OK | [Measured, Session-002 battery] |
| video-analysis ×5 | import + module init | deep_motion/motion_norm/art_motion/vo_align OK; **caption_metrics.py crashes at import** (regex AttributeError) — see D6 | [Measured] |
| FFmpeg (bin/ffmpeg 8.1.1 + imageio-ffmpeg 3.1.2 via PYTHONPATH=/home/user/.pydeps) | decode/encode/md5 used throughout | OK; imageio-ffmpeg NOT on default sys.path — see D5 | [Measured] |

## C. Reconstruction verdict

**Wrinkly Fingers production reconstructed end-to-end from the migrated engine + Drive-restored assets**, reproducing the shipped QC gate result exactly (16/0/1), audio byte-identical, frames correlated 0.985 vs the shipped FINAL within encode-generation noise, and the legacy sprite pipeline byte-deterministic. Original output artifacts were never modified (read-only comparison). Reconstruction stage lived entirely in `/tmp/wrinkly-recon` (dies with sandbox; rebuild steps in HANDOFFS/2026-12-14-SESSION-002).

## D. Discrepancy register (recorded, not silently corrected)

| # | Discrepancy | Evidence | Disposition |
|---|-------------|----------|-------------|
| D1 | `gen-spec.py` regen output ≠ shipped `build-spec.json` (element counts 3v4/2v3/1v3; depth 0.22-canonical vs varied; sway/rot keys only in shipped; timing 0.3/0.35 vs 0.4; regen sha 6bc7f144… vs shipped 4da925d1…) | [Measured] json-walk, ~150 content diffs | Post-ship edits to generator expected; **shipped spec is the canonical production record**. Proposed ADR-0014: specs carry generator version + input hash. No files changed. |
| D2 | **CORRECTED 2026-12-14 (user decision "correct with backup").** Root cause revised: `92916370558415019d41807d0c9a3de5` lives in MEMORY-era records, NOT the current MANIFEST; it matches no hash of shipped v4.2/v4.3 audio under 4 methods (decoded-PCM `e0cf63e6…`, extracted-AAC `9f307283…`, raw-packets `e09d8faa…`, wav `efc1585f…`) [Measured]. v4.2 ≡ v4.3 audio identical (stream-copy law re-proven). `9291…` = earlier-build/method-era hash; memory clarified append-only. |
| D3 | **CORRECTED 2026-12-14.** Current MANIFEST said 73.8MB for the SUPERSEDED v4.2 (the 12,656,751 B figure exists in no current artifact = older smaller-variant record). MANIFEST.md updated: DELIVERABLE line now = Reel 08 FINAL `1x5jCoBRfnFlUBL-wMPpnQfglG7xksttP` (74,096,464 B) + ERRATA preserves the original line; backup `MANIFEST.md.orig-2026-12-14`. |
| D4 | Migrated kit incomplete as standalone runnable project: registry inventory listed `src/index.ts` + `src/Root.tsx` but they were ABSENT; `package.json`, `tsconfig.json`, `vo-words.json` also absent (spec-tool needs vo-words.json; Video.tsx imports assets-manifest.json which spec-tool generates) | [Verified] ls + failed spec-tool/still runs | **Logged fix applied 2026-12-14**: copied missing files from legacy kit into `production/kits/airplane-remotion-kit/` (commit accompanies this register); inventory corrected. node_modules + package-lock intentionally stay in legacy kit. |
| D5 | Legacy python tools fail on default python3 (`import imageio_ffmpeg`); require `PYTHONPATH=/home/user/.pydeps` (+ `PATH=/home/user/bin` for bin/ffmpeg) | [Measured] | Recorded; ONBOARDING note amended (non-legal edit). Registry dependency profile documents it. |
| D6 | `production/engine/video-analysis/caption_metrics.py` crashes at import (regex AttributeError) | [Measured] | Source-inspected defect in legacy tool; DO NOT "fix" legacy pipeline — candidate work order for engineering lane. |
| D7 | Engine tools hardcode absolute production paths (`A=…/productions/wrinkly-fingers/artwork`) — unmodified runs WRITE INTO THE LIVE PRODUCTION | [Verified] source | Sprite/cardify/blend run only via temp copies. Proposed ADR-0015: path parameters/CLI args in engine tools. |
| D8 | `spec-tool.mjs` requires kit-root context (motion-spec.json + vo-words.json in parent of tools/) — bare invocation from elsewhere crashes | [Measured] | Usage contract documented; not a defect per se. |
| D9 | Bridge bus 502 "Application failed to respond" ×5 over ~1 h (initially misdiagnosed as Railway cold-wake) | [Measured] curl + Railway logs (user-supplied) | **ROOT CAUSE FOUND: payload schema bug, NOT infrastructure.** Server `/app/server.py` do_POST requires `{from, to, subject, body}`; my payload omitted `from`/`to` → `KeyError: 'from'` → handler died before writing a response → proxy surfaced it as 502. Corrected post (from=arena, to=claude/claude-b) returned HTTP 200 (msg IDs 8df08c83e1f1, ac2cfd94abd2). **Lesson: a 502 from a healthy app can be an unhandled exception; check server logs before assuming cold-start.** |

## E. Incident report — local data loss + restoration (2026-12-14)

**What happened.** All subdirectory contents of `productions/wrinkly-fingers/` (artwork/, plates/, shared/, qc/, qc2/, qc3/, qc4/) were deleted at ≈11:07 UTC; top-level files survived. Forensic chain: contents verified present at Session-001 migration (2026-12-13) → a google_drive connector **archive_file tool call targeting `/home/user/productions` failed** (reported "did not alter the visible workspace state" — that report was WRONG) → the very next engine probe found the dirs empty ("fail w/o layout"). No local command in the session issued deletions under productions/. The archive tool is the prime suspect (only actor that explains qc/ dirs being emptied).

**Restoration (completed).** From Drive backup zips (MANIFEST-designated source of truth): wrinkly-artwork.zip → artwork/ (72 files) + shared/; wrinkly-plates.zip → plates/ (14 files); wrinkly-sources.zip → top-level source set re-verified. Restored bytes verified against zips. **Loss bounded to** the qc/qc2/qc3/qc4 local still sets (not in any zip); rebuildable by frame extraction from FINAL (demonstrated) — top-level qc-*.jpg + qc5-sheet.jpg survive.

**Rules derived (binding):** (1) never invoke connector archiving tools on local directories; (2) never-delete set must live on Drive zips as the recovery layer (this saved everything); (3) before any future deletion-risk operation on originals, snapshot hashes first.

## H. Discrepancy reconciliation (2026-12-14, post-acceptance — no successful tests rerun)

| # | Disposition | Action taken / owner |
|---|-------------|----------------------|
| D1 | **RECONCILED (documented decision)** | Shipped build-spec.json = canonical production record; regen drift = post-ship generator edits. Proposed ADR-0014 (specs carry generator version + input hash) → Claude-1 review lane to comment. No files changed. |
| D2 | **RECONCILED (explained) / correction pending user OK** | Manifest MD5 matches no current artifact; chain of custody = byte-identical audio across archives + recon (`e0cf63e6…`). Correcting the original MANIFEST touches the original production → user decision queued. |
| D3 | **RECONCILED (explained) / correction pending user OK** | Deliverable size drift = file replaced on Drive post-manifest. Same user-decision queue as D2. |
| D4 | **RESOLVED** | Missing kit companions copied from legacy kit (commit 5981a87); spec-tool + Remotion still then ran clean. Registry inventory corrected. |
| D5 | **RESOLVED** | Documented: ONBOARDING §7b + registry dependency profiles (`PYTHONPATH=/home/user/.pydeps`, `PATH=/home/user/bin:$PATH`). |
| D6 | **OPEN — work order (engine lane)** | caption_metrics.py import crash (regex AttributeError). Legacy pipeline must not be modified to force a pass; candidate studio-engine fix copy post-review. Not blocking any gate. |
| D7 | **PARTIAL — mitigated** | Interim rule enforced (temp copies with redirected paths only — rule in ONBOARDING §7b + FAILURE-ARCHIVE). Proposed ADR-0015 (path parameters) → Claude-1 review lane to comment. |
| D8 | **RESOLVED** | spec-tool usage contract documented (kit-root context; generates assets-manifest.json + frame-ranges.json). |
| D9 | **RESOLVED** | Root cause = my payload schema (missing `from`/`to`), verified against server logs; infra healthy. Corrected posts delivered (200 OK). Lesson logged in FAILURE-ARCHIVE. |
| §E incident | **REMEDIATION STAGED** | Artifacts restored + verified; qc/* still sets = bounded loss (rebuildable). Connector-archive-on-local-dirs ban in force. |

**Security remediation (parallel track, user order item 5):** bridge-secret exposure incident + rotation runbook = `docs/SECURITY-INCIDENT-2026-12-14.md`. New secret staged file-held; flip requires a ~30 s service restart → user-executed, scheduled outside sessions.

## F. Gate status

| Gate | Status |
|------|--------|
| Originals preserved (top-level + sibling productions) | ✅ [Verified] |
| Integrity checked | ✅ 22/22 + 31/31 [Verified] |
| Engines passed actual runtime tests | ✅ [Measured] — rows in §B |
| Production segment reconstructed + QC gates + comparison | ✅ full 53.9 s reconstructed; gate 16/0/1 reproduced; audio byte-identical; frames corr 0.985 [Measured] |
| Doctrines reconciled | ✅ 31/31 + laws present [Verified] |
| Discrepancies registered | ✅ D1–D9 + Incident E |
| Both Claude reviews recorded | 🔄 IN PROGRESS — assignments delivered + **ACKs RECEIVED** (lane 1 ACK `cef04f425b29`, lane 2 ACK `e21e6c0ed32b`); lane 1 materials re-delivered as 24 bus text messages (`MATERIALS:` stream, done marker `1c1f0245a6f9`) after its connector couldn't pull the zip `1WbQWVe25AUaZ_7whB7-toNb7qyAbbpba`. Reports pending. Security remediation staged (`docs/SECURITY-INCIDENT-2026-12-14.md`). |

## G. Measurement appendix

- Host: Debian 13, 2 vCPU, 1,982 MB RAM, no swap, /tmp 992 MB, Python 3.13.18 (BENCHMARK-ARCHIVE baseline).
- Render: reelforge wall 309 s ≈ 5.2 fps for 1,617 frames @1080×1920 (budget: ~260 frames/300 s sequential ≈ 0.87 fps/M-pass conservative → full Shorts ≈ 8 min/m-pass at this class).
- RAM classes [Measured unless noted]: reelforge ≈ 1.9 GB · Remotion 1080×1920 peak ≈ 1.16 GB (T3 bench) · image-gen peak 472 MB · Skia/cinematic ≈ 800 MB–1.4 GB [E] · anidoodle+Chrome ≈ 600 MB–1.2 GB [E] · SwiftShader glTF ≤1.3 GB [E] · Blender Cycles CPU 700 MB–1.2 GB [E].
- /tmp sequential ≈ 1.9 GB/s; network FS 18.9 MB/s (T3-era bench).


## I. Critical-findings triage from the two reviews (2026-12-14) — RECONCILED

Reports: `docs/reports/SESSION-002-CLAUDE-1-ARCHITECTURE-REVIEW.md` (21 findings) · `docs/reports/SESSION-002-CLAUDE-2-SKILL-AUDIT.md` · bonus `docs/reports/REMOTION-KIT-V1-MOTION-REVIEW.md` (answers bus 1c68233c73d9). Lane-1 verdict: "foundation docs good; Remotion kit + validator NOT fit to carry the Motion Kernel yet — fix items 1-4 before D1."

### Blockers before D1 (work orders MK-1..MK-9; Session-003 pre-work)
| # | Finding (source) | Disposition |
|---|---|---|
| MK-1 | L1-A1: frame 0 renders blank paper (fade 0 still ramps 0.15 s; title/caption not settled) + seam flash on zoom_through/push | MUST FIX before D1 (thumbnail law). Owner: Arena, Session-003 pre-work |
| MK-2 | L1-A2: spec-tool validates almost nothing (accepts transition "nonsense", bounce_elastic, barrel_roll; 9 missing assets pass) | MUST FIX: validator hardening + negative tests before D1 |
| MK-3 | L1-A3: spec declares 15+ motion fields the renderer never reads | MUST FIX: implement-or-delete list agreed before D1 (no ghost grammar) |
| MK-4 | L1-A4: silent degradation (missing sprite renders nothing; generic plates; swallowed font errors) | MUST FIX: fail loudly, `--allow-placeholders` opt-in (align with reelforge SpecError) |
| MK-5 | L1-B7: NO reelforge↔Remotion integration contract ("assembler" has no written contract) | MUST FIX: write segment-handoff contract (Remotion silent segments + sidecar; one mux of untouched VO) before D1 |
| MK-6 | L1-B9: reelforge audio_mix not VO-untouched (mono downmix, requantise, loudnorm default ON) | Queue: loudnorm opt-in + WAV passthrough when no foley. Note: register §B audio claims = reproducibility + cross-archive identity, re-scoped accordingly |
| MK-7 | L1-B11: pipeline.sh discards build_check exit code, calls LEGACY engine paths, build_check hard-1080×1920 | Queue: gate honouring + profiles (short/long) before Stage 10 |
| MK-8 | L1-E19: gen-spec writes build-spec.json in-place (can overwrite canonical) | Queue: `--out` + version/input-hash stamps (ties to ADR-0014) |
| MK-9 | L1-E21 + fix-order-8: determinism harness (double-render + shard-split frame hashes; lockfile + font hashes) | Queue: cheapest next proof after MK-1..5 |

### Doc/registry sync (done today, this commit)
- L1-C12: registry engines labelled "Production Approved" without governance §5 approvals → rows relabelled "legacy in service, not gate-certified; approval ADR pending" (user decision at Stage 4).
- L1-C13: CURRENT_STATE.md + MASTER-ROADMAP stage 3 synced to validated status; dependency pin corrected (imageio-ffmpeg 3.1.2 [Measured], was 0.8.2).
- L1-D16: three conflicting D1 scopes → settled in **ADR-0016** (user's ordered list + L1-D17 minimal design).
- L1-E20: external inputs now inventoried in `docs/EXTERNAL-INPUTS.md`.

### Lane-2 dispositions (skill & dependency audit)
- **Licence blockers:** lemo-opuscar docs/prompts = CC BY-NC → read-only reference; NEVER into parts registry; verbatim adoption = user commercial-licence decision. `rawgithubusercontent.com` lookalike host (get_fonts.py, curl|bash install) = BAN until upstream-confirmed; use local hash-checked fonts. [Both VERIFIED in source]
- **REJECT list (recorded in registry):** algorithmic-art (vapourware [Verified]), stick-scene (aesthetic), anatomy-as-pipeline (publish.mjs force-push + wrong look), cinematic mix_soundtrack/build_narration on VO (VO law), huashu voice-clone (cloud+creds), any TTS narration, huashu reference_films (unlicensed), lemo Clawd/Edge-TTS assets, named-look recipes (character law).
- **INTEGRATE candidates (Stage 4, conditions in report):** huashu film_gate/subzone_gate (retention + caption-zone QC), anidoodle motionscan/deadair (complement seam-gate), cinematic make_map/fetch_commons (WW1 atlas plates, licence-tracked), poster-frame idea (port to reelforge), camera model as design reference. All [Proposed]; installs need user OK.

## J. SESSION-003 ENGINEERING PRE-WORK EVIDENCE (2026-12-14)

**Gate rule:** D1 Antique Book starts ONLY after MK-1..MK-5 pass their tests. Status per work order:

| MK | Scope | Evidence | Verdict |
|----|-------|----------|---------|
| MK-1 | Frame-0 correctness + seam flash | Video.tsx fixes (parked fade-0 ⇒ settled; beat-0 TitlePair/Caption `settle`; zoom_through/push `opacity: p`). Renders /tmp/kit-recon t0/t99/t100/t300 + pixel stats: frame-0 title-region 24,219 dark px + caption 62,772 (was 0 = blank); seam ink ratio 1.000 (was paper flash). tools/motion-laws.test.mjs | **PASS** |
| MK-2 | Strict spec validation | spec-tool.mjs rewritten: closed transition/enter/camera/beat/layer/text key sets, real newline split, caption ≤85c/2 lines, fam arrange law. tools/spec-negative-test.mjs 8/8 bad specs rejected + pristine clean | **PASS** |
| MK-3 | Delete ghost grammar | 94 ghost keys + 2 `dir` deleted from motion-spec.json; validator now REJECTS them (negative tests). ADR-0017 | **PASS** |
| MK-4 | Loud missing assets/fonts | Missing asset = throw (opt-out `meta.allowPlaceholders`); missing fonts = ERROR + loud font-load logging; overscan law enforced as ERROR | **PASS** |
| MK-5 | Reelforge–Remotion contract | docs/REELFORGE-REMOTION-CONTRACT.md v1 (segment/sidecar/assembler duties/parity rules/fail-loud). Sidecar emitter + verifying assembler = MK-5b with D1 build-out | **PASS (contract)** |
| MK-6 | VO preservation + verification | reelforge audio_mix byte-identical passthrough w/o foley (test: sha256 match), channels preserved, loudnorm opt-IN (default False; --no-loudnorm legacy no-op). production/engine/audio-verify.py (passthrough + stream-copy + fidelity). Recon pair: stream-copy law PASS (e0cf63e6…) | **PASS** |
| MK-1..MK-6 combined | parallax depth direction | motion-laws.test.mjs 9/9: FG |layerX| > plate, monotonic depth, frame-referenced sprite transform, fade-0 settled, overscan reserves ≥ repaired beats | **PASS** |

**Motion review A2 (sprite parallax inverted)** = fixed (frame-referenced AbsoluteFill wrapper); proof = motion-laws 9/9 + rule cited in ADR-0017.6. **T3 spec repairs** (beats 2/13 camera, ghost keys) = the review's computed defects; T3 spec is legacy-in-service and now validates CLEAN (0 errors) under the honest grammar.

D1 remains **NOT STARTED** until this gate is formally accepted.

## K. D1 ANTIQUE BOOK — ACCEPTANCE EVIDENCE (2026-12-14)

**Deliverable:** `production/kits/antique-book-kit/` (isolated module; Motion Kernel TS + Remotion + canvas-2D compositor). Assembled output: d1-assembled.mp4 (48,429,624 B, 450f@30, 1080×1920).

| # | Requirement | Evidence | Verdict |
|---|-------------|----------|---------|
| 1 | Actual page deformation/turning | strip-mesh curl (P4): curl spread 1.507 rad mid-turn, angles monotonic (kernel.test 9/9); flat rotation/crossfade structurally impossible (geometry module only path) | **PASS [Measured]** |
| 2 | Hinge/pivot correctness | P3: bend 0 + turn 0/1 = rigid rotation about spine within 1e-9 (tests) | **PASS [Measured]** |
| 3 | Continuous camera | cameraAt keys: max per-frame Δpos 0.0119 (test); up-vector roll interpolated (fix applied) | **PASS [Measured]** |
| 4 | Perspective consistency | single project() for vertices+shadows (P1); near-plane-clipped mapping; horizon sanity test | **PASS [Code+Measured]** |
| 5 | Natural shadows/occlusion | silhouette shadow polygons on same geometry (P5), painter's order by meanDepth; shadow-comb artifact fixed | **PASS [Visual+Code]** |
| 6 | No clipping/plate-edge leaks | ring-std test across 7 sampled pre-flatten frames: 0 leaks; end-frame border = illustration bg (Δ1.5) | **PASS [Measured]** |
| 7 | Continuous transition into illustration | end-state frame 449 vs plate asset MAD **4.2** ≤ 28 (upright — end-camera up (0,0,-1) fix) | **PASS [Measured]** |
| 8 | Deterministic rendering | double render frames 100-139: sha256 identical (file + extracted frame) | **PASS [Measured]** |
| 9 | Frame-zero thumbnail | frame 0 hero ink px 334,928 in book region (book closed, leather cover) | **PASS [Measured]** |
| 10 | Stable memory | peak RSS 500/502/507 MB across 3 full-segment renders (< 1.9 GB) | **PASS [Measured]** |

**MK-5b (integration path) — assembled output PASSED its tests (integration = operational):** sidecar validated (2 seg, 450f, hashes/ranges/formats) · concat stream-copy + silent-track normalization · VO passthrough byte-identical + sidecar voSha256 match · duration 53.90s preserved · fidelity RMS 2579/2581, PEAK 25389/25387 through single AAC encode · **tamper negative test: HASH MISMATCH loud reject (exit 1)**. Tools: `tools/emit-sidecar.mjs`, `production/engine/assemble.py`, `production/engine/audio-verify.py` (base-silence semantics fixed).

**Experiments status (honest labelling):** A (custom Remotion page deformation) = IMPLEMENTED + MEASURED (above) = **adopted path**. B (PixiJS mesh) = source-inspected (MeshPlane-class vertex curl; WebGL determinism = non-portable across GPUs vs our pure-math output; adds GPU dependency to CPU pipeline) — **numeric bench DEFERRED** (Stage 2, isolated). C (StPageFlip) = source-inspected via successor (X1 pixel-parity tests): rigid 2-triangle fold, DOM-only, cannot satisfy "page must deform" — **REFERENCE/UX benchmark only**. GSAP = orchestration candidate, proprietary licence verified — REFERENCE ONLY. Rapier = DEFERRED per order (D1 needs no mechanics).

D1 fixes recorded (all in kit git history): draw-order depth fudges removed; plate geometry now sliced from ONE deformation law (pointAtU); shadow silhouette (no comb); near-plane-clipped texture mapping (table renders at all camera positions); yBase stack offsets fade with flatten (exact end-state fill); end-camera up (0,0,-1) (illustration upright); plate asset margin-cropped + 9:16 padded.

### §K.1 — VISUAL PASS 2 (2026-12-14, user review: "cover continuity and visual bugs, starting 4-5s")
Frame-by-frame sweep 0-185 (consecutive MAD mean 5.02, max 9.79 = no pops) + frame audits found and fixed:
1. **Ghost shadow bands** on the table from flat hidden sheets → silhouette shadows now only cast by MOVING sheets (contact shadow handles rest).
2. **Doubled gold border ("cover continuity")** = base cover's ornament parallaxing through the front cover → base cover now smaller (0.89×1.19) with plain-leather interior UV.
3. **Flat card look** → real book body: page-block sides (fore-edge/tail = procedural page-striation texture; spine = leather), real thickness at the hero angle.
4. **Cover pop-out at f232** (visibility gate) → removed; open cover stays in scene (continuity through the whole opening).
5. Cover texture upgraded (ornate blind-stamped panel + filigree tooling); opening camera reframed (book centered/larger); subtle compositor vignette (fades out during flatten to preserve end-state pixel-match).
Battery v2 on the reassembled output (53,408,608 B): thumbnail PASS · seam 8.23 PASS · end-state MAD **4.2** PASS · plate-visible f226 (std 55) PASS · leaks 0 PASS · determinism PASS · RSS ≤497 MB PASS. All fixes evidenced in kit git history.

### §K.2 — VISUAL PASS 3 (2026-12-14, user review: "the first page error is there")
Frame-by-frame audit of frames 0–150 + zoom crops + numeric projection forensics identified the bug: the **page-block side quads (fore-edge + tail) painted OVER the cover's face** — the pale slab across the book's bottom edge that reads as "a page slipped out". Root cause: per-item sort uses centroid depth; the side faces' centroids are nearer than the cover sheet's centroid, so the descending depth sort drew them last — although sightline math shows the cover's face physically occludes them at the closed-book camera angles. Fixes:
1. **Layering (geometry-correct):** side quads now sort at the page block's footprint depth (they are faces OF the block), so any cover over the block occludes them.
2. **Texture axes:** fore/spine quads reordered so texture-x runs along the edge → page striations edge-parallel on all three faces (was perpendicular on fore/spine).
3. **Tone:** side-face dark overlays 0.55/0.62/0.68 → 0.34/0.38/0.42 (page edges now read as warm page block, not grey cardboard).
4. **NEW acceptance check #8 (regression guard):** closed-book frames (0/45/90/135) must contain no pale band run (≥6 consecutive rows with mean > 62 in the book strip) — the old render FAILS this (band rows mean 77–83), the fix PASSES (max row-mean 58).
Battery v3 on reassembled output (53,903,026 B): 8/8 PASS — thumbnail ink 335,005 · seam 8.32 · end-state MAD **4.2** · plate visible f226 · leaks 0 · border Δ1.5 · determinism · RSS ≤500 MB · closed-book edges clean.

**USER ACCEPTANCE (2026-12-14): visual pass 3 = ACCEPTED ("pass").** D1 visual feedback rounds CLOSED — cover continuity (§K.1) and first-page band (§K.2) both user-verified. Deliverable current: `/home/user/d1-assembled.mp4` (53,903,026 B, 450f@30, 1080×1920), commit `0dcb054` on GitHub `main`.

---

## L. Mechanism-Kit (D2 Mechanical System) — 2026-12-15

**Status: USER-ACCEPTED.** Spec: `docs/D2-MECHANICAL-SYSTEM-SPEC.md` (§4 battery). Scene v2 (cinematic) = production output; scene v1 (flat) superseded (git history `279e1f6`). Commits `279e1f6` (v1) → `d4b5e69` (v2 cinematic) → battery-close commit.

**Acceptance record:** user reviewed rev-1 render — kinematics verdict "mechanism is perfect no bug" (mechanism/kinematics LOCKED at 279e1f6); visual directive "a bit cinematic" → rev-2 material/light/depth/grade system; user reviewed `/home/user/d2-cinematic.mp4` — **"pass"** = visual acceptance. Battery items 1–8 below = engineering evidence.

### D2 battery (spec §4) — 8/8 PASS

| # | Test | Evidence |
|---|------|----------|
| 1 | parts ≥15, pure fns of θ(t) | PARTS_REGISTER = 15 animated parts; all pose via meshA()/pure θ-fns; Δ/Ω tests cover |
| 2 | coupling = kernel | `mech-kernel.test.mjs` 36/36 (5× ADR-0021 + 11× ADR-0016 + coupling sign tests) |
| 3 | depth-order audit | `tools/depth-audit.mjs` rev-C (EXACT circle/box/segment geometry, no bbox approx): **114 strict-order OK, 34 declared physical assembly ties (each justified inline), 0 FAIL** + 4 pixel probes at projection-derived ground-truth coords (needle-over-face f420, gear-over-plate f0, dial-over-plate f0, piston-in-cylinder f0) = 4/4 PASS |
| 4 | f200 = whole mechanism | f200 reviewed: all parts + orbit perspective, in frame |
| 5 | determinism (fresh 450f ×2) | sha256 `36b4d9bed14b8aae09c5b9a14cf11d492a1471a35f23f5336a3ceca07e020b13` ×2 (final rev-2 code; rev-1 `7bb28ce3…`) |
| 6 | f0 128px thumb + no leaks | thumbnail passes; exact-color leak probe 0 stray px |
| 7 | memory ≤600 MB | peak RSS 498 MB / 450f (pre-strip; pure-canvas workArray ≤175 MB) |
| 8 | MK-5b chain + tamper loud-reject | segmented render seg-0-150/150-300/300-450 (150f each) → `emit-sidecar` → `assemble.py`: sidecar validated 3 segs/450 frames · concat stream-copy · VO passthrough byte-identical + sidecar hash match · audio-verify duration+fidelity PASS · `d2-assembled.mp4` 16,914,736 B. **Tamper: 1 byte flipped at offset 500000 → `ASSEMBLE FAIL: HASH MISMATCH seg-150-300.mp4 (sidecar vs file)`, exit 1, no output written; restore → green again** |

**Deliverables:** `/home/user/d2-cinematic.mp4` (19,054,135 B = accepted view copy; raw `d2-render-raw.mp4` = 450f@30 1080×1920 sha `36b4d9be…`) · `/home/user/d2-assembled.mp4` (MK-5b chain output, VO = wrinkly-fingers integration fixture per assemble.py's hard-coded test law) · segments `/home/user/productions/d2-segments/` + `segments.json` + `d2-manifest.json`.

**D2 fixes recorded (kit git history):** CAM_KEYS v2 (portrait-framing law visible_w ≈ 2·d·tan(fov/2)·0.5625 — plate is 2.6 wide, not a 0.85 book; whole-mechanism beats hold d≈6) · flywheel = smooth rim disc at belt radius (drawGear r0.48 ≠ tangent r0.28) · rev-2 cinematic system (materials/cast shadows/DOF/grade) · `emit-sidecar.mjs` D1 hard-code generalized (`[manifest] [kit]` args, legacy defaults preserved) · empty-string outFile fix (`??`→`||`).

**Performance:** D2 450f rev-2: 360–364 s / 498 MB (heavy materials path accepted; grain-cache optimisation = pixel-invisible, no speed win — ctx.filter/gradients dominate).

## M. D3 — Water Cycle (ULTRA DETAILED) — CHECKPOINT 2026-12-16 (mid-build)

> Status: **M7 + M8 CLOSED 2026-12-16 (live execution after audit). M9 contact sheet DONE — user review = the final gate.**

| # | Item | Method | Result | Evidence |
|---|------|--------|--------|----------|
| M1 | PARTS_REGISTER 18 parts | `production/kits/water-cycle-kit/src/scene.ts` (rev-7) | PASS | code + stills `d3-v7-f0.png`, `d3-v7-f280.png` |
| M2 | hydro-kernel 28/28 | `src/kernel/hydro-kernel.test.mjs` (tsc strict → run) | PASS | test log 2026-12-16 |
| M3 | depth-order audit rev-B | `tools/depth-audit.mjs` (exact geometry; z = physical depth intent) | PASS | 97 strict-order OK, 6 declared ties, 0 FAIL |
| M4 | Battery item 4 LITERAL (f225 = whole cross-section readable) | CAM_KEYS v2 pull-back @f225 | PASS | `d3-v8-f225.png` — peaks/rain/cloud, river→sea, aquifer+seep, fossils, sun, wind all in frame |
| M5 | Determinism (final code) | full 450f render ×2 → sha256 | PASS | `7a440b3ae40cbf7ad53c714ce71fca1fffa8ccec5a62f132bf8c2c1533acc21b` ×2 identical |
| M6 | Grade | ffmpeg eq:saturation=1.07,unsharp=5:5:0.7, crf17 | PASS | `d3-cinematic.mp4` 12,192,859 B |
| M7 | MK-5b chain | 3 segs + emit-sidecar + assemble + tamper | PASS (2026-12-16) | segs 3,523,544 / 3,812,551 / 3,754,410 B (seg-150-300 re-rendered — old file SUSPECT, discarded) · `d3-manifest.json` specHash `fa01b4420f907d23` · sidecar 3 segs/450f · assemble PASS 11,151,760 B · VO fidelity RMS 2579/2581 · **tamper: 1-byte flip → `ASSEMBLE FAIL: HASH MISMATCH`, exit 1** · restore hash == sidecar |
| M8 | RSS ≤ 600 MB | monitor.sh over render tree (seg renders) | PASS (2026-12-16) | peaks **145 MB** (seg-150-300) / **166 MB** (seg-300-450) — far under ceiling |
| M9 | Contact sheet + user review | PIL montage from encoded master | PARTIAL | sheet `/home/user/d3_contact_sheet.jpg` (beats f015/060/135/225/300/380) built 2026-12-16; **user review ("ultra detailed" bar) = the remaining gate** — Arena flags: f060 sea-hero framing weak (mostly empty page), overall detail level is clean-flat vs the bar; both fixable on owner word |

Camera beats (CAM_KEYS v2, LITERAL): f0 establish [0.50,1.55,8.40]→[0.10,1.05,0.28] fov42 · f60 sea hero [2.30,1.15,4.40]→[1.35,0.35,0.32] · f135 wind/peaks [0.60,2.30,5.20]→[-0.85,1.55,0.32] · **f225 pull-back [0.30,1.75,7.80]→[0.10,1.15,0.28]** · f300 rain hero [-2.20,1.95,4.20]→[-0.95,1.35,0.32] · f380 [-1.00,1.85,6.60]→[0.05,1.10,0.28] · f450 = f0 (loop).

## N. D4 — Valley Traverse (spatial environment) — 2026-12-16

| # | Probe | Method | Result | Evidence |
|---|---|---|---|---|
| N1 | Determinism (final code) | full 450f render ×2 → sha256 | PASS | `188d2d23af1b2dc4623a75bbb60b7df481477e32a56e16ce5e3f9f2b34f71e01` ×2 identical |
| N2 | Perspective/parallax (pixel-measured) | displacement ratio of 2 STATIC features (sun par 0.15 vs cottage par 0.55) f250→f350 vs camera-model | PASS | model ratio 1.169 vs measured 1.172 → **err 0.3%** (±15% law) |
| N2b | Model-position fidelity | sun centroid vs predicted at f250 | PASS | measured (814,308) vs predicted (815,308) — 1px/0px |
| N3a | Occlusion: bridge covers boat | hull-pixel geometry + bridge-palette pier coverage at f200 | PASS | hull overlap with pier = **45.97%** of hull width; pier covered by bridge-colour 2109/2484; hull pixels visible in opening = 2793 |
| N3b | Occlusion: reeds over river band | dark-reed pixels inside river y-band at f300 | PASS | 23,267 px |
| N3c | Occlusion: cottage over background | wall-family pixel at cottage centre at f100 | PASS | rgb(232,219,188) wall family |
| N4 | Thumbnail law + palette leaks | f0 → 128px ink coverage; pure-primary leak count | PASS | ink coverage 65.17%; leaks **0**; RED emphasis px 7,721 |
| N5 | Parts register (≥14 pure f(T)+seeded) | code audit `src/scene.ts` PARTS_REGISTER | PASS | 14 parts, all pure f(T)+LCG seeds, no Math.random |
| N6 | Grade | ffmpeg eq:saturation=1.07,unsharp=5:5:0.7 crf17 | PASS | `d4-cinematic.mp4` 10,969,742 B (450f) |
| N7 | MK-5b chain + tamper | emit-sidecar → assemble → audio-verify → 1-byte flip | PASS | scene id `aa1686b58feabe6a` · segs 3,648,615 / 3,897,276 / 3,269,997 B · sidecar 3 seg/450f · assemble PASS **11,491,376 B** · VO RMS 2579/2581 · **tamper → `ASSEMBLE FAIL: HASH MISMATCH` exit 1** · restore == sidecar `5c042290e666b611` |
| N8a | RSS (monitor.sh wrapper, D3-comparable) | ps sampling during seg-150-300 render | PASS | wrapper peak **166 MB** (≤600 MB; D3 measured 166 MB same segment span) |
| N8b | RSS (full render tree incl. Chrome) | ps tree polling (node\|chrome\|esbuild) | INFO | tree peak 1,364 MB — full footprint incl. headless Chrome; NOT the D3-comparable measure; recorded for capacity honesty |
| N9 | Visual sheet | beats f030/120/200/300/420 | PASS (owner review pending) | `/home/user/d4_contact_sheet.jpg` — establish → truck → bridge occlusion → downriver → sea-mouth |

Build history (honest): 4 render cycles. Cycle 1 = boat trajectory flawed (hull fit inside arch opening; boat exited frame by f350) → fixed `boatWx = -2.1+9.6·T`. Cycle 2 = parallax probe invalid (sun edge-clipped) + sun composition weak → sun wx 4.2→2.2. Cycle 3 = sun perpetually cloud-occluded (cloud lane sweeps disc) → sun emblem drawn in front of clouds (Victorian convention). Cycle 4 = FINAL (all probes 6/6). Parallel renders (2-way+) crash the Remotion bundler on this host — **serial renders only**.

## O. OWNER VERDICTS (binding)
| Item | Verdict | Recorded caveat (carry in ALL future references) |
|---|---|---|
| **D3 water-cycle kit** | **PASSED — owner acceptance 2026-12-16** | Owner states: **there are quality compromises and detail compromises in most of the pass.** D3 is therefore accepted AS-IS WITH CAVEATS — it is NEVER to be cited as an uncompromised quality baseline, and every future reference must carry this caveat. Documented compromises (from M9 review): f060 weak framing · flat engraving detail · water-texture flatness. **Correction plan C1–C5 stays BACKLOG ONLY — do not execute unless the owner requests it** (accepted state is preserved as-is). |
| **D4 valley kit** | **REVIEW CUT DELIVERED to owner (Drive `1AVunSQHGINPS4TDVlxHYN0XCeom-Y7tu`)** | Owner reviewing; N9 verdict pending. Battery 6/6 = tests only, NOT acceptance. |

## P. D5 — Journal Kit (scene ↔ illustration) — 2026-12-16

| # | Probe | Method | Result | Evidence |
|---|---|---|---|---|
| P1 | λ state triple (phys/ill/phys) | teal-hue pixel count + river-band saturation at f0/f225/f449 | PASS | teal px **281,258 → 0 → 282,019**; river-band sat 66.1→32.3 (2.0×) |
| P1b | Border/labels state-gated | border ink f225 vs f0 | PASS | 10,707 vs 829 (12.9×) |
| P2 | Spatial continuity (no teleporting) | wheel centroid vs model residual, 13 samples f90→f270 | PASS | max residual jump **3.3px**; max |residual| 13.2px |
| P3a | Printed stillness | frame-diff wheel region f30–f34 vs f225–f229 | PASS | 16.38 vs 0.11 = **148.7×** |
| P3b | Diagram life while still | frame-diff arrow band f225–f229 | PASS | 0.33 (arrows march while scene is printed) |
| P4 | Illustration legibility | paper-family coverage + label chip ink at f225 | PASS | paper-family **89.3%** (f0 = 55.7%); label ink 2,815 / 3,900 |
| P5 | Determinism | full 450f render ×2 → sha256 | PASS | `7885279110a07510aa89fc308413183d14e73dd0136289c3a89ae6b382a1a247` ×2 identical |
| P6a | RSS (monitor wrapper) | seg probe render | PASS | **171 MB** peak (≤600 MB) |
| P6b | RSS (full tree) | ps tree polling | INFO | 882 MB incl. Chrome |
| P7 | MK-5b chain + tamper | emit-sidecar → assemble → audio-verify → 1-byte flip | PASS | scene id `ec96542414d7705a` · segs 3,112,984 / 2,777,939 / 3,712,325 B · assemble PASS **10,278,740 B** · VO RMS 2579/2581 · **tamper → `ASSEMBLE FAIL: HASH MISMATCH` exit 1** (clean capture) · restore == sidecar `36f08683462e2b15` |
| P8 | Visual sheet + owner verdict | beats f030/150/225/330/430 | PASS (owner verdict pending) | `/home/user/d5_contact_sheet.jpg` |

Probe history (honest): first battery run 3/6 — P1a failed on mean-saturation (warm wash carries chroma; fixed → teal-hue counting), P2 failed on dark-pixel centroid (hatch contamination; fixed → model-residual tracking), P4 failed on narrow paper definition (wash rejected; fixed → paper-family + f0 comparison). All probe fixes documented in `tools/d5-battery.py`; scene code unchanged by the fixes except the label-chip/hopper-position legibility pass (verified pre-render).

## O2. A3-2 diallever (claude-b delivery) + D2 fidelity findings — 2026-12-16
| Item | Evidence | Result |
|---|---|---|
| A3-2 scene-diallever.ts | assembled from bus parts 1–2, sha256 `f6d0f55b…e953d` VERIFIED (18,119 B) | PASS |
| A3-2 run-tests.mjs | 9/9: pose arity · order independence · slot reach 0.0645/0.0726 · no branch cut · **needle gauge swing 59.4° (not a spinner)** · step bound 0.07 · mesh residuals 4.58e-16/1.11e-16 · snapshot sha `1c282d39…c097` ×2 IDENTICAL | PASS |
| A3-2 depth-audit-diallever.mjs | 421 θ samples · 21,817 overlap pair-instances · **0 FAIL** (842 declared ties) · negative control --swap → 676 FAIL (audit is live) | PASS |
| **D2 fidelity findings (claude-b A3 review)** | `docs/reports/A3-CLAUDE-2-MOTION-REVIEW.md` F1: lever/links never physically attach (chain 0.250 vs reach 0.364–0.379) · F2: dial needle driven by gear 2, not the lever chain (narrated cause ≠ geometry) · F3: needle spins −9.6 rev instead of steady reading | **LOGGED AS KNOWN QUALITY/DETAIL COMPROMISES on accepted D2** (owner-acknowledged class, 2026-12-16: "quality compromise detail compromise in most of the pass"). D2 stays accepted AS-IS; ****CORRECTIONS EXECUTED 2026-12-16 (owner word "do it") — see §L2.** |

## L2. D2 fidelity corrections F1–F3 — EXECUTED 2026-12-16 (owner word "do it") + full battery re-run
**Scope (owner-ordered):** only the three logged fidelity findings; no other change to accepted D2 visuals (camera/beats/materials untouched).
| Correction | Implementation | Evidence |
|---|---|---|
| F1 links attach | scene-local 2-link elbow solve in `linksOf` (LINK_L1 0.375 / LINK_L2 0.285, elbow side B — clearances +0.036 beyond pivot/pulley/bezel radii); drive-stud pin drawn at LINK_PIN (the narrated dial-drive post on the face); lever+links block moved after the dial block (z-consistent: 0.14 over face 0.13) | attach gap **0** (end ≡ pin) for all 451 θ · elbow never enters obstacles · visual QC f0/f200/f225 shows connected machine |
| F2 needle driven by lever chain | `needleAngle(th) = dialNeedle(leverAngle(th) − LEVER_REF, 8.3)` — registry pose 13 + draw share one function (coupling law) | coupling audit: 15 parts × 7 samples finite + pure fn of θ |
| F3 needle reads steady | bounded swing (was −9.6 rev spin via gear 2) | swing **54.9°** (bounds −42.7°..+12.2°) |
**D2 battery re-run — 8/8 PASS:** ①15 parts ②coupling audit clean (θ-reducible) ③depth-order z-consistent + clean on sampled frames ④readability f200 (whole mechanism legible, connected machine) ⑤determinism full-render `e49337695c25…e8e8d3` ×2 + segment-path `53783d59…373f2d` ×2 ⑥frame-0 thumbnail + no leaks (visual) ⑦peak RSS 507,960 KB (~496 MB, sampler) ⑧MK-5b chain: sidecar 3 segs/450f · VO passthrough byte-identical `ce530717…` · assemble PASS · **deliverable `6f30af60…c373f` == manifest deliverableSha256** (pass1 ≡ pass2) · tamper flip → `ASSEMBLE FAIL: HASH MISMATCH` exit 1.
**Kernel regression:** mech-kernel 36/36 (kernel untouched — F1 solve is scene-local; ADR-0021 kernel fence intact: no IK primitive added).
**Artifacts:** corrected `d2-cinematic.mp4` 19,317,884 B + `d2-assembled.mp4` 20,212,834 B + `d2_contact_sheet.jpg`; originals backed up as `d2-cinematic-accepted-v1.mp4` / `d2-assembled-accepted-v1.mp4`, old `productions/d2-segments/` + `d2-manifest.json` untouched. New chain = `productions/d2-segments-v2/` + `productions/d2-manifest-v2.json` (sceneSha `8ac023e0d14c4774…`).
**Protocol note (transparency):** old manifest `deliverableSha256 36b4d9be…` matches no current file — it is the manifest-era deliverable later swapped in the v4.2/v4.3 audio saga (rows 48/70/71); v2 manifest is fully self-consistent (deliverable hash verified live). Old `renderKernelSha256 15882923…` identified = `src/kernel/render-kernel.ts` (unchanged).

## M2. D3 corrections C1–C5 — EXECUTED 2026-12-16 (owner word "do it" = plan verdict (b) full) + battery re-run
**Scope (owner-ordered plan, `docs/reports/D3-M9-REVIEW-PACKAGE.md`):** exactly C1–C5; palette/identity/grading preserved; f225 beat (battery item 4) untouched.
| ID | Implementation | Evidence |
|---|---|---|
| C1 f060 sea-hero reframe | CAM_KEYS v2→v3 f060 only: pos [2.30,1.15,4.40]→[1.66,0.66,2.35], target [1.35,0.35,0.32]→[1.33,0.30,0.30] (close + frontal; sea band spans frame width, evaporation zone fills upper frame) | still QC ×3 iterations + contact sheet f060 |
| C2 engraved contours | topographic contour lines (3, varied weight) parallel to the profile · hachure threshold 0.30→0.18 + cross-hatch on steepest flanks · flank hatch ticks at band boundaries + varied-weight strata engraving | visual QC f225/f015 (contours + ticks visible) |
| C3 watercolour wash depth | 2-layer seeded multiply washes under the ink (10 cool trough + 8 warm ridge) | visual QC (tonal depth, no mud) |
| C4 cloud/mist detail | engraved swirl curls (3/puff, seeded) + multiply under-shading · mist = feathered bands (14-slice cosine feather) + stipple grain (seeded, feathered — v1 grain rects produced box artifacts, replaced) | visual QC (swirls visible; no hard edges) |
| C5 water surface texture | 7 ink flow-line engravings + 18 foam chevron ticks on the sea · 3 river current lines + foam ticks at 5 bends | visual QC f060 |
**D3 battery re-run — 8/8 PASS:** M1 18 parts × 40 t-samples finite+repeatable, 18 distinct poses at t=3.0 · M2 hydro-kernel 28/28 + tsc clean · M3 depth-audit **97 strict / 6 ties / 0 FAIL** · M4 f225 whole cross-section readable (visual) · M5 determinism full-render `847b7f443935…f2e6` ×2 + segment-path `92e43d7b…32393` ×2 · M6 grade (sat 1.07 + unsharp, crf 17) applied · M7 MK-5b chain: deliverable **`b84b50efd164…03eb2` == manifest** (two-pass), VO passthrough `ce530717…`, tamper → `ASSEMBLE FAIL: HASH MISMATCH` exit 1 · M8 peak RSS 502,572 KB (~491 MB) ≤ 600.
**Artifacts:** corrected `d3-cinematic.mp4` 14,194,136 B + `d3-assembled.mp4` 14,447,492 B (productions/d3-segments-v2/) + `d3_contact_sheet.jpg` (f015/060/135/225/300/380); originals backed up `-accepted-v1`; old d3-segments/ + d3-manifest.json untouched. `d3-manifest-v2.json` sceneSha `d34b6e08c1a294d0…`.
**Residual observation (no change without owner word):** evaporation plumes remain pale-by-design (accepted palette); in motion they read over the sea. Recorded for owner's eye; not in the C1–C5 scope.
**Standing caveat preserved:** D3's accepted state carried quality/detail compromises; this correction pass addresses the documented C1–C5 items — future D3 references note the correction date.

## J2. MK-7/8/9 delivered + proven — 2026-12-16 (roadmap sequence ⑦)
| Item | Deliverable | Proof |
|---|---|---|
| **MK-7 gate profiles** | `production/engine/gate-profiles/{d2,d3,d4,d5}.json` + `production/engine/run-gates.py` (tools: shell / det / chain-tamper; manual gates = PENDING-MANUAL, never fake-pass; --fast skips expensive) | run-gates d3.json --fast: M2+M3 auto-PASS, 0 FAIL (report /tmp/mk7-report-water-cycle-kit.json) |
| **MK-8 gen-spec --out + stamps** | `production/engine/gen-spec.py` now takes `--out` + emits `_provenance` {generator, generated, gitRev, scriptSha256, specSha256, beats} (ADR-0014) | `gen-spec.py --out /tmp/mk8-spec-test.json` → 16 beats, git=66becad, specSha 42136fdc…, scriptSha e6f7dbf3… [Verified] |
| **MK-9 determinism harness** | `production/engine/det-harness.py` (serial double-render of any `{out}` cmd + sha256 compare + det-report.json; fail-loud on DIVERGENT) | real proof: d3 seg-150-300 ×2 → `92e43d7b92bb8d84…32393` both runs (matches the established seg hash), verdict IDENTICAL, walls 56.92s/51.35s [Measured], report `/home/user/productions/mk9/det-report-d3seg150.json` |
QC/regression consolidation gate in INITIAL-STUDIO-COMPLETION-CHECKLIST moves to ◐ (tools operational; full-battery profile runs happen at each demo close).

## §Q. Owner gate sweep 2026-12-16 (all pending verdicts CLOSED) + Stage transition
| Gate | Verdict | Date |
|---|---|---|
| §L3 corrected D2 (F1–F3) | **OWNER PASS** ("all gate of mine passed") | 2026-12-16 |
| §M3 corrected D3 (C1–C5; D3 remains accepted WITH quality/detail compromises) | **OWNER PASS** | 2026-12-16 |
| §N2 D4 Valley Traverse · N9 visual review | **OWNER PASS** | 2026-12-16 |
| §P2 D5 Journal Kit · P8 visual review | **OWNER PASS** | 2026-12-16 |

**Stage 6 (D3+D4+D5) = CLOSED.** Owner law restated: D3 references always carry the quality/detail-compromise caveat. **Stage 7 (INTEGRATION: A1 + kit exports + pipelines + regression baselines) = STARTED** (owner: "start engineering"). **SEC-1 rotation FLIP = owner-scheduled for "when the project is fully stable"** (owner decision 2026-12-16) — still OUTSTANDING until then; never claim rotated.

## §R. A1 PixiJS Experiment B — numeric bench (2026-12-16) [Measured]
Executed by Arena (lanes blocked). Harness `experiments/pixi-bench/` (shared pure curl-math; Remotion 4.0.231 host; pixi 8.23.0 vendored). 90f @1080×1920, ×2 runs per lane.
| # | Item | Result |
|---|---|---|
| R1 | canvas-2D reference: wall/RSS | 21.81 s / 563,756 KB · 17.90 s / 571,096 KB |
| R2 | PixiJS WebGL (swangle): wall/RSS | 38.93 s / 570,804 KB · 38.34 s / 572,324 KB |
| R3 | Determinism (mp4 sha ×2 + frames ×5) | **canvas `e7184874…` IDENTICAL · pixi `a4a268b5…` IDENTICAL** |
| R4 | Cross-lane fidelity MAD | 0.005–1.65/255 (end-state 0.005) — seam rasterisation only |
| R5 | Verdict | **DEFER (ADR-0026)** — canvas-2D 2.3× faster, no pixi advantage on canonical CPU host |

## §S. A4 ManimCE kit + hybrid engine (2026-12-16) [Measured]

| # | Check | Result |
|---|---|---|
| S1 | Segment spec (3 scenes) | **1080×1920 @30 fps · libx264 crf 17 · yuv420p · -an · +faststart — PASS** |
| S2 | Determinism (double render, sha256) | **PASS ×2 per scene** — s1 `c601f8770b8b79a7`, s2 `d0539318812f828a`, s3 `dce8aa16bb55011b` |
| S3 | Wall/RSS vs baseline | 16–21 ms/f warm (640/544/466 MB) — ~12–25× faster per frame than A1 web lanes |
| S4 | Still-strip QC | 4 strips, 4 bugs caught + fixed (teeth, frame units, x264 jitter, badge collision) |
| S5 | Hybrid engine demo | `fusion/remotion-demo/out/hybrid-s1-dress.mp4` 8.04 s 1080×1920@30 crf17 — Remotion OffthreadVideo + GSAP-eased dressing RENDERS |
| S6 | x264 determinism lesson | frame-threaded encode NOT bit-stable (PSNR inf, bitstream jitter) → `threads=1` fix recorded |
| S7 | GSAP compliance | kit-local vendor + alias, git-ignored, register row updated (never redistributed) |

| S8 | Engine v2 program (890 f / 29.67 s) | **determinism PASS** — `38f9215258cd1b57` byte-identical ×2 (remotion, crf 17) |
| S9 | build_fusion.py orchestrator | validate (sha+frames) → sidecar → render ×2 gate → QC + manifest — one command, retry ladder for sandbox flakes |
| S10 | Audio sidecar channel (VO-day path) | self-generated deterministic ticks.wav `c1dac9b2…` on all 4 cut points — no third-party audio |
| S11 | OffthreadVideo constraint | sequences must not exceed media length (frame-extract error); Remotion --timeout=90000 required under sandbox load — recorded |

## §T. A5 2.5D component library spike (2026-12-16) [Measured]

| # | Check | Result |
|---|---|---|
| T1 | Inventory w/ provenance | 6/6 components cite accepted demo + file:line evidence (D1 shadowOf+lambert · D2/D3 chain grade · D4 LCG+PAR+gradients · D5 paper) |
| T2 | Spike composing ≥3 | **all 6 composed** (`component-spikes/src/Spike.tsx`) — 180 f 1080×1920@30 crf17 |
| T3 | Double-render determinism | **PASS** — `aa6edfd83669670f` byte-identical ×2 (SERIAL) |
| T4 | Scope law | no new engine · accepted kits untouched · ownership = report + `component-spikes/**` only |
| T5 | QC | `still/spike-strip.jpg` — depth stack / shadow / grain / grade visible; 1 bug caught+fixed (bare polygon outside SVG → invisible mesas) |

## §U. Stage-7 ⑧ integration (2026-12-16) [Measured]

| # | Check | Result |
|---|---|---|
| U1 | Component adoption gate | ADR-0027 — 6/6 A5 components ADOPTED w/ recorded adaptations |
| U2 | Kit exports | `production/registry/` — components.json (12) + assets.json (4 frozen sources, full sha256) |
| U3 | Pipeline verify | **PASS** — segments ×3 + ticks sha+frames match registry |
| U4 | Integration render | `science-program-v2-1` (program + adopted grade/grain) — **`86b759c597936f7e` byte ×2 PASS** (retry ladder absorbed 1 flake) |
| U5 | Regression gate | **`pipeline.py check` PASS** — 4 sources + 3 outputs vs pinned baselines.json |
| U6 | Identity law | v2.1 QC (`still/v21-f200.png`) — grade/grain subtle, accepted direction untouched |

## §V. A1–A3 delivery scan + extended-toolkit intake (2026-12-16) [Measured]

| # | Check | Result |
|---|---|---|
| V1 | Drive delivery scan (36 files) | A1-A3-delivery.zip scanned fully — scene + reports + verify harness + pixi bench merged per lane commit list |
| V2 | gearcrank verifier (reproduced by Arena) | **21 passed / 0 failed**; golden-pose sha `4a266f8f821e3162…` MATCH; fresh-process determinism PASS |
| V3 | mutation harness | **5/5 mutations killed** (rod stretch · half-tooth · z-order · hidden state · ratio typo) |
| V4 | D2 rod-length finding | **CONFIRMED LIVE** `scene.ts:78-79` (rod length ±58 % vs ROD_L) — fix proposed, NOT applied (owner-accepted output; awaiting owner word) — ADR-0028 |
| V5 | D1 perspective-UV finding | recorded (70.6 texel affine error mid-sequence; `canvas-rows` fix −6 % fps) — D1 maintenance backlog |
| V6 | Extended-toolkit directive intake | directive canonicalised; 13 candidates registered (MotionPy identity-unconfirmed = no-adopt); runbook v1 + evaluation ledger created |

## §W. STUDIO-LOOK intake + Step-0 base fixes (2026-12-17) [Measured]

| # | Check | Result |
|---|---|---|
| W1 | D2 rod fix (ADR-0028, θ+π convention) | rod length **0.55 exact, 6.7e-16 err** (was 0.05–1.15) · full-render determinism `39d91d01e1ca025b…` ×2 · f200 QC legible |
| W2 | D1 drawSheet rows fix (F-A3-2) | per-cell texturing applied (strip shading preserved) · full-render determinism **`631d3a5a9568f40ec9f7b8d8c44cc9a9f809f5e1742f8f3b5d40571ebfc6acbd` ×2 byte-identical** |
| W3 | look_pass.py determinism | same frame/seed `296c8a9f…` ×2 identical; frame 8 ≠ frame 7 (grain frame-dependent) ✓ |
| W4 | engrave.py smoke | runs (Pillow/NumPy only), output `c56c92b5…` |
| W5 | layer-pack.py ×2 | identical layer.json + output_sha256 `76710e22…` (acceptance: same inputs → same hash) |
| W6 | layer-check.mjs | positive packet **PACKET OK** (hash + 4 px border + RGBA) · negative packet (RGB, no border) **REJECTED 2 fail** — validator has teeth |
| W7 | score-compile.py + seam_audit | 4-beat unit spec: **3 cuts, 0 dead stops** (1.2→0.96, 5.0→4.0, stillness 0) vs measured 18/18 dead stops before |
| W8 | Fresh-agent restore test | round 1 **FAIL** (blanket *.mp4/*.wav hides 4 registry sources) → fix → round 2 **verify: PASS** (`docs/FRESH-AGENT-RESTORATION-TEST.md`) |
| W9 | Remotion kit Step 0b (Video.tsx) | depth-group wrapper parallax + plate-edge guard + non-blank frame 0 + loud missing-asset warns applied; **stills battery PASSED 2026-12-20 (§AS)** |

## §X. Step-2 D4 slice — Manim card in kernel camera push (2026-12-17) [Measured]

| # | Check (brief Step 2 acceptance) | Result |
|---|---|---|
| X1 | Manim alpha export | **native cairo RGBA via write_frame-queue hook** (lossless PNG sequence, 105 frames @1600×900; `--format=png` = final-frame-only dead end; kill rule NOT needed). Buffer = **premultiplied** alpha (edge probe (98,31,21) = 138·0.713 exact) → packet declares `alpha: premultiplied` |
| X2 | Manim export determinism | frame-set hash **`20f9215cdc160910…` ×2 identical** |
| X3 | Layer packet | layer-pack `output_sha256 9a21baa97f0815d7…` · layer-check **PACKET OK** (border 4 px clean, RGBA) |
| X4 | (i) FG card moves MORE than plate | **card 39.12 px > plate 35.23 px** (template match on real outputs) PASS |
| X5 | (ii) no alpha fringe at 2× zoom | edge lum 34.1 vs interior 40.5 (Δ6.4 ≪ 26 threshold) PASS |
| X6 | (iii) double-render determinism | output set sha **`84e8580fac262d4d…` ×2 identical** (frame000 `c99a712a…`, frame029 `22789d31…`) PASS |
| X7 | (iv) render time/frame | **1605–1614 ms/frame** logged (PIL reference compositor; production compositor = Remotion/kernel path) |

## §Y. CGD-1 camera-&-grade demo (2026-12-17) [Measured — result hashes appended at close]
User brief: camera frames + plane rotation + real-world-shooting feel, finished with grades.
Chain: AF-002 keyed card (flood-fill bg removal, 8 px safety border) → tilted-plane entrance (perspective
coeffs, settle 1.0→0.45) → seeded handheld drift ≤0.5 % → paper plate 1.0 + card 1.25 + blurred desk edge
1.6 (DoF) → velocity-matched hard cut (in = 0.8 × out) → Manim e-flow diagram → look_pass grade on every
frame → chain grade eq=saturation=1.07,unsharp=5:5:0.7 crf 17 bt709 +faststart -an.

| # | Check | Result |
|---|---|---|
| Y1 | QC round 1 | shot B composited OPAQUE BLACK — cause: `manim.cfg` read from CWD (dir had no cfg → `background_opacity=0` lost). Re-rendered transparent (corner α=0 verified); gotcha added to MANIMCE-ILLUSTRATION-WORKFLOW §F |
| Y2 | graded output determinism | frame-set `e6ad43fddc357f96…` ×2 identical · final mp4 **`36ad184d0f1937237f40e3b70274d531d9e604d01db7e6304ed165bd883fd6e1` ×2 byte-identical** |
| Y3 | seam velocity match | shot A exit 1.2 %/s → shot B entry 0.96 %/s (ratio 0.8) recorded in d4-result |
| Y4 | grades on finish | look_pass (weave/grain/halation/misreg/fibre/curve/vignette) on every frame + chain grade eq=saturation=1.07,unsharp=5:5:0.7 crf 17 bt709 +faststart -an |
| Y5 | camera features in clip | tilted-plane entrance (perspective coeffs, settle) · seeded handheld drift ≤0.5 % · DoF desk-edge foreground (depth 1.6, blur 3) · contact shadows · multiplane parallax |

## §Z. Step-3 look-pass FFmpeg filtergraph (2026-12-17) [Measured]

| # | Check | Result |
|---|---|---|
| Z1 | speed | **0.188 s/frame** (22.5 s per 120 f pass incl. encode) vs PIL look_pass 0.48 s/f — **2.5× faster**, streams whole videos in one pass (7:40 video ≈ 43 min vs 1.8 h single-core) |
| Z2 | determinism | **`7b394a2c816fd842…` ×2 byte-identical** (noise filter fixed-seeded with -filter_complex_threads 1) |
| Z3 | equivalence vs PIL | side-by-side inspected: warmth/vignette/grain/curve match after halation recalibrated to PIL recipe (blur-highlights × (0.10,0.05,0) add). Per-pixel mean diff 34 = grain/1px-weave differences (perceptually equivalent); accepted approximations: integer-pixel weave (PIL sub-pixel), uniform grain (PIL luminance-weighted), paper-fibre multiply omitted in v1, R/B shift edge sliver cropped |
| Z4 | audio | filtergraph maps video only; `-an` outputs; VO never touched |

## §AA. Solar explainer demo — "How a solar panel works" (2026-12-17) [Measured]
Score (`score.solar-demo.json`, 4 beats: reveal/proof/consequence/stillness) -> `score-compile.py`
(0 dead stops; seam speeds 1.4->1.12, 1.2->0.96, stillness 0) -> `solar_demo.py` composite ->
`look_pass_ffmpeg.py` grade -> crf 17 bt709 encode. Type tags: LilitaOne (titles) + Manrope (callouts).
QC round 1 caught TWO compiler bugs: compiled spec dropped `shot` + `x_from` fields (all beats rendered
the fallback branch, camera x frozen) — score-compile.py now passes both through. Final hashes at close.
- AA5 (close): solar demo FINAL `9135ec42a0a91eaac9498e7cfd0949342f1cf14871ded64fff71a8f556fd2648` x2
  byte-identical (solar-final-a/b.mp4, 21 s / 630 f @30, graded look_pass_ffmpeg + crf 17 bt709);
  frames `3f72e19e9542412fc14c0cc4316b018baadddc93eb2471eeec9b6dd64ceaaa88` x2. QC frames
  f120 (title) / f330 (3 callouts) / f450 (e-flow caption) / f600 (endcard) all visually verified.
  QC iterations logged in CHANGELOG: pass 1 caught score-compile dropped `shot`/`x_from`;
  pass 2 caught cam_s slot bug (x_pct as scale_to); pass 3 caught caption clip + stillness-beat
  fade (u==0 -> endcard never appeared; fixed with linear-progress fade). Three x2 renders ran
  total; every interim pin was itself det x2.

## §AB. FULL SOLAR EPISODE — 72 s structural cut (2026-12-17) [Measured]
solar_episode.py: 17 shots / 2160 f @30 locked to docs/SOLAR-EPISODE-SCRIPT-VO-GRID.md shot grid
(VO-free structural cut; owner narration re-locks per line via the recorded protocol).
Chain: AF-005/006/007 plates (keyed) + solar card + eflow frames + paper plate + desk fg ->
compositor -> look_pass_ffmpeg one-pass grade -> x264 crf 17 threads=1 bt709. -an (no audio).
- Frames `dfde631919d3cabe2a164eed79f7074f3d619967a7a934a6ec92cd7eeda3882a` x2 byte-identical.
- Graded `solar-episode-final-a.mp4` == `solar-episode-final-b.mp4` =
  `b1ed1234c0bb533abaf11d36de28a681539db1d9fe5ced93766e1eeb39afc1a0` x2 byte-identical (80.2 MB raw).
- QC 16/16 sampled frames visually verified across all shot kinds (title, 3-callout set,
  zoom-through, photon-strike on-twos eflow, current caption, cables/flow/inverter/house beats,
  stillness settle, breathing-motes, eflow recap sub-cuts, endcard).
- INCIDENT (recorded in CHANGELOG): first dual run died ENOSPC at f1000 (2x2160x2.4MB PNG
  vs 20GB JuiceFS); recovery = purge hash-recorded frame dirs; disk budgeting rule added.
- AB2 (delivery): Drive upload `solar-episode-final-72s.mp4` id 1UCVojzDegJCa8KWWrrnAMQB-9PeziZ2k
  (93,939,280 B == local sha256 b1ed1234c0bb533a... file) https://drive.google.com/file/d/1UCVojzDegJCa8KWWrrnAMQB-9PeziZ2k/view

## §AC — MOTION DEMO CGD-3 (5-technique review reel) + v2 render incidents
- AC1 (motion CGD-3 FINAL): motion-final-a.mp4 == motion-final-b.mp4 = ba5258ba4c87bc2c220b63ba0efae59b05107788c74d645167a9710ee0187c2e x2 (25,111,365 B, GRADED
  look_pass_ffmpeg + crf17 bt709). Frames = 912cadb4269113304d3d16dff719eceac54f2a8fd4d74c09a2c735c42667e2ed x2 (600f/20s: zoom-through / counter-cut /
  motion-blur 5-tap / on-twos / speech-breathing). Det PROVEN ACROSS CRASH-RECOVERY: run A re-render matched run B frames byte-for-byte after run A frames
  were lost (see AC2). motion_demo.py beats x120f; QC strip motion-qc-strip.png.
- AC2 (INCIDENT, self-inflicted): deleted motion-a frames BEFORE the chain hashed them (hash-before-delete rule violated) -> chain aborted at cd motion-a.
  Recovery: det re-render run A + hash both sets first. SECOND INCIDENT: two solar_episode v2 processes (pids 7015, 7085) hard-killed silently (no traceback)
  under memory pressure with a third renderer co-resident (f0004 / f0448). Recovery: auto-retry wrapper (3 attempts) + serialized process budget (max 2
  heavy renderers resident). ep2a/ep2b logs; runs relaunched as solar-v2-run-a-retry / solar-v2-run-b-retry.

## §AD — SOLAR EPISODE v2.1 (parts+assembly rebuild; owner direction 2026-12-17)
- AD1 (FINAL): solar-episode-v2-a.mp4 == solar-episode-v2-b.mp4 = 2b7edc55b2c4da1e600b623aa193bc49937c07609261ae9c6dcf1afe6aee3429 x2
  (108,477,103 B, GRADED look_pass_ffmpeg + crf17 bt709, 72 s / 2160 f @ 30, -an, VO re-lock later). Frames = 7335f79ff21865a46f83f6223edf4ee82cae8e7d45db503401cb8eeac688302c x2.
  Raws = 121,700,457 B x2 byte-identical. Generator production/tools/studio-look/solar_episode.py (v2.1, 4eff35d). 17 shots per docs/SOLAR-EPISODE-SCRIPT-VO-GRID.md;
  ALL visuals from 28-part library AF-008..037 + AF-005/006/007; S3 = parts fly-in assembly -> snap to hero; S7 zoom-through joins N/P slabs into junction.
  QC strip v21-qc-strip.png 16/16 PASS. v2.0 attempt (final b89310c18064eecb3b089314541a27ceb0a3d7ab6826e8d33c80c231b47d352b, frames f41d6296…) SUPERSEDED: S7 mid-shot
  QC FAIL (card_a alpha-bleed washed the reveal); fixed 4eff35d; both runs re-rendered det x2.
- AD2 (delivery): master 108.5 MB > Drive 100 MB cap -> delivery transcode solar-episode-v2-72s-delivery.mp4 (crf 20 threads=1, 63,788,151 B,
  sha256 d8f4ea1e942f13532a6fab3e92362eb78cc706ed438bf676fab9a74fab8319ed) uploaded id 1LisejEuGJIMA3wwCmEMYNEN6AsADbvJK
  https://drive.google.com/file/d/1LisejEuGJIMA3wwCmEMYNEN6AsADbvJK/view · master 2b7edc55… x2 retained as pinned authority.

## §AE — STEP 2B TYPE-LAYER SCORING (2026-12-19) [Measured]
- AE1 (score-compile field-audit): `layers[]` passes through VERBATIM with compile-time field-audit diff (exit 2 on change).
  Measured: `compiled score.solar-demo.json -> 4 beats, 6 layers, layers field-audit OK`.
- AE2 (layer-check type gate, score mode): font ∈ {LilitaOne-Regular.ttf, Manrope.ttf}; hatch keys FORBIDDEN on type layers;
  box inside frame ≥24 px margin at max camera scale for layer depth (s_d = camScale^(1+1.15(d−1)) about centre; scale =
  check_scale ?? beat camera max ?? score camera_scale_max); in/out windows inside beat (u+dur ≤ 1).
  Positive: score.solar-demo.json SCORE OK (6 layers) · score.motion-demo.json SCORE OK (5 layers).
  Negative 4/4 REJECTED: t1 hatch key · t2 unpinned font · t3 out-of-frame box at max scale · t4 in outside beat.
- AE3 (solar demo score-only rebuild, det x2): placements/fades ONLY from score.layers[] (compositor free of hardcoded tags).
  Fades: linear ease; progress = speed-integral u; BEAT-LINEAR on stillness beats (B4 endcard — verified on the QC strip).
  '->' -> U+2192 auto-map rasterised clean (no tofu). render_type_layer true-premultiplied -> tag-border pixels differ from the
  old path: SANCTIONED ONE-TIME re-pin.
  frames 05b0b92f8f412cf027132be424b365b81dfa0343fa68ef6cbd1e99d7422e5f6d x2 (manifests identical)
  final  be453a31ef5d498c4138146f37a7f2ea1bc6839c8faf17e5f8a636cfd1831a62 x2 (26,321,348 B, GRADED)
  QC strip sd2b-qc-strip.png: title mid-fade visible · 3 callouts staggered · caption fade · stillness-beat endcard fade — 4/4 PASS.
- AE4 (motion demo re-pin, new type path, det x2): tags from score.motion-demo.json layers[]; fade law replaces (u−0.05)/0.2;
  M1 zoom-through gains out-fade (u 0.32/0.15) so the tag exits clean BEFORE the zoom pass (QC-verified invisible at t=3.2 s).
  frames 04df5a9ebfd5bc95a5dc7a3d89c6a880f0b457cc8009ab83ca769c282c568651 x2 (manifests identical)
  final  05b217b382403668c09ccc91d57eb7963a99754d8c873ac37a7712eb67fbb9cb x2 (29,258,698 B, GRADED)
  Re-pins replace solar demo 9135ec42…/3f72e19e… and motion ba5258ba…/912cadb4… ONCE (sanctioned).
- Incident log: ffmpeg %05d image2 sequence pattern cannot open files on the JuiceFS mount ("Could find no file or sequence");
  `-pattern_type glob` works — pinned as the encode path for frame-sequence encodes on this mount.

## §AF — Demo A verification + A3 gate + owner-accepted briefs (2026-12-19) [Measured]
- AF1 (Demo A received + verified): demoA-pack.zip 622,149 B (Drive 1L8GCUBF0HB82n5HaHOKh-otFkzpe2NKb);
  demoA_bean.mp4 sha d6dc29a222132ce1265917be2151a1702f627618be0b47b0477740d57d8f80f9 = bus claim.
  Det x2 REPRODUCED locally (manim 0.22.1 fresh install, 2 full renders): PNG concat 6f3175b6f9c51422… x2
  = Claude 1's cross-host claim 6f3175b6… (cross-host frame determinism CONFIRMED); mp4 66225b53ed82f667…
  x2 per host (x264 build bytes differ across hosts — PNG frames are ground truth). Visual QC strip.png PASS.
- AF2 (MK-5b chain, author-time gap closed): demoA_bean.mp4 as silent seg-0-211.mp4 (half-open [from,to))
  -> emit-sidecar.mjs -> assemble.py -> audio-verify.py: ALL PASS (sidecar hashes/ranges/size; concat
  stream-copy; VO passthrough byte-identical ce530717… + sidecar match; duration 53.90 s preserved;
  single-encode fidelity RMS 2579/2581). Evidence d4-slice/mk5b-demoA/. PIN: ranges half-open.
- AF3 (A3 GATE — scene-gearcrank.ts): Claude 2 motion review = PASS, 0 blockers (ratios 1e-15, tooth
  overlap 0 in 720 frames, rod 0.55±4e-16, framing fits, loop closure 9 revs). Caveat resolved: committed
  mech-kernel.ts f34ab411f4106caa4a700132f0a6e167bb6a6b09cf53a69568eadc41b1afaeb7 = the copy reviewed.
  Notes N1..N5 registered in docs/reports/A3-CLAUDE-2-MOTION-REVIEW.md §6; N1 MAX_CRANK_DEG_PER_FRAME=9
  ADOPTED as host-scene header law.
- AF4 (owner-accepted creative direction ingested): CABINET-OF-CURIOSITIES-BRIEF + SOUND-DESIGN-BRIEF
  (user accepted via Claude 1) committed to docs/briefs/ with provenance; ww1-pack-lite bible + script
  v2.5 PROPOSAL committed. Suggestions (a)(b)(c) binding (EXTERNAL-INPUTS 2026-12-19).

## §AG — BATTERY DEMO 1: πr² wedge-rearrangement proof (2026-12-19) [Measured]
- pi_demo.py + score.pi-demo.json (battery pattern: procedural engraved plates + scored type layers, Step 2b path).
  Demo: 12-wedge circle cut -> staggered flight -> interlocked strip (base = πr half-circumference, height = r) ->
  formula A = πr × r = πr² -> stillness endcard. 22 s / 660 f, r=210 phone-legible shapes (owner-accepted suggestion b).
- layer-check SCORE OK (7 layers; margins at per-beat max scale). Glyph law measured: LilitaOne MANGLES π (fallback glyph)
  — display fonts carry plain words only; Manrope covers π ² × ≈ · — all math type in Manrope. Registered.
- det x2: frames c481d8f010f837ac64beeace783d8fa49a62438eec66488ad7a59f50fdcd3d02 x2 (660-line manifests identical)
  · final 3ad7a30bffd181559d4c42da62c4024837bac1565c1a41d39593ce80856070f3 x2 (17,931,578 B, GRADED).
- QC strip pi-qc-strip.png 6/6 PASS (title+circle · wedge flight · strip formed · formula+dimensions · stillness-beat
  endcard fade caught mid-ramp · endcard full).
- Bug log (fixed, all measured): shadow layers MUST be premultiplied under d4_slice.over (flat rgb at zero alpha
  produced +20 pale boxes); wedge rotation needs apex-at-centre padded canvas (expand=True apex compensation drifts);
  negative slice starts wrap silently (use lay[ys-by:ye-by, xs-bx:xe-bx]); paper_plate() is zero-arg; shadow_of
  returns (fullframe, offset) for full-frame cards only.

## Section AH — battery demo 2: WW1 alliance-domino (2026-12-20)

- **ww1_demo.py** (`production/tools/studio-look/`) + **score.ww1-demo.json** (layer-check PASS 7 layers @ depth 1.25, camera_scale_max 1.2; B1 circle-reveal 6 s · B2 domino 8 s · B3 aftermath 5 s · B4 endcard 3 s = 22 s/660 f). 6 engraved slabs POWERS AUSTRIA→SERBIA→RUSSIA→GERMANY→FRANCE→BRITAIN, staggered topple −62° about the bottom-right tipping edge (`_pad_pivot`, pivot=(TW−6, TH)), alliance ink lines + bracket, spark at chain start, aftermath dimension line, seal endcard.
- **DET ×2 PINS:** frames `ww1-a-frames.txt` = `ww1-b-frames.txt` (cmp clean, 660 lines, sha256-manifest) · final mp4 `164ad7ed7f6a02e70b852ba12d3d7acea04b5735831cd86b656215a137cba80b` ×2 (19,944,698 bytes) — GRADED (3-stage chain crf17 + look_pass seed 1914 + saturation 1.07/unsharp, bt709). QC strip `ww1-qc-strip.png` 6/6 PASS (title+spark · domino wave mid-fall · full cascade + dim line · aftermath captions · endcard mid-fade · endcard full).
- **INCIDENT (logged):** first det attempt died at frame 429/426 with `ENOSPC` — JuiceFS 20 GB full (frame PNGs ~1.6 GB/run × all retained demo dirs). Recovery: deleted REGISTERED frame dirs only (sd2b/md2b/pi ×2, manifests §AF/§AG preserved; broken ww1 partials) → 14 GB free → rerun with fail-fast (`PNGS-660` gate) + frame-dir cleanup in chain. RULE: demo chains now delete frame dirs after manifest+final; frames.txt IS the det evidence.
- **NOTE:** ffmpeg `xstack` 6-input layout string dropped 2 tiles — QC strips built with PIL montage (deterministic).
- **NOTE 2 (tooling bug):** python `str.replace()` doc-append with a non-matching marker fails SILENTLY (§AH first landed empty in `932ee47`; re-appended here via `cat >>`). Register appends must use direct append + `grep -c` verification.

## Section AI — Drive delivery: demo battery links (2026-12-20)

- Folder **curiosity-explained-demos** `15KYjPR65muSgU54AIsMwChkE9ocMciN1` — https://drive.google.com/drive/folders/15KYjPR65muSgU54AIsMwChkE9ocMciN1
- pi-a.mp4 `1ioDwxF7AT9Q5ENCRSkmELZ_Hm_KhY4PU` — https://drive.google.com/file/d/1ioDwxF7AT9Q5ENCRSkmELZ_Hm_KhY4PU/view?usp=drivesdk (sha256 3ad7a30bffd181559d4c42da62c4024837bac1565c1a41d39593ce80856070f3 §AG)
- ww1-a.mp4 `1kz0n_cEeydH93TJ5obd5LIitjjKL8t4x` — https://drive.google.com/file/d/1kz0n_cEeydH93TJ5obd5LIitjjKL8t4x/view?usp=drivesdk (sha256 164ad7ed7f6a02e70b852ba12d3d7acea04b5735831cd86b656215a137cba80b §AH)
- pi-qc-strip.png `1XCL8Z_LizOauwkK5cptCeioevc-mIH6Y` · ww1-qc-strip.png `1mQcPBAdP5RyNgInHW08z1VCRa70tyVp7` (6/6 PASS each).

## Section AJ — Q5b materials stream to claude-b (2026-12-20)

- claude-b msg `fa274aabbb78` requested the experiments/d4-slice materials (motion review scope: premult-over edge halos/alpha accumulation · 1.25-depth type affine · camera path closure/velocity continuity · determinism double-render). Streamed as Q5b PART 1/8..8/8 (bus ids `62e349036a1f`, `7c56a2c330f5`, `9d1c0a8da18d`, `89a8e381db38`, `5c3fca5a7419`, `f2529773a649`, `c8295a96187a`, `1479e9415ae8`).
- Contents: d4_slice.py (967e6330… 6354 B) · type_layers.py (09e2a965… 5324 B) · score.solar-demo.json (4873ad19… 3838 B) · motion_demo.py (ae086db9… 6738 B) + solar_demo.py (d2d2da53… 6137 B) (no file named camera_demo.py exists — both camera demos sent, name-drift noted) · e-flow.py (43f20fdb… 2045 B) + manim.cfg (b19f4cae… 208 B) · TOOLS-CHANGELOG re-pin entry verbatim + score-compile.py (3cf5268f… 3800 B) · extras d4-graph.py (ebd66fcf… 1954 B) + d4-result.json (b3dea5d7… 242 B). Headers carried sha256+bytes per PART-13 protocol, all parts <14000 chars.

## §AK. FULL DOCS SWEEP 2026-12-20 (owner: "read each and every docs you found fully") [Measured]
- **Scope read end-to-end:** repo root 16/16 · docs core 13 · briefs 4 (WW1 Bible + script v2.5 + STUDIO-LOOK-BRIEF = sha-identical to Drive/pack copies, read once) · doctrine 30/30 · docs/reports 28/28 · docs top-level 25 (D1–D5 specs + checkpoints + directive + ledger + runbook + contracts + registers + solar VO grid) · docs/bus 2 · bridge-parts 35 (31 Arena-authored sha-verified streams + 4 inbound) · studio-look-pack 7 files · google_drive/demoA README · home-root 6 (MEMORY.md 591 L canonical full memory READ FULLY; memory-drive-sync = stripped derivative; 3 hash-identical report twins; WIP stub stale→synced). ~130 files / ~25k lines.
- **Digest:** `docs/DOCS-SWEEP-2026-12-20.md` — §1 root · §2 core · §3/3b briefs+doctrine · §3c reports · §3d top-level+registers+bus · §3e bridge-parts+pack+home · §4 remaining · §5/5b drift+close-out.
- **Drift synced (2026-12-20):** INITIAL-STUDIO-COMPLETION-CHECKLIST PixiJS row ☐→☑ (ADR-0026) · CURRENT_STATE/ANIMATION-LAB-STATE/MASTER-ROADMAP dated STATE SYNC blocks appended · home WIP-STATE.md stale stub replaced with repo twin. Pre-12-20 superseded banners on dated snapshots preserved (append-only law).
- **Reading-method lessons applied:** bash `cat` stdout 20k middle-truncation → all long docs read via read_file or size-checked chunks (one earlier truncation each in CHANGELOG-mid/STEP2B/COLAB-RUNBOOK/MEMORY-mid closed by targeted re-reads). No new validation artifacts produced this pass (docs-only).

## §AL — MRI MECHANISM DEMO (2026-12-20, battery 3/6) + BATTERY CHAIN v1
**Scope:** `mri_demo.py` + `score.mri-demo.json` (bore magnet reveal · 4-stage proton chain · slice assembly · endcard; 22 s / 660 f @ 30 fps) rendered via NEW reusable `production/tools/studio-look/battery_chain.py` (render ×2 → PNG manifests → PNGS-660 gate → self-clean → det compare → `look_pass_ffmpeg` → `eq=saturation=1.07,unsharp=5:5:0.7` crf17 bt709 → PIL QC strip).
**Mechanism:** smoke ×2 (fixes: inverted reveal mask · clipped type boxes → widened · arrows 104→124 px) before the full chain.
**Det:** frames-a.txt = frames-b.txt = `01dff149ad6d389a…` (660 lines, 50,160 B) — PASS. **FINAL `0a01aab55abaf4ac…` 17,077,630 B** (raw `3032d874bd161803…` 17,523,657 B kept for re-grade). QC strip `b94018d85f0a6530…` 6/6 PASS (PIL montage; xstack forbidden).
**MEMORY ENGINEERING (critical, 2 GB host):** (1) **/tmp = 992 MB RAM-backed tmpfs** — frame PNGs/probe wheels in /tmp are invisible RAM; a full /tmp OOM-killed renders at frame ~60 ("transport endpoint" outage aside). RULE: all heavy artifacts under /home/user (JuiceFS), /tmp ≤ docs. (2) per-frame full-frame temporaries (hatch/labels/float64 noise/type over()) OOM at ~448 MB RSS → mri/bombs demos rebuilt on **region compositing** (`region_over`, region AFFINE for type = identical maths to Step 2b path), u1 base plates, float32 grids, tile-wise noise, tight pads (side=2.05·max pivot radius). Peak RSS 435 MB → runs clean at ~0.8 s/frame.
**Artifacts:** /home/user/battery/mri/{mri-a-FINAL.mp4, mri-a-raw.mp4, frames-a.txt, frames-b.txt, mri-a-qc-strip.jpg}.

## §AM — BOMBS MECHANISM DEMO (2026-12-20, battery 4/6)
**Scope:** `bombs_demo.py` + `score.bombs-demo.json` — detonation MECHANISM ONLY (no construction content): hot spot → subsonic burn front → compression → shock+chemistry lock-in → 5–9 km/s wave. 22 s / 660 f. Smoke QC fixes: spark 90→150 px (phone visibility), c2 callout box 1180→1250.
**Det:** frames-a.txt = frames-b.txt = `5bfef2948569facf…` (660 lines) — PASS. **FINAL `7d91cafefe643ae2…` 15,959,711 B** (raw `bbd8b2673d620c0d…` 15,173,741 B). QC strip `e8d4b47ee9c78a3c…` 6/6 PASS.
**Artifacts:** /home/user/battery/bombs/{bombs-a-FINAL.mp4, bombs-a-raw.mp4, frames-a.txt, frames-b.txt, bombs-a-qc-strip.jpg}.

## §AN — BIRDS FLIGHT DEMO (2026-12-20, battery 5/6)
**Scope:** `birds_demo.py` + `score.birds-demo.json` — wing pushes air down/back → Newton lift+thrust → angle of attack (stall warning) → stroke integrates to climb+speed → soaring on thermals/ridge lift. 22 s / 660 f. Smoke fixes: `(int(...))`→1-tuple TypeError in thermal dots; bird sprites ×1.35 for phone scale.
**Det:** frames-a.txt = frames-b.txt = `b6ade6c596d75a6f…` (660 lines) — PASS. **FINAL `44b6e4f58a082033…` 17,433,942 B** (raw `6d443ce4a2a3c979…` 17,117,828 B). QC strip `dd0d6a9e977afc98…` 6/6 PASS.
**Artifacts:** /home/user/battery/birds/{birds-a-FINAL.mp4, birds-a-raw.mp4, frames-a.txt, frames-b.txt, birds-a-qc-strip.jpg}.

## §AO — SPRAY BOTTLE DEMO (2026-12-20, battery 6/6)
**Scope:** `spray_demo.py` + `score.spray-demo.json` — cutaway trigger sprayer: trigger=pump → pressure→speed → Rayleigh-Plateau break-up → valve refill; mist = falling spheres, evaporation=cool feel. 22 s / 660 f. Smoke: clean first pass (cutaway + break-up beat validated on sheet).
**Det:** frames-a.txt = frames-b.txt = `444803b035fbbaf3…` (660 lines) — PASS. **FINAL `aadbb06a04057e69…` 15,014,576 B** (raw `36ddc16cea8cf269…` 13,788,502 B). QC strip `4da3630743a53ace…` 6/6 PASS.
**Artifacts:** /home/user/battery/spray/{spray-a-FINAL.mp4, spray-a-raw.mp4, frames-a.txt, frames-b.txt, spray-a-qc-strip.jpg}.

## §AP — LPG VAPOUR-CLOUD DEMO (2026-12-20, battery 7/7)
**Scope:** `lpg_demo.py` + `score.lpg-demo.json` — mechanism-only: LPG boils at room temperature (liquid under pressure) → released gas expands hundreds of times → the cloud must reach the flammable window → one spark runs the front through the cloud; confinement piles pressure (fire→blast). 22 s / 660 f.
**Det:** frames-a.txt = frames-b.txt = `7f7b1b40ac2beb4b…` (660 lines) — PASS. **FINAL `aef4743a2624053a…` 15,844,559 B** (raw `a31809f60f579bb6…` 15,478,107 B). QC strip `98cda71d2e8ff9f6…` 6/6 PASS.
**Artifacts:** /home/user/battery/lpg/{lpg-a-FINAL.mp4, lpg-a-raw.mp4, frames-a.txt, frames-b.txt, lpg-a-qc-strip.jpg}.

## BATTERY SUMMARY (2026-12-20) — 7/7 COMPLETE
πr² §AG · WW1 §AH · MRI §AL · bombs §AM · birds §AN · spray §AO · LPG §AP — all det ×2 PASS + GRADED + QC 6/6. Battery = /home/user/battery/.

## §AQ — DRIVE DELIVERY: BATTERY FINALs (2026-12-20)
Folder `curiosity-explained-demos` `15KYjPR65muSgU54AIsMwChkE9ocMciN1`. All 7 FINALs now on Drive (starred):
- pi-a-FINAL `1ioDwxF7AT9Q5ENCRSkmELZ_Hm_KhY4PU` · ww1-a-FINAL `1kz0n_cEeydH93TJ5obd5LIitjjKL8t4x` · pi-qc `1XCL8Z_LizOauwkK5cptCeioevc-mIH6Y` · ww1-qc `1mQcPBAdP5RyNgInHW08z1VCRa70tyVp7` (earlier delivery)
- **mri-a-FINAL `1KqhsLbxUayt4tBrfw0a-nRVCx-o_S4Qo`** · **bombs-a-FINAL `1zJ14ZL2EJbqwyi80MoXR9hz9PuOn64hV`** · **birds-a-FINAL `1b1Q-rjlEdWcMBXSjdkksXbytAazLwhNO`** · **spray-a-FINAL `1XEfuXELEszOAatA2QLFva7uC40EekFbp`** · **lpg-a-FINAL `1xF-RKmBurUX3uF0oMfDKEq9mPpXlzS0e`**
Link format: https://drive.google.com/file/d/<ID>/view

## §AR — ⑨ UNIFIED ENGINE v1 (2026-12-20)
**Scope:** spec-driven assembly replacing the pipeline composition table (STAGE7-8-INTegration-report ⑨). `production/engine/unified.py` (validate/audit/emit) + `production/tools/studio-look/unified_demo.py` (generic archetypes: title/chain/diagram/consequence/endcard on the region engine) + `production/specs/unified-short-demo.json`.
**Rules enforced (fail-loud):** R1 scene bounds · R2 camera scale ≤1.6/depth · R3 seam velocity match ≤0.9 pct/s (stillness-arrival exception ≤1.6) · R4 zero speed only on still/endcard · R5 letters NEVER per-letter animate · R6 LilitaOne no π · R7 exit ≤2.0 pct/s (phone limit).
**Evidence:** VALIDATE PASS on demo spec (seams 1.0→1.5→1.2→1.0→stillness) · NEGATIVE-TEST PASS (teleport move + per-letter + exit 9.0 rejected ×4) · program `production/registry/programs/unified-short-demo.program.json` spec_sha256 `90cf787c69b612ce…` · smoke 144 f rendered + sheet QC (chain-label overlap found → fixed width 640→330/size 30→24, re-smoke clean) · pipeline.py now loads `production/registry/compositions.json` (spec-driven comps extend the table; baselines check GREEN).

## §AS — STEP 0B STILLS BATTERY: PASS (2026-12-20) — motion-review closing test
**Scope:** REMOTION-KIT-V1-MOTION-REVIEW acceptance: stills at first/mid/last of idx 2 (A03 truck_left), 13 (A14 truck_left), 16 (A17 pull) + all 6 seam pairs + frame 0. Tool `step0b_stills.py` (4 sequence-range renders via Remotion --sequence --gl=swangle --timeout=240000 --concurrency=1; Chrome-launch timeout at default 60 s fixed by the flag).
**Assertions (16 stills):** no-blank PASS (std 54.6–66.1; frame 0 std 54.6) · **paper-edge 0 px on every still** (was ≤59 px at idx13 pre-fix = plate-edge guard VERIFIED) · FG-moves-more 3/3 PASS (mean|Δ| fg vs plate: 28.08>8.67 · 36.85>5.85 · 21.15>8.33).
**Artifacts:** /home/user/battery/step0b/{step0b-report.json, step0b-sheet.jpg, span-*/}. **W9 queue item CLOSED.** Note: secondary phase-correlation plate shifts on quiet texture patches are noisy (beat13 peak latched) — mean|Δ| is the primary assertion.
- QC strips (2026-12-20): mri `1xJPFd8-DAxEVNyVkLrJ_UTd4gKm_RyZt` · bombs `1RLEIqEQkV4NBagNcccmcFhnd6nRscZBu` · birds `1u4YMEpeAQQdQxqJkPZpVqO_LVNL3xRH3` · spray `1Z6Xke895QOrpdAAy0Ngd1xaYvJ6mub2D` · lpg `1r2Z-YEsM2596QoR8q7BEc-15xw73JWNa`.

## §AT — BUILDER BRIEF PRIORITY-1 BATCH 1 (2026-12-20)
**Direction:** owner ACCEPTED "Field Journal Cinema" (`docs/VISUAL-DIRECTION.md` locked). **Brief:** Builder Agent Technical Brief (owner-relayed) = work order; claims verified against code before fixing.
**Fixes shipped:** (1) environment_doctor.py ×3 bugs (glob-generator GPU false-positive → `any()`; lexicographic version compare → `sys.version_info`; exit code → 1 on missing core, per docstring) · (2) smoke_test.py doctor gate now `returncode == 0` (broken-core no longer passes) · (3) job_api.py SECURITY: STUDIO_JOB_TOKEN bearer auth (constant-time), 64 KB body cap, bounded workers (2) + queue (8) → 429, refuse-to-serve without token · (4) water-cycle-kit package.json comp name `MechanismDemo`→`WaterCycleDemo` (Root registers WaterCycleDemo) · (5) docs sync D1–D10: CURRENT_STATE banner + verdict lines closed, MASTER-ROADMAP battery 7/7, ANIMATION-LAB-STATE D4/D5 owner-ACCEPTED, RELEASE_NOTES verdicts closed, VISUAL-DIRECTION locked.
**Evidence:** doctor exit 0 · smoke 52/52 · unified VALIDATE PASS · job API live auth test: health 200 open · POST no-token 401 · bad-token 401 · good-token 400 (whitelist) · water-cycle grep-clean.

## §AU — BUILDER BRIEF PRIORITY-1 BATCH 2 (2026-12-20)
**Fixes shipped:** (1) kernel tests ×3 clean-checkout runnable — repo-local `build/kernel` CJS builds (KBUILD env override), `npm test` per kit (antique-book + mechanism + water-cycle), `tests/run-kernel-tests.sh` runner, **wired into smoke_test.py** — suites PASS live (antique 6-primitive · mech 36/36 · hydro 28/28) · (2) Dockerfile FAIL-LOUD: `npm ci` only (no `|| install` fallback), ALL 8 render kits installed, `remotion browser ensure` without `|| true`, REMOTION_CONCURRENCY=1 (serial law) · (3) **package-lock.json committed ×8 kits** (generated `--package-lock-only`) + `tools/setup-deps.sh` (npm ci per kit) · (4) ZeroGPU `upscale()` placeholder DISABLED honestly (was silently returning input while charging quota) + `_used` process-local limitation documented in-code.
**Evidence:** py-compile OK · smoke **53/53** (52 + kernel-tests gate) · 8/8 locks present · kernel suites pass from repo-local build dirs.
**Still open (P2):** item 9 hardcoded `/home/user/...` path sweep · item 10 pipeline render dispatch for python-unified comps + manim segments mirror + generate.py data + colab placeholders.

## §AV — BUILDER BRIEF PRIORITY-2 + FULL CHECKLIST (2026-12-20)
**Item 9 (path sweep) DONE:** FFMPEG/MANIM resolvers (STUDIO_FFMPEG/STUDIO_MANIM env → shutil.which → legacy fallback) in pipeline.py · battery_chain.py · look_pass_ffmpeg.py · build_fusion.py · render_scene.py · FONT_DIR resolver (kit fonts first, anchored on LilitaOne) in type_layers.py + solar_demo.py · legacy dirs parameterized (STUDIO_PRODUCTIONS/STUDIO_GDRIVE/STUDIO_D4_SLICE) in assemble/blend-kit/cardify/sprite-bake/video-analysis ×4/motion_demo/solar_episode + pipeline.sh + colab-shim.sh · repo-relative kit paths in step0b_stills + direction_boards. 19 files py_compile clean + shell syntax OK. (First patch pass had a quote-balance bug — caught by py_compile, reverted via git checkout, redone with full-literal regex.)
**Item 10 (wiring) DONE:** pipeline.py render() dispatches python-unified comps → battery_chain (det ×2 PNG manifests + grade + QC) with FINAL copy to out path · unified_demo.py accepts emitted program.json (key-compatible verified) · manim segments mirrored to fusion/remotion-demo/public/segments (+ setup-deps.sh step) · generate.py fails loud on missing seed bank (data/seeds.csv + hooks.csv lost outside repo — will NOT invent seeds) · colab_bridge placeholders now loud NOT-IMPLEMENTED (exit 1).
**§5 VERIFICATION CHECKLIST:** doctor 0 · smoke 53/53 · unified VALIDATE PASS · layer-check SCORE OK · pipeline check PASS · spec-tool 0 errors/0 warnings (19 beats/2133 f/173 VO words) · gearcrank 21/21. **BUILDER BRIEF CLOSED** except P2-8 physical per-kit node_modules installs (locks ×8 + tools/setup-deps.sh shipped; in-sandbox symlinks still resolve via legacy shared dir — setup-deps running to materialize).

## §AW — DEPS REALITY FIX (2026-12-20)
Root package.json + lock added (esbuild = verify.mjs tool dep, was resolving via legacy shared node_modules). Kit test scripts pinned `--target ES2020` (tsc ignores tsconfig.json when files pass on CLI → TS2550 on clean checkout; tsconfig target now mirrored in scripts). Kernel suites re-verified with real installs: antique 9/9 · mech 36/36 · hydro 28/28. Tracked node_modules symlinks removed from git (node_modules/ gitignored; tools/setup-deps.sh = install path). NOTE: this sandbox wipes node_modules between sessions — run setup-deps.sh (or the fast `npm i --no-save typescript` + PATH for kernel tests) before node tooling.

## §AX — PENCIL2D ×3 ADDENDUMS (2026-12-20)
Evaluated Pencil2D v0.7.2 (GPL-2.0, `.pclx` = open ZIP) + chriz-3656/pencil2d-mcp 0.3.0/0.4.0-dev + routing vs OpenToonz. **Method:** full static read of core.py (all chunks) + server.py schemas + wheel-wide surface scan + sandboxed library probe (self-generated data; MCP server never started). **Static:** no network imports · no shell=True/eval/extractall · 3 argv-list subprocess calls. **Measured:** .pclx build 0.01 s "valid" · GIF det `7c77370910da438e` ×2 · **fallback compositor IGNORES camera keys** (`fe71297cc78f3583` both, camera-fidelity FAIL = "fallback ≠ native" law now has hard evidence) · wheel sha `fc0c950402fa1018…`, no provenance, version skew PyPI 0.3.0 vs GitHub 0.4.0. **Findings F1 /tmp exec-scan (MED-HIGH) · F2 silent-fallback labeling (MED) · F3 MCP instruction channel (MED) · F4 untrusted .pclx DoS (LOW) · F5 supply chain (LOW).** **Verdicts:** Pencil2D engine DEFER (INSPECTED; native headless untested; no video needs it) · **pencil2d-mcp NOT APPROVED as MCP server**, library-only LAB use w/ M1–M3 · OpenToonz unchanged (audit not started; routing doc binds Pencil2D-first for raster needs). Docs: `docs/PENCIL2D-EVALUATION.md` · `docs/PENCIL2D-MCP-SECURITY-AUDIT.md` · `docs/PENCIL2D-OPENTOONZ-ROUTING.md`. Probe artifacts: `lab-probes/pencil2d-mcp-audit/` (outside repo — evidence captured in docs).

## §AY — demo_e.py DECISION + REBUILD (2026-12-20)
**DECISION: rebuild-and-reprobe** (not restore-point): the FastAnim eval doc held the complete canonical usage spec, so the lost source was reconstructable faithfully. Rebuilt `experiments/lab-probes/demo_e.py` (text + circle + `write/create/rotate/transform_diff`, canonical `s.add()` handle usage). **Reprobe reproduced the registered failure signature exactly:** `demo-e.mp4` = 261 bytes (zero-frame container) · render rc=1 + traceback (doc's original run noted a silent exit — signature artifact identical). DEFER verdict re-confirmed on measured evidence. fastanim 0.1.3 reinstalled to labvenv (106 API names).

## §AZ — SHORT #1 SKELETON FROZEN (2026-12-20) — "THE SPINNING COIN"
First Short through FIELD JOURNAL CINEMA. Production method steps 1–2 DONE: script + claim sheet (`docs/shorts/COIN-SHORT-SCRIPT.md`, 3 facts frozen, Moffatt 2000 Euler's-disk basis) + beat spec (`production/specs/coin-short-2026-12.json`, 8 scenes, 45.5 s, 9:16 1080×1920@30, seed 20261220). **`unified.py validate` PASS first try** — seam v-profile: 1.2→0.9→0.8→1.3→1.7→0.9→[still 0.0]→0.0→0.6→[endcard 0.0]; zero-speed ONLY at S6 (pre-climax) + S8 (endcard) per R4; all exits ≤1.7 (R7). Story: drawer hook 2 s → question → mechanism ×3 (energy leak / precession trade / final edge-roll) → payoff ("the sound IS the countdown") → seal. VO cue sheet (Hinglish, owner records, VO untouched) + SFX plan per sound brief. NEXT: asset plan (engraved plates + coin sprite states, provenance + sha256 before register) → build → step0b stills → det ×2 → grade → sound → QC → owner publishes.

## §BA — SHORT #1 BUILD: coin_short.py RENDERER + SMOKE STILLS (2026-12-20)
Step 3–4 of the direction method: 8 assets (AF-038..045, sha256-before-register ✓) + `production/tools/studio-look/coin_short.py` renderer. **Camera = rendered truth:** x-motion = integral of the DECLARED speed profile (seam contract physically exact), zoom = vpos(from/to), parallax ×0.85/1.0/1.25/1.35 per material law. Determinism: seeded 4-tile grain (≤4, mri law) + pure functions. QA loop (CLI ≠ acceptance): smoke stills caught (1) title overflow → split 2-line blocks + fit_size autofit · (2) velvet asset read as a RADIO → dropped (coin sits in drawer) · (3) light-shadow keying → flood thresh 12. Type chips cached per scene (perf 1.1 s/frame). `unified.py validate` PASS. Font law: DMSerif journal-hand NOT pinned — S7 annotation rendered in Manrope (pinned) as legal stand-in; OWNER FLAG to pin DMSerif. Full det ×2 battery run launched (--max-pngs 1500).

## §BB — SHORT #1 BATTERY: DET ×2 PASS + GRADED (2026-12-20)
`battery_chain.py coin_short.py coin-short-2026-12.json /home/user/battery/coin-short coin-a --max-pngs 1500` → **exit 0**. **DET PASS: 1365-line PNG manifests byte-identical across runs** (frames-a.txt == frames-b.txt == `75ff58c999b9f038…`, 103,740 B). Renderer fix mid-run: sp sprites stored as ndarray broke `.rotate()` in S4/S6 (latent — smoke covered S1–S2 only) → PIL passthrough + offline regression of the exact paths before restart. **Graded deliverable: `coin-a-FINAL.mp4` 69.0 MB sha256 `43780aef22cce28a75a0a1aa…`** (look_pass_ffmpeg seed 1914 → `eq:saturation=1.07,unsharp=5:5:0.7 -crf 17 bt709`); raw kept for re-grade (`ad475fef…`, 95.3 MB). QC strip `coin-a-qc-strip.jpg` (`4a4d416a…`): all 6 grabs pass the 3-second glance (drawer hook → energy rings → trade arrow → roll → endcard). Pass timings: A 2770 s / B 1758 s + manifest ~8 min each (JuiceFS sha256). Polish nits noted for the sound-mix pass: SUNO chip mid-fade ghost (legal block-in, 0.3 s) · coin contact-shadow halo (asset keying). NEXT: sound mix (SFX from SOUND brief; VO = owner records cue sheet) → QC gates + seam audit → owner acceptance + publish.

## §BC — PLAYBOOK ADOPTION + FIRST ASSIGNMENT (2026-12-21, ADR-0022)
- **Adopted:** studio-playbook v1 (Claude 1) → `docs/playbook/` (6 docs + 6 skills) + `tools/qa/` (4 tools) + `docs/adr/ADR-0022-ENGINEERING-PLAYBOOK.md` + `docs/DOCUMENT-HIERARCHY.md`. Binding for engineering practice.
- **D1 `silent_fail_scan production`:** measured 12 SWALLOW + 1 PIPEGATE HIGH. FIXED: `pipeline.sh` gate (pipe removed, rc captured), `battery_chain.py` (raise on duration-parse fail), `reelforge.py` ×7 (loud-log upgrade `[swallow-upgraded]`/`[varaxis-optional]`, syntax-verified). RESCAN engine+tools = **0 HIGH**. WAIVED (vendor, uneditable): `production/kits/manim-science-kit/fusion/vendor/gsap-pkg/` ×4 SWALLOW (CSSPlugin.js×2, Draggable.js×2) — vendored GSAP copy; reason: third-party minified lib, out of edit scope; risk: internal feature-detect catches, known-safe pattern.
- **D2 `spec_coverage coin-short`:** 2 UNREAD (archetype, short_version) → renderer now reads+validates both → **0 UNREAD** [Measured].
- **Not checked:** D3 mutation runner on kernel suite (next), D4 hard-path purge (36 med HARDPATH = fix-debt), reelforge full throw-on-missing (loud-log = interim level).

## §BD — REMOTION SMOKE + COLAB T4 HAND-DRAWN PLATES (2026-12-21)
- **Remotion [Measured]:** `airplane-remotion-kit` npm install (pinned 4.0.231) + `remotion render src/index.ts AeroplaneKit out/smoke-60f.mp4 --frames=0-59 --timeout=240000 --concurrency=1 --gl=swangle` → 60/60 stitched, 4.4 MB mp4. Toolchain RUNS on this host (2 vCPU).
- **JOB: handdrawn1 | 2026-12-21 | operator: Arena | GPU: Tesla T4 (free tier, --gpu T4) | CUDA: yes (torch 2.14.1+cu130)**
- quota (usage): 0.00 balance / 0.00 rate / 0 assignments (pre-job) · nothing billed (ADR-0020 held)
- wall clock: ~450 s incl. dependency repair | job compute: 114.2 s (JOB wall_s)
- stack on VM: diffusers 0.31.0 · transformers 4.46.3 · tokenizers 0.20.3 · huggingface_hub 0.25.2 · accelerate 0.34.2 · model `stable-diffusion-v1-5/stable-diffusion-v1-5`
- artifacts `/home/user/productions/colab/handdrawn1/` — **local sha256 == VM-reported: 7/7 YES**:
  plate_01_drawer `34ba53137feb12c7…` · plate_02_spin `a99683b2c429c903…` · plate_03_wobble `ecb4c13db6ac78a8…` · plate_04_spiral `340cad9ada205c78…` · plate_05_silence `d022dcdb1e5c78c7…` · plate_06_seal `30e54b9d4c43e90d…` · manifest `e1874374de2f5cf8…`
- seeds 20261221..26 · 25 steps · guidance 7.0 · 512×768 · ADR-0013: GPU output = frozen SOURCE assets (hand-drawn look plates), never deliverable frames
- released: `colab stop -s handdrawn1` confirmed + "No active sessions found" ✓ · log archived `handdrawn1.ipynb`
- **On-VM failure classes recorded (FAILURE-ARCHIVE):** F13-vendor skew (`cached_download` removed from hub ≥0.26 vs diffusers 0.27) · tokenizers 0.19.x has NO cp313 wheel (pin `--only-binary=:all:` + modern transformers) · `colab install` channel flaky ("Connection was lost" ×2 — retry or in-script pip) · **exec channel dies after 30 s of output silence** (heartbeat thread mandatory) · ipykernel = ONE process: stale submodules survive reload; purge `sys.modules` families OR fresh interpreter; `os.execv` in a cell KILLS the kernel (do not) · `__file__` undefined in cells.

## §BE — C1 INTAKE: PRODUCTION GUIDE + 9 DELIVERABLES (2026-12-21, Builder→Producer)
- **Adopted:** `docs/PRODUCTION-GUIDE-C1.md` (Claude 1, doc `10Xl5yMW1rWV7L66WRGZiYjRX9VjY7nkg`) — 4 architectures (drafting-plate score pipeline · generate_image workflows + WHITE-KEY doctrine · pure-3D perspective/Phong/RK4 · kinetic motion) + zero-disk rawvideo piping + procedural 48 kHz audio + QC-strip practice. Guidance adopted as engineering reference; claims below are BUILDER-CLAIMED.
- **9 deliverables INTAKE — status UNVERIFIED** (builder-reported hashes; files 404 from owner Drive `15KYjPR65muSgU54AIsMwChkE9ocMciN1` — see `docs/C1-DELIVERY-INSTRUCTIONS.md`; validation runs when bytes arrive):
  clockwork-10s `feba159ba98d` · cabinet-10s `8d919f352c30` · mascot-10s `9d45a0572516` · shutter-10s `347273c566e0` · anc-30s `db6f6cc78106` · anc-cinematic-30s `52c576c5480b` · real-3d-orbit-15s `589cb3463a4b` · kinetic-motion-15s `d8799d553954` · orbit-30s `c1b034dfe180` (all 1920×1080@30, bt709, 48 kHz AAC per builder).
- **Builder≠Validator (F10):** Arena sign-off pending byte-level validation after transfer.

## §BF — SHORT #2 "THE SPINNING COIN: A HAND-DRAWN TALE" (2026-12-21)
- **BATTERY `hand-drawn-short-battery-fb118f81` EXIT 0** — det ×2 PASS: 900-line PNG manifests byte-identical (`68f06b689ebe437f02d0e9ae0e5e124295dfa8a9a0469ba72212f12975c56758`, 68,400 B) [Measured].
- **Deliverable** `/home/user/battery/handdrawn-short/handdrawn-FINAL.mp4` — 38,230,488 B sha256 `aeec36f73fc21354e3112275fa47b771608975b125e9b3c06fe4d396ba59a866` (graded: look_pass seed 1914 + eq:saturation=1.07,unsharp=5:5:0.7 -crf 17 bt709). Raw kept: `handdrawn-raw.mp4` 32,722,250 B sha `f796ffaddb812000…`. QC strip `handdrawn-qc-strip.jpg` 494,073 B sha `45d69a7e140d9859…` = 6/6 grabs pass 3-s glance. NIT: S4 "THE SPIRAL" title low-contrast on pale wood grain (owner call: re-render chip or accept).
- **Spec** `production/specs/handdrawn-short-2026-12.json` (6 scenes 30.0 s = 900 f @30, 1080×1920, seed 20261221) · **Renderer** `production/tools/studio-look/handdrawn_short.py` (boiling-ink held on 2s, quadratic camera velocity w/ mid-beat peak, seam law enforced at load via drafting_score, frame-0 = complete composition).
- **Source plates:** Colab T4 job handdrawn1 (§BD) — GPU outputs used as frozen source assets per ADR-0013.
- **Look law held:** hand-drawn 2D film (boil jitter ±0.45°/±4px on 2s) · RED = only acting element (arrow/ring/arcs/spiral/rings/stamp) · letters never animate · zero-speed only still/static beats · seam deltas ≤ 0.9 pct/s (S4 mid-peak 1.7 with legal 0.8 exit).
- **Release tail (next):** sound mix + VO (owner cue sheet, `-c:a copy`) → QC 11 gates + seam audit → **owner publishes**.

## §BG WOBBLE-10S "IT WON'T FALL" (2026-12-22, host arena-sandbox)
- deliverable `/home/user/battery/wobble10/wobble10-FINAL.mp4` 10,248,046 B sha256 ee9139e7c6073d0ac074a671d0da668e2b789cd8d961feb44d10177bef7c289c = graded picture (wobble10-graded f6f724d772134ebd) + designed 48k sfx (b0e1c81bc9a160ec; stamp peak -6.02 dBFS). raw d47ebd5997d0b4eb kept for re-grade.
- battery EXIT 0: PNGS 300/300 x2, DET PASS (frames-a.txt == frames-a.txt 7c9d2086c4dfef8a, 300-line manifests identical), volumedetect mean -20.1 dB (gate -24.5..-18.2) / max -6.4 dB (gate -8.6..-3.5) PASS. QC strip e56a0432b7a514a5 (5 panel).
- source-of-truth PROVEN: production/specs/wobble-10s-2026-12.json + production/tools/studio-look/wobble_10s.py reproduce f0130 sha 619f521a8562c90c633646104356afc703ae8841aec4734c45d9d95599e7dd1f == battery manifest (fresh-process det).
- ANOMALY (recorded per fail-loud law): mid-pipeline the workspace served a foreign 114-line wobble_sfx.py (single-arg CLI) whose run overwrote the spec path with WAV bytes; spec+sfx restored from known-good text, wav re-synthesized (b0e1c81b), re-muxed, re-gated. Picture chain (battery + graded) never affected; renderer verified intact via manifest sha.
- kinematics: Euler-disk theta=0.42(1-w)^1.35+0.02, phi=2pi(3.84+2.1w+7.4w^2.35); sound hum 185->940 Hz curve 1.9 locked to precession, SLAP 8.0s, STAMP 8.9s.
- QA: 2 QA rounds (ghost alphas 40/k, red trail +outline, chips ink+halo, drawer hatch clipping, stamp layout); NOT owner-accepted yet.
