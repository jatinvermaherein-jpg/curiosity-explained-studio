# FRESH-AGENT RESTORATION TEST — run record

**Purpose (directive Part 9):** prove a fresh agent can restore the released studio from git alone and pass the runbook Step-1 doctor. **Run by:** Arena, 2026-12-17, on `761520a`.

## Method [Measured]
`git clone <repo> restore-test` → `python3 production/engine/pipeline.py verify` + doctor checks (node/python/ffmpeg/fonts/runbook present) + registry listing.

## Result round 1 — **FAIL (defect found)**
```
FAIL s1-gears:  missing production/kits/manim-science-kit/segments/s1-gears.mp4
FAIL s2-hearts: missing …/s2-hearts.mp4
FAIL s3-halflife: missing …/s3-halflife.mp4
FAIL ticks:     missing …/public/audio/ticks.wav
verify: FAIL
```
**Root cause [Verified]:** `.gitignore` lines 27/29 carry blanket `*.mp4` / `*.wav` rules; the four **frozen registry sources** (build inputs, not outputs) were therefore never tracked. A pristine clone could not reach GREEN — the fresh-agent release path was broken.

## Fix
`git add -f` exactly the 4 registry sources (3 segments + ticks.wav, 8.5 MB total). Retry-ladder intermediates (`_src_*-r1/r2.mp4`) remain ignored. Committed in `761520a`.

## Result round 2 — **PASS**
```
PASS s1-gears   sha=848872f85970ec6b frames=238
PASS s2-hearts  sha=c29686c4b85375b2 frames=307
PASS s3-halflife sha=46f363a75b550e9f frames=240
PASS ticks      sha=c1dac9b2f9c4744e
verify: PASS
```
Doctor: Node v20.20.2 ✓ · Python 3.13.18 ✓ · fonts Caveat/LilitaOne/Manrope/STIXTwoMath ✓ · runbook + registry present ✓ (ffmpeg is environment-provisioned at `/home/user/bin/ffmpeg`, documented in the runbook).

## Standing rule added
Any new **registry source asset** must be `git add`-ed with `-f` if a blanket media ignore rule matches it, and the restore test re-run. This test re-runs at every release tag.
