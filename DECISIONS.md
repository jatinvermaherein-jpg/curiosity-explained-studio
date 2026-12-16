# DECISIONS — Architecture Decision Records
Format: **ADR-NNNN · title · date · status**. Statuses: Accepted / Superseded / Proposed / Rejected. Every material architecture decision gets an ADR here; supersede, never rewrite.

## ADR-0001 · Private monorepo `curiosity-explained-studio` = canonical source of truth · 2026-12-14 · Accepted
One private monorepo holds Studio OS + Production + Animation Lab. Owned code and knowledge are canonical here; Google Drive holds large artifacts (by ID); credentials live only in protected local files/env. Originals in the legacy workspace are preserved until migration integrity is validated (Stage 3). GitHub remote = pending user credential (ADR-0011).

## ADR-0002 · Primary animation architecture: Remotion + custom Motion Kernel · 2026-12-14 · Accepted
Remotion 4.x remains the primary scene-rendering host (frame-pure rendering = shardable). The Motion Kernel (TypeScript/React/SVG/Canvas/CSS) adds rig/physics/deform/camera primitives **incrementally — only what a demo requires**. reelforge remains the production assembler; FFmpeg remains core post. Rationale + alternatives evaluated in `docs/reports/PROPOSAL-ANIMATED-DOC-SYSTEM.md` Part 3 (Motion Canvas dormant [Verified via sources]; Revideo/Canvas Commons not adopted).

## ADR-0003 · Specialised scene engines alongside Remotion · 2026-12-14 · Accepted in principle
Four supplementary engines, each behind its own release gates: anatomy-style mechanism figures · anidoodle painterly/mechanism engine · cinematic Skia documentary board · Python frame-bake (procedural/deform). Three.js (SwiftShader/CPU) for short selective-3D segments only (≤10% target). Each engine class is [Untested] in our identity until its demo passes; nothing enters production without the release gates (governance §5).

## ADR-0004 · Asset Foundry: parts, not compositions · 2026-12-14 · Accepted
Image generation feeds the animation system as an asset foundry: generate → key/segment → (selective) vectorize → pivot/anchor registry → reusable part families + programmatic supplementary art. **Raster-first rule:** do not vectorize everything; vectorize only where rigging/deformation requires it. Generated artwork and animation remain separate production stages.

## ADR-0005 · Memory architecture: compact entry + durable records + legacy preservation · 2026-12-14 · Accepted
`MEMORY.md` = compact index (never enormous). Durable records: MASTER-ROADMAP, PROJECT-GOVERNANCE, CURRENT_STATE, WIP-STATE, DECISIONS, CHANGELOG, SESSION-LOG, KNOWLEDGE-INDEX, PRODUCTION-STATE, ANIMATION-LAB-STATE + HANDOFFS/EXPERIMENT-LOGS/BENCHMARK-ARCHIVE/FAILURE-ARCHIVE. Pre-repo memory frozen in `memory/legacy/` and preserved on Drive; never deleted or silently overwritten.

## ADR-0006 · Compute: measured evidence only; multi-pass first · 2026-12-14 · Accepted
Railway Compute Manager is **conditional (Stage 9)** on measured performance evidence. Structural answers to memory limits: multi-pass layered rendering + ffmpeg compositing; per-scene budget governor; Python frame-bake does NOT remove the RAM ceiling; multiple workers do NOT create one RAM pool. No GPU assumption for the target mix (3D = toon/flat, CPU-class). Design preserved at `infrastructure/compute-manager/STRUCTURE.md` (incl. secret-flow law §8.0).

## ADR-0007 · Agent Identity Neutrality in shared artifacts · 2026-12-14 · Accepted
Shared documents and the bus use role titles (Studio Builder / Animation & Motion Specialist / Independent Specialist Reviewer / Owner). No document discloses or speculates about agents' underlying model identities. Preserves the standing dual-workspace secrecy law without breaking portability.

