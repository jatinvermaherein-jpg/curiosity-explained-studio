# 04 — QA and testing: eight levels, and "test the test"
| Level | What | Tool / template | Pass rule |
|---|---|---|---|
| 0 Static | silent-failure scan, spec coverage, lint, type-check | `silent_fail_scan.py`, `spec_coverage.py` | no HIGH hits; no unread spec keys |
| 1 Unit/laws | pure functions and physical laws (ratios, constant rod length, volume preserved) | node/py test files | exact or tolerance stated |
| 2 Contract | schemas, enums, ranges, unknown keys, cross-field laws | `spec_validator_template.mjs` | `--selftest` all negatives rejected |
| 3 Mutation | does the suite kill deliberate bugs? | `mutation_runner.py` | all real mutations killed; the comment-only control survives; control run passes |
| 4 Determinism | double render (same process), fresh process, other host | `det-harness.py` / `run_demoA.sh` pattern | hashes equal at the claimed level; mp4 pinned `-threads 1` |
| 5 Visual | frame 0, each seam, key poses, diff vs reference | contact-sheet script; PSNR/MAD; seam_audit | frame 0 non-blank; seams reviewed; stated tolerances |
| 6 Media | ffprobe size/fps/codec, VO byte-identity, duration, loudness profile | `audio-verify.py`, `build_check.py` with profile | gate exit code honoured |
| 7 Human | watch on a phone; listen on a phone | owner | go / no-go recorded |
## Rules
1. **Test the test.** Every new check ships with a case it must reject, and a control that proves the harness runs (unmutated copy passes). [M: my first mutation run "killed" everything because the copy lost node_modules — only the control exposed it.]
2. **Invariants over the whole motion**, sampled densely, against exact geometry — not only the accepted end frame (F6).
3. **Name collisions are bugs** — a symbol used as both data key and rule marker broke my own validator (`t`); use sentinels/Symbols.
4. **Numbers need context:** host, version, runs, p95; one machine per comparison.
5. **A failing check is information, never an obstacle:** record it, do not weaken it silently; a waiver needs a reason in the register.
## Templates (copy from `tools/`)
Negative-case list for any spec (`NEG` in the validator template) · mutation config JSON (see tools/README.md) · determinism triple (frames sha ×2, fresh process, host label) · seam contact sheet (last frame of beat N | first frame of N+1).
