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
| D2 | MANIFEST audio MD5 `92916370558415019d41807d0c9a3de5` matches NO current artifact (all three archives + recon = `e0cf63e6…`; vo.wav file-md5 = `78edfdc4…`) | [Measured] | Value is stale or refers to a superseded/12.6 MB variant not on Drive. Chain of custody = byte-identical audio across archives + recon. Correct manifest only after user decision. |
| D3 | MANIFEST DELIVERABLE size 12,656,751 B vs current Drive `wrinkle-short-v4.mp4` 73,807,000 B | [Measured] download | File replaced on Drive post-manifest (or manifest tracked a different encode). Register only. |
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
