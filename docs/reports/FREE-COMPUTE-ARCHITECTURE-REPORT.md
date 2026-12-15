# FREE-COMPUTE ARCHITECTURE REPORT (reconciled final architecture)

_Date: 2026-12-14 · Reconciles: Free-Compute Lanes proposal + peer-agent review memo + Master Directive. Labels per studio law (discovered → … → production-validated). Zero-spend = ADR-0020 (absolute)._

## 1. Final architecture (one diagram, no duplicate control planes)

```
Claude <====== existing Railway MCP bridge ======> Arena agent        [UNTOUCHED]
                                                     |
                                        direct CLI (primary) / local Colab MCP (fallback)
                                                     v
                                        Google Colab FREE (T4/CPU only — L4/A100/H100 = PAID, excluded)
                                        bounded jobs: colab run / colab exec  (no ssh, no workers, no keep-alives)
                                                     |
                                              result files + logs (.ipynb)
                                                     v
                                        Arena workspace → SHA-256 verify → Google Drive (durable backup/recovery)
Secondary GPU lane: HF ZeroGPU (≤2 Gradio, 5 GPU-min/day ACCOUNT quota — 2 spaces do NOT double quota; fail closed)
Canonical renders: current pinned CPU host (ADR-0013). GPU outputs = frozen source assets, never deliverable frames.
```

## 2. Verification findings (evidence)
| Candidate | Finding | Label |
|---|---|---|
| **Official Google Colab CLI** `googlecolab/google-colab-cli` | REAL, first-party (Google Developers Blog 2026-06-05; PM Spencer Shumway). Apache-2.0, Python, Linux/macOS. Installs via pip/uv. Command set: new/exec/run/repl/download/log/ls/upload/rm/install/sessions/status/stop/usage/logout + COLAB_SKILL.md for agent discovery. `colab run` = one-shot provision→exec→retrieve→teardown = the compliant bounded-job primitive. | **[Installed] v0.8.1 pinned** (`infrastructure/colab/colab-cli-requirements-pinned.txt`), isolated venv `/home/user/.colab-tools` + shim `infrastructure/colab/colab-shim.sh` (isolated HOME — also isolates OAuth tokens) |
| **Official Colab MCP** `googlecolab/colab-mcp` | REAL (2026-03). Local stdio server bridging agent ↔ browser Colab tab; requires client `notifications/tools/list_changed` support + local process + browser session. | [Discovered/Source-inspected] — fallback only (C8); Arena MCP-client compatibility unverified |
| **Google-hosted Colab API MCP** `colaboratory.googleapis.com/mcp` | Exists per docs; setup requires Google Cloud MCP enablement + auth config. Billing requirement UNVERIFIED. | **EXCLUDED unless proven billing-free** (directive: do not create billing-enabled project to test) |
| Custom adapter/server | Permitted only on demonstrated gap after the two official routes. | [Deferred] |
| Drive-mailbox polling worker | Demoted to FALLBACK (directive correction: direct execution is the requirement). Protocol corrections applied: no delete-on-read (requests move to `completed/` after verified result), required dirs, hashes. | [Implemented-as-fallback] |

## 3. Compliance posture (Colab free tier)
Permitted & used: bounded, explicitly initiated `colab run`/`colab exec` jobs (the CLI's designed agent pattern), `colab download`, `colab usage` (quota checks), `colab stop` (always). **Forbidden & not used:** `colab ssh` on free managed runtimes, persistent polling workers, keep-alives, remote-desktop/remote-control patterns, distributed-computing workers, file-hosting use, quota evasion, `colab pay`, any paid accelerator request. Free-account hardware = T4/CPU only; requesting anything else is a stop-and-report event.

## 4. Acceptance tests C1–C8 status
| Test | Status | Evidence |
|---|---|---|
| C1 CLI installation | **PASS** | v0.8.1 Apache-2.0 in isolated venv; pinned freeze; `colab --help` OK |
| C2 Authentication | **PASS** | OAuth2+PKCE, user-approved; tokens in isolated HOME; PKCE-cross-process failure mode documented |
| C3 Runtime discovery | **PASS** | Tesla T4 free entitlement ×4; hardware recorded (x86_64, Py3.13.18, NVRM 580.82.07) |
| C4 Direct script execution | **PASS** | 3× remote runs; artifact retrieved; SHA-256 `ee57e9e9…` identical VM/local/×3 |
| C5 GPU asset op | **DEFERRED** | capacity refusal after provisioning burst (fail-closed); script ready; GPU hardware evidence secured |
| C6 Cleanup | **PASS** | verified ×2 ("No active sessions on server", 0.00/0.00/0); orphan-kill = `stop -s <endpoint>` / `--all` |
| C7 Agent workflow | **PASS** | full lifecycle as bounded Arena tool calls with real artifacts |
| C8 MCP fallback | **N/A** | CLI route complete; colab-mcp in reserve |

## 5. HF / other lanes
- HF ZeroGPU: secondary only, quota-aware fail-closed (existing `infrastructure/hf/zero-gpu-space/`), never an essential dependency. Docker CPU Basic = NOT provisioned (paid, ADR-0020).
- Excluded resources (security/licence): `wstcpyt/manim-mcp` (dangerous FS + unauthenticated execution — do not deploy), `paulnegz/manim-mcp` (ManimGL ≠ ManimCE — not the production server), `news-documentary-video-skill` (CC BY-NC-SA — non-commercial), `video-talkcraft` (PolyForm NC). Ideas may inform independent work; no copying.
- Free control-plane hosts (only if a server becomes demonstrably necessary): Railway Free ($5 credit, no card, sleeps) / Cloudflare Workers Free (100k req/day, 10 ms CPU) — control plane only, never compute; the existing bridge must not be risked.

## 6. Rollback
`colab logout` + remove `/home/user/.colab-home`; uninstall venv; nothing else changes. The canonical CPU pipeline and the Railway bridge are untouched by this integration.
