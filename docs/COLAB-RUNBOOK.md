# COLAB RUNBOOK — canonical reproducible workflow (T4 free tier)

> **LANE STATUS 2026-12-16 (later): owner released T4 — "try t4 too".** Arena T4 tries allowed (bounded jobs per this runbook). Owner may still have parallel use — keep jobs short, always release, never assume exclusivity.

_Compiled 2026-12-16 per owner directive ("document exact reproducible workflow; secure auth; verify eligible free hardware before jobs; record execution time + GPU availability; retrieve + hash-check every artifact; release runtimes correctly"). Companion: `docs/FREE-COMPUTE-OPERATIONS.md` (rules + lessons). Policy: ADR-0020 zero-spend — free runtimes ONLY._

## 0. Preconditions (every session)
```bash
C="bash /home/user/curiosity-explained-studio/infrastructure/colab/colab-shim.sh"
$C usage            # quota check — FAIL CLOSED if unclear/exhausted
```
- Shim isolates `HOME=/home/user/.colab-home` (token hygiene — never print/commit tokens; `colab logout` revokes).
- **T4 is the free-tier ceiling.** Never request L4/A100/H100/TPU. Never `colab pay`. Never `colab ssh` on managed runtimes. No keep-alives, no persistent workers.

## 1. Hardware verification (mandatory BEFORE any job batch)
```bash
$C new -s t4verify --gpu T4
$C exec -s t4verify -f /home/user/curiosity-explained-studio/tests/colab/c5_gpu_test.py
$C download -s t4verify /content/c5_result.json /home/user/productions/colab/t4verify/c5_result.json
$C log -s t4verify -o /home/user/productions/colab/t4verify/t4verify.ipynb
$C stop -s t4verify    # ALWAYS release
```
Record in the job log: GPU name (must be Tesla T4), CUDA availability, `exec_ms`, wall-clock of the whole session, and the artifact sha256. **Fail closed** if `cuda_available` is false or the GPU is not the expected free-tier device.

## 2. Bounded job execution (the ONLY approved style)
```bash
$C new -s <jobid> --gpu T4
$C install -s <jobid> <pinned deps — use infrastructure/colab/colab-cli-requirements-pinned.txt where applicable>
$C exec -s <jobid> -f <job.py>
$C download -s <jobid> /content/<artifact> /home/user/productions/colab/<jobid>/<artifact>
# ↓ BEFORE stop — the VM dies on stop
sha256sum /home/user/productions/colab/<jobid>/<artifact>   # record hash in the job report
$C log -s <jobid> -o /home/user/productions/colab/<jobid>/<jobid>.ipynb
$C stop -s <jobid>    # ALWAYS release — never leave sessions running
```
Rules (from live-tested lessons): write remote artifacts to `/content/...` · verify downloads+hashes BEFORE `colab stop` · never filter a new command's first output · complete OAuth in one live process (single-use codes bound to PKCE mint) · GPU outputs = frozen source assets (ADR-0013), not deliverable frames.

## 3. Artifact handling
1. Download → 2. sha256 local → 3. sha256 cross-check against the job's own reported hash (scripts should print their output hash) → 4. mirror to Drive (recovery law) → 5. record in VALIDATION-REGISTER with job id, wall time, GPU line, hashes.

## 4. Runtime release checklist (end of every job)
- [ ] outputs downloaded + hashed
- [ ] log archived (.ipynb)
- [ ] `colab stop -s <jobid>` executed (and confirmed)
- [ ] `colab usage` re-checked if running a batch sequence
- [ ] job record written (execution time + GPU availability + artifact hashes)

## 5. Mailbox fallback (only if CLI unavailable)
`infrastructure/colab/colab_bridge.py` — directories `inbox/ processing/ results/ completed/ failed/ dead-letter/`; immutable job IDs; input hashes; no delete-on-read. Zero-secret design.

## 6. Job log template
```
JOB: <id> | date | operator: Arena
GPU: <nvidia-smi line> | CUDA: yes/no
quota (usage): <output>
wall clock: <s> | job compute: <exec_ms from result>
artifacts: <name> sha256=<hash> (local == remote: yes/no)
released: colab stop confirmed <time>
notes: <deviations, none = "none">
```
