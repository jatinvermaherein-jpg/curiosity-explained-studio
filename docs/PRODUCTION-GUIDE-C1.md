# Curiosity Explained Studio — Production & Engineering Guide

This guide documents **how every video, visual engine, audio track, QC check, and live preview in this session was designed and built** inside `/home/user/curiosity-explained-studio`.

---

## 1. Deliverables Inventory (All Verified `1920×1080 @ 30fps`, `bt709`, `48 kHz` AAC)

| # | Video File | Duration | Size | Engine / Style | SHA-256 (first 12) | Google Drive ID |
|---|---|---|---|---|---|---|
| 1 | `renders/clockwork-10s/clockwork-10s-FINAL.mp4` | 10.0s (300f) | 25,987,320 B | Studio-Look 2.5D Drafting + Involute Gear Kinematics | `feba159ba98d` | `1EMMPf5Vo4GIknZhl0fy-7U1fxZQU7ef0` |
| 2 | `renders/ai-showcase/cabinet-10s-FINAL.mp4` | 10.0s (300f) | 16,206,766 B | `generate_image` Multi-Plane World (`0.85 / 1.05 / 1.15`) | `8d919f352c30` | `1RUDaFRAd4CzOV96wKLGt5w9PWPWAiKpd` |
| 3 | `renders/ai-showcase/mascot-10s-FINAL.mp4` | 10.0s (300f) | 13,399,977 B | `generate_image` Reference-Chained 2-Pose Mascot ("Pip") | `9d45a0572516` | `1qDXNwFROBuGyTUtzHt9pcgU3zjvlSgaz` |
| 4 | `renders/ai-showcase/shutter-10s-FINAL.mp4` | 10.0s (300f) | 12,861,433 B | `generate_image` Modular Parts + Procedural 8-Blade Iris | `347273c566e0` | `1Bnl9sOxS6p-PNrRFcR7UOgm1PlsPg_Wv` |
| 5 | `renders/anc-30s/anc-30s-FINAL.mp4` | 30.0s (900f) | 46,906,576 B | Studio-Look Drafting Explainer ("How Headphones Erase Sound") | `db6f6cc78106` | `1ux7cGDY-d8ZWy3GDtQbSDLYRSWxrRBxX` |
| 6 | `renders/anc-30s/anc-cinematic-30s-FINAL.mp4` | 30.0s (900f) | 27,569,422 B | Full-Bleed `generate_image` Documentary + Additive HUD Waves | `52c576c5480b` | `1qUYAjzvvPQ9wb4lkxQTifi-YbhzZQZdB` |
| 7 | `renders/motion-tests/real-3d-orbit-15s.mp4` | 15.0s (450f) | 29,485,411 B | Pure-Python Real 3D Perspective Camera Orbit ("Curved Space") | `589cb3463a4b` | `1bMxbjHu8WTOnchogwOIGaprnqW0M9_3U` |
| 8 | `renders/motion-tests/kinetic-motion-15s.mp4` | 15.0s (450f) | 705,570 B | Fast Kinetic Motion Graphics ("Binary 0 & 1") | `d8799d553954` | `1unQJEBkK47fkOwySb7BqXSwkXaU6wM6c` |
| 9 | `renders/space-orbit-30s/orbit-30s-FINAL.mp4` | 30.0s (900f) | 37,912,977 B | Real 3D Space Explainer ("Why Earth Doesn't Fall Into the Sun") | `c1b034dfe180` | `1-CD-0pMHLHgzH-rakyrXGO9mQyq9_918` |

---

## 2. Sandbox Runtime & Core Pipeline Pattern

