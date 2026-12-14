# MOTION SPEC — Aeroplane Reel · Remotion Kit v1 (2026-12-14)

**Target:** Reel 05 "Aeroplane ki window round kyun" motion-layer rebuild (TASK: REMOTION-KIT).
**Source materials:** reelpack `1pNvqDB9UR45SjESnYBRPuOG7ToxWiRao` (spec.json beat map, vo-timing, script, PLAN) · VO `1bm1vxV0AOMkoRCdZVmPQ3tyGDw2KQbjO` (3,412,364 B, 71.09s — swap-law verified) · final ref `1ZCTsr3u8cudbblHJ8SwaoCuMji6d7l6V`.
**Machine spec:** `motion-spec.json` (19 beats — the renderer reads this). **Timing:** `vo-words.json` (word-level, whisper-aligned to frozen line text).

## GLOBAL LAWS (binding — Reel-08 verdict + RULE #0 + §19)
1. **Combined-scene law:** every beat = ONE 2.5D/3D scene. Keyed elements PARK at composed positions. Camera carries motion. Max ONE arrange-settle per beat (beat 14 owns it). No roaming, no decorative sway (story loops only: beats 10, and caused one-shots).
2. **Curves:** entries power4.out ≤0.4s · camera power2/power4 inOut · caused travel linear · bounce/elastic BANNED.
3. **Depth (focal parallax):** plate 0.85–0.9 · mid 1.0 · FG 1.25 · macro FG 1.6. Settled arrange sets share one depth.
4. **Vector ledger:** LEFT current (beats 2, 13 trucks LEFT; 7, 13 slides LEFT). Bookends: beat 1 zoom_through IN ↔ beat 16 zoom_through INVERSE. Stillness 0.3–0.75s before climaxes (5, 8, 12, 16).
5. **Text:** title pair poster+editorial draw-in 8px power4.out ≤0.4s · captions ≤85 chars ≤2 lines, word-synced · formula = FULL-TEXT lockup "Stress =" / "Force ÷ Area" with deliberate stillness · no pills/scrim/badges.
6. **Audio:** user VO = stream copy, NEVER re-edited. Foley: 28.5 (pen, .8) · 46.2 (pop, .9) · 52.9 (pin, .6) · 65.29 (ding, 1.0).

## BEAT TABLE (times = measured VO bounds; frames = 30fps)
| # | id | t (s) | camera | signature motion | transition in |
|---|----|-------|--------|------------------|---------------|
| 0 | A01-split | 0.00–3.35 | push 1.00→1.06 | frame-1 final composition; crack flicker 2f on "kyun" | cold open |
| 1 | A02-round | 3.35–8.05 | push 1.04→1.12 | tricolon word-sync draws (deadpan stillness) | zoom_through .5 |
| 2 | A03-1954 | 8.05–11.92 | truck L 2% + micro push | "1954." stamp slam .22s scale1.06→1.0 | push .35 |
| 3 | A04-breakup | 11.92–16.86 | hold .4s → push 1.08 on "toot gaye" | break halves + 2 debris falls (one caused action) | push .35 |
| 4 | A05-calm | 16.86–19.74 | static | clouds drift R 1.5% (wind); punch on "nahi" | ink_bleed .4 |
| 5 | A06-square | 19.74–21.79 | push 1.0→1.14 | ink circle draws corner; stillness .35s | zoom_through .5 |
| 6 | A07-stress | 21.79–24.63 | static +1.02 | 4 arrows staged draw-ins, stagger .10s | ink_bleed .4 |
| 7 | A08-quill | 24.63–27.12 | push 1.0→1.05 | nib underline draws on "formula" | ink_bleed .35 |
| 8 | A09-formula | 27.12–30.74 | STILL (formula law) | lockup staged: "Stress =" 27.30 · "Force ÷ Area" 28.10 | slide L .35 |
| 9 | A10-corner | 30.74–34.14 | push 1.0→1.18 | area box contracts 6% on "chhota"; tag parks | push .35 |
| 10 | A11-cabin | 34.14–41.66 | slow push 1.0→1.10 (7s) | gauge ±14° sine 2s + breath arrows (story loop) | ink_bleed .4 |
| 11 | A12-crack | 41.66–44.36 | hold .3s → push 1.03 | crack path GROWS linear .8s (the one drift) | zoom_through .5 |
| 12 | A13-balloon | 44.36–48.21 | static (gag law) | inflate→BURST→4 frags; 1f punch on "phat"; pop 46.2 | ink_bleed .35 |
| 13 | A14-invest | 48.21–52.59 | truck L 4% | red thread draws on "pakdi"; pin foley 52.9 | push .35 |
| 14 | A15-rounding | 52.59–56.12 | static +1.02 | **THE ARRANGE**: 4 square corners slide out staggered → round frame settles | slide L .35 |
| 15 | A16-flow | 56.12–59.63 | push 1.0→1.03 | 6 flow arrows radiate, stagger .06s; stillness .4s | ink_bleed .35 |
| 16 | A17-oval | 59.63–64.54 | **pull 1.10→1.00 (inverse bookend)** | one sunset light-sweep 1.2s; stillness .5s | zoom_through .5 (inverse) |
| 17 | A18-cta | 64.54–67.63 | static | sub-anim IN-SCENE card extreme-bottom 65.0–66.9; bell shake + ding 65.29 | crossfade .4 |
| 18 | A19-aisle | 67.63–71.09 | pull 1.05→1.00 (settle close) | tag draws at (270,905); tail formula echo 68.5/68.9 | ink_bleed .35 |

