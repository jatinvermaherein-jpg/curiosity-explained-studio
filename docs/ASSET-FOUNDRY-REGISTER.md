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

## Batch 2026-12-17c — solar PARTS LIBRARY, batch 1 (owner direction: generate all parts, assemble on screen)
Source: gpt-image-2 via Arena generate_image (approved; EXTERNAL-INPUTS/ADR-0022) · Victorian steel-engraving identity · flat plain cream bg (keying-friendly) · zero text in-image · licence: AI-generated original · sha256 MEASURED before registration. Purpose: solar episode v2 rebuild — parts+assembly replacing single sliced-plate approach (owner review 2026-12-17).

| ID | File | sha256 (full) | Dims | Bytes | Intended use | Behaviour |
|---|---|---|---|---|---|---|
| AF-008 | production/asset-foundry/solar/parts/silicon-wafer.png | `c8b2d9c33b08bdb2e8b08631417ce10df1ab75288cecaff7ef82080758eb3a56` | 1536×1024 | 3123279 | S2/S3 silicon wafer part | keyed; rigid card; assembly layer |
| AF-009 | production/asset-foundry/solar/parts/silicon-lattice.png | `8ea0eee9983d5ed87ddf699878fa2d0d5753e47ad0040e670356b426c731bd07` | 1536×1024 | 3335106 | S3 crystal-lattice plate | keyed; parallax depth layer |
| AF-010 | production/asset-foundry/solar/parts/ntype-slab.png | `48c369febd12dd7f238a2d1709700900570160d1a85bbdedba5a28271d598c96` | 1536×1024 | 3567031 | S5 N-type slab | keyed; rigid; joins AF-011 at junction shot |
| AF-011 | production/asset-foundry/solar/parts/ptype-slab.png | `64abfa99b7eeb7a5101b64a9222e4b503d8a55977cb835cd5ae2991400d3ea81` | 1536×1024 | 3310557 | S5 P-type slab | keyed; rigid; joins AF-010 at junction shot |
| AF-012 | production/asset-foundry/solar/parts/pn-junction.png | `1a15a7d39855438e048b4027d9a7c3a68193dd12b834610a3e72a4c0fae62d61` | 1536×1024 | 3164198 | S5/S6 depletion-zone plate | keyed; field-arrow draw-on overlay region |
| AF-013 | production/asset-foundry/solar/parts/photon.png | `ed09f05bb3a45ba394d0fe75a1c0eb76812a42824a8e9208e70bdc71ef2ca3bc` | 1536×1024 | 2817981 | S3/S4 photon motif | keyed; moving sprite (travel along path) |
| AF-014 | production/asset-foundry/solar/parts/electron.png | `d372b316d1ae8be58f8726ac154b1ea3abb90dc74bc9423b4ffbd49bd6a5db0a` | 1536×1024 | 2559353 | S4–S8 electron motif | keyed; moving sprite; loopable trail |
| AF-015 | production/asset-foundry/solar/parts/electron-hole-pair.png | `95812ca78db8eb70850577ef2c7c07b794d6390ab2087e10a2699c94cf8058b1` | 1536×1024 | 2718879 | S4 pair-generation hero plate | keyed; impact-flash accent region |
| AF-016 | production/asset-foundry/solar/parts/tempered-glass.png | `8174139324373eb13ba6f7e30825398a06cf6a8fe5b7c67c38a2bc98d3fc639c` | 1536×1024 | 3235736 | S2 stack-assembly glass layer | keyed; assembly layer (top of stack) |
| AF-017 | production/asset-foundry/solar/parts/silver-busbar-grid.png | `b355983c7efa6c5e74ce1801a5bf6daf7bf0c67b4cad1857ac29c2c3d39f64b8` | 1254×1254 | 3685429 | S7/S8 front-electrode layer | keyed; assembly layer; current-collect overlay |

## Batch 2026-12-17d — solar PARTS LIBRARY, batch 2 (panel structure & electrical path)
Source: gpt-image-2 via Arena generate_image (approved) · same identity/law as batch c · sha256 MEASURED before registration · QC spot-checks: inverter-internals / copper-wire-flow / junction-box all PASS.