### Python Virtual Environment (`.venv`)
System Python in this sandbox lacked `PIL`, `numpy`, and `ffmpeg` on `PATH` (causing `tools/environment_doctor.py` to report `core: BROKEN`), while headless browsers (`Chromium`/`Playwright`) and `Blender`/`OpenGL`/`Cairo` are not installed.
We provisioned a self-contained Python 3.11 `.venv` with:
- `pillow` (rasterization, `2×` supersampled LANCZOS sprites, affine warps, Gaussian bloom)
- `numpy` (vectorized physics, 3D projections, per-pixel Phong sphere shaders, audio DSP)
- `imageio-ffmpeg` (`ffmpeg-linux-x86_64-v9.0.2`, H.264 `libx264` + AAC `48 kHz`)

### Zero-Disk `rawvideo` Piping Pattern
Writing 900 full-HD PNGs to disk caused timeouts (`>300s`). Every builder from `build_showcases.py` onward streams `rgb24` bytes directly over `stdin` into `ffmpeg`:
```python
enc_cmd = [
    ffmpeg_bin, "-y", "-loglevel", "error",
    "-f", "rawvideo", "-vcodec", "rawvideo",
    "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS), "-i", "-",
    "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-threads", "1",
    "-pix_fmt", "yuv420p", "-colorspace", "bt709",
    "-color_primaries", "bt709", "-color_trc", "bt709", "-an", str(raw_mp4),
]
proc = subprocess.Popen(enc_cmd, stdin=subprocess.PIPE)
# per frame:
proc.stdin.write(rgb.tobytes())
```
Deterministic reproducibility is enforced with `SEED = 1914`, `-threads 1`, and pure `f(frame)` math.

---

## 3. Architecture 1 — Studio-Look 2.5D Drafting-Plate Engine
Used in `clockwork-10s` and `anc-30s` (`production/tools/studio-look/`).

### A. Formal Score → Validation → Seam Audit
1. **Author `score.<name>.json`**: Defines `beats[]` (`intent`, `dur_s`, `camera.move`, `from`, `to`, `exit_speed_pct_s`) and `layers[]` (`kind: "type"`, `depth`, pinned `font`, `box`, `in`/`out` ramps).
2. **Validate (`layer-check.mjs`)**:
   - Fonts must be pinned (`LilitaOne-Regular.ttf` or `Manrope.ttf`).
   - Type layers must **never** be hatched.
   - Every `box` projected at `max_scale` and `depth` must retain a **`>= 24 px` margin** inside `1920×1080`.
3. **Compile (`score-compile.py`)**: Expands `beats[].camera` into smooth `v_profile` velocity curves (`motion.<name>.json`) and audits layer schemas.
4. **Seam Continuity (`seam_audit.py`)**: Verifies **0 dead stops** across every beat cut (camera velocity enters/exits smoothly at `>= 1.1 %/s`, except `stillness` endcards).

### B. Multi-Plane Parallax Law (`d4_slice.py`)
Every depth group transforms using the repository's canonical parallax law:
```text
layerScale = camScale ^ (1 + 1.15 * (depth - 1))
layerX_pct = camX * (0.6 + 0.9 * depth)
```
- Background plate (`depth = 1.0`, `#F1E7CE` warm drafting paper + `60px` engineering grid + fiber grain).
- Hero diagrams/hardware (`depth = 1.05..1.15`), pre-rendered at **`2×` supersampled resolution** with diagonal engraving hatching and soft Gaussian contact shadows (`offset=(8, 10)`, `blur=7`, `30%` opacity), cached once per beat so per-frame rendering avoids repeated blurs.
- Scored Type Cards (`depth = 1.25`), ROI-composited (`type_layers.py`).

### C. Filmic Grade (`look_pass_ffmpeg.py`)
Applies single-threaded deterministic post-processing: integer camera weave, subtle `rgbashift` chromatic misregistration (`rh=-1:bv=1`), highlight warm halation (`gblur=14` + `addition`), filmic S-curve, editorial vignette, and subtle grain.

### D. Lessons Learned in Visual QC
- **Font glyph trap:** `LilitaOne-Regular.ttf` lacks the Unicode arrow `\u2192` (`→`), whereas `Manrope.ttf` supports it. Always inspect rendered QC frames when mapping `->`.
- **Double vignette:** Keep the raw paper plate vignette mild (`~4.5%`) so `look_pass_ffmpeg` doesn't crush corners.

