# D3 WATER CYCLE — M9 REVIEW PACKAGE (awaiting owner visual verdict)

**Status: M1–M8 PASS · assembled version PRESERVED · D3 NOT YET ACCEPTED.** Deliverable under review: `/home/user/d3-cinematic.mp4` (12,192,859 B · 450f@30 · 1080×1920 · determinism `7a440b3ae40cbf7ad53c714ce71fca1fffa8ccec5a62f132bf8c2c1533acc21b` ×2). Contact sheet: `/home/user/d3_contact_sheet.jpg` (beats f015/060/135/225/300/380). MK-5b chain output: `/home/user/productions/d3-segments/d3-assembled.mp4` (11,151,760 B).

## Battery summary (register §M, all evidence in-repo)
| # | Item | Result |
|---|---|---|
| M1 | 18 parts, all pure fns of T(t) | PASS |
| M2 | hydro-kernel 28/28 (tsc strict) | PASS (re-verified 2026-12-16) |
| M3 | depth-order audit 97 strict / 6 declared ties / 0 FAIL | PASS |
| M4 | f225 whole cross-section readable (LITERAL) | PASS |
| M5 | determinism sha256 ×2 | PASS |
| M6 | grade (sat 1.07 + unsharp, crf 17) | PASS |
| M7 | MK-5b chain + tamper loud-reject (exit 1) | PASS (2026-12-16) |
| M8 | RSS ≤ 600 MB (peaks 145/166 MB) | PASS (2026-12-16) |
| M9 | **Owner visual review ("ultra detailed" bar)** | **PENDING — this package** |

## Documented concerns (Arena visual QA on the contact sheet)
1. **f060 "sea hero" framing weak** — the camera beat intended to hero the sea + evaporation shows mostly empty journal page; the sea band sits small at frame bottom.
2. **Illustration detail density below the "ultra detailed" bar** — clouds read as plain puffs, mountain/strata treatment is clean-flat vs the doctrine's engraved-contour + watercolour-wash register (`docs/doctrine/ART-STYLE.md`).

## TARGETED CORRECTION PLAN (prepared only — NOT executed; no subjective creative changes without owner feedback)
| ID | Correction | Method | Frames affected | Cost |
|---|---|---|---|---|
| C1 | f060 sea-hero reframe | adjust CAM_KEYS v2 f060 pos/target lower + toward the sea band (so sea + plumes fill the portrait frame); keep battery item 4 (f225) untouched | 30–90 rendered; camera keys file only | re-render ~1 min + sheet update |
| C2 | Engraved contours on relief | add ink contour strokes + hatching to mountain/flank profiles (per ART-STYLE §4 spirit) | all frames (scene code) | code pass + full re-render ×2 (determinism re-proof) |
| C3 | Watercolour wash depth | layered translucent washes under ink on terrain + cloud shading (multiply washes, seeded) | all frames | combined with C2 in one pass |
| C4 | Cloud/mist detail | engraved swirl lines + soft under-shading on cloud puffs; mist gets grain | all frames | combined with C2/C3 |
| C5 | Water surface texture | flow-line engraving + foam ticks on sea band + river | all frames | combined |

**Proposal:** one combined C2–C5 scene pass + C1 camera fix → full re-render ×2 → re-run affected battery (M4 at f225, M5, sheet). Palette/identity preserved (no grading changes). Estimated total ≈ 20–25 min work + ~15 min renders. **Awaiting your verdict: (a) accept as-is, (b) execute full plan, (c) execute subset (specify IDs).**

---
**OWNER VERDICT 2026-12-16: D3 PASSED.** Owner acknowledges quality/detail compromises across most of the pass (f060 framing, flat detail, texture flatness remain real and accepted-with-caveats). C1–C5 correction plan = BACKLOG ONLY, not to be executed unless requested. Future references to D3 must always carry the "accepted with quality/detail compromises" caveat.

---
**UPDATE 2026-12-16 (later same day): owner ordered "do it" = verdict (b) EXECUTE FULL PLAN.** C1–C5 implemented as specified (see VALIDATION-REGISTER §M2): f060 reframed (CAM_KEYS v3), engraved contours + cross-hatch, seeded multiply washes, cloud swirls + feathered mist grain, sea/river flow-lines + foam ticks. Battery re-run 8/8 (M5 determinism `847b7f44…` ×2 + seg `92e43d7b…` ×2; M7 chain `b84b50ef…` == manifest; tamper loud-reject; M8 491 MB). Originals backed up `-accepted-v1`.