## ADR-0008 · Provenance labels · 2026-12-14 · Accepted
Eight labels mandatory across records: Verified, Measured, User-reported, Estimated, Proposed, Untested, Deprecated, Unknown. Proposed functionality is never claimed as implemented.

## ADR-0009 · Release pipeline + environment tiers · 2026-12-14 · Accepted
Every Lab component: Experimental → Benchmarked → Validated → Production Approved (regression tests + independent review at Validated; user approval at Production Approved). Environments: stable production / development / experimental. Tiered install profiles: Core Studio · Production · Animation Lab · Selective 3D · Remote Compute (`registry/dependencies/`).

## ADR-0010 · Animation distribution targets enforced by validator · 2026-12-14 · Accepted (validator = Proposed, Stage 7)
Locked targets: 50–55% proper 2D · 25–35% genuine 2.5D · ≤10% selective 3D (flexible when justified) · remainder supporting visuals. Creative runtime targets, not scene quotas. Plan: spec-level animation-class tags + build-time distribution validator + budget governor (proposal Part 9.1). Visual identity = frozen identity core + controlled register variants (kickoff §3).

## ADR-0011 · GitHub remote: pending user credential · 2026-12-14 · Proposed → **RESOLVED 2026-12-14**: ed25519 deploy key (write) added by user to jatinvermaherein-jpg/curiosity-explained-studio; `main` pushed (`f85183b`)
The kickoff authorizes private GitHub repository creation "if the existing authorized connection permits it." **[Verified] no GitHub connector or credential exists in the current environment** (only google_drive is connected; no git credentials present). Exact prepared action: user creates the private repo `curiosity-explained-studio` and provides a deploy key or fine-scoped token (contents:write only) — then Arena adds the remote and pushes. Until then local git + archive = portable canonical.

## ADR-0012 · Migration = copy, never cutover-until-validated · 2026-12-14 · Accepted
Owned code/doctrine/reports are copied into the repo; legacy originals remain in place until Stage 3 validation passes and the user authorizes any cleanup. Third-party skill repos are referenced + pinned + licence-recorded, not redistributed wholesale.

## ADR-0013 · Deterministic rendering requirement · 2026-12-14 · Accepted (tooling = Proposed, Stage 7)
Scene and frame rendering must be deterministic; frame splitting (for workers) must not change simulations/interactions/results. Implication for Motion Kernel design: seeded randomness only; physics state derived from frame index or carried deterministically per shard; verified by double-render diff tests at the Validated gate.


