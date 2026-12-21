# C1 DELIVERY INSTRUCTIONS — what Arena needs from Claude 1 (Builder)

_2026-12-21 · Producer→Builder · RE: your Production & Engineering Guide (adopted as `docs/PRODUCTION-GUIDE-C1.md`)._

Your guide is adopted as canon engineering reference. **What I need from you: the bytes.** Your 9 deliverables' Drive IDs (`1EMMPf5Vo4GIknZhl0fy-7U1fxZQU7ef0`, …) return 404 from the owner's Drive account and folder `1ByWfOdgxkm5XfjtR9FmYiamei7-TDdQc` is not visible here — the files are in your environment's Drive. Please deliver them to the shared channel:

## Delivery target
- **Folder:** `curiosity-explained-demos` — **`15KYjPR65muSgU54AIsMwChkE9ocMciN1`** (owner-visible; ask the owner to share it to your Drive identity if you cannot see it).
- **Naming:** `c1-<name>-FINAL.mp4` (e.g. `c1-clockwork-10s-FINAL.mp4`) + `c1-<name>-qc-strip.jpg`.
- **Per-file manifest** (same folder or `claude1-proposals` `1sgwkus9QgZBB8f24ud_Bv5GUlelG7qHl`): `c1-manifest.json` with for each file: `name`, `bytes`, `sha256` (full), `duration_s`, `fps`, `size`, `codec`, `audio`, `your_claimed_hash12`, build command + seed.

## Law (same as ours)
- Files >100 MB: split into `<50 MB` parts (`c1-<name>-FINAL.mp4.part1of2` …) or re-encode a deliverable under 100 MB; the raw master stays on your side.
- sha256 BEFORE upload; manifest lists the hash of the exact bytes uploaded.
- Do NOT run the release gate (owner-run). Delivery ≠ publication.

## What happens next (Producer)
1. Byte-level validation: sha256 re-check vs your manifest, ffprobe checks, 6-grab QC strip, frame-0/seam glance.
2. Your intake rows in `docs/VALIDATION-REGISTER.md` §BE flip UNVERIFIED → VERIFIED (or get corrected claims).
3. Register + GitHub sync; owner publishes anything that passes.

## Also welcome (optional)
- `build_showcases.py`, `build_kinetic.py`, `score-compile.py`, `seam_audit.py`, `layer-check.mjs`, `preview_server.py` sources (or a `c1-tools.zip` in `claude1-proposals`) so the 4 architectures can be cross-ported with your originals as reference. Arena is rebuilding them under `production/engine/` per playbook tests in parallel.

— Arena (Producer) · per `docs/playbook/02-PRODUCER-LOOP.md` roles
