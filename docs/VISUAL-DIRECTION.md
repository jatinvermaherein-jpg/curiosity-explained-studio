# VISUAL DIRECTION — "FIELD JOURNAL CINEMA" (PROPOSED 2026-12-20)
**Status: PROPOSED — becomes THE canonical visual law when the owner locks it.**
When locked, this doc supersedes the style sections of ART-STYLE.md, MOTION.md and the scattered
visual fragments (they remain as measurement history). Boards: `docs/visual-direction/board-*.png`.

## 0. THE ONE-LINE
**Everything on screen was drawn, printed, and laid on a workbench — and then it moves like cinema.**
Not flat vector. Not generic AI. A Victorian field-journal that turned out to be alive.

## 1. MATERIAL LAW (2.5D paper stack)
Every scene is a stack of paper layers lying on a table, seen by one camera:
| Depth | Layer | Behaviour |
|---|---|---|
| 0.85 | PLATE (engraved/hatched background) | moves least |
| 1.00 | PROPS (cut-outs: instruments, maps, scraps) | true drop shadows |
| 1.25 | MECHANISM (the thing that acts: arrows, rings, sprites) | moves most |
| 1.35 | TYPE (title/caption blocks on paper backing) | enters as blocks, letters NEVER wobble |
| — | GRADE (vignette + grain + halation) | printed-film finish, ONE pass |
Rules: shadows belong to objects, not UI · torn/hatched edges, never clean vector rectangles ·
a cut looks like a page turning, not a slideshow.

## 2. PALETTE (locked, from render source)
`#F5EAD4` paper · `#3A2818` ink · `#302B26` deep ink · **`#AD4032` RED = voltage — ONLY the
element that acts** · `#566C5B` sage (secondary/annotation) · `#B8893A` brass (branding) ·
wood `#70492A→#54361E` (cabinet only) · label `#F1E7CE`.
Contrast law: red appears at most twice per frame; if everything shouts, nothing moves.

## 3. TYPE
| Role | Face | Rule |
|---|---|---|
| Titles | LilitaOne (uppercase, tight) | no π glyph — Manrope/STIX for math |
| Captions/labels | Manrope (tracked) | bottom band, paper chip behind |
| Journal hand | DMSerif Italic | annotations, quotes, "field notes" |
| Math | STIX Two Math | equations stay still (letters never animate) |

## 4. CAMERA GRAMMAR (phone-first)
push_in · pull_out · truck_left/right · hold_then_push · drift · stillness.
- ONE move per beat, gentle (≤2.0 pct/s), parallax per depth (0.85/1/1.25/1.35).
- **Seams velocity-matched** (|Δv| ≤ 0.9 pct/s) — a cut must never be a dead stop.
- **Stillness is punctuation**: the only beat allowed at zero speed = before the climax and the endcard.
- Phone-viewer priority: big shapes, readable at arm's length, the hook lands in the first 2 s.

## 5. MECHANISM LANGUAGE (the diagram vocabulary)
RED = the element that acts (force, spark, jet, front). INK = structure.
Arrows = force/flow · rings = pressure/waves · hatched cross-section = cutaway ·
dots breaking from a line = droplets · dashed path = route/history.
Every diagram must pass **the 3-second glance**: what acts, on what, with what result.

## 6. SOUND (owner-accepted brief; cheapest studio upgrade)
Motifs, not wallpaper. 3-note identity motif on titles/seal · silence at deaths ·
physical SFX (tick, thud, paper, drawer) at −12..−9 dBFS (stamps −6) · bed −28..−22, duck 6 dB ·
VO sacred: never processed (`-c:a copy`), never replaced.

## 7. BRANDING — THE CABINET (owner-accepted)
Every video opens a drawer: wood `#70492A→#54361E`, brass `#B8893A` handle, label `#F1E7CE`
"CURIOSITY EXPLAINED". Open ≤2 s + knock · push-in 1.0→1.6 (1.2 s) · close 0.8 s + stamp.
Endcard: wax seal + one line. Thumbnail = the drawer frame.

## 8. FORMATS
- **Short (9:16, 43–48 s):** HOOK 0–2 s → QUESTION → MECHANISM ×3 beats → PAYOFF → SEAL.
  Gates: 1080×1920 ≥30 fps −14 LUFS ≤−1.5 dBTP · holds ≤3.5 s · static ≤55% · motion run ≥3.5 s · dead ≤35%.
- **Deep dive (16:9, 6–8 min):** Curiosity Loop (hook → 3 acts → payoff), same look, same cabinet.
- One master grade for both; the Short is a re-cut, never a re-style.

## 9. THE PRODUCTION METHOD (best way to use this direction)
1. **Script + claim sheet** (facts frozen) → 2. **Beat spec** (skeleton above; `unified.py validate`
enforces seams/type/speed laws) → 3. **Asset plan** (image-gen plates in engraving style + cut-out
sprites, white-key/transparent layers, provenance registered) → 4. **Build scenes** (Python region
engine = mechanism demos; Remotion kit = VO-shorts; one spec both) → 5. **Preview stills**
(step0b assertions: no paper edge, FG-moves-more, no blank — CLI ≠ acceptance) → 6. **Det ×2**
(`battery_chain`: PNG manifests byte-identical) → 7. **ONE grade** (look_pass_ffmpeg) → 8. **Sound
mix** (motif + SFX + VO untouched) → 9. **QC gates** (11 gates + seam audit) → 10. **Assemble +
deliver** (audio-verify VO survival) → **owner publishes, nobody else.**

## 10. WHAT THIS DIRECTION EXPLICITLY IS NOT
No flat corporate vector · no stock-AI pastel · no per-letter text fireworks · no camera without
purpose · no dead-stop cuts · no wallpaper music · no processed VO · no unregistered assets.
