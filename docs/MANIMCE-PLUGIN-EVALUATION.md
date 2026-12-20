# ManimCE Plugin Evaluation (directive Part 9)

**Date:** 2026-12-20 · **Evaluator:** Arena (studio build phase) · **Base:** ManimCE 0.22.1 + system pycairo 1.29.2 (the e-flow/Q5b toolchain)
**Versions tested:** manim-slides 5.7.1 · manim-voiceover 0.4.0 · **Verdict:** manim-slides = **ADOPTED (lab/review role)** · manim-voiceover = **TESTED, DEFER (policy-bound)**.

## manim-slides 5.7.1 — presentation/review tool for ManimCE scenes
**What it is:** turn `Slide`-based scenes (`.next_slide()` breakpoints) into scrubbable presentations; exports PPTX with embedded per-slide video (+ reversed clips for scrub-back), PDF, or a web player.

**Measured (2-slide scene `demo_slides.py`, `-ql`):**
| Step | Result |
|---|---|
| install (pure-python wheel, 82 kB) | ✅ |
| `manim_slides render -ql` (2 slides) | ✅ 6.4–10.3 s wall / 2.6 s CPU; writes `slides/TwoSlides.json` + `slides/files/TwoSlides/<hash>.mp4` (+ `_reversed.mp4`) |
| `manim_slides convert TwoSlides two-slides.pptx` | ✅ 77,019 B pptx in 0.8 s |
| `--format=png` render mode | ⚠️ renders PNGs but **skips the slides JSON** — convert then fails. Use video mode for slides export. |
| CLI arg gotcha | `convert` takes **scene names** (`TwoSlides`), not module paths — passing `demo_slides.py` looks for a nonexistent `slides/demo_slides.py.json`. |

**Recommendation:** use in the **review loop** — render a ManimCE sequence as slides, scrub it frame-accurately with the presenter, export PPTX for owner review annotations. Zero impact on the production render path (we consume PNG frames, not slides). Production-approval status of ManimCE itself is unchanged (runbook).

## manim-voiceover 0.4.0 — timed VO with scene sync
**What it is:** `VoiceoverScene` + service backends (pyttsx3 offline, gtts/edge-tts/coqui etc. network) that auto-schedule `self.wait()` to match audio length; `add_sound()` for SFX timing.

**Measured:** install ✅ (43 kB pure-python) · import ✅ alongside manim 0.22.1 · service layer enumerates pyttsx3 (fully local) as the only no-network path.

**Policy constraints that gate it (owner-accepted briefs + directive):**
- **User VO is NEVER processed** and is the release audio (`-c:a copy`, RE-LOCK ±0.2 s) — TTS has no role in release audio.
- "No paid cloud/model/media APIs" + sound brief: gtts/edge-tts/coqui = cloud/network → excluded for production; pyttsx3/espeak quality is not studio-grade.
- Legitimate remaining use: **draft/scratch VO** timing tests in the lab before user VO arrives.

**Verdict:** DEFER — import-validated, policy-blocked for production audio; revisit only for scratch-timing workflows. Audio remains: user VO + Freesound CC0 + Sonniss copy.

## Register vocabulary
manim-slides: **discovered → tested → adopted (lab/review role)** · manim-voiceover: **discovered → tested → deferred (policy)**.

## Artifacts
`experiments/lab-probes/demo_slides.py`, `slides/TwoSlides.json`, `slides/files/TwoSlides/*.mp4`, `two-slides.pptx` (77,019 B).
