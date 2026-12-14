# ENVIRONMENT BASELINE — 2026-12-14 (studio kickoff)
**[Measured]** first Environment Doctor run at Stage 1. Machine-readable: `2026-12-14-environment-baseline.json`.

| Check | Value |
|---|---|
| os | Linux 6.1.190+ [Linux-6.1.190+-x86_64-with-glibc2.41] |
| cpu_count | 2 |
| ram_total_mb | 1983 |
| disk_free_gb | 19.5 |
| python | 3.13.18 [/usr/local/bin/python3] |
| node | v20.20.2 |
| git | git version 2.47.3 |
| py:pillow | Available |
| py:numpy | Available |
| py:opencv | Available |
| py:faster-whisper | Unavailable |
| py:skia-python | Unavailable |
| ffmpeg:bundled imageio binary | Unavailable |
| studio:README.md | Available |
| skill:anatomy | Available |

**Verdict:** core = OK · non-core gaps = 6 (py:faster-whisper, py:imageio-ffmpeg, py:skia-python, py:pyav, ffmpeg:PATH ffmpeg, ffmpeg:bundled imageio binary)

Legacy render benchmark [Measured 2026-12-14]: 2,133 frames / 390 s = 5.44 fps (1080x1920@30, Remotion 4.0.231, segmented); peak RAM during bundling+launch ≈ 1.16 GB of 1.98 GB.
Constraints: no GPU · no swap · network-FS workspace (18.9 MB/s writes) · /tmp 992 MB tmpfs (1.9 GB/s) · turn-scoped background processes.