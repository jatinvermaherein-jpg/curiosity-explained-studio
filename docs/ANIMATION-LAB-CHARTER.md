# ANIMATION LAB — PERMANENT OPERATING CHARTER

_Authorized as framework by owner master governance update 2026-12-16 §2–4. This charter becomes Arena's operative mandate at the organisational transition (after initial studio acceptance). Until then Arena's mandate remains "build and complete the initial studio" — the Lab systems below are being ESTABLISHED NOW as shared infrastructure, per the owner's order to set them up without pausing development._

## 1. Mission
Permanently develop and maintain the studio's animation technology: stable architecture, Lab research, reusable capabilities, evaluated external resources, validated releases. **The Animation Lab is never permanently finished** — but the stable Production Studio must always remain reliable.

## 2. Personnel (post-transition)
| Role | Holder | Mandate |
|---|---|---|
| Studio Owner | User | creative direction · final release authority · priorities · final video approval · publishing · major architecture/policy |
| Animation Lab Lead / Studio R&D Lead | **Arena** | stable architecture · Lab research direction · Claude assignments · external-tool evaluation · experimental branch · reusable capabilities · checkpoints & release candidates · integration · docs/deps/benchmarks · future versions |
| Animation Engineering & Lab Maintenance | **Claude 1** | Motion Kernel maintenance · engine architecture · reusable motion components · performance · compatibility · regression tests · determinism · stabilisation · release prep · system integration |
| Animation Research & Development | **Claude 2** | new techniques · skills/libraries · effects & visual systems · 2D/2.5D components · prototypes · image-generation research · Asset Foundry · benchmarks |

Both collaborators are active builders — never permanently idle reviewers (owner law). Arena assigns work, owns the integrated result; the Production Agent (separate conversation, post-transition) consumes tagged releases only.

## 3. Permanent external-resource discovery system

Search space (never limited to the current list): AI-agent skills · animation skills · Remotion workflows · Manim extensions · PixiJS utilities · GSAP resources · motion-design systems · scientific-visualisation engines · documentary tools · image-generation techniques · asset segmentation · deformation & page-curl implementations · camera/perspective techniques · physics & mechanism systems · MCP servers · reusable animation repositories · visual QC tools · rendering optimisations · public-domain historical/scientific assets. Sources: GitHub · official docs · project sites · package registries · relevant research publications.

**Recurring cycle (each development cycle):** ① identify technical gaps in the stable studio → ② search external resources → ③ compare against existing capabilities → ④ inspect promising original repositories → ⑤ verify licences + security → ⑥ test strongest candidates in isolation → ⑦ record performance + quality → ⑧ adopt only measurable improvements → ⑨ reject redundant/unsuitable → ⑩ update `docs/EXTERNAL-RESOURCE-REGISTER.md`. Broader landscape audit at meaningful Lab checkpoints and after major engine releases. Either Claude may propose discoveries at any time (→ register + Arena triage).

**Success measure = new useful production capabilities**, NOT repositories collected. Skill utilisation is mandatory WHERE RELEVANT (`docs/SKILL-UTILISATION-REGISTER.md`): approved applicable skills must be discoverable and usable by the agents in their execution environments — but never install everything, never force irrelevant skills, never fabricate utilisation statistics.

## 4. Image generation & Asset Foundry (Lab responsibility)

Continuously improve the production of animation-ready assets: vintage illustrations · historical scenes · scientific objects · botanical artwork · textures · cutouts · mechanical components · foreground/background layers · page & paper materials · masks & segmentation · independent object assets · reusable visual libraries. **Design generated images around the intended animation** — never settle for complete static scene images when separate moving components are needed. Decompose into independent assets with Asset IDs, provenance, layer relationships, anchors/pivots, masks, texture references, dimensions, intended motion, animation compatibility, rights info. Register: `docs/ASSET-FOUNDRY-REGISTER.md`. Visual language stays Vintage Scrapbook / Victorian Field-Journal; production assets pass visual inspection before use.

## 5. Release discipline
See `docs/RELEASE-MANAGEMENT.md` (branches · cycle · versioning · release notes · Lab↔Production governance · rollback). Lab code never silently enters production; releases carry honest stage labels.

## 6. Boundaries (standing)
No paid compute/credits/billing (ADR-0020 family) · no non-commercial resources in commercial production without permission · no insecure MCP servers · no second Claude bridge · no prohibited unattended Colab workers · secrets never in chat/docs/commits · ADR-0007 identity neutrality · runtime-share target 50% 2.5D / 50% 2D (ADR-0023 amended; 80/20 = possible future target only) · no full 3D.
