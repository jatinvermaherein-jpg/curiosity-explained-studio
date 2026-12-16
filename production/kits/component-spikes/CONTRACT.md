# A5 COMPONENT CONTRACT — 2.5D visual-component library (spike)

**Status: SPIKE (experimental — Arena review before any adoption; per TEAM-ASSIGNMENTS A5 handoff).**
**Scope law:** no new engine — components render inside the proven Remotion lane. Accepted kits untouched (this directory is isolated).

## Determinism law (every component)
- Pure `f(frame)` motion only — no `Math.random`, no `Date`, no network, no external assets.
- Fonts: system (Manrope / Caveat). Colors: accepted studio identity (INK #302B26, PAPER #F5EAD4, RUST #AD4032, SAGE #566C5B).
- Proof: double render, sha256 byte-identical (`out/` gate in the A5 report).

## Components (extracted from accepted demos — see report inventory)

| Component | Provenance (accepted demo) | Contract |
|---|---|---|
| `CastShadow` | D1 antique-book `shadowOf` + painter's-algorithm pass (`antique-book-kit/src/scene.ts:8,131`) | `{w,h,r?,angle,dist,opacity?}` — layered offset alpha silhouettes (3 layers, no blur — faithful to D1's hard shadow) |
| `MaterialGradient` | D1 `lambert` shading + D4 sky/halo gradients (`valley-kit/src/scene.ts:157,199`) | `{w,h,r?,stops,lightBand?}` — SVG linear gradient material fill + soft light band |
| `DofEdge` | D4 parallax depth stack + horizon blend (`valley-kit/src/scene.ts:72` PAR table) | `{depth, horizon, band:{x,y,w,h}, children}` — depth-haze overlay: far = more horizon-color wash |
| `DeterministicGrain` | D4 LCG grain (`valley-kit/src/scene.ts:51-59,509-515`) | `{frame, count?, w, h}` — EXACT LCG port, per-frame seeded 2 px squares |
| `SplitToneGrade` | D2/D3 chain grade `eq=saturation=1.07,unsharp=5:5:0.7` (battery protocol) | `{children}` — `saturate(1.07) contrast(1.03)` + cool-screen / warm-multiply tint passes |
| `PaperTexture` | D5 journal paper sky + plate motifs (`journal-kit/src/scene.ts:110`) | `{w,h}` — paper ground + double-rule plate border + hatch ticks |

## Spike composition (`src/Spike.tsx`)
Composes **all six** (acceptance requires ≥3): paper ground → 3 DOF depth bands (mesa silhouettes, parallax drift) → plate card (material gradient + cast shadow) → grain overlay → split-tone grade wrapper.
