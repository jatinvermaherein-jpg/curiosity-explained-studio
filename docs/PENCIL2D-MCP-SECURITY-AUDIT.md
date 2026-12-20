# Pencil2D MCP Security Audit — chriz-3656/pencil2d-mcp (directive Part 9)

**Date:** 2026-12-20 · **Auditor:** Arena · **Artifact audited:** `pencil2d-mcp==0.3.0` wheel (`fc0c950402fa1018…`, PyPI, **no provenance attestation**) + GitHub main @ `129159a` (v0.4.0-dev). **Method:** full static read of `core.py` (all 6 chunks) + `server.py` header/tool schemas + wheel-wide import/exec surface scan + sandboxed functional probe on self-generated data (library import only — **server never started**).
**Verdict:** **NOT APPROVED as an MCP server** (policy: insecure MCP excluded; findings F1–F3 open). **Library-only use acceptable in LAB** with mitigations M1–M3. Functional path measured: **TESTED (pure-Python fallback path)**.

## What it is
MIT-licensed pure-Python (stdlib + Pillow) MCP stdio server + CLI that creates/edits/renders `.pclx` Pencil2D projects. 17 tools (v0.4.0). Rendering is **dual-path**: official Pencil2D AppImage CLI (native) OR built-in pure-Python Pillow compositor (fallback). Commit history = 3-day burst Oct 30–Nov 1 2026, author "AI Contributor".

## Static audit findings
| # | Severity | Finding |
|---|---|---|
| F1 | **MEDIUM-HIGH** | `get_appimage_path()` scans `~/Downloads`, `$HOME`, **`/tmp`** for any executable `pencil2d*.AppImage` and `export_project`/`launch_gui` **executes** it. Untrusted-executable execution surface (any local writer of `/tmp/pencil2d*.AppImage` wins if `PENCIL2D_APPIMAGE` unset). Hardcoded `/home/demo/Downloads/...` path = demo-env leakage. |
| F2 | **MEDIUM** | **Silent-fallback labeling gap:** on AppImage failure/timeout for GIF, `export_project` returns `True` with fallback output (message discloses fallback; the boolean does not). Pipelines checking only `ok` treat fallback renders as native → violates "fallback ≠ native" law. |
| F3 | **MEDIUM (inherent to MCP)** | `SERVER_INSTRUCTIONS` + `pencil2d_get_guide` inject content into the agent's context ("ALWAYS call pencil2d_look…"). Benign craft text here, but the channel is a prompt-steering vector — any MCP server instructions ride at tool-privilege level. |
| F4 | LOW | Untrusted `.pclx` parsing: `xml.etree` on archive XML (entity-expansion DoS possible; no external-entity reads) + PIL on embedded PNGs (decompression-bomb partially guarded by PIL defaults). No `extractall` anywhere → **no zip-slip**. |
| F5 | LOW | Supply chain: PyPI release **without provenance** (no sigstore), Development Status Beta, AI-authored 3-day burst, version skew (PyPI 0.3.0 vs GitHub 0.4.0 — `generate_preview_strip`/`drawing.py`/`styles.py` absent from the wheel). |
| — | ✅ CLEAN | **No network surface** (zero `requests/urllib/socket/http/ftplib/xmlrpc` imports in wheel). **No `shell=True`, `os.system`, `eval`, `exec`, `pickle.loads`**. All 3 subprocess calls use argv-list form with `timeout`. |

## Measured probe (lab sandbox, self-generated data — `lab-probes/pencil2d-mcp-audit/`)
| Step | Result |
|---|---|
| Build 3-frame 320×240 project via library API | ✅ `validate()` = "valid", 0.01 s |
| GIF export ×2 (`force_pure_python`) | ✅ **byte-identical** `7c77370910da438e` ×2, 0.11 s/3 frames — deterministic |
| PNG single-frame export | ✅ `d04604ec7ed9ce7f` |
| **Camera-fidelity check** (same frame, camera key dx=100/s=2 on vs off) | ❌ **identical hashes** (`fe71297cc78f3583` both) → **fallback compositor IGNORES camera keys** (also ignores vector layers & sound). Fallback = bitmap paste + opacity only. |
| `generate_preview_strip` | ❌ absent in 0.3.0 wheel (GitHub-main only) |

## Verdict detail
1. **As an MCP server: NOT APPROVED.** F1 (executable scan-and-run) must be fixed upstream (pin `PENCIL2D_APPIMAGE`, never auto-exec from `/tmp`); F2 must return distinct status for fallback renders; per studio law insecure MCPs are excluded and the instruction-injection channel (F3) is disqualifying for unattended use.
2. **As a library (`pencil2d_mcp.core` import): LAB-USE ACCEPTABLE** with mitigations: **M1** always set `PENCIL2D_APPIMAGE` to a pinned path (or `force_pure_python=True` explicitly) · **M2** label every output `native`/`fallback` in provenance registers (never ship fallback frames as Pencil2D renders — camera/vector fidelity differs, now measured) · **M3** never process untrusted `.pclx` in privileged contexts.
3. Related warning: `keerthi-jeslin/pencil2d-premium-tools` ("Pencil2D Advanced Toolkit 2026 Pro", OpenAI/Claude integrations) surfaced in research — **unverified third-party fork, not affiliated with the Pencil2D team** (its own text admits). Do NOT install; registered as ecosystem noise.
