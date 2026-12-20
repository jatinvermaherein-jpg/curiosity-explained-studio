# OpenToonz MCP Feasibility (directive Part 9) — incl. security audit

**Date:** 2026-12-20 · **Evaluator:** Arena (studio build phase) · **Scope:** MCP server candidates + headless-Debian OpenToonz feasibility (Directive E8) + security-first review (no server may be used before audit).
**Verdict:** **DEFER-CONDITIONAL.** The headless path is architecturally sound (`tcomposer` CLI + `--appimage-exec`), and one MCP server passes a first source-level security review, but **no stable login-free Linux OpenToonz binary exists as of 2026-12-20** (PR #7175 still a proposal) — the demonstrator cannot run in this sandbox today. Re-test trigger: an official AppImage attached to an OpenToonz Release, or a host with root/GPU.

## 0. Name collision — FOUR projects share the name
| Project | Stack | Headless Linux | Notable surface |
|---|---|---|---|
| `konkomaji/opentoonz-mcp` (PyPI `opentoonz-mcp` 1.2.0, MIT, in official MCP registry, 52–59 tools) | Python, stdio | via tcomposer + extracted AppImage | otbridge local-socket plugin; Windows-first |
| `c0d33ngr/opentoonz-mcp` (v0.8.0, MIT) | Python, stdio | **primary design goal** (AppImage + tcomposer) | `opentoonz_run_script` = **arbitrary OpenToonz JS escape hatch** |
| `DrunkTrader/opentoonz_mcp` (Node 20+, MIT) | Node, stdio | sidecar around tcomposer/tconverter | explicit safety model (below) |
| `prostasiai/opentoonz-mcp` (URL remembered in earlier docs) | — | — | **repo not retrievable — treat earlier URL as UNVERIFIED; use the table above** |

## 1. Security audit — konkomaji/otmcp v1.2.0 (the registry package) — SOURCE-LEVEL PASS
Method: `pip download opentoonz-mcp` (wheel `opentoonz_mcp-1.2.0-py3-none-any.whl`) → extracted → grepped + read subprocess/socket/network surfaces (`otmcp/server.py`, `otmcp/bridge.py`).
| Check | Result |
|---|---|
| `shell=True` anywhere | **0 occurrences** — all subprocess calls are argv lists ✅ |
| Bounded execution | `_tcomposer()` always sets `timeout=` (120 s + 6 s/frame), bounded captured output ✅ |
| Command injection surface | fixed argv vectors (`tcomposer scene -o pattern -nthreads all [-range a b] [-shrink n]`; ffmpeg crf 17) ✅ |
| Network egress | none — no urllib/requests/http client; the only "http" hit is an SVG xmlns string ✅ |
| `eval`/`exec` | none ✅ |
| Transport | stdio MCP + `bridge.py` over **AF_UNIX socket / named pipe** ("otmcp-bridge") — local only ✅, but **the Unix socket has no authentication**: any local process may connect → acceptable for single-user lab host, NOT for multi-tenant |
| GUI launch | `Popen([OpenToonz.exe, scene])` — benign |
Residual (must clear before adoption): path containment for scene-derived paths; socket peer authentication if multi-user; runtime behaviour of the `learn` module's file writes.
**c0d33ngr** carries `opentoonz_run_script` (arbitrary JS) → **critical-by-design**; would require sandboxing review beyond this pass. **DrunkTrader** documents the strongest posture (workspace containment + symlink resolution + `shell:false` + timeouts + no-overwrite) but is Node 20+ (lab-only Node permitted; production Node upgrade stays forbidden).

## 2. Headless Debian OpenToonz feasibility (E8) — MEASURED BLOCKER MAP
| Path | Status (2026-12-20) |
|---|---|
| Official Release AppImage | ❌ **does not exist** — PR `opentoonz/opentoonz#7175` (ci: publish AppImage on tag, draft-gated) still a **proposal** (Oct 2026) |
| Ubuntu CI workflow artifact | ❌ expires + requires GitHub login — not automatable here |
| `--appimage-exec tcomposer ARGS` | ✅ **documented official CLI route** (builds ≥ 2016-11-23) — tconverter/tcomposer/tcleanup run headless from the AppImage; this is the integration shape to use when a binary exists |
| Flatpak/Snap | ❌ need daemon/root — absent in sandbox |
| Build from source | ❌ needs Qt 5.15+/Boost/SuperLU/LibMyPaint/OpenCV dev packages + root |
| morevnaproject builds | ❌ ancient (1.4/1.7 era), stale |

## 3. Integration shape (for the re-test)
`MCP server (stdio, audited) → .toonzscript + RGBA/PNG frames → OpenToonz CLI script mode → tcomposer → PNG frames → ffmpeg (glob pattern; `%05d` FAILS on JuiceFS) → our Engrave/grade chain`. Kernel discipline (ADR-0016/0021) unchanged: OpenToonz would be a **LAB-ONLY traditional specialist** (runbook vocabulary), never a kernel.

## 4. Recommendation
1. **Do not install any opentoonz-mcp today** (no binary + audit residual items). Register all four projects in EXTERNAL-RESOURCE-REGISTER with the disambiguation table.
2. Re-test sequence when an official AppImage lands: extract → `--appimage-exec tcomposer -help` → render a 24-frame bouncing-ball scene → measured RAM/time → then (and only then) re-open the konkomaji audit residuals + decide sidecar vs direct CLI.
3. If a decision is needed sooner, **DrunkTrader's safety model is the template** any adoption must match (containment, no shell, timeouts, no-overwrite).

## Register vocabulary
OpenToonz MCP (all variants): **discovered → inspected → deferred (blocked on binary availability)**. konkomaji source: **inspected (audit pass 1)**.
