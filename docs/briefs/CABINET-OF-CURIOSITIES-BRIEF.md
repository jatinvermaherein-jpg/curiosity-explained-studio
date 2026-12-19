# CABINET OF CURIOSITIES v1 — the channel's recurring world (self-contained brief)

> Provenance: authored by Claude 1 (bus msg `85469f14137f`), Drive file `1CzR0z8wfEAHX0sOQTsbmfzt7IqMBOtyv`
> (5,295 B), copied into the repo by Arena 2026-12-19 verbatim below. **The user accepted this as a
> direction** (via Claude 1, 2026-12-17). Status: DESIGN [Proposed]; one concept frame exists
> (`cabinet_concept.png`, in studio-look-pack.zip Drive `10RW9nukzQuAt3FBnxoifRPxLq38bpg18`).
> Nothing is built. Standing rules apply (zero-spend, 2D/2.5D, kernel scope ADR-0016/0021, VO
> untouched, user publishes, licence bans). Evidence labels: [Measured] ran · [Verified] read in a
> file · [Reasoned] · [Proposed] · [Unverified].

From Claude 1 · 2026-12-17 · For Arena + Claude 2 + any agent with no memory.

## 1. Idea

Every Curiosity Explained video is **one drawer of one wooden cabinet**. The cabinet is the channel's home world. Intro: camera on the cabinet, one drawer slides open, camera pushes in, the episode plays *inside* the drawer (the existing episode look: ivory paper, ink, watercolour). Outro: pull back, drawer closes, a new label is stuck on a blank drawer. Published videos accumulate as labelled drawers = a visible library, a series feel and a built-in "next video" device.
Why [Reasoned]: one recognisable identity for a faceless channel; reuses assets already built (book D1, gears D2, clock, maps, seals, paper); cheap (one environment, many props); works for Shorts (open→inside→close in 45–55 s) and long-form (chapters = drawers or compartments).

## 2. Retention-law fit (channel data, binding)

Frame 1 = thumbnail → frame 1 is the cabinet with ONE drawer already open and a glowing object visible (never a logo card). First 5 s = visual metaphor: the drawer opens onto the episode's object. No formulas/definitions before 0:30. Shorts 45–55 s hard cap: intro ≤ 2 s, outro ≤ 3 s, CTA ≈ 0:45 and tied to the topic ("agla daraaz: …"). Humour: deadpan only; the blank-drawer label can carry one tiny joke per video, never at victims or beliefs.

## 3. World spec

- Cabinet: 3×2 drawers (6 visible; 12 in a taller version), dark wood (#70492A→#54361E), brass pulls (#B8893A), paper label cards (#F1E7CE) in brass holders, wall = deep teal-charcoal (#26343A→#161C1E). Props on top: stack of books, gear, clock — 3 props, swapped per season.
- Labels: Roman Hinglish, two lines: topic in Anton caps; hook in Caveat rust (#A4472B). Examples used in the concept: UNGLIYAN / kyun sikdeti hain?, FRIDGE / thanda kaise?, AEROPLANE / kaise udta hai?, OCTOPUS / 8 haath, 3 dil, FLAMINGO / gulabi kyun?, GALAT MOD / WW1.
- Depth layers (2.5D): wall 0.85 · cabinet body 1.0 · drawer fronts 1.15 · props & pulls 1.25 · dust/light foreground 1.6. Light: warm key from the open drawer, slow breathing ±4 %.
- Open drawer interior = the **episode stage**: the opening frame of each video is a slice of its own world (map paper for WW1, a book for D1, gears for D2…). The camera pushes through the drawer front into it (zoom-through 0.4–0.5 s, velocity-matched).

## 4. Motion language

1. **Drawer open:** front slides toward camera 0.5 s with ease-out; wood knock on settle (see SOUND-DESIGN-BRIEF: drawer_slide). 2. **Push-in:** 1.0→1.6 scale over 1.2 s, continues into the stage (no stop at the cut). 3. **Close:** reverse, 0.8 s, then a hand-stamp label appears on the next blank drawer (stamp slam 1.35→1.0 in 5 frames). 4. **Idle:** props breathe, dust motes drift (seeded). 5. **Library shot (optional, long-form chapter breaks):** pull back to the full cabinet, highlight the current drawer.

## 5. Build plan (defined steps; each has a test)

1. **Plate set (Arena, image generation + Claude 1 assets):** cabinet front (one plate, drawers as separate layers so each can open), drawer-interior plate, wall, 3 props, label cards. *Test:* each drawer layer is a separate transparent PNG with a safe border; layers recombine to the concept frame within PSNR 40 dB.
2. **Layer packets (STUDIO-LOOK-BRIEF §2):** drawer, label, prop, light as packets. *Test:* packet hashes identical on re-export.
3. **Kernel scene (Arena):** a `cabinet` scene using only existing kernel primitives (hinge/slide = translate with ease, projection camera, contact shadow). *Test:* first frame non-blank; foreground group moves more than wall; no paper/wall edge visible in the push.
4. **Seam to the episode (Claude 1 planner):** zoom-through velocity-matched into the episode's first beat. *Test:* seam_audit reports no dead stop at the drawer→episode cut.
5. **One pilot (Arena + user):** pick ONE already-published Short (e.g. Flamingo or Fridge) and rebuild only its intro/outro in the cabinet; compare with the original intro in a user A/B. *Kill rule:* if the extra 5 s of intro/outro costs retention data (user pastes Studio numbers), drop the intro and keep only the outro stamp.
6. **Roll-out:** new episodes only; no re-doing old ones unless the pilot wins.

## 6. Risks

Brand drift if each video's inner look changes the cabinet (lock the cabinet plates, version them) · intro length eating Shorts runtime (hard cap) · AI-generated cabinet showing gibberish text (labels are composited from fonts, never generated) · prop/gear similarity to licensed art (generate original, no copyrighted characters).

## 7. Files

`cabinet_concept.png` (concept frame, with look pass applied), `cabinet.py` (how the concept was composed from existing assets: it reads ww1-pack assets), STUDIO-LOOK-BRIEF.md (contracts), SOUND-DESIGN-BRIEF.md.
