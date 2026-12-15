# ADR-0018 Runtime-Share Evaluation — post D1+D2 (2026-12-15)

**Mandate:** MASTER-ROADMAP direction update (2026-12-14): "Initial runtime-share target 50% 2.5D / 50% 2D … Evaluate 80/20 after D1+D2." D1 and D2 are now user-accepted — the evaluation is due. Decision authority: **User** (this document is Arena's evidence-based recommendation).

## Evidence

| Signal | D1 (2.5D book) | D2 (2.5D mechanism) | 2D reference (reels 1–8, 2D kit) |
|---|---|---|---|
| User verdict | Accepted (3 visual passes) | Accepted ("mechanism is perfect", "a bit cinematic") | History (pre-lab) |
| Render cost | 225f = 127–138 s / 486–507 MB (~1.7 fps) | 450f = 360 s / 498 MB (~1.25 fps, cinematic path) | 5.44 fps (~2.3 min per 15 s) |
| Determinism | sha-stable, end-state MAD 4.2 | sha `36b4d9be…` ×2 | n/a |
| Chain/verification | MK-5b assembled + battery | MK-5b + tamper loud-reject (register §L) | — |
| Ceiling fit | ✓ ≤600 MB RSS | ✓ 498 MB | ✓ |

## Findings

1. **Quality:** the user's explicit standard is now cinematic 2.5D ("a bit cinematic is perfect", 2026-12-15) — the rev-2 material/light/grade system is the bar for future kits. Flat 2D cannot carry that bar; 2D remains correct for diagrammatic/graphic beats.
2. **Cost:** 2.5D ≈ 1.25–1.7 fps on the CPU lane ≈ 8–13 min per 15 s segment with the cinematic system — 3–5× slower than 2D, but well within the zero-spend ceiling (≤600 MB RSS held on both kits; no paid compute needed).
3. **Reliability:** both 2.5D kits render deterministically (sha-stable) and pass the MK-5b verification chain — required properties the 2D lane also satisfies.
4. **Directional rule preserved:** ADR-0018's "never scene-degrading" clause stands; the share is a planning target, not a per-scene quota.

## Recommendation (pending user approval)

**Adopt 80% 2.5D / 20% 2D** (by final video runtime):
- **2.5D ≈ 80%** — mechanism/phenomena/environment/transformation content (the demo classes D1–D5 and the channel's "how it works" core).
- **2D ≈ 20%** — title cards, badges, pure-graphic chart/diagram beats, full-flat segments where the content is inherently diagrammatic (ADR-0018 2D lane stays healthy and cheap).

If approved, record as ADR-0023 (amendment to ADR-0018) and use 80/20 for Short/long-form runtime budgets in spec v3.
