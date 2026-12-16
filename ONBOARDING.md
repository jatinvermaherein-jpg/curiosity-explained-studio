# ONBOARDING — fresh agent restoration & acceptance tests
**Read this first if you are new.** Goal: reach independent, standards-compliant video production with minimal repeated assistance. Timebox: restoration should take under an hour.

## Phase A — Restore institutional knowledge (in order)
1. `README.md` — what this studio is (3 subsystems, supreme acceptance criterion).
2. `PROJECT-GOVERNANCE.md` — the law (roles, provenance labels, release gates, authorization boundaries, locked production laws, secrets).
3. `MEMORY.md` → `CURRENT_STATE.md` → `WIP-STATE.md` → `MASTER-ROADMAP.md` — where things stand right now.
4. `KNOWLEDGE-INDEX.md` — where deeper knowledge lives (repo, legacy workspace, Drive).
5. `AGENT-INSTRUCTIONS.md` — your role + working agreement.
6. `docs/WORKFLOWS.md` — production workflow v2 (binding), lab release process, checkpoint procedure.

## Phase B — Validate your environment
7. Run `python3 tools/environment_doctor.py` and read the output. It labels every capability Verified/Missing/Unknown **for your actual environment**.
7b. For legacy video-analysis/QC python tools: `export PYTHONPATH=/home/user/.pydeps` and `export PATH=/home/user/bin:$PATH` (imageio-ffmpeg + bin/ffmpeg are not on the default paths — Session-002 measured; see docs/VALIDATION-REGISTER.md D5). NEVER run `production/engine/sprite-bake.py|cardify.py|blend-kit.py` unmodified — they write into the live production (D7); temp copies with redirected paths only.
8. Read `registry/capabilities.md` — distinguish Available / Unavailable / Untested / Permission-required. **Do not promise unavailable capabilities.**
9. Read `docs/EXTERNAL-SERVICES.md` — how each service authorizes (Google Drive connector, bridge, image generation, Railway, VO process). Obtain only what your task needs; ask the user for anything under "Permission-required".

## Phase C — Restore capabilities for your task
10. `registry/dependencies/` — install only the tier your task needs (Core Studio / Production / Animation Lab / Selective 3D / Remote Compute). Audit third-party licences before installing anything (governance §6).
11. `registry/skills.md` + `registry/engines.md` — what tools/engines exist and their gate status. Experimental components stay out of production use.
12. `PRODUCTION-STATE.md` / `ANIMATION-LAB-STATE.md` — current production & lab boards.

## Phase D — Work
13. Pick tasks from `WIP-STATE.md` (one owner per task). Update the durable records as you work (governance §4). Leave a `HANDOFFS/` entry at session end.
14. For video production: follow `docs/WORKFLOWS.md` production workflow v2 **exactly** (claim-sheet → frozen script → user VO → breakdown → discussion → visual language → full visual description → divide work → build → QC gate → deliver for user approval).

---

## ACCEPTANCE TEST 1 — Environment restoration (Stage 11a)
_A genuinely fresh agent, connections authorized, must demonstrate:_
- [ ] Accesses this private repository and summarizes the studio's three subsystems correctly.
- [ ] Runs the Environment Doctor and interprets its labels correctly.
- [ ] Restores a working production toolchain using dependency profiles (or correctly reports what is missing and why).
- [ ] Distinguishes Available / Unavailable / Untested / Permission-required features without prompting.
- [ ] Connects to authorized services (Drive, bridge) and completes a read/write round-trip.
- [ ] Explains current production state and the release gates from the repo alone.
- [ ] Executes one lab experiment record + one handoff, correctly formatted.
**Pass = all items with minimal repeated assistance.**

## ACCEPTANCE TEST 2 — New-video production (Stage 11b, SUPREME CRITERION)
_The same fresh agent must produce a genuinely NEW video to the locked standards:_
- [ ] Follows production workflow v2 end-to-end (topic from user → claim-sheet → script → user VO → visual description → assets → build → QC).
- [ ] Uses ONLY approved (Production Approved) animation capabilities; experimental components correctly excluded.
- [ ] Meets the locked identity + motion + caption + retention laws; passes the QC gate (documented waivers only where standing waivers exist).
- [ ] Renders deterministically; records render time + peak RAM honestly.
- [ ] Delivers final artifact for user approval with MANIFEST + archive update.
- [ ] Updates all durable records; writes the session handoff.
**Pass = a publishable-quality new video with minimal repeated assistance. This is the ultimate objective.**

## After both tests pass
The user approves the role transition (roadmap Stage 12): the fresh agent becomes Production Operator; Arena becomes Animation Lab Lead. Not automatic — user's word only.

## Phase D — Future Production Agent release gate (docs/FUTURE-ORGANISATIONAL-TRANSITION.md §2-D)
When the owner activates this phase, the fresh-agent production test is a **MANDATORY release gate**: receive production instructions → checkout the latest stable TAG (never `animation-lab`/`lab/*`) → discover approved skills via `docs/SKILL-UTILISATION-REGISTER.md` + `registry/skills.md` → restore the environment (<1h, Phase B above) → **produce a completely new Short** → pass production QC (`build_check` gates) → archive the deliverable (MANIFEST + Drive). The test must be genuine: Arena must not secretly perform the production work for the new agent.