## ADR-0016 (2026-12-14) — D1 Antique Book: the ONE primitive list (settles lane-1 D16)
Three conflicting D1 scopes existed (proposal MVP incl. gears; SESSION-002 handoff; DEMOS.md). DECISION — D1 implements exactly this minimal set (user's ordered list, aligned with lane-1 D17):
1. `project(x,y,z,camera)` — ONE projection for all vertices AND shadows (anti-fragmentation; flatten end-state must match the flat illustration within a stated tolerance).
2. Page/cover geometry struct (vertices + bend parameter).
3. Cover hinge = the geometry rotated at bend 0 around the spine.
4. Page deformation + page-turn = strip-mesh curl on the same geometry struct (the bend parameter does deformation; curl path does the turn).
5. Camera approach/follow = a target function, NOT a standalone primitive.
6. Shadows + occlusion = one pass reading the same geometry.
DEFER (do not build in D1): gears, crank-slider, 2-bone IK, path-follow, springs (use eases until a shot demands a spring), particles, layered liquids, spec v3, budget governor, distribution validator. Binding law for D1 renders: frame 0 = complete thumbnail (MK-1 fixes the kit first).
## ADR-0017 (2026-12-14) — Spec grammar = implemented grammar; engine-copy divergence policy (Session-003 pre-work)
1. **Ghost grammar DELETED** (MK-3, "implement or delete" → delete): motion fields the renderer never read are removed from motion-spec.json (94 keys + 2 `dir`) and REJECTED by spec-tool. Deleted beat keys: micro, stillness_before_out, transition_out; text keys: chip, clean_zone, deliberate_stillness, punch_frames, punch_in_word, punch_scale, stamp, tag, tail_formula, title_draw, tricolon_word_sync; camera keys: ease, push_at_word; enter keys: ease, pos. Re-adding any requires a working implementation + tests first (no spec-only ghosts).
2. **Arrange law defined:** ONE arrange ACTION per beat = one arrival-time cluster (starts within 0.6 s; departures belong to the arrival — the staged-swap cover trick is one action). Two clusters = error.
3. **Overscan law:** plate layers must satisfy |layerX%| <= (layerScale_end-1)*50 (truck needs matching zoom). Beats 2/13 of the T3 spec were repaired (scale 1.03→1.07; none→[1.02,1.14]) — the defects lane-1 computed (8px/30px edge leak).
4. **Engine copies diverge from originals BY POLICY from now on:** `production/engine/*` and `production/kits/*` are the living studio engines (fixes MK-1..MK-6 applied); the migration-integrity pairs (22/22 at Session-002) remain as the frozen baseline evidence at tag `session-002-baseline`. Originals in `hinglish-channel-pack-v2/` and `productions/` stay untouched.
5. **VO audio policy hardened (MK-6):** no-foley mixes are byte-identical passthrough; loudnorm is opt-IN (`--loudnorm`); `--no-loudnorm` kept as a legacy no-op. Historical shipped finals keep their audio as built (documented in VALIDATION-REGISTER D2); future renders are source-identical by construction.
6. **MK-1 motion fixes are law:** fade 0 = settled at frame 0; beat-0 title/caption settled (thumbnail law); zoom_through/push blend in (no seam flash); sprite parallax transforms are frame-referenced (FG moves faster than BG).

## ADR-0018 (2026-12-14) — Animation direction: genuine 2D + 2.5D only; no full 3D
The studio produces **genuine 2D** and **genuine 2.5D** animation exclusively. Full 3D production is out of scope. Initial creative target **50% 2.5D / 50% 2D by final video runtime** (not shot count) — a direction, NOT a rigid quota: never degrade a scene to hit a percentage. 2.5D owns physical objects, spatial movement, deformation, perspective, camera choreography, depth (Motion Kernel lane). 2D owns diagrams, illustrations, explanatory graphics, typography, transitions, visual concepts (spec-renderer/airplane-kit lane). After D1 and D2, evaluate a shift toward 80% 2.5D / 20% 2D. ADR-0016's six primitives already serve the 2.5D lane — no expansion implied by this direction.

## ADR-0019 (2026-12-14) — HF migration policy: dual-environment validation, no cutover without written authorization
Hugging Face Docker Space (cpu-basic class) is the prepared migration target. Rules: (1) Railway + the MCP bridge stay untouched and operational; the current validated environment remains canonical and the fallback; (2) the Space runs in parallel as an experimental worker until Tests A–D pass and metrics are compared against `docs/RENDER-BENCHMARK-BASELINE.md`; (3) each deliverable renders end-to-end on ONE host (ADR-0013 — no cross-host segment mixing until byte-parity is measured); (4) secrets via platform secret storage only, never in git/logs; (5) **no cancellation, no replacement, no final migration until benchmark evidence supports it AND the user authorizes the switch in writing**. Note verified 2026-12: HF requires a paid plan (PRO $9/mo) to create Docker/Gradio Spaces on cpu-basic (HTTP 402) — option decision (A PRO / B free-only ZeroGPU / C hold) is a user cost decision, not an engineering one.

## ADR-0020 (2026-12-14) — Zero-spend infrastructure policy (binding, standing)
**No billing accounts and no credit cards — ever.** All infrastructure runs on free tiers only. Consequences: HF = free-only (ZeroGPU Gradio ×2; Docker Spaces excluded — PRO is paid); Google Cloud excluded entirely (free tier requires a billing account); Oracle = free-only account at most (no PAYG upgrade — which also removes its capacity-lottery workaround); Colab/Kaggle = free tiers only (no Pro/Pro+). Any future compute proposal MUST be free-tier-compatible or come with an explicit, separate user authorization that supersedes this ADR in writing. Records the HF Option-B decision and adopts `infrastructure/colab/` + `infrastructure/hf/zero-gpu-space/` as the GPU lanes (both zero-secret by design). ADR-0019's migration rules stand (no cutover; canonical host unchanged).

## ADR-0021 (2026-12-14) — Motion Kernel v2: minimal mechanical primitives for D2 (PROPOSED — reported before implementation per standing rule)
**Trigger:** D2 (Stage 5, approved slate) requires a coupled mechanism — gear trains, crank-slider, linkages, dial/needle — which ADR-0016 explicitly deferred "until a demonstrated need". `labs/animation-lab/DEMOS.md` §D2 (≥15 animated parts, every part physically coupled, no independent spins) **is** that demonstrated need. The deferral was against premature expansion, not against Stage-5 requirements.
**Proposed additions — four pure functions + one geometry helper, nothing else:** (1) `gearAngle(driver, ratio, phase)` tooth-phase coupling θ₂ = −(N₁/N₂)θ₁ + φ; (2) `gearTeeth(N, module)` deterministic tooth-profile point generator (geometry, rendered through existing P1/P2); (3) `crankSliderPos(θ, r, l)` planar slider kinematics x = r·cosθ + √(l² − r²sin²θ); (4) `linkAngle(base, lengths)` rigid 2-link coupling; (5) `dialNeedle(driven, ratio)` = gearAngle reuse. **Not added** (still deferred): IK, springs, particles, liquids, cloth, path-following (D2 meets its criteria via crank/link coupling), spec v3.
**Laws preserved:** all functions deterministic/pure; ONE master crank angle drives every part (coupling asserted in unit tests — "no independent spins" becomes a testable invariant); rendered via the existing six ADR-0016 primitives (no renderer changes); tests accompany every function; ADR-0016's six remain the rendering core.
**Status: PROPOSED 2026-12-14 (this report precedes any code change). Implementation begins next work cycle unless redirected; tests + D2 acceptance battery gate the result as always.**

## ADR-0022 (2026-12-15) — Organisational: Arena-led multi-agent production team
User order (supersedes the reviewer-only arrangement for Claude 1/Claude 2). **Studio Owner (user)** retains final creative authority, approvals, spending. **Arena = Production Lead**: owns direction, planning, task breakdown, assignments to collaborators, acceptance criteria, parallel-development coordination, integration, review, quality, progress reporting; accountable for the integrated result. **Claude 1 & Claude 2 = Development Collaborators** — full contributors building under Arena's direction (animation/motion code, visual systems, Motion Kernel components, Remotion/Manim/PixiJS scenes, assets, skills research/integration, tools/MCP, debugging, prototypes, assigned production tasks, peer review). Rules: concrete assignments with context/paths/expected outputs; collaborators report work + blockers to Arena; parallel work uses clear file ownership / isolated areas / integration review; both Claude lanes share ONE logical specialist side of the bridge (not independent infrastructure). Delegation never relaxes production laws, licences, zero-spend (ADR-0020), isolation of experiments, or acceptance criteria. Live assignments: `docs/TEAM-ASSIGNMENTS.md`.

## ADR-0023: Runtime-share target 80/20 (2.5D/2D) — APPROVED 2026-12-15
- **Decision:** Amend ADR-0018: runtime-share target moves from 50% 2.5D / 50% 2D to **80% 2.5D / 20% 2D** (by final video runtime; directional, never scene-degrading).
- **Evidence:** `docs/reports/ADR-0018-RUNTIME-SHARE-EVALUATION.md` (D1+D2 both 2.5D, user-accepted; cinematic 2.5D is the user's stated visual standard; both kits deterministic + within CPU ceiling).
- **2D lane stays healthy:** title cards, badges, diagrammatic/graphic beats, pure-flat segments.
- **Authority:** user approved 2026-12-15. Applies to spec v3 runtime budgets and demo planning (Stage 6+).
