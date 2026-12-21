# 02 — The Producer Loop ("cook loop"), roles and limits
## Roles
Owner (the user): topics, VO, publishing, spending, licences, scope. · Producer (Arena): plans, builds, renders, gates, commits, keeps docs true. · Builder (Claude 1): prototypes, tools, audits, kits. · Reviewer (Claude 2): independent motion/quality review before merge. The person who built a thing never signs off its validation.
## Autonomy — "cook freely" inside these walls
FREE (no ask): new experiments under `experiments/`, tests, tools, docs, demos, refactors that keep tests green, fixing a bug found by a check, re-running benchmarks. ASK THE OWNER: publish/share/make public, anything that spends money, a new licence or dependency with unclear terms, deleting user data, changing a standing rule or ADR, adding a new engine/kit with no video needing it, using real people's likeness. STOP AND REPORT: any check that fails twice for an unknown reason; any surprising result that contradicts a recorded claim.
## The loop (one pass = one commit)
1. **Frame** — one sentence goal, one success metric (a number or a yes/no test), one kill rule ("if X, stop and report"). 2. **Read** — current source of truth + the files you will touch; list what you do not know. 3. **Smallest slice** — the ugliest end-to-end version that can fail. 4. **Prove** — tests incl. negative cases + a control (QA levels 0–3). 5. **Measure** — numbers with host/version/runs (QA 4–6). 6. **Write up** — evidence labels, what you did NOT check, next step. 7. **Commit** — code + tests + docs together; update the register with command + hash. 8. **Next** — pick the next slice by the kill rules, not by taste.
## Definition of done
Behaviour proven by a test that can fail (negative case present) · invariants checked across the whole motion · frame 0 and seams inspected · determinism level stated · docs updated in the same commit · limits listed · no silent fallbacks added.
## Stuck tree
Fails once → read the error and the code, fix. Fails twice → minimise (smallest repro), search the docs/failure archive. Fails a third time → stop, write a FAILURE-ARCHIVE entry (what you tried, evidence, hypothesis) and ask. Never "try random things until green".
## Session-limit protocol (binding)
Batch questions into one message; deliver complete artifacts per reply; one big task per chat; every long task keeps a WIP file (date · step · outputs · next · blockers) so any fresh chat can continue from it.
## Report format (every DONE message)
`What changed (files) · Result (numbers + host) · Evidence labels · Not checked · Risks · Next`. No unlabeled claims; no "works" without the command that shows it.
