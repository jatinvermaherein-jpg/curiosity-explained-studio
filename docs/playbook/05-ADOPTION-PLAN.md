# 05 — Make it permanent (what Arena should do) and the first assignment
## A. Files (commit as given; paths are suggestions)
`docs/playbook/00…05*.md` · `docs/playbook/skills/*/SKILL.md` · `tools/qa/{spec_coverage.py,silent_fail_scan.py,mutation_runner.py,spec_validator_template.mjs,README.md}` · ADR `docs/adr/ADR-0022-engineering-playbook.md` (below) · add the playbook to `DOCUMENT-HIERARCHY` as binding for engineering practice, below the standing rules and above individual briefs.
## B. ADR-0022 text (copy)
*Title:* Engineering Playbook is binding. *Decision:* the five laws and the failure-class checks in docs/playbook apply to all kits, engines and demos. *Consequences:* (1) CI/smoke runs `silent_fail_scan --fail-on high`, `spec_coverage --fail` per kit, each validator's `--selftest`; (2) status words follow the F10 ladder; (3) every DONE report uses the report format; (4) deviations need an owner-approved waiver entry. *Review:* after the first 3 demos or 30 days.
## C. Wire into gates
`run-gates.py` / `smoke_test.py`: add the three scanners + selftest; `pipeline.sh`: `set -euo pipefail`; remove piped gates; add `--out` requirement to `gen-spec.py`; add a "profiles" file for `build_check` (short 9:16, long 16:9, lab) with an explicit waiver list.
## D. First assignment (acceptance is numeric)
1. Run `silent_fail_scan.py production --fail-on high` on current main → fix or waive every HIGH (reference snapshot: 7 SWALLOW, 1 PIPEGATE). 2. `spec_coverage.py` on each kit's spec → every unread key either implemented, tested, or removed; target 0 unread. 3. Add `--selftest` negative cases (≥10) to `spec-tool.mjs`; target: the 5 nonsense inputs listed in F2 all rejected. 4. Mutation config for one existing suite (kernel tests): ≥5 mutations killed + 1 control survives. 5. Replace the 29 hard-coded paths with config in at least `pipeline.sh` and `sprite-bake.py`. 6. Report with the format in 02. Done when all six have a commit hash.
## E. Keeping it alive
Every bug found → add its class (or an example) to 01 and a check in `tools/qa` the same day. Quarterly: re-run the scanners on main and record counts in the register (trend must fall).
