# THE SPINNING COIN — first Short through FIELD JOURNAL CINEMA
**Status:** skeleton FROZEN 2026-12-20 (production method steps 1–2 done). Assets → build → det ×2 → grade → sound → QC pending.
**Format:** Short 9:16, 1080×1920, 30 fps, **45.5 s** (band 43–48) · spec `production/specs/coin-short-2026-12.json` · seed 20261220.
**One-line:** A spinning coin's rising hum is a countdown — you can hear the landing before you see it.

## THE STORY SKELETON (direction §8: HOOK → QUESTION → MECHANISM ×3 → PAYOFF → SEAL)
| Beat | s | What happens | Red (= the acting element) |
|---|---|---|---|
| S1-hook | 0–5 | Cabinet drawer opens (≤2 s, knock) → coin spinning on velvet → hold_then_push | coin-edge glint |
| S2-question | 5–10 | Type: "PAR AKHIR KYUN?" — the fall is not the mystery, the countdown is | wobble axis |
| S3-energy | 10–18.5 | MECH 1: energy leaks away as sound + heat — rings pulse off the edge | energy rings |
| S4-trade | 18.5–27 | MECH 2: the more it tilts, the faster it wobbles (precession trade) | trade arrow |
| S5-roll | 27–32.5 | MECH 3: the last edge-roll along the table ("catapult" regime) | roll path |
| S6-still | 32.5–35 | STILLNESS (only legal zero-speed beat before climax) — hum highest, silence under it | hum ring |
| S7-payoff | 35–40 | Impact + silence at the death → "WOH AWAAZ COUNTDOWN HAI." | impact ring |
| S8-seal | 40–45.5 | Drawer closes + stamp + wax seal + "CURIOSITY EXPLAINED" | seal wax |

## CLAIM SHEET (facts frozen — completeness claimed only where verified)
1. A spinning/settling coin (Euler's-disk regime) dissipates energy via rolling resistance, air and sound; its **precession (wobble) rate increases as the tilt angle decreases** — the classic "rising hum". [Classical mechanics — H. K. Moffatt, *Euler's disk and its finite-time singularity*, Nature 404, 833–834 (2000)]
2. The rising sound is therefore a **countdown to the fall** — audible evidence of the accelerating wobble. [Direct consequence of 1; audible pitch rise in Euler's-disk experiments]
3. The final phase is an **edge-roll along the surface** before rest (the "catapult"/rolling regime). [Standard Euler's-disk terminal behaviour]
- Not claimed (avoid overreach): exact pitch values, exact final-rotation counts, energy split percentages. No math symbols on screen (R6-safe anyway).

## VO CUE SHEET (Hinglish, Latin caps on screen; owner records — VO is master clock, never processed)
| Time | VO | SFX under (−12..−9 dBFS; stamps −6) |
|---|---|---|
| 0–2 | (none — silence + drawer) | drawer knock + slide; coin spin hum starts |
| 2–5 | "Yeh sikka ghoom raha hai. Aur ab — yeh girne wala hai." | spin ring |
| 5–10 | "Par har baar aakhir yeh kyun girta hai? Asli raaz iska girna nahi — iski awaz hai." | spin continues, slight ring |
| 10–18.5 | "Har wobble ke saath iski energy kahin ja rahi hai — awaz mein, garmi mein." | ring pulses (2 taps) |
| 18.5–27 | "Jitna yeh jhukta hai, utna tez yeh dolta hai. Oonchaai ki keemat — raftaar se chukti hai." | wobble ticking faster |
| 27–32.5 | "Aur aakhri daud — kinare par, poore josh ke saath." | roll rumble |
| 32.5–35 | (none — silence at the death; hum rises) | hum rises only |
| 35–40 | "Woh awaz countdown hai. Suno." | impact THUD (−9) then silence |
| 40–45.5 | "Curiosity Explained." | drawer close + stamp (−6) + 3-note motif |

## PRODUCTION CHECKLIST (direction §9 — do not skip; CLI ≠ acceptance)
- [x] 1. Script + claim sheet (this doc)
- [x] 2. Beat spec + `unified.py validate` (seam/type/speed laws)
- [ ] 3. Asset plan: engraved plates (image-gen, provenance + sha256 BEFORE register) + coin sprite states (spin/wobble/roll/impact) + drawer/seal parts
- [ ] 4. Build scenes (Python region engine per direction; one spec both)
- [ ] 5. Preview stills — step0b assertions (no paper edge, FG-moves-more, no blank)
- [ ] 6. Det ×2 (battery_chain: PNG manifests byte-identical)
- [ ] 7. ONE grade (look_pass_ffmpeg)
- [ ] 8. Sound mix (motif + SFX per cue sheet; VO untouched)
- [ ] 9. QC gates (11 + seam audit)
- [ ] 10. Assemble + deliver (audio-verify VO survival) → **owner publishes**
