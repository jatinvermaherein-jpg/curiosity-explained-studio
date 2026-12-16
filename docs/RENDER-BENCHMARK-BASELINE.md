# RENDER BENCHMARK BASELINE (control group for the HF comparison)

_Baseline date: 2026-12-14 · Environment: Arena sandbox — 2 vCPU / ≈1.98 GB RAM / no GPU / Debian 13 / Node v20.20.2 / Python 3.13.18 / workspace network FS (18.9 MB/s writes) / /tmp tmpfs ≈992 MB (1.9 GB/s). All rows [Measured] unless noted; repro commands below. Compare HF results against THESE numbers — do not assume more RAM = faster._

## 1. Measured baseline

| # | Workload | Wall time | Peak RSS | Throughput | Notes |
|---|---|---|---|---|---|
| B1 | D1 segment render (AntiqueBook 0–224, 225f, 1080×1920) | 127–138 s | 486–507 MB | ≈1.6–1.8 fps | heavy 2.5D scene, 22×6 strip mesh |
| B2 | D1 segment render (225–449) | 132–134 s | 497–500 MB | ≈1.7 fps | |
| B3 | Airplane-kit render class (1080×1920@30) | — | ≈1.16 GB (remotion class) | **5.44 fps** | kickoff measurement (2D kit) |
| B4 | Cold webpack bundle per `remotion render`/`still` | 25–40 s | — | — | paid on every invocation; Chrome cold-start timeout = known flake (retry OK) |
| B5 | Remotion still (warm bundle) | ≈6 s | — | — | |
| B6 | Acceptance battery v3 (11 frame grabs + 8 checks) | ≈35 s | — | — | includes end-state MAD vs plate |
| B7 | MK-5b sidecar + assemble (2 segs, VO mux, audio-verify) | <2 s | — | — | tamper test: loud `HASH MISMATCH`, exit 1 |
| B8 | Reelforge 7.4 full reconstruction (Wrinkly, 53.9 s output) | 309 s | **≈1,913 MB** | 0.17× realtime | studio's largest RAM consumer |
| B9 | Sprite-bake determinism | — | — | 38/38 byte-identical | legacy pipeline |
| B10 | D1 determinism (double render) | — | — | sha256-identical | ADR-0013 satisfied same-host |

## 2. Repro commands (control group)

```bash
# B1/B2 — D1 segments (memsample.py = /proc RSS sampler; shipped in infrastructure/portable/monitor.sh)
cd production/kits/antique-book-kit
bash infrastructure/portable/monitor.sh node_modules/.bin/remotion render src/index.ts AntiqueBook /tmp/seg-0-225.mp4 --frames=0-224
bash infrastructure/portable/monitor.sh node_modules/.bin/remotion render src/index.ts AntiqueBook /tmp/seg-225-450.mp4 --frames=225-449

# B6 — acceptance battery (python one-shot, see VALIDATION-REGISTER §K scripts)
# B7
node tools/emit-sidecar.mjs /tmp 450 /home/user/productions/wrinkly-fingers/vo.wav /tmp/segments.json
python3 production/engine/assemble.py /tmp --out /tmp/d1-assembled.mp4
# B8
export PATH=/home/user/bin:$PATH PYTHONPATH=/home/user/.pydeps
python3 production/engine/reelforge.py --spec <build-spec.json> --out /tmp/recon.mp4
```

## 3. HF comparison template (fill during Tests A–D)

| # | Workload | Current env | HF cpu-basic | Δ | Verdict |
|---|---|---|---|---|---|
| B1 | D1 seg 0–224 | 127–138 s / 486–507 MB / 1.7 fps | | | |
| B3 | 2D kit fps | 5.44 fps | | | |
| B8 | Reelforge recon | 309 s / 1,913 MB | | | |
| B10 | Determinism | sha-identical | | | |
| — | Restart persistence | n/a (sandbox) | | | required |
| — | Storage footprint | — | | | ≤50 GB w/ rotation |

_Signed-off comparison goes into VALIDATION-REGISTER §L when the HF benchmark runs._

## 4. ManimCE lane (2026-12-16, kit `production/kits/manim-science-kit`)

| Scene | frames | wall cold → warm | RSS | warm ms/f |
|---|---|---|---|---|
| AntikytheraGears | 238 | 12.5 → 3.7 s | 640–660 MB | 16 |
| ThreeHearts | 307 | 14.9 → 5.7 s | 544–551 MB | 19 |
| HalfLife | 240 | 14.0 → 5.0 s | 466–487 MB | 21 |

Context: A1 lanes = canvas-2D 242 ms/f, PixiJS 432 ms/f (90 f strips @1080×1920). ManimCE (vector mobjects, single-pass python) = 16–21 ms/f — fastest diagram lane proven; not a replacement for Remotion dressing/assembly. Determinism: sha ×2 PASS with `threads=1` encode. Repro: `python3 tools/render_scene.py <Class> <seg>` from kit root.
