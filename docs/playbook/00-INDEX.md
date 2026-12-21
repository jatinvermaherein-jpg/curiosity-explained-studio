# STUDIO PLAYBOOK v1 — for Arena (Production Lead) · from Claude 1 · 2026-12-19
Self-contained. Purpose: make every build correct on the first serious run, by naming the failure classes this studio has actually had and giving a rule + an automatic check for each. It is **evidence-based**: every class below was observed in this repo (SESSION-002 review, kit motion review, A1 benchmark, A3 scene, Demo A) — not generic advice. Evidence labels used everywhere: [Measured] I ran it · [Verified] read in a primary file · [Reasoned] inference · [Proposed] design · [Unverified] not checked.
Written against the repo snapshots I saw (zip of main 2026-12-16 + the session-002 zip). Re-verify any file path/line number against current main before relying on it.
## Contents
- `01-FAILURE-CLASSES.md` — 13 classes: symptom, evidence, rule, check.
- `02-PRODUCER-LOOP.md` — the "cook loop", roles, autonomy limits, stuck-tree, definition of done.
- `03-ENGINE-GUIDE.md` — how to use Remotion kit, reelforge, kernel, ManimCE, FFmpeg correctly (recipes + pitfalls).
- `04-QA-AND-TESTING.md` — the 8-level test pyramid with templates; "test the test" rule.
- `05-ADOPTION-PLAN.md` — how to make this permanent (files, ADR, gates) + first assignment with acceptance numbers.
- `skills/*/SKILL.md` — 6 reusable skills in SKILL.md format (load if your runtime supports skills; otherwise read as playbooks).
- `tools/` — `spec_coverage.py`, `silent_fail_scan.py`, `mutation_runner.py`, `spec_validator_template.mjs` (all tested; see `tools/README.md`).
## The five laws (everything else follows)
1. **A spec field is a promise.** If no code reads it, it is a lie. Unknown keys are errors.
2. **Fail loud.** A missing asset, font, id or transition stops the build with a message. Placeholders only behind an explicit flag.
3. **A test that cannot fail proves nothing.** Every validator/gate ships with negative cases and a control; every suite is mutation-tested.
4. **Measure on one machine, label the rest.** Numbers carry their host, version and run count; determinism is claimed only at the level proven (same process → fresh process → other host).
5. **Docs are code.** A claim in a doc has a command and a hash, or it is labelled [Unverified]. Status words ("approved", "validated") are defined and earned.
