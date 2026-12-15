# COLAB DIRECT INTEGRATION REPORT (Tests C1–C8)

_Date: 2026-12-14 · Tool: official Google Colab CLI `google-colab-cli` v0.8.1 (Apache-2.0) · Zero-spend ADR-0020 · All evidence reproducible from commands below._

## Summary: C1–C4 PASS · C5 DEFERRED (capacity) · C6 PASS · C7 PASS · C8 N/A

## C1 — CLI installation: PASS
- Isolated venv `/home/user/.colab-tools` (system Python + production deps untouched).
- Pinned: `infrastructure/colab/colab-cli-requirements-pinned.txt` (google-colab-cli==0.8.1 + keyrings.alt for file-based token backend — sandbox has no OS keyring).
- Shim `infrastructure/colab/colab-shim.sh`: isolated `HOME=/home/user/.colab-home` (sandbox `~/.config` is a root-owned FILE; isolation also keeps OAuth tokens off-workspace).
- `colab --help`/`run --help` verified. `--high-mem` = Pro-only → NEVER used.

## C2 — Authentication: PASS
- OAuth2 + PKCE (Google's official public client), user-approved. Tokens + session metadata under `/home/user/.colab-home` (isolated, never committed, never printed).
- Failure mode recorded: an authorization code is bound to the PKCE verifier of the exact process that minted the URL; a dead process burns its code ("Invalid code verifier"). Fix used: one live auth process on a FIFO (`/home/user/.colab-auth-fifo`) so the code completes against its own verifier.

## C3 — Runtime discovery: PASS
- Free-account entitlement confirmed: **Tesla T4** GPU sessions allocatable (×4 provisions), CPU always available.
- Actual hardware (recorded from the VM): Tesla T4 · x86_64 · Linux 6.6.159+ · glibc 2.39 · Python 3.13.18 · 2 vCPU · NVRM 580.82.07.
- `nvidia-smi` rc=0 on every run. Paid hardware (L4/G4/H100/A100/TPU) never requested (ADR-0020).
- `colab usage`: balance 0.00 compute units before and after — free tier is quota-based; nothing billed.

## C4 — Direct script execution + retrieval: PASS
- `tests/colab/c3_first_test.py` (stdlib-only) executed remotely on 3 independent VMs.
- Artifact `c3_artifact.png` (7,858 B) written to `/content`, retrieved via `colab download` into `/home/user/colab-artifacts/`.
- **Integrity: local SHA-256 = VM-reported = `ee57e9e93a8ed97e1432bccc16c2df78fa516bf5faf29c59a9cc3eadf9c3a450` on all 3 runs** (transit integrity + cross-VM determinism in one number).
- Replayable logs exported: `c5get-log.ipynb`, `infra-c4-log.ipynb`.

## C5 — GPU asset operation: DEFERRED (capacity-limited; script ready)
- `tests/colab/c5_gpu_test.py` = torch conv2d blur on synthetic 256×256 CUDA image + cold-start/load/exec/GPU+SYS-mem records. NOT YET RUN: after the provisioning burst, `colab run` returned "Allocation refused (precondition failed)" (temporary capacity/rate limit). Per fail-closed policy: no hammering, retried once after 90 s, then stopped.
- GPU hardware evidence already secured in C3/C4 (nvidia-smi rc=0, Tesla T4 ×3). Retry `colab run --gpu T4 --keep -s c5gpu tests/colab/c5_gpu_test.py` after cooldown.
- Measured so far: cold start/provision ≈ 100–110 s; exec (stdlib artifact) 0.2 s; full one-shot lifecycle 1 m 47 s.

## C6 — Cleanup: PASS
- Verified twice: post-`colab stop` → `colab sessions` = "No active sessions found on server"; `colab usage` = 0.00 balance / 0.00 rate / 0 assignments.
- Orphan-kill primitives (learned the hard way): `colab stop -s <backend-endpoint>` accepts server endpoints; `colab stop --all` is the hard sweeper. CLI failure modes recorded: `run --keep` can orphan a backend session on mid-run abort or allocation refusal — ALWAYS re-check `colab sessions` after any failed run.

## C7 — Agent workflow: PASS
- The entire sequence (probe → auth → provision → exec → download → verify → teardown) was executed by Arena as ordinary bounded tool calls, with real artifacts and hashes — not documentation-only.

## C8 — MCP fallback: N/A
- CLI route satisfies direct access completely; `googlecolab/colab-mcp` stays in reserve (it needs a local MCP client with `tools/list_changed` + a browser tab — a worse fit than the CLI here). Hosted `colaboratory.googleapis.com/mcp` remains excluded (billing requirement unverified).

## Policy compliance checklist
[✓] T4/CPU only · [✓] no `colab ssh` · [✓] no persistent workers / keep-alives · [✓] no `colab pay` · [✓] no billing/credits (balance stayed 0.00) · [✓] bounded `colab run` jobs only · [✓] fail-closed on refusal · [✓] tokens never printed/committed · [✓] every session reaped.

## Rollback
`colab logout`; remove `/home/user/.colab-home` + `/home/user/.colab-tools`; delete `tests/colab/` + `infrastructure/colab/colab-shim.sh`. Canonical CPU pipeline and Railway bridge untouched throughout.

## Drive mirror (recovery law): COMPLETE — 2026-12-15
The earlier 403 was folder-scoped (WIP folder denies this connector's writes); root uploads succeed. Mirrored: report `1Jxpt8NhYS1D4AreMjUmMoDhDe123MWyL` · c3_artifact.png `1zpbCDh2OUYqEQB91wqnd4UNKlwoV1kXH` · c3_info.json `1DanuMLqObTMyCxbtxiokUZkZRarrJ-49` · c5get-log.ipynb `1i-vgY0jRy0fYNUPwF0uAFPkDT4onRCZh`.
Upload of the 4 evidence artifacts to the WIP folder via the google_drive connector returned **403 Forbidden (app access denial)** on every file. Not retried per tool guidance. Canonical copies live at `/home/user/colab-artifacts/` + this repository (pushed). User action may be required to grant the Drive app file-creation (write) scope, or we mirror through the established bus upload path. Until then: Drive recovery copy = MISSING (honest label).
