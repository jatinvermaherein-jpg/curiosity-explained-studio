# MIGRATION INVENTORY — what exists, where it came from, migration status
Rule (ADR-0012): migration = **copy**; originals preserved until Stage 3 validation passes and the user authorizes cleanup. Statuses: `migrated` (copy in repo) · `referenced` (external, pinned) · `deferred` · `n/a`.

## A. Owned engine & tool code → `production/engine/` + `production/kits/`
| Item | Legacy path | Version | Licence | Status |
|---|---|---|---|---|
| reelforge.py (spec-renderer) | hinglish-channel-pack-v2/tools/reelforge.py | 7.4 | owned | migrated |
| build_check.py (QC gate) | hinglish-channel-pack-v2/tools/build_check.py | — | owned | migrated |
| video-analysis suite (deep_motion, caption_metrics, motion_norm, art_motion, vo_align) | hinglish-channel-pack-v2/tools/ | — | owned | migrated → production/engine/video-analysis/ |
| check_script.py / generate.py | hinglish-channel-pack-v2/CONTENT-SEA/ | — | owned | migrated |
| art_brief.py / keycheck.py | hinglish-channel-pack-v2/tools/ | — | owned | migrated |
| gen-spec.py v4.3 | productions/wrinkly-fingers/gen-spec.py | 4.3 | owned | migrated |
| pipeline.sh (canonical grade recipe) | productions/wrinkly-fingers/pipeline.sh | v4.2-grade | owned | migrated |
| sprite-bake / cardify / blend-kit | productions/wrinkly-fingers/ | — | owned | migrated |
| spec-tool.mjs (motion-spec validator) | productions/airplane-remotion-kit/tools/ | — | owned | migrated |
| draw-prims.py (paper-cut sprite generator) | productions/airplane-remotion-kit/tools/ | — | owned | migrated |
| Remotion kit sources (Video.tsx, motion.ts, motion-spec) | productions/airplane-remotion-kit/ | v1 | owned | migrated (code only; node_modules + media excluded) |

## B. Doctrine (channel law) → `docs/doctrine/`
| Item | Legacy path | Status |
|---|---|---|
| CONTENT-SEA 15-document doctrine set (ART-STYLE, MOTION, CAPTIONS, BUILD-CHECKS, REEL-SPEC, WHITE-KEY, ASSET-CONTRACT, HUMAN-VOICE-RULES, SHORT-STRUCTURE, FOX-LICENCE… ) | hinglish-channel-pack-v2/CONTENT-SEA/ | migrated (copies) |
| PACK-GUIDE + LONGFORM-STYLE-BRIEF + HISTORY-VISUAL-BRIEF + CLAUDE-HANDOVER-COMBINED | productions/reference/ | migrated (copies) |
| compute-manager STRUCTURE.md (design, conditional) | productions/compute-manager/ | migrated → infrastructure/compute-manager/ |

## C. Reports & planning (preserved artifacts) → `docs/reports/`
| Item | Status |
|---|---|
| SYSTEM-INVENTORY.md (2026-12-14 workspace audit) | migrated |
| TECH-CONTEXT-REPORT.md (external-review context + addendum) | migrated |
| PROPOSAL-ANIMATED-DOC-SYSTEM.md (approved architecture basis) | migrated |

## D. Institutional memory → `memory/legacy/`
| Item | Status |
|---|---|
| MEMORY.md production log 2026-12-06 → 2026-12-14 (134 KB) | migrated (frozen copy; live copy remains in workspace + Drive `1mljZFAVFb1nOC2m7sAbIrC7lp3esyp9z`) |
| WIP-STATE.md pre-kickoff board | migrated (frozen copy) |

## E. Third-party skill repositories → `registry/skills.md` (referenced + pinned, NOT redistributed)
| Repo | Licence | Location | Note |
|---|---|---|---|
| anatomy | MIT | productions/reference/skills/anatomy | engine code present; audit before shipping |
| anidoodle (engine v0.10.2 + guides) | Apache-2.0 | productions/reference/skills/anidoodle | node_modules NOT installed |
| cinematic-skill | see repo LICENSE | productions/reference/skills/cinematic-skill | requires skia-python |
| huashu-art-motion | see repo LICENSE | productions/reference/skills/huashu-art-motion | grammar docs adopted; renderer not adopted |
| lemo-opuscar | see repo LICENSE | productions/reference/skills/lemo-opuscar | style/pipeline reference |
| stick-scene | MIT | productions/reference/skills/stick-scene | QC taxonomy adopted |
| algorithmic-art | — | — | ABSENT (README only) — not migrated |

## F. External / not migrated (by design)
- **Media artifacts** (videos, VOs, plates, zips): Google Drive only (IDs in `PRODUCTION-STATE.md` / manifests).
- **node_modules / model weights / browser binaries**: restored via `registry/dependencies/` profiles (never committed).
- **Credentials** (`.bridge-secret`, `.railway/`, `google_drive/`, `.acct-protocol.md`): stay in protected workspace paths, gitignored, operator-managed (`docs/EXTERNAL-SERVICES.md`).
- **WW1 pre-production** (`productions/ww1-start/`): stays in workspace until Stage 10 planning; referenced in KNOWLEDGE-INDEX.
- **CC-licensed video source material** (old-era reels): on Drive with licences recorded in legacy MANIFESTs.

## G. Migration validation plan (Stage 3 gate)
1. Import-check every migrated python module (no syntax/import errors).
2. Re-run build_check on an archived reel's spec (identical results vs legacy record).
3. Re-render one short test segment with migrated reelforge vs legacy reelforge (byte-comparable frames).
4. Diff doctrine copies against legacy originals (identical).
5. Record results here + `SESSION-LOG.md`; only then request authorization for any legacy cleanup.
