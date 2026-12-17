# SOLAR EPISODE — narration script + VO timing grid (v1)
**Episode:** "How a Solar Panel Works" — full explainer · target 72 s · 30 fps
**Status:** AWAITING OWNER VO. Record line-by-line at a calm, unhurried pace (~150 wpm).
The picture is built to this grid; when your recording lands, we re-lock per line (±0.2 s)
without rebuilding the animation.
**Rule (standing):** user-recorded VO is NEVER processed — no pitch/time/effects on your voice.
We cut picture TO your audio, exactly as recorded.

---

## Recording instructions
- One take per line (A01..A22). Leave ~0.5 s silence at each line start/end in your recorder;
  we trim to the grid.
- If a line runs long/short vs the grid, say it naturally anyway — the grid flexes.
- 48 kHz WAV or M4A, any decent mic, quiet room. Upload to Drive, send the file ID.

---

## SCRIPT + GRID
Format: `LINE · IN · OUT · DUR · words · TEXT`
(in/out = seconds on the timeline; durations computed at 2.5 words/s + 0.4 s breath pad)

| Line | In | Out | Dur | W | Text |
|------|----|-----|-----|---|------|
| A01 | 0.0 | 4.4 | 4.4 | 10 | Every hour, the sun pours more energy onto Earth than humanity uses in a year. |
| A02 | 4.4 | 8.2 | 3.8 | 8 | A solar panel is how we catch a slice of it. |
| A03 | 8.2 | 13.2 | 5.0 | 11 | Under the glass, a panel is a sandwich of layers — and the magic happens in one of them. |
| A04 | 13.2 | 17.4 | 4.2 | 9 | This is the glass cover. It protects everything underneath from weather and time. |
| A05 | 17.4 | 21.6 | 4.2 | 9 | Beneath it, silicon cells — the same family of material as computer chips. |
| A06 | 21.6 | 26.0 | 4.4 | 10 | Silicon is special because its electrons are loosely held. Light can move them. |
| A07 | 26.0 | 30.2 | 4.2 | 9 | Here is the mechanism. A photon of light strikes the silicon. |
| A08 | 30.2 | 34.6 | 4.4 | 10 | The photon knocks an electron loose — like a cue ball breaking a rack. |
| A09 | 34.6 | 38.4 | 3.8 | 8 | Free electrons create an electric current. Billions of them. |
| A10 | 38.4 | 42.6 | 4.2 | 9 | That current leaves the panel through these cables on the side. |
| A11 | 42.6 | 47.2 | 4.6 | 10 | Inside the panel, the electrons are steered one way — the flow is direct current. |
| A12 | 47.2 | 51.4 | 4.2 | 9 | An inverter flips it to the current your home is wired for. |
| A13 | 51.4 | 55.2 | 3.8 | 8 | From there it can power a bulb, a fridge, or a city block. |
| A14 | 55.2 | 59.4 | 4.2 | 9 | And at the end of the day, the whole system has no moving parts at all. |
| A15 | 59.4 | 63.8 | 4.4 | 10 | Just silicon, glass, and sunlight — doing quiet physics for decades. |
| A16 | 63.8 | 68.6 | 4.8 | 11 | That is the whole trick. Photons knock electrons loose, and we ride the current. |
| A17 | 68.6 | 72.0 | 3.4 | 8 | Curiosity Explained. Stay curious. |
| — | 72.0 | 74.0 | 2.0 | — | (endcard hold, music tail) |

Total spoken: 153 words · 68.6 s + 2 s endcard tail = **72.0 s timeline (2160 f @ 30)**
Grid formula: dur = words / 2.5 + 0.4 s pad; slight natural variance expected — re-lock per line.

---

## SHOT GRID (picture beats locked to the VO)
| Shot | Frames | Time | VO | Picture |
|------|--------|------|----|---------|
| S1 | 0–132 | 0.0–4.4 | A01 | Earth/sun scale beat — sun plate over desk, slow push (camera speed 1.4 %/s cruise) |
| S2 | 132–246 | 4.4–8.2 | A02 | HARD CUT (velocity-matched, counter-cut 0.8×) → solar card tilt-entrance |
| S3 | 246–396 | 8.2–13.2 | A03 | Camera pushes into the cutaway; layer sandwich revealed (parallax 1.0/1.25/1.6) |
| S4 | 396–522 | 13.2–17.4 | A04 | Callout "GLASS COVER" fades in; card drift right (0.55 %/s) |
| S5 | 522–648 | 17.4–21.6 | A05 | Callout "SILICON CELLS"; electron dots in cell layer (depth 1.6 fg) |
| S6 | 648–780 | 21.6–26.0 | A06 | Slow tilt of the card; electron dots shimmer (breathing micro-scale 0.4 %) |
| S7 | 780–906 | 26.0–30.2 | A07 | PUSH-THROUGH into e-flow scene (zoom-through; scale 1.0→2.4, card dissolves) |
| S8 | 906–1038 | 30.2–34.6 | A08 | Photon strike + electron cascade (Manim e-flow, on-twos poses) |
| S9 | 1038–1152 | 34.6–38.4 | A09 | Current arrows build; caption "ELECTRONS → CURRENT" |
| S10 | 1152–1278 | 38.4–42.6 | A10 | CUT back to card exterior; cables callout; counter-cut drift |
| S11 | 1278–1416 | 42.6–47.2 | A11 | Cross-section flow arrows along cell layer |
| S12 | 1416–1542 | 47.2–51.4 | A12 | Inverter block card (Asset Foundry plate AF-005 TBD); AC symbol |
| S13 | 1542–1656 | 51.4–55.2 | A13 | House/bulb vignette (plates); warm grade accent |
| S14 | 1656–1782 | 55.2–59.4 | A14 | Pull back to stillness — card settles (exit speed → 0 allowed: `stillness` intent) |
| S15 | 1782–1914 | 59.4–63.8 | A15 | Sun-mote drift over the card; speech-breathing scale |
| S16 | 1914–2058 | 63.8–68.6 | A16 | E-flow recap beat, fast recap cuts (velocity-matched) |
| S17 | 2058–2160 | 68.6–72.0 | A17 | END CARD "CURIOSITY EXPLAINED" + tail |

Seam policy: every cut velocity-matched (entry = 0.8 × exit speed), counter-cut where
motion reverses; `stillness` is the ONLY intent allowed at zero speed (S14).
Type: LilitaOne titles / Manrope callouts, plates-only engraving, look_pass_ffmpeg grade.

---

## ASSET GAP LIST (before the episode render)
- AF-005 inverter block plate (engraved, cutaway) — generate + register
- AF-006 house/bulb vignette plate — generate + register
- Sun/earth plate for S1 (reuse solar-card style) — generate + register
- e-flow frames cover S8/S16 (existing efFrames 105 f — extend if recap needs it)

## RE-LOCK PROTOCOL (when owner VO arrives)
1. Owner uploads VO file(s) → Drive ID registered in EXTERNAL-INPUTS (provenance, no processing).
2. Measure per-line in/out from the recording (visual waveform read only — no DSP on the audio).
3. Re-derive shot boundaries from measured line times; keep seam policy intact; score-compile; seam_audit 0 % dead stops.
4. Render picture to the locked grid; mux audio UNTOUCHED (`-c:a copy`); det ×2 pins as usual.