| ID | File | sha256 (full) | Dims | Bytes | Intended use | Behaviour |
|---|---|---|---|---|---|---|
| AF-018 | production/asset-foundry/solar/parts/aluminum-frame.png | `7c1c29d36fbc33efbb2b1137c9b7060651b6a1603a4dad290afaea7ea5f8cad4` | 1536×1024 | 3087097 | S2 stack-assembly frame layer | keyed; rigid; assembles around stack |
| AF-019 | production/asset-foundry/solar/parts/eva-encapsulant.png | `e0d2711e61b196fa1520038a54c29860990e9d74a113ae0ec2346e0ba4c77f17` | 1536×1024 | 2664540 | S2 stack-assembly EVA layer ×2 | keyed; translucent blend |
| AF-020 | production/asset-foundry/solar/parts/backsheet.png | `b53c9a0bf353248ee783ae994b6636bbf8a52151208c057a2eb579a29f98613c` | 1536×1024 | 2585641 | S2 stack-assembly back layer | keyed; rigid |
| AF-021 | production/asset-foundry/solar/parts/junction-box.png | `c1bb85d52156942dd54cb832503fcdd332ad7bf53b659ef94529b59343ec612b` | 1536×1024 | 3446088 | S8 junction box + bypass diode | keyed; rigid; diode accent region |
| AF-022 | production/asset-foundry/solar/parts/dc-cable-mc4.png | `9b13cd22613ea954ce78b71dc4e91a946115877a02044e699d5b17db6550f218` | 1536×1024 | 3324267 | S8 DC cable run | keyed; rigid; path-draw overlay |
| AF-023 | production/asset-foundry/solar/parts/copper-wire-flow.png | `8721dffe27cb3133fafdb64838570f79e6e10bdd3a9006183a379a78144283bd` | 1536×1024 | 3363346 | S8/S9 electron-flow hero plate | keyed; bead-drift overlay animates |
| AF-024 | production/asset-foundry/solar/parts/inverter-internals.png | `03473e698f44ff03263ce5536af68d9754e3a525f89411cbb92c2e9968a19920` | 1536×1024 | 3499941 | S12 inverter stages (MPPT/switches/caps/transformer) | keyed; stage-spotlight overlay L→R |
| AF-025 | production/asset-foundry/solar/parts/breaker-meter.png | `bb883b5b0a7aef3f71444faabab2535972e67909ca385005fd03f80605040893` | 1024×1536 | 3119656 | S13/S14 meter + breaker | keyed; rigid; needle accent |
| AF-026 | production/asset-foundry/solar/parts/battery.png | `5559cc2cec845945d5ccc79ba2265e08c311b93a162f1897c12cf9feac5cd48a` | 1536×1024 | 3438541 | S12 night/no-sun battery beat | keyed; rigid |
| AF-027 | production/asset-foundry/solar/parts/transformer-pole.png | `a6c39d0abf964c159f9cb44bd16dd38f038e84d3823e803287297cd89c68efe9` | 1024×1536 | 2955782 | S13/S14 grid interconnection | keyed; rigid |

## Batch 2026-12-17e — solar PARTS LIBRARY, batch 3 (assembly + closure; completes 28-part library)
Source: gpt-image-2 via Arena generate_image (approved) · same identity/law as batch c · sha256 MEASURED before registration · QC spot-checks: panel-exploded-hint / assembled-panel-hero / silicon-ingot all PASS.

