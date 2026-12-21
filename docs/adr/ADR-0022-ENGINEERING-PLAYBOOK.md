# ADR-0022 — Engineering Playbook is binding

_Date: 2026-12-21 · Status: ACTIVE · Source: studio-playbook v1 from Claude 1 (Builder), adopted by Arena (Producer), owner directive "implement them"._

## Decision

The **five laws** and the **failure-class checks** in `docs/playbook/` apply to all kits, engines and demos:

1. A spec field is a promise — unknown keys are errors (`tools/qa/spec_coverage.py`).
2. Fail loud — placeholders only behind an explicit flag (`tools/qa/silent_fail_scan.py`).
3. A test that cannot fail proves nothing — negatives + controls + mutation tests (`tools/qa/mutation_runner.py`).
4. Measure on one machine, label the rest — determinism claimed only at the proven level.
5. Docs are code — every claim has a command and a hash, or is labelled [Unverified].

## Consequences

1. CI/smoke runs `silent_fail_scan --fail-on high`, `spec_coverage --fail` per kit, each validator's `--selftest`.
2. Status words follow the F10 ladder: experimental → reviewed → validated → approved (owner decision recorded).
3. Every DONE report uses the report format in `docs/playbook/02-PRODUCER-LOOP.md`.
4. Deviations need an owner-approved waiver entry in `docs/VALIDATION-REGISTER.md`.

## Review

After the first 3 demos or 30 days.
