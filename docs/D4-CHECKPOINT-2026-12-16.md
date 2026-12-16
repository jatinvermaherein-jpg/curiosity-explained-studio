# D4 — VALLEY TRAVERSE · CHECKPOINT 2026-12-16

**Status: BUILT + BATTERY 6/6 PASS — owner visual verdict PENDING (N9). NOT accepted until the owner says so.**

## Deliverables (all measured)
| Artifact | Path | Size / ID |
|---|---|---|
| Graded full cut | `/home/user/d4-cinematic.mp4` | 10,969,742 B · 450f · crf17 · sat1.07+unsharp 5:5:0.7 |
| MK-5b assembled | `/home/user/productions/d4-assembled.mp4` | 11,491,376 B · VO RMS 2579/2581 (placeholder VO = wringly-fingers vo.wav; production VO pending script pipeline) |
| Segments | `/home/user/productions/d4-segments/seg-{0-150,150-300,300-450}.mp4` | 3,648,615 / 3,897,276 / 3,269,997 B |
| Sidecar + manifest | `…/segments.json` + `/home/user/productions/d4-manifest.json` | 3 seg · 450f · scene id `aa1686b58feabe6a` |
| Contact sheet | `/home/user/d4_contact_sheet.jpg` | 1168×3169 · beats f030/120/200/300/420 |
| Kit | `production/kits/valley-kit/` | `src/scene.ts` (14-part PARTS_REGISTER + cameraAt model exported) · `tools/d4-battery.py` · `tools/d4-sheet.py` |
| Spec | `docs/D4-SPATIAL-ENVIRONMENT-SPEC.md` | creative objective + tech spec + battery |
| Battery evidence | `docs/VALIDATION-REGISTER.md` §N | N1–N9 rows |

## Battery summary (full numbers in §N)
- **N1 determinism** `188d2d23af1b2dc4…f71e01` ×2 identical.
- **N2 parallax** model 1.169 vs measured 1.172 = **0.3% err** (sun par 0.15 vs cottage par 0.55, f250→f350, static features).
- **N2b** sun centroid (814,308) vs model (815,308) = 1px.
- **N3a/b/c occlusion** bridge covers **45.97%** of boat hull at f200 (pier coverage 2109/2484, hull visible through arch) · reeds over river band 23,267 px at f300 · cottage over background at f100.
- **N4** thumbnail ink coverage 65.17% @128px · palette leaks **0** · RED emphasis 7,721 px.
- **N5** 14 animated parts, all pure f(T)+seeded LCG — no Math.random.
- **N7 MK-5b** chain PASS · **tamper → `ASSEMBLE FAIL: HASH MISMATCH` exit 1** · restore == sidecar.
- **N8a** RSS wrapper peak **166 MB** (D3-comparable; ≤600 MB law) · N8b full tree incl. Chrome = 1,364 MB (informational).

## Spatial-environment requirements (owner directive §D4) → evidence
| Requirement | Evidence |
|---|---|
| Meaningful spatial depth | 5 parallax layers (0.15/0.30/0.55/0.75/1.15) pixel-validated (N2) |
| Environmental movement | waterfall flow+mist, river flow lines, smoke, cloud shadows, windmill sails, water wheel + splash, boat + wake + flag, reeds/trees sway, cloud drift, birds, halo breathe (14 parts, N5) |
| Camera choreography | 7-key cosine-smoothed path (establish → descend+truck → bridge approach → downriver → sea-mouth), model exported + measured (N2/N2b) |
| Perspective | parallax constants + zoom/dolly keyframes — measured, not claimed |
| Object relationships | cause-effect reads: river drives wheel; boat travels river through bridge; wind drives clouds/sails |
| Occlusion | bridge↔boat (45.97%), foreground reeds↔river, cottage↔background, sun emblem over clouds (N3a/b/c) |
| NOT static-with-zooms | every layer carries independent f(T) motion; camera moves through world space |

## Honest defects / open items
1. **Owner visual verdict pending** (N9 sheet above) — like D3, not accepted until owner reviews.
2. VO is placeholder (d3-era vo.wav); production VO needs the script pipeline.
3. "Sea" at the mouth reads as a widening river (style choice — flag if owner wants a distinct coastline).
4. Mountain ridge hatch kept minimal after the "scratch-lines" critique in build 1.
5. Parallel Remotion renders crash the bundler on this host — renders MUST stay serial (capacity note for Colab lanes).

## Next concrete task
D5 scene↔illustration spec + kit (authorized), then Colab runbook doc, then MK-7–9 (per §8 sequence).
