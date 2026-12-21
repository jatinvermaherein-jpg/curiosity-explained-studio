---
name: negative-testing
description: Use whenever you write or change a validator, gate, test suite or spec checker for the studio. Ensures the check can actually fail (negative cases, controls, mutation testing).
---
1. List ≥10 inputs that MUST be rejected (typo key, bad enum, out-of-range, NaN, wrong type, cross-field violation, empty). Put them in a `--selftest`.
2. Run the check on a known-good input: must pass. Then on each negative: must fail. A negative that passes = the check is broken; fix the check, not the case.
3. Add a mutation config (tools/qa/mutation_runner.py): ≥5 realistic bugs the suite must kill + 1 harmless change (comment) that must survive + the built-in control.
4. Never weaken a failing check silently; waive with a reason in the register.
5. Avoid marker collisions (a data key named `t` or `type` vs rule markers) — use Symbols/sentinels.
