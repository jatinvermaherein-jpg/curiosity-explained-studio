# DOCKER PORTABILITY AUDIT (HF Docker Space — CPU target)

_Audit date: 2026-12-14 · Target: Hugging Face Docker Space, cpu-basic class (2 vCPU / 16 GB RAM / 50 GB **ephemeral** disk / no GPU / single HTTP port 7860). Scaffold location: `infrastructure/portable/` (isolated; nothing in the stable pipeline imports it)._

## 1. Portability defects found in the current tree (evidence)

| # | Defect | Evidence | Portable fix |
|---|---|---|---|
| P1 | Engine tools hardcode `/home/user/productions/…` absolute paths | `blend-kit.py:8-10,96-98`, `cardify.py:7`, `sprite-bake.py:8-9`, `assemble.py:60` (VO fallback) | Parameterize (`--artwork/--plates/--vo`); interim: temp-copy rule already in force (D7/ADR-0015 proposed) |
| P2 | `emit-sidecar.mjs` hardcodes `/tmp/d1-manifest.json` | runtime ENOENT trace (2026-12-14) | Accept manifest path as argv (fix staged with migration work; kit copy stays canonical) |
| P3 | `antique-book-kit/node_modules` = **absolute symlink** to `/home/user/productions/airplane-remotion-kit/node_modules` | `ls -la` shows symlink target | Real `npm ci` from a committed `package-lock.json` in the image (no symlinks) |
| P4 | Legacy python requires `PYTHONPATH=/home/user/.pydeps`, `PATH=/home/user/bin` | register §D5 | Docker installs numpy/pillow/imageio-ffmpeg via pinned `requirements.txt`; system PATH normal |
| P5 | Helpers/manifests live in `/tmp` (wiped on sandbox restart) | memsample.py, d1-manifest copy lost mid-session | `infrastructure/portable/` ships `monitor.sh`; all scratch under `$STUDIO_TMP` inside the container |
| P6 | Two Remotion versions (4.0.537 kit / 4.0.231 legacy) | package.json ×2 | Image pins both workspaces explicitly; ADR-0017 divergence preserved (never merge) |
| P7 | Network-FS assumptions (18.9 MB/s writes measured) | benchmark baseline | Container local disk = faster; benchmark compares, not assumes |

**Rule being enforced:** no Railway-specific paths exist in the engine today (good); equally, none get added for HF. The engine addresses everything via CLI args / env vars (`STUDIO_DATA`, `STUDIO_TMP`, `STUDIO_OUT`).

## 2. Requirement → artifact map (the scaffold)

| Requirement (order) | Artifact in `infrastructure/portable/` |
|---|---|
| Reproducible Dockerfile | `Dockerfile` (debian bookworm-slim + pinned Node 20.20.x + pinned Python 3 + ffmpeg + Chrome headless-shell deps + `npx remotion browser ensure`) |
| Pinned runtime/packages | `requirements.txt` (numpy==2.5.5, pillow==13.0.0, imageio-ffmpeg==0.8.2) + npm lockfile policy (both kit package.json versions pinned; `npm ci`) |
| Environment setup | `Dockerfile` build stages + `entrypoint.sh` (`/data` layout creation, env sanity checks) |
| Remotion + headless browser | `Dockerfile` (browser ensure) + `entrypoint.sh` sets `REMOTION_BROWSER_EXECUTABLE` if provided; concurrency = 2 (matches 2 vCPU); software GL (SwiftShader) — **no mandatory GPU dependency** |
| FFmpeg + natives | apt `ffmpeg` + `imageio-ffmpeg` pinned binary fallback (v9.0.2 static, x86_64) |
| Font/asset provisioning | `entrypoint.sh` verifies `/data/buckets/assets` + fonts dir; fonts also baked at `/app/fonts` (Liberation/DejaVu base) |
| Startup/shutdown | `entrypoint.sh` (tini init, SIGTERM trap → `shutdown.sh` flushes jobs + logs) |
| Health checks | `healthcheck.sh` → HTTP `GET /health` on `${PORT:-7860}` (liveness + free-mem + queue depth) |
| Process management | tini + `entrypoint.sh` supervises: (1) job API (node), (2) worker loop, (3) `monitor.sh` |
| Env/secret handling | `env.example` documents names only; real values via HF Space Secrets (env vars). Nothing secret in git or image layers |
| Persistent storage | `/data/buckets` = **Storage Bucket volume** (durable); `/data/tmp`, `/data/cache` ephemeral-safe; source in image+git. **No important file exists only on container disk** |
| Backup/restore | `backup.sh` (tar outputs+logs+manifests → bucket `backups/` + Drive mirror via connector) / `restore.sh` (pull + verify hashes) |
| Logging/monitoring | stdout logs (HF captures) + `monitor.sh` → `/data/logs/monitor.csv` (rss, cpu%, disk, per-job wall) |

## 3. Storage layout (source / assets / outputs / caches / temp — strictly separated)

```
/app                    SOURCE (image + git)         — read-only at runtime
/app/production         engine + kits (pinned)
/data/buckets/assets    PRODUCTION ASSETS (durable)  — fonts, textures, plates, specs
/data/outputs           OUTPUTS (durable)            — deliverables + segment builds
/data/backups           BACKUP ARCHIVES (durable)
/data/logs              LOGS + monitor.csv (durable)
/data/cache             CACHES (rebuildable)         — npm/pip/browser caches
/data/tmp               TEMP (scratch; STUDIO_TMP)   — safe to wipe any time
```
Ephemeral-disk law: everything written under `/data/tmp` or `/data/cache` must be reproducible from durable sources; anything else is a bug.

## 4. Runtime envelope (design for CPU efficiency)
- Scene budget: canvas-2D strip compositing is CPU-bound at ~1.6–5.4 fps [Measured]; the Space's 2 vCPU ≈ same class as the current sandbox → expect **similar fps, more headroom (16 GB vs 2 GB)** for parallel segments/batteries. The benchmark proves this; nothing assumes it.
- No GPU dependencies anywhere in the required path. `forge-gpu` (ZeroGPU) is optional and quota-aware.
- 50 GB disk budget: node_modules + browser ≈ 2–3 GB; assets ≈ 1 GB; outputs bounded by backup policy (rotate to Drive).

## 5. Secrets & backup procedures
- Secrets: `STUDIO_JOB_TOKEN` (Space↔Arena job auth), `DRIVE_*` (mirror), optional `BRIDGE_*` — provided via HF Space Secrets; `env.example` lists names; never echoed.
- Backup cadence: `backup.sh` after every accepted deliverable + nightly tar of `/data/logs`; restore drill documented in `HUGGINGFACE-MIGRATION-PLAN.md` Test D.
