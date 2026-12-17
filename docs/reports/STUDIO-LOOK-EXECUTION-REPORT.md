# STUDIO-LOOK EXECUTION REPORT — Step-0 + Step-1 + Step-4 close-out (2026-12-17)

**Scope:** the STUDIO-LOOK v1 brief's "defined way" backlog items executable in this environment + the standing backlog behind them. Owner directive: "do every backlog… with speed but quality". Everything below is [Measured] in this environment unless labelled.

## 1. Step 0 — base fixes (all three items)

| Item | Fix | Evidence |
|---|---|---|
| (a) D1 `drawSheet` UV | every (i,j) grid cell now textured (was 1 full-height quad/strip); strip shading preserved so accepted look is unchanged | A1-bench numbers: UV error 70→2.6 texels, −6 % fps; determinism re-pin in VALIDATION §W2 |
| (b) Remotion kit defects | `Video.tsx` restructured: **one full-frame wrapper per depth group** carries `parallax()` (sprites were transformed in their own boxes → inverted depth, review A1); plate-edge guard `scale ≥ 1+2·|shift|+0.01` (A2); plates always present at frame 0 (non-blank acceptance); missing drop-ins now `console.warn` loud | stills battery QUEUED (next: render first/mid/last at idx 2/13/16 + seams per review acceptance) |
| (c) D2 rod/pin convention | kernel evaluated at **θ+π** (pin stays θ) — ADR-0028 | rod **0.550000000000 constant, 6.7e-16 err** (was 0.05–1.15) · full-render `39d91d01e1ca025b…d2d6250` ×2 byte-identical · f200 QC: mechanism legible, rod pin→piston |

## 2. Step 1 — layer-packet tools
`production/tools/studio-look/` — delivered pack (look_pass.py · engrave.py · seam_audit.py · contracts · compare.png) + **new** `layer-check.mjs` (schema + PNG size + 4 px safety border + RGBA/alpha + recomputed output_sha256; pure-node PNG decode) + **new** `layer-pack.py` (sequence → packet; deterministic).
**Acceptance (brief §2.2):** packet built twice → identical `output_sha256` **`76710e22…` ✓** · validator rejects a nonsense packet (RGB, no border → 2 FAIL) and accepts a real one (PACKET OK) ✓.

## 3. Step 4 — velocity-matched seam planner
`score-compile.py` implements the brief's three rules (v-profile: seam-matched 60–100 % incoming speed; edge-ease 10 %; stillness = only legal zero-speed beat). `seam_audit.py` extended to audit `v_profile` (+ zero-cut guard). **Unit test:** 4-beat spec (drift→push→counter→stillness): **3 cuts, 0 dead stops** — before the fix the delivered audit measured **18/18 dead stops** on the kit spec. Rule 2 unit-tested on the spec before any render ✓.

## 4. Backlog items also closed this pass
- **Fresh-agent restore defect found + fixed:** blanket `*.mp4`/`*.wav` gitignore rules hid the 4 registry frozen sources → pristine clone `verify: FAIL`. Tracked with `-f`; round-2 clone **verify: PASS** (`docs/FRESH-AGENT-RESTORATION-TEST.md`).
- **look_pass.py determinism** proven (same frame/seed identical ×2; different frame → different grain) — Step 3's test clause satisfied at tool level.
- `docs/MANIMCE-ILLUSTRATION-WORKFLOW.md` created (Part 1 SVG/PNG/motion discipline).
- Studio-look brief + pack canonicalised in-repo (`docs/STUDIO-LOOK-BRIEF.md`, `production/tools/studio-look/`).

## 5. Explicitly QUEUED (not claimed done)
1. D1 ×2 determinism hash re-pin (renders running at report time; hash lands in VALIDATION §W2).
2. Step 0b stills battery (first/mid/last @ idx 2/13/16 + seams; FG-moves-more assertion).
3. **Step 2 — Manim card proof (D4 slice):** transparent Manim diagram → layer packet → card at depth 1.25 in a kernel camera push (acceptance: parallax assert, 2× alpha-fringe check, det-harness ×2, render-time log). Kill rule ready: keyed flat colour if alpha export is non-deterministic.
4. Step 3 — look-pass in-pipeline wiring + cheap FFmpeg filtergraph variant (vignette/curve/noise/gblur-halation/rgbashift) for full-video cost (0.48 s/frame → 1.8 h/7:40 single-core as delivered).
5. Step 5 — engraving animation (threshold sweep mask; hatch-spacing no-shimmer test).
6. Step 6 — baked physics = ADR FIRST, only on a demonstrated beat need (not yet).
7. Demos B–G (HyperFrames isolated runtime etc.) + Part-9 evaluation docs with measured results.
8. `meshPhase` kernel ADR · depth-audit generalisation · Word-06 citation-tag fix (earlier debt).

## 6. Contradictions in the toolkit list (brief §0) — resolutions proposed, owner may override
- Two banned Manim MCPs (wstcpyt, paulnegz) remain **banned** — standing security law outranks any listing.
- Motion Canvas = **evaluation candidate** (the old "rejected" applied only as primary Remotion replacement; directive reopened the benchmark). Not a production engine.
- remotion-dev/skills = **reference-only tool** (no LICENSE) — consistent with the hard-limits list; never executed in production.