| ID | File | sha256 (full) | Dims | Bytes | Intended use | Behaviour |
|---|---|---|---|---|---|---|
| AF-028 | production/asset-foundry/solar/parts/charge-controller.png | `4298456dff814030ec08b2fe03b2083ecc0245944554adbd95c10abaf062aaec` | 1024×1536 | 3527707 | S12 storage-path beat | keyed; rigid |
| AF-029 | production/asset-foundry/solar/parts/assembled-panel-hero.png | `41c7491179456f25f0744884a48ebc664e60ad10955d45e1f3341972fd53cced` | 1536×1024 | 3337950 | S2/S15/S17 assembled target + endcard | keyed; rigid; assembly target reference |
| AF-030 | production/asset-foundry/solar/parts/panel-exploded-hint.png | `414d86c8ae76692688c8c46eb05d2009713b286d95ccbb12ce3ca8df75df93d7` | 1024×1536 | 3096195 | assembly-choreography REFERENCE ONLY (animation built from individual parts) | reference; not composited |
| AF-031 | production/asset-foundry/solar/parts/sun-spectrum.png | `431d864c11bdd83e864ba8663c221848cf2aa265c468fc07d52bbab79603943f` | 1024×1536 | 3411371 | S1/S4 spectrum rays | keyed; rays region = draw-on overlay |
| AF-032 | production/asset-foundry/solar/parts/ac-sine-wave.png | `7a9292c646224f82e1a595c58dbbe57f44de90631f29b825c95c1190f3f3f827` | 1536×1024 | 2464097 | S11 DC→AC motif | keyed; sine path-draw overlay |
| AF-033 | production/asset-foundry/solar/parts/roof-mount.png | `c38957c18ebe190ab32e8675da378df166c185a162ef1934e696548ff785b943` | 1536×1024 | 3343297 | S13/S15 rooftop grounding | keyed; rigid |
| AF-034 | production/asset-foundry/solar/parts/multimeter.png | `279d5c8ef08a8071ca0384c98f91cfbcf1a02440ff82fb7990f04acca4d07501` | 1024×1536 | 3288156 | S8 current-measurement accent | keyed; needle accent |
| AF-035 | production/asset-foundry/solar/parts/heat-phonon.png | `bd6addc0f75fcec7b6b61d8652c92aa7378bfeb318a48e43d0e8bd7e62907334` | 1536×1024 | 3209419 | S4 heat-loss accent | keyed; shimmer overlay |
| AF-036 | production/asset-foundry/solar/parts/silicon-ingot.png | `8ddae2399e1892d0837eccdcf36882fd68982578a14e5ea4ca3495c9a998acca` | 1024×1536 | 3294670 | S2/S3 crystal-growth beat (ingot→wafer) | keyed; rigid |
| AF-037 | production/asset-foundry/solar/parts/led-bulb.png | `c402ab5d66b1fa4e207f66b956f1dd927d9dbccd9648d0c0c9a11cfe5d7d3ccc` | 1024×1536 | 3367756 | S13 bulb payoff | keyed; glow accent |

## COIN-SHORT-2026-12 (2026-12-20, gpt-image-2 via Arena generate_image, sha256-before-register ✓, provenance: AI-generated studio-owned)
| AF-038 | production/assets/coin-short-2026-12/plate_workbench.png | `14f9eb6843e44e78b7e61a58a9d89766096628ffefdc8ea3961c605a71c934f2` | 1024x1536 | 4273286 | coin-short S1-S7 PLATE (depth 0.85) | engraved workbench, blank center page; cover-fit 9:16 |
| AF-039 | production/assets/coin-short-2026-12/drawer_open.png | `c8d755aef5b6d9c6528930a4ab19d4c6adf18e4425fb8587ff624167d5a2029e` | 1536x1024 | 2725378 | coin-short S1/S8 PROP cabinet drawer | white-key cut-out + drop shadow; branding opener/closer |
| AF-040 | production/assets/coin-short-2026-12/velvet_bed.png | `156c6deefe8c097b7f53e3a57309a80df9372784839a61264e1b1049b1c5e696` | 1536x1024 | 2877599 | coin-short S1 PROP velvet insert | white-key cut-out |
| AF-041 | production/assets/coin-short-2026-12/coin_spin.png | `481dd21a2aacb409a6906ee8a8fa0039a9faf4c75d8ec371cf45fb11400edd2e` | 1254x1254 | 2289134 | coin-short S1/S2 MECH spin state | white-key; red rim glint |
| AF-042 | production/assets/coin-short-2026-12/coin_wobble.png | `6a82462729e79b810e76541355d56c66f3ad3722f6f597afe587a0d7262c6a24` | 1254x1254 | 1831660 | coin-short S3/S4 MECH wobble state | white-key |
| AF-043 | production/assets/coin-short-2026-12/coin_roll.png | `0dab03d33ea9ae5c66b6e8ff558d93e0678aa9fd638a7833e0dfeea84f8f7792` | 1536x1024 | 1107382 | coin-short S5 MECH edge-roll state | white-key |
| AF-044 | production/assets/coin-short-2026-12/coin_rest.png | `251e72dba725447cd751c8ccc4921caf60251bd836d963836188eb9a4d310f90` | 1254x1254 | 1996431 | coin-short S6/S7 MECH at-rest state | white-key |
| AF-045 | production/assets/coin-short-2026-12/wax_seal.png | `8faee8c9a2cfc7ddfc0eeaa96df80987e4c1dc87589319cf0188ddd23fe3365a` | 1254x1254 | 2788084 | coin-short S8 seal endcard | white-key; red wax = stamp action |