## TEXT LAW DETAIL
- Captions = the frozen script lines (user spellings, verbatim from spec.json `caption` fields).
- Title pairs = poster (heavy) + editorial (serif italic) — the §19 lockup; draw-in from 8px below/left, power4.out.
- Chips ("illustration" 11.9s · "modern jet" 61s) = editorial furniture, NOT pills: small serif notes on paper scraps.
- Tags (beat 9 "chhota area, bada stress." · beat 18 "comment me batao!") = paper-scrap stickers, draw-on ≤0.35s, then parked.

## KIT FILE MAP
```
airplane-remotion-kit/
  motion-spec.json      ← THIS beat/camera/layers engine (machine)
  motion-spec.md        ← this doc (human)
  vo-words.json         ← word-level timing (whisper-aligned to frozen text)
  beats-source.json     ← the reelpack spec.json (original beat map + captions)
  plates/plate-0{1,2,3}-*.png   ← extracted from the approved final (text baked = known tradeoff; regenerate clean plates at a quality-pass order)
  src/                  ← Remotion project (index/Root/Video/Plate/Caption/motion.ts)
  tools/spec-tool.mjs   ← validates motion-spec.json + emits frame ranges for the renderer
  README.md             ← npm i · npx remotion browser ensure · npx remotion render
```

## RENDER NOTES
- Composition: 1080×1920 · 30fps · 2133 frames (71.09s) · name `AeroplaneKit`.
- Chrome: `npx remotion browser ensure` (Remotion's headless shell). If storage.googleapis.com is DNS-blocked in a sandbox, render in a sandbox where Chrome for Testing exists; the kit code itself is environment-independent.
- Audio: mux the VO with stream copy (`-c:a copy`) AFTER render — never run resampling tools on the user VO.
- QC gate: `tools/build_check.py` from the channel pack on the render output; loudness waiver = standing VO law.

## KNOWN TRADEOFFS (honest)
1. Plates extracted from the approved final carry burned titles/captions (original artwork deleted in the 12-13 archive; pack = text-only). Acceptable for the kit's motion demo; clean plates = image-gen at a quality-pass order.
2. Beat 17 reuses plate-02-cabin as the CTA bed (doc pattern allows beat reuse with re-crop).
3. The old reelforge spec's roaming/sway elements are intentionally NOT carried over — the kit implements the Reel-08 combined-scene law.
