# FREE-COMPUTE OPERATIONS (Colab direct integration)

_Shim: `bash infrastructure/colab/colab-shim.sh <colab args…>` (isolated HOME = token hygiene). Policy: ADR-0020 zero-spend; free runtimes only (T4/CPU)._

## Bounded job pattern (the ONLY approved execution style)
```bash
C="bash infrastructure/colab/colab-shim.sh"
$C usage                                  # 1. quota check — abort if unclear/exhausted
$C run --gpu T4 job.py                    # 2. one-shot: provision → exec → outputs → teardown
# or explicit session form:
$C new -s job1 --gpu T4                   #    (T4 is the free-tier ceiling; anything larger = stop & report)
$C install -s job1 numpy pillow
$C exec -s job1 -f job.py
$C download -s job1 out.png ./out.png     # 3. retrieve + sha256 verify locally
$C log -s job1 -o job1.ipynb              # 4. replayable log archive → Drive
$C stop -s job1                           # 5. ALWAYS release
```

## Rules
- **Always** `colab stop` after a job; never leave sessions running. Never `colab ssh`, never keep-alives, never persistent workers (Colab free-tier policy).
- Never call `colab pay`; never request L4/A100/H100/TPU (paid plans). `colab usage` before heavy jobs; fail closed on quota exhaustion.
- Never print/commit tokens or OAuth config (`~/.colab-home` is off-workspace; `colab logout` to revoke).
- Artifacts: download → SHA-256 → mirror to Drive (recovery law). GPU outputs = frozen source assets, not deliverable frames (ADR-0013).
- Mailbox fallback (only if CLI unavailable): `infrastructure/colab/colab_bridge.py` — corrected protocol: `inbox/ processing/ results/ completed/ failed/ dead-letter/`; immutable job IDs; input hashes; no delete-on-read (request preserved until verified result).
