# CAPABILITY MANIFEST — what this environment can actually do
**Authoritative for current-environment claims** (docs/SOURCE-OF-TRUTH §rules). Labels: `[Available]` works here now · `[Unavailable]` not present · `[Untested]` present, never exercised in studio use · `[Permission-required]` needs user authorization/connection. Re-validated by `tools/environment_doctor.py`. Last full validation: 2026-12-14 [Measured].

## Platform capabilities
| Capability | Status | Notes |
|---|---|---|
| Shell + Python 3.13 toolchain | [Available] | bash ≤1800 s/call; PIL 13, numpy 2.5, cv2 4.11, scipy, skimage, librosa, soundfile, faster-whisper 1.2.1 |
| Node 20 + npm + Remotion 4.0.231 + headless Chrome | [Available] | 5.44 fps measured 1080×1920@30; cold-start timeout on network FS = known failure mode |
| FFmpeg (imageio v9.0.2 binary) | [Available] | aac-mux recipe (pre-upsample + explicit -map); no ffprobe binary (parse `ffmpeg -i` stderr) |
| Image generation (built-in) | [Available] | 10/turn; no seed; content filter observed; output → workspace files |
| Google Drive connector | [Available] | 44 tools; 100 MB upload cap; private-by-default |
| Message bridge (bus) | [Available] | REST face; protected endpoint/secret files in workspace |
| Web research tools (search/fetch) | [Available] | cite by [id](url) |
| Background processes | [Unavailable beyond turn] | turn-scoped lifetime; foreground segmentation required for long jobs |
| GPU / CUDA | [Unavailable] | software WebGL (SwiftShader) only; heavy 3D impractical |
| System ffmpeg/ffprobe/sox/docker | [Unavailable] | use bundled binary paths (env doctor reports them) |
| GitHub connection | [Available] | deploy key live 2026-12-14; pushed to jatinvermaherein-jpg/curiosity-explained-studio (ADR-0011 resolved) |
| Railway remote workers | [Permission-required]+[Conditional] | Stage 9 only, on measured evidence |
| Live MCP tool surface (specialist side) | [Permission-required] per client | not observable from every lane; do not assume |
| User VO files | [User-reported] process | supplied externally per production workflow |
| anidoodle engine (npm deps) | [Untested] | source present; provisioning authorized AFTER licence/dependency audit |
| skia-python (cinematic engine) | [Unavailable] → install authorized post-audit | engine code present |
| Three.js segments via SwiftShader | [Untested] | cost unknown [Estimated] 5–20× GPU-class |
| manim / pydub / cairosvg | [Unavailable] | not installed; not currently required |

## Environment constraints (measured 2026-12-14)
2 vCPU · ≈1.98 GB RAM (no swap) · no GPU · workspace = network FS (18.9 MB/s writes) · /tmp ≈ 992 MB tmpfs (1.9 GB/s) · save-snapshot caps ≈128 MB / 10k files · image/upload caps above. **Peak render RAM ≈1.16 GB [Measured]** — design scenes with multi-pass + budget governor; RAM ceilings are real.
