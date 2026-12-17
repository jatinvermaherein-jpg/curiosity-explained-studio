# STAGE 7 · ⑧ INTEGRATION — kit exports + pipelines + regression baselines

**Date:** 2026-12-16 · **By:** Arena · **Status:** COMPLETE (all gates green; owner acceptance pending)
**Scope (CURRENT_STATE:3 canonical sequence):** "kit exports + pipelines + regression baselines" — the step between A5 and ⑨ unified engine.

---

## 1. Component adoption (the A5 review gate — CLOSED)

**ADR-0027** (DECISIONS.md): all **6 A5 spike components ADOPTED** with recorded adaptations (hard-silhouette shadows faithful to D1; haze-only DofEdge; exact LCG grain; unsharp→contrast stand-in noted). Adoption grants no creative latitude — creative-direction law stands. Full provenance: `docs/reports/A5-COMPONENT-LIBRARY-REPORT.md` §1.

## 2. Kit exports — unified registries (machine-readable, one source per fact)

| File | Contents |
|---|---|
| `production/registry/components.json` | **12 components** — 6 adopted A5 (2.5D material/depth/texture/grade) + 6 engine-native journal-kit (chrome/motion), each with kit path, provenance, status |
| `production/registry/assets.json` | **frozen source assets** (ADR-0013): 3 manim segments + audio sidecar with FULL sha256 + frame counts + specs; derived outputs listed separately |

## 3. Pipelines — one entry point (`production/engine/pipeline.py`)

| Subcommand | Function |
|---|---|
| `verify` | every source asset exists + sha256 + frame count match the registry |
| `render <id>` | registered composition rendered **twice (SERIAL)** with retry ladder → **byte-determinism gate** |
| `baseline <id>` | record output sha into `production/registry/baselines.json` |
| `check` | regression gate: sources (assets.json) + outputs (baselines.json) all match |

Composition table wires `science-program-v2`, `science-program-v2-1`, `a5-spike` to their remotion projects. The tool reuses every engine lesson (retry ladder, `--timeout=90000`, SERIAL, no npm installs).

## 4. Integration composition — adopted components wired into the engine

**`science-program-v2-1`** (`fusion/remotion-integrated.tsx`): the engine v2 program + `SplitToneGrade` (D2/D3 chain-grade adoption) + `DeterministicGrain` (D4 LCG, 140 pts) as cross-kit imports from `component-spikes/src/lib.tsx` (no copies). Output: `fusion/remotion-demo/out/science-program-v2.1.mp4` — 890 f, 1080×1920@30 crf 17.
**Determinism: `86b759c597936f7e` byte ×2 — PASS** (run 1 absorbed one compositor flake via the retry ladder — gate judged final bytes).
QC: `still/v21-f200.png` — grade/grain subtle, accepted identity untouched.

## 5. Regression baselines — pinned + gate green

`production/registry/baselines.json` (recorded via `pipeline.py baseline`):

| Baseline | sha256 (16) |
|---|---|
| science-program-v2 | `38f9215258cd1b57` |
| science-program-v2-1 | `86b759c597936f7e` |
| a5-spike | `aa6edfd83669670f` |

**`pipeline.py check` = PASS** (4 sources + 3 outputs verified against pinned hashes).

## 6. Gate summary (⑧ acceptance)

- ✅ kit exports: unified registries (12 components, 4 frozen sources)
- ✅ pipelines: one verified entry point (verify/render/baseline/check)
- ✅ regression baselines: pinned + `check` green
- ✅ adoption gate closed (ADR-0027) with first real wiring (v2.1)
- ✅ determinism held at every layer (segments ×2 · program ×2 · v2.1 ×2 · spike ×2)

## 7. Honest limits

- v2.1 proves grade+grain wiring only; CastShadow/MaterialGradient/DofEdge/PaperTexture await ⑨/⑩ scene use (adopted, not yet scene-wired).
- `pipeline.py` renders known compositions (table-driven); ⑨ unified engine should replace the table with spec-driven assembly (Short-spec in, program out).
- Baselines pin this sandbox's renderer bytes; a different host may re-baseline legitimately (recorded, not asserted portable).

---
_⑧ by Arena · next: ⑨ unified engine → ⑩ first Short · fresh-agent release gate remains owner-run._
