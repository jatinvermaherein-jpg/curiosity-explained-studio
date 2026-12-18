# Solar parts library — generation queue (owner direction 2026-12-17: "generate all parts… assemble it… cook")
Tool: generate_image · limit 10/turn (hit 2026-12-17) · save under `production/asset-foundry/solar/parts/` (ABSOLUTE paths) ·
style anchor per prompt: "Vintage scientific technical illustration, precise ink linework with fine engraved cross-hatching,
restrained muted colors on flat plain warm cream background, generous empty margin, soft paper texture" + "No text, no letters,
no numbers, no labels, no watermarks." · After each batch: sha256 + dims MEASURED, then register AF-xxx in ASSET-FOUNDRY-REGISTER.

## Batch 2 (DONE 2026-12-17 → AF-018..027) — panel structure & electrical path
1. `aluminum-frame.png` — extruded aluminum frame corner section: silver-anodized L-profile, hollow chambers, screw channel, mitered joint.
2. `eva-encapsulant.png` — translucent EVA film sheet: milky-clear, gentle waves, light passing through, curled edges.
3. `backsheet.png` — white polymer backsheet laminate sheet, one corner curled to reveal thin multi-layer edge.
4. `junction-box.png` — open junction box cutaway: bypass diode, cable terminals, mounting flanges, cable glands.
5. `dc-cable-mc4.png` — DC solar cable loop with matched male/female MC4 connectors, ribbed grips.
6. `copper-wire-flow.png` — copper conductor cutaway: bundled strands in insulation, electron beads streaming with trails.
7. `inverter-internals.png` — opened inverter chassis, stages left→right: DC in, MPPT coil, switch bank on heatsink, filter caps, transformer windings.
8. `breaker-meter.png` — house electricity meter (round dial) above breaker box with toggles, front view.
9. `battery.png` — deep-cycle battery with terminals, plate cutaway hint at side.
10. `transformer-pole.png` — utility pole transformer: cylindrical can on crossarm with insulators and drop lines.

## Batch 3 (DONE 2026-12-17 → AF-028..037) — assembly + closure parts
11. `charge-controller.png` — wall-mounted charge controller, indicator dials and heat-sink fins.
12. `assembled-panel-hero.png` — complete assembled panel, front view (reference for assembly target).
13. `panel-exploded-hint.png` — panel with its layers slightly exploded apart in perfect alignment (assembly direction reference; composite animation built from individual parts, NOT this plate).
14. `sun-spectrum.png` — sun disc with delicate spectrum bands / rays fanning to earth (richer than AF-007 for S1/S4).
15. `ac-sine-wave.png` — elegant sine-wave motif emerging from copper coil (S11 DC→AC symbol).
16. `roof-mount.png` — rooftop mounting rails with tilted panel footprint (S13/S15 grounding).
17. `multimeter.png` — vintage multimeter with needle dial (S8 current measurement accent).
18. `heat-phonon.png` — lattice with wavy heat/phonon waves (S4 energy-waste accent).

## Registration order: AF-018… (batch 2), AF-028… (batch 3). Behaviour: keyed moving sprites = animate in composition; rigid cards = parallax layers.
