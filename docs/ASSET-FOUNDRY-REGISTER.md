# ASSET FOUNDRY REGISTER (permanent)

_Authorized by owner master governance update 2026-12-16 §4. Register of foundry assets, methods and provenance. Visual language: Vintage Scrapbook / Victorian Field-Journal (never changes without owner direction). Production assets pass visual inspection before use._

## 1. Operating principles (charter §4)
- Generate images **designed around the intended animation** — separate moving components over monolithic static scenes wherever motion is needed.
- Decompose into independent assets with: Asset ID · source provenance · layer relationships · anchors/pivots · masks · texture references · dimensions · intended motion · animation compatibility · rights information.
- Continuously improve generation methods (vintage illustrations · historical scenes · scientific objects · botanical art · textures · cutouts · mechanical components · FG/BG layers · page/paper materials · masks/segmentation · reusable libraries).
- Generated output is ALWAYS AI-generated imagery; provenance line records model/session + prompt basis + any source photo.

## 2. Reusable methods already production-proven (evidence)

| Method | Proven in | Evidence | Notes |
|---|---|---|---|
| Region-heal (box-confined inpaint; never touch outside box) | ASoIaF `01_jon_ghost_14998.jpg` heal | `asoiaf-studio/kit/*.py` QA pass; crumb law x130–1120/y170–350 only | sword x>1085 NEVER touched |
| Palette discipline: MEDIANCUT256 → merge_palette(pad 256×3) → idxmed3 | ASoIaF PNG set | ≤520KB/target + palette probe PASS | artefact-free proven |
| Sprite bake + independent object layers | D1/D2 sprite pipeline | D1/D2 acceptance batteries | anchors/pivots per sprite |
| Layered parallax world (per-layer parallax constants + painter's-order occlusion) | D1/D2/D3 + D4 valley-kit | depth-audit.mjs + battery probes | P5 semantics |
| Deterministic seeded texture/grain (LCG; never Math.random) | D3/D4 canvas | double-render sha256 | determinism law |
| Composite ladder (deform → wash → engrave → grain → grade) | D1–D3 | battery PASS | vintage-journal identity |

## 3. Asset inventory (active production assets)

| Asset ID | Type | Source provenance | Layers/masks | Rights | Status |
|---|---|---|---|---|---|
| ASoIaF 12-artwork set | public-domain fine art | Wikimedia PD scans (session downloads) | healed/keyed masters in `asoiaf-studio/outputs/` | Public Domain | PRODUCTION-VALIDATED (pack delivered `1_eYy74Tb9aqAODcwOWwe5u6oREL0UbIb`) |
| ASoIaF textures (gilded foil, pressed flower, letter, key etc.) | generated + composited | image generation + session composite scripts | per-artwork masters | AI-generated + PD composite | delivered in zip |
| d3 water-cycle plates/washes | kit-drawn (canvas) | `production/kits/water-cycle-kit/src/scene.ts` | procedural layers | studio-authored | TESTED (owner verdict pending) |
| valley-kit layers (D4) | kit-drawn (canvas) | `production/kits/valley-kit/src/scene.ts` | sky/mtn/hills/river/fg parallax layers | studio-authored | IN BUILD |
| Reel 05–08 image sets | generated + keyed | legacy pipelines | sprite sets per reel | studio-produced | PRODUCTION-VALIDATED |

## 4. Foundry development backlog
- Independent object decomposition for D5 scene↔illustration pairs (continuity requires matched layer identities).
- Batch generation + QA harness (palette probe + thumbnail law + zero-text law automated per asset).
- Public-domain source intake (historical/scientific) with rights line per file.
- Deformation/page-curl asset prep (texture seams, tileable materials — see ASoIaF `tileable2d` crumbs).

## Batch 2026-12-17 — image-generation assets (approved source: gpt-image-2, private mode; EXTERNAL-INPUTS/ADR-0022)
All three: 1536×1024 PNG · style = Victorian field-journal / steel-engraving identity (no text in-image; labels added at composition) · licence: AI-generated original, no third-party IP · QC'd visually before registration.

| ID | File | sha256 (head) | Intended use | Behaviour |
|---|---|---|---|---|
| AF-002 | production/asset-foundry/solar-cutaway-plate.png | `a53fe27892f63e6d…` | solar-panel explainer: hero cutaway card (depth 1.25) | white bg → keyed to transparent layer packet (flood-fill bg-removal); body rigid; electron-arrow motifs draw-on companions generated in Manim |
| AF-003 | production/asset-foundry/bird-wing-plate.png | `97d349172061b6a7…` | how-birds-fly: anatomy plate card | white bg → keyed; wing = rigid card; jointed-flap rig = separate per-feather layers to be cut later if articulation needed |
| AF-004 | production/asset-foundry/europe-1914-map-plate.png | `2d19b85c07a60a30…` | WW1 explainer: background plate (depth 1.0) | full-bleed plate, no keying; territories are wash regions for per-region tint/arrow overlays at composition |

## Batch 2026-12-17b — solar episode plates (approved source: gpt-image-2, private mode; EXTERNAL-INPUTS/ADR-0022)
All: PNG · Victorian field-journal / steel-engraving identity (no text in-image) · licence: AI-generated original, no third-party IP · sha256 MEASURED before registration · for the full solar episode (docs/SOLAR-EPISODE-SCRIPT-VO-GRID.md shots S1/S12/S13).

| ID | File | sha256 (full) | Dims | Bytes | Intended use | Behaviour |
|---|---|---|---|---|---|---|
| AF-005 | production/asset-foundry/solar/inverter-block.png | `2baa4af7bf73e02f6a55556d6361a2ada7d9cccf3b4738fcaf6d84da1a632569` | 1536×1024 | 4115517 | S12 inverter cutaway card (depth 1.25) | paper-bg plate → keyed to transparent layer packet at composition |
| AF-006 | production/asset-foundry/solar/house-bulb-vignette.png | `066fbf59188f80ba7cbe514a8d760fe47f07d472c5ff6a530f20d46018c5330f` | 1024×1536 | 3965736 | S13 house/bulb vignette (depth 1.25) | vignette card; warm grade accent at composition |
| AF-007 | production/asset-foundry/solar/sun-earth-plate.png | `d5f4301d88596f3ed0c3c99b522603a1d1da2199f3dc74c6caf24a871ff86661` | 1536×1024 | 3664120 | S1 cold-open sun→earth plate (depth 1.0/1.25) | full-bleed plate; rays region usable for draw-on animation overlay |