---

## 4. Architecture 2 — AI Image Workflows (`generate_image`)
Demonstrated across `cabinet-10s`, `mascot-10s`, `shutter-10s`, and `anc-cinematic-30s`.

### A. Modular Assets & Character Reference-Chaining
- **Multi-Plane World (`cabinet`):** Generated 3 separate depth assets (`cabinet_wall.png`, `cabinet_drawer.png`, `artifact_astrolabe.png`) so the astrolabe physically rises *out of* the sliding drawer.
- **Reference-Chaining (`mascot`):** Generated `mascot_curious.png` first, then passed `images=["renders/ai-showcase/assets/mascot_curious.png"]` when generating `mascot_aha.png` to lock character anatomy, brass goggles, and scarf across poses.
- **Parts-Not-Compositions (`shutter`):** Generated 3 isolated mechanical parts (`lens_barrel.png`, `glass_element.png`, `shutter_iris.png`) that fly along the optical axis into assembly before handing off to a live procedural 8-blade iris.

### B. WHITE-KEY Doctrine (Border Flood-Fill Keying)
Luma-threshold keying punches holes inside white eyes, cream paper highlights, and glass reflections. `flood_key_white()` in `renders/ai-showcase/build_showcases.py` only removes exterior white connected to `(0, 0)`:
1. Detect near-white pixels: `min(R,G,B) >= 220` and `max - min <= 30`.
2. Pad by `1px` of pure white on all 4 edges.
3. **Important Pillow 13 fix:** `ImageDraw.floodfill` silently performs a **no-op on `"L"` grayscale images**; always pad & flood-fill in **`"RGB"` mode** (`(255,255,255) -> (0,255,0)`), then invert the exterior mask into a feathered alpha matte.

### C. Full-Bleed Documentary Scenes vs. Isolated Stickers
In `anc-cinematic-30s`, instead of pasting isolated PNGs onto grid paper, we generated **4 lighting-matched `16:9` widescreen scenes** (`scene1_cabin.png` → `scene4_listener.png`), scaled to `2240×1260` for smooth `Image.EXTENT` Ken Burns motion, linked by `0.40s` `Image.blend` cross-dissolves, and overlaid with half-res Gaussian-blurred waveforms composited via `ImageChops.screen`.

---

## 5. Architecture 3 — Pure-Python Real 3D Perspective Engine
Used in `real-3d-orbit-15s.mp4` and `orbit-30s-FINAL.mp4` to eliminate the "slideshow" feel of still photos.

### A. True 3D Camera & Perspective Projection
Given `cam_pos` and `target`, construct an orthonormal camera basis (`fwd`, `right`, `up`) and project any 3D point `P`:
```text
x_c = (P - cam_pos) · right
y_c = (P - cam_pos) · up
z_c = (P - cam_pos) · fwd
u = W/2 + (x_c / z_c) * fov_px
v = H/2 - (y_c / z_c) * fov_px
```
All `29×29` spacetime funnel grid segments (`y(x,z) = -M / sqrt(r^2 + 1.30)`) are projected, culled off-screen, and **depth-sorted back-to-front** by `z_avg`, with depth-fog attenuation and funnel-depth color shifting (steel-blue rim → warm amber core).

### B. Vectorized Per-Pixel Phong 3D Spheres
`draw_phong_sphere()` rasterizes analytical 3D spheres directly into NumPy float arrays inside each sphere's projected bounding box:
- Surface normal `(nx, ny, sqrt(1 - r^2))`
- Sun (`emissive=True`): radial limb brightening + `GaussianBlur(18)` solar bloom composited with `ImageChops.screen`.
- Planets (`emissive=False`): real directional `sun_pos - planet_pos` transformed into camera space → diffuse `N·L`, Blinn-Phong specular (`(N·H)^24`), and warm rim bounce `(1 - nz)^2.5`.
- Back-to-front sorting gives automatic 3D occlusion when planets cross in front of or behind the Sun.

