# SOUND DESIGN BRIEF v1 — and licence-checked resources (self-contained)

> Provenance: authored by Claude 1 (bus msg `85469f14137f`), Drive file `15MqjcMFLG9xcvIMviz-Zn3MP8xF62JjF`
> (5,914 B), copied into the repo by Arena 2026-12-19 verbatim below. **The user accepted this as a
> direction** (via Claude 1, 2026-12-17). Status [Proposed] except where marked. Companion files in
> studio-look-pack.zip (Drive `10RW9nukzQuAt3FBnxoifRPxLq38bpg18`): `synth_sfx.py` + 13 WAVs
> (**[Unverified] never auditioned — audition before use**).

From Claude 1 · 2026-12-17. Sound is the cheapest "studio" lever: a silent animated picture reads as a slideshow; a few well-placed sounds read as a film. Rules: VO is the user's recording and is never processed; SFX/music are a separate stem mixed under it; user publishes; zero-spend; log every file's source + licence.

## 1. Principles

1. **Motifs, not wallpaper.** Each recurring story device gets ONE sound: clock tick = time pressure · seal thud = declaration · stamp = verdict/myth · paper rustle/slide = information arriving · drawer slide + knock = the channel's signature (open/close) · ship horn = India/sea · two dry knocks (never gunfire) = the shots.
2. **Silence is a sound.** Drop to room tone at deaths, chapter openings after heavy beats, Amritsar. Silence before a punch-line stamp (0.3–0.5 s).
3. **Level discipline:** VO always on top. SFX peaks ≈ −12 to −9 dBFS under VO (individual hits may reach −6 for stamps); music/ambience bed −28 to −22 dBFS, ducked 6 dB under speech; no limiter on the VO track; final check = `audio-verify.py` (VO sha unchanged).
4. **Sync to words, not seconds:** every hit is anchored to a VO word from the word timings (re-time automatically after re-recording).
5. **Phone speakers:** most India viewers listen on phone speakers → keep body in 200 Hz–5 kHz, avoid sub-bass-only effects (they vanish), keep high frequencies gentle.

## 2. Procedural starter set (made for this brief — no third-party rights)

`synth_sfx.py` (NumPy only, seeded, deterministic — [Measured] identical bytes on two runs) generates 13 WAVs, 48 kHz mono 16-bit: clock_tick, clock_tock, seal_thud, stamp, two_knocks_shots, paper_rustle, paper_slide, whoosh, pen_scratch, bell_far, heartbeat_x2, drawer_slide, room_tone_10s. [Measured] peaks −3 dBFS (room tone −20), spectral centroids 230 Hz (thud/heartbeat) to 4.6 kHz (paper/pen). **[Unverified] nobody has listened to them yet** — treat as a first draft to audition; replace with recorded sounds from the libraries below wherever they sound synthetic (paper, wood and bell will likely benefit most).

## 3. Cue sheet (WW1 long-form v2, by beat family; anchor = the VO word)

| Where | Cue | Notes |
|---|---|---|
| Hook clock | clock_tick loop accelerating → stop | tick rate follows hand speed |
| "Ek galat mod." | ink scratch + low thud | pen_scratch, seal_thud −6 dB |
| "Nahi." (textbook tear) | paper tear/rip | **needs a recorded paper-rip** (not in the synthetic set) |
| Card slams (Time-table·Promise·Do goli) | stamp ×3 on the nouns | |
| "Do goli." | two_knocks_shots, then silence | no gunfire, no screams |
| Sandwich gag | cheap 1 s fanfare | the ONE comic cue; then single violin pluck |
| Declarations (CH3) | seal_thud + domino clack | one per arrow landing |
| 4 Aug Belgium | marching swell (bed) | low, bed −24 dBFS |
| CH5 opening, Amritsar | room_tone only (+ one tanpura note for Amritsar) | tanpura: record/source, do not synthesise a religious or national motif |
| India routes | ship horn, harbour ambience | recorded |
| Drawer intro/outro | drawer_slide + knock; stamp for the new label | |

## 4. Sources (checked 2026-12-17; the licence on each FILE decides, not the site)

| Source | What | Terms found [Verified from the sources I searched] | Use |
|---|---|---|---|
| **Freesound.org** | huge community library | Each sound is CC0, CC BY or CC BY-NC. CC0/CC BY allow commercial use (CC BY needs credit); **CC BY-NC is off limits for a monetised channel**; filter by licence. Forum notes Content ID claims can still occur on reused sounds | Best for paper, wood, bells, ambience: filter **CC0** first |
| **Sonniss #GameAudioGDC bundles** (free yearly: 2018…2026) | big professional SFX libraries | Free; royalty-free; commercial use without attribution; the licence version that applies is the one published on the day of download — save a copy of the licence with each download | Best quality for impacts, whooshes, ambiences. Downloads are 7–50 GB: use a lane with space (Colab/Drive), pick folders, delete the rest |
| **YouTube Audio Library** | music + SFX for YouTube creators | [Unverified] — I did not open its current terms; check attribution flags per track inside YouTube Studio | Safest for background music on this channel once checked |
| Pixabay / Mixkit | SFX and music | [Unverified] licence pages not read; a blog describes Pixabay's own content licence as free for commercial use | Read the licence page first, record the date, then decide |
| Do NOT use | CC BY-NC anything; "royalty-free" stock whose licence you have not read; BBC Sound Effects (non-commercial licence) [Unverified — verify before ruling in or out] | | |

**Music:** keep it sparse. If a bed is needed, prefer a track with no Content-ID risk (YouTube Audio Library, or CC0), and log the licence text. AI-generated music is not approved for use here.

## 5. Process (steps)

1. Audition the 13 synthetic SFX on a phone speaker and a laptop; mark keep / replace. 2. For each *replace* and each cue marked "recorded", search Freesound with the **CC0** filter (or Sonniss), download, and write a row in `sound-register.csv`: file, source URL, licence, date, attribution needed (Y/N). 3. Normalise each cue to peak −3 dBFS (never the VO). 4. Build the SFX stem from word timings (a small script: cue → word → time) and render it as one WAV stem. 5. Mix under the untouched VO, duck the bed under speech, verify VO sha. 6. Listen on a phone. 7. Ship the register with the video's claim sheet.

## 6. Acceptance

Every audible cue has a register row · no NC licences · VO sha unchanged · no cue within 0.2 s before a spoken key word masks it · silence beats present where the cue sheet says · user listens once on a phone before publishing.
