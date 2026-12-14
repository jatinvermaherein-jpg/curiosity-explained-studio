# D1 — ANTIQUE BOOK ANIMATION · TECHNICAL SPEC (Session-003)

_Status: MILESTONE 1 COMPLETE — acceptance battery 7/7 + MK-5b assembled output PASS (VALIDATION-REGISTER §K). D1 demo renders + assembled output delivered 2026-12-14; visual pass 2 (cover continuity + book body + shadow cleanup) same day — see VALIDATION-REGISTER §K.1. Authorized 2026-12-14. Engine: Remotion (existing architecture) + Motion Kernel TS (ADR-0016). Dev home: `production/kits/antique-book-kit/` — isolated module; nothing in the stable pipeline imports it._

## 1. Scene (what the demo shows)
An antique book rests on a wooden table. The camera approaches in perspective. The cover opens physically around its spine. Pages lift, bend, curl and turn with real deformation. Shadows and occlusion respond. The camera follows one page until it fills the frame and flattens continuously into the flat illustration printed on it.

## 2. The six ADR-0016 primitives (ONLY these — no premature expansion)
| # | Primitive | Module | Contract |
|---|-----------|--------|----------|
| P1 | `project(pt, cam)` | `src/kernel/project.ts` | One perspective projection for vertices AND shadows → `{x, y, depth}`. Shared by every pass. |
| P2 | page/cover geometry struct with bend | `src/kernel/geometry.ts` | `pageGrid(state)` → 3D vertex grid; `bend ∈ [0,1]` curls the sheet crosswise. |
| P3 | hinge = geometry @ bend 0 | `src/kernel/hinge.ts` | Cover rotates about the spine axis; at bend 0 the sheet is rigid = hinge definition. |
| P4 | page turn = strip-mesh curl | `src/kernel/curl.ts` | N strips along the turning direction, progressive rotation about the spine + curl curvature; produces genuine bending (not a flat rotation). |
| P5 | shadows + occlusion = one pass on same geometry | `src/kernel/shade.ts` | Same vertices projected along the light direction onto the table plane (shadow) + painter's order by depth (occlusion) + Lambert shading from the same normals. |
| — | camera approach/follow = target fn | `src/kernel/camera.ts` | NOT a primitive (ADR-0016): `camera(t)` feeds P1. |

**Deferred (do NOT build):** gears, crank, IK, path-following, springs, particles, liquids, cloth, spec v3.

## 3. Timeline (30 fps, 1080×1920, 450 frames = 15 s)
| Frames | Beat |
|--------|------|
| 0–60 | Hero shot: book on table, settled at frame 0 (thumbnail law). |
| 60–150 | Camera approach (dolly + slight orbit); shadows deepen. |
| 150–225 | Cover opens around the spine (hinge + bend). |
| 225–330 | 2–3 pages lift/curl/turn (strip-mesh curl; shadow + occlusion respond). |
| 330–420 | Camera follows one page; it fills the frame; curvature/shading → 0; paper margin → 0. |
| 420–450 | Flat illustration fully established (pixel-match target). |

## 4. Acceptance tests (all reproducible; evidence to VALIDATION-REGISTER §K)
1. **Page deformation:** sampled strip normals vary across the page mid-turn (curl curvature ≠ 0); a flat rotation/crossfade is structurally impossible (geometry module is the only path).
2. **Hinge/pivot:** cover vertices at bend 0 lie on a rigid rotation of the rest state about the spine axis (ε ≤ 1e-6).
3. **Continuous camera:** camera position/rotation continuous (no per-frame jumps: max Δpos between consecutive frames bounded).
4. **Perspective consistency:** one `project()` used by every pass (code-level); horizon/vanishing consistency test on sampled frames.
5. **Shadows/occlusion:** shadow quads coplanar with table (y=0), drawn under their page; painter's order by depth (unit test).
6. **No leaks/clipping:** canvas fully covered at sampled frames; border ring never uniform.
7. **Flatten continuity:** final frame vs flat illustration asset, compared in the page region — mean abs diff ≤ tolerance (recorded); per-frame geometry monotonic convergence.
8. **Determinism:** double render of selected segments → identical sha256.
9. **Frame-0 thumbnail:** frame 0 shows the full book hero (non-blank, ink present, book centered).
10. **Memory:** peak RSS of full render ≤ 1.9 GB (recorded).

## 5. Rendering pipeline
Kernel (pure TS math) → canvas-2D compositor (texture-mapped strips, painter's algorithm) hosted in Remotion → segments → **MK-5b** sidecar + verifying assembler → mux VO once (audio passthrough) → build_check. Deterministic: all state = f(frame), no randomness, no network.

## 6. MK-5b (integration path — must PASS on an actual assembled output)
- `tools/emit-sidecar.mjs` (kit side): hashes segments, writes `segments.json` per `docs/REELFORGE-REMOTION-CONTRACT.md` §1.
- `production/engine/assemble.py` (assembler side): validates sidecar + files (hashes/ranges/formats), concat, VO mux once via `audio_mix` passthrough, runs `audio-verify.py`, **exits non-zero on any violation**.
- Test: render D1 as ≥2 segments → assemble → validate; plus negative tests (tampered segment must fail).