### C. RK4 Newtonian Orbital Physics (`orbit-30s-FINAL.mp4`)
In Beat 3 of `orbit-30s-FINAL.mp4`, three probes launch simultaneously from `r0 = 4.6` under `F = -GM / r^2` integrated via 4th-order Runge-Kutta (`dt = 0.005s`):
- `0.46 × v_circ` → spirals down the funnel and crashes into the Sun
- `1.00 × v_circ` → locks into a stable circular orbit
- `1.46 × v_circ` (`> sqrt(2) × v_circ`) → hyperbolic slingshot escape off the grid
Live 3D force vector arrows (`30 KM/S SIDEWAYS` + `GRAVITY PULL`) and a dynamic 3D chase camera (`Beat 4`) keep perspective moving continuously.

---

## 6. Architecture 4 — Fast Kinetic Motion Graphics
Used in `kinetic-motion-15s.mp4` (`renders/motion-tests/build_kinetic.py`):
- **Elastic overshoot:** `ease_out_back(u, s=1.8)` on every card pop and slide.
- **Impact squash & stretch:** Gaussian pulse `sx = 1 + 0.28*exp(-dt^2/0.006)`, `sy = 1 - 0.22*exp(...)` when `0` and `1` drop.
- **Full-screen diagonal wipes:** `ease_out_expo` angled polygon sweep between color worlds (`SLATE -> CREAM -> TEAL -> SLATE`).
- **3D vertical bit-card flips:** `sy = max(0.06, |cos(pi * u)|)` swapping old bit value to new bit value cleanly at `u = 0.5`.

---

## 7. Procedural 48 kHz Audio Synthesis (`wave` + `NumPy`)
Every video generates a deterministic stereo `48 kHz` PCM track and muxes it cleanly to `192 kbps` AAC:
- **Foley (`clockwork`, `ai-showcase`):** Exponentially decayed escapement ticks, wooden drawer rumble + filtered air hiss, brass latch clicks, mechanical shutter *snick-clack*, and harmonic chimes.
- **Pedagogical Acoustic Proof (`anc-30s`, `anc-cinematic-30s`):** Low `96/144/192 Hz` cabin engine drone + bandpass air hiss plays through Beats 1–2 and **physically fades to `0.0` at `14.3–16.2s`** right as the noise + anti-noise waves flatten to `0.0 dB`, followed by a clean `C5–E5–G5–B5–C6` arpeggio over pure silence.
- **Spatial / Kinetic Audio (`real-3d`, `kinetic`, `orbit-30s`):** Cosmic `D2–A2–F#3` synth pads with frequency-swept orbital swoops (`swoop()`) or snappy sub-thumps & marimba pops locked to motion hits.
- **Loudness Gate:** Verified with `ffmpeg -af volumedetect` (`mean_volume` between `-24.5 dB` and `-18.2 dB`, `max_volume` between `-8.6 dB` and `-3.5 dB` — zero clipping).

---

## 8. QC Contact Strips, Live Browser Preview & Cloud Delivery
1. **6-Panel QC Strips:** Every builder seeks directly into the **final encoded `.mp4`** at 6 key timestamps across all beats (`ffmpeg -ss <t> -frames:v 1`) and tiles them into a `1920×720` `*-qc-strip.jpg` for visual inspection (`read_file`) to catch text clipping, overlap, or keying defects.
2. **Live Gallery Server (`renders/preview_server.py` + `renders/index.html`):** Bound to `0.0.0.0:8765` with HTTP `206 Partial Content` byte-range support so `<video>` scrubbing works smoothly in the Arena live preview proxy.
3. **Google Drive Sync:** Final `.mp4` deliverables and `*-qc-strip.jpg` proofs are uploaded to Drive folder `curiosity-explained-demos` (`1ByWfOdgxkm5XfjtR9FmYiamei7-TDdQc`).
