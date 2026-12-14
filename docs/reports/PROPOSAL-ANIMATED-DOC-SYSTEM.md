# PROPOSAL — GENUINE ANIMATED DOCUMENTARY PRODUCTION SYSTEM
## Curiosity Explained · Independent strategic & technical assessment
**Date:** 2026-12-14 · **Author:** Arena AI (production engineering lane) · **Status:** PROPOSAL — nothing implemented; no package installed; MCP untouched; no workers deployed.
**Basis:** production memory, SYSTEM-INVENTORY.md, TECH-CONTEXT-REPORT.md (2026-12-14), WIP-STATE.md, CONTENT-SEA doctrine (MOTION.md v2, ART-STYLE.md, BUILD-CHECKS, CAPTIONS…), all seven skill repositories **read at source level** (not README claims), production kits (wrinkly-fingers gen-spec v4.3, airplane-remotion-kit), plus external verification of engine landscape (Oct–Dec 2026 sources, cited inline).

**Fact labels:** `[V]` verified by inspection · `[M]` measured · `[E]` estimate/inference · `[P]` proposal (not built) · `[U]` user-reported · `[X]` external source cited.

---

# PART 1 — WHAT WE ARE ACTUALLY BUILDING

You are not asking for better motion graphics. You are asking for a **change of the fundamental production unit**: from *"a generated still that moves on screen"* to *"an animated subject that behaves on screen"*. [paraphrase of brief §1–§3]

Restated precisely, so we can test every later decision against it:

1. **The subject moves, not the picture.** A diagram's components participate in the explanation; a mechanism's gears, levers and pistons perform their actual actions; paper bends, pages curl, water flows, heat rises. Camera motion is choreography over *animated* content, not the animation itself.
2. **Distribution target (per-video runtime mix, flexible):** ~50–55% proper 2D animation (independent object motion, interaction, deformation, frame-based where apt) · 25–35% genuine 2.5D scenes (spatial structure, occlusion, perspective-aware camera, deformable surfaces, camera moving *through* an environment) · ≤10% selective 3D where it earns its place · remainder supporting visuals/transitions.
3. **Quality bar = the book sequence** (brief §4): one continuous physical scene — approach → cover opens on its spine → pages lift/bend/turn with believable curvature, shadow and timing → camera follows into a page → page flattens into a full-screen illustration → the explanation continues from it. *Not* three stills with dissolves.
4. **Identity = Vintage Scrapbook / Victorian Field-Journal** (warm ivory, engraved ink, dimensional watercolour, sepia/rust/charcoal, tactile paper, editorial type). Identity is preserved; *the visual world becomes animated*. Scene families may use register variants anchored to the same identity core (brief §5 — answered in Part 4.5).
5. **Subjects = environments, objects, machines, phenomena, processes.** Character animation is explicitly deprioritised; the mascot direction is being removed.
6. **The team & laws stand:** claim-sheet → frozen script → user-recorded VO (never synthesized) → binding visual description → division of work; style laws, BORE law, humour law, gate QC, human final approval; the live MCP stays untouched.
7. **Goal is a reusable system**, not a demo reel: complete Shorts (and eventually long-form documentaries) produced by the same rig.

One sentence for the engineering team: **art becomes *parts*, motion becomes *code*, scenes become *physics + choreography*, and the image generator becomes an *asset foundry* instead of a frame factory.**

---

# PART 2 — CURRENT CAPABILITIES (verified vs incomplete)

## 2.1 Verified and production-proven `[V]`
| Capability | Evidence |
|---|---|
| Spec-driven 2.5D compositing (parallax 0.85–1.6, camera moves, staged swaps, transitions) | 8 shipped Shorts; reelforge 7.4; airplane Remotion kit (19 beats, 2,133 frames / 390 s) |
| Camera choreography grammar + motion law ("never fully stops", max-unbroken-motion metric) | MOTION.md v2 (measured across 4 reference reels) |
| Generated-plate asset pipeline (image gen → white-key alpha → sprite bake → manifest) | ~30+ keyed assets; sprite-bake/cardify/blend-kit; `WHITE-KEY.md` doctrine |
| Typography/captions/retention engineering | CAPTIONS.md, BUILD-CHECKS (11 hard / 7 soft gate), frame-1=thumbnail law |
| VO-accurate timing & verification | faster-whisper word timings; MD5/word-match swap law |
| Distributed-*ready* rendering model | Remotion frames are pure functions of frame number → any frame renders anywhere `[X]` (see Part 5) |
| QC automation | build_check.py + video-analysis suite + per-beat still QC |

## 2.2 Experimental / staging-level `[V]`
- The 7-skill bench (audited in Part 3) — code present, **never used in a shipped video**.
- Sub-animations (python-baked overlays, e.g. wrinkly-fingers "breathe" overlay) — worked, but ad-hoc, not a system.
- Long-form text stage only (WW1 script v2.4 + claim sheet).

## 2.3 Absent (the actual gap) `[V]`
| Target capability | Today |
|---|---|
| Independently animated objects / articulated mechanisms | ❌ only whole-sprite transforms + staged card swaps |
| Deformation (page curl, bend, cloth, fluid-ish surfaces) | ❌ |
| Physical interaction (collision, cause-effect, gravity) | ❌ |
| Occlusion-correct spatial camera (true perspective, not linear parallax) | ❌ |
| Scene→diagram continuous transformation | ❌ |
| Animation-class production targeting (the 50/30/10 mix) | ❌ (no spec-level classification exists) |
| Asset decomposition (riggable parts from generated art) | ❌ (we key whole objects only) |

**Honest summary:** our current system is an excellent *motion-graphics documentary* factory. Every rejection cause in our history (style drift, slideshow feel, blur) has been fixed *within that paradigm*. The requested quality is a different paradigm — reachable, but it needs new primitives, not more polish.

---

# PART 3 — TECHNOLOGY & SKILL EVALUATION

## 3.1 Skills bench — what the code actually is (audited 2026-12-14 at source level)

| Skill | What the code genuinely produces | Engine present? | Verdict for our system |
|---|---|---|---|
| **anatomy** (MIT, Node 20.10+) | **Real animated mechanism figures**: isometric SVG machines of 40–240+ solids with springs, sliders, hinges, coin-chutes with rolling physics, dial gauges, per-frame depth re-sorting; lathe/tube geometry generators; geometry **audit tooling** (clearance, collisions, depth order, line-ends); WebGL FX layers (fire, water, caustics) registered into iso planes; 8 shipped examples incl. `raptor-engine` (11-assembly explode) and `arcade-cabinet` (operating mechanism) | ✅ `kit/` + examples, pure Node | **CORE ASSET.** This is the closest thing we own to "the machine is the explanation". Extract: iso-kit, lathe, tube, audit, craft docs. Output is frame-renderable via headless Chrome → fits video. |
| **anidoodle** (Apache-2.0) | Two copies: `directory/` = **craft guides only** (32 style recipes, motion grammar, camera, music, workflows incl. `machines.md`); `skills/anidoodle/engine/` = **FULL engine v0.10.2**: deterministic pure-function paint core (`canvas-core/`: style adapters incl. **adaptScrapbook/adaptAquarelle**, `mechanismKit.ts` = real 3D mechanism parts with explode/fold, `bitRig`, bake tooling), `three-core/`, gate.mjs determinism/QC gates, procedural SFX (physics/typing synth), optional Remotion 4.0.522 backend | ✅ engine source present; **node_modules NOT installed** (deps: esbuild, three 0.170, playwright-core) | **PRIMARY CANDIDATE for painterly/hand-drawn frame sequences + mechanism films.** Provisioning = one `npm i` (needs your approval; third-party code audit first per standing law). Its `machines.md` philosophy matches brief §3A almost verbatim. |
| **cinematic-skill** (47 files) | A complete **documentary board engine in Skia-Python**: one continuous camera over one world of photos/cards/maps/routes/big-numbers; word-timed hits (`doc.W(line, "word")`); spotlight dimming; motion-blur subframes; graded archival looks (wall/slate/blueprint/paper); **parallel memory-safe render** (per-section workers); SFX synthesis from cue lists; caption burn; shipped template + wright-flyer documentary example. Engine code documents its own measured performance rules (e.g. shader-under-rotation = 70× slower in Skia CPU — `[V]` read from source) | ⚠️ code present, **skia-python NOT installed** (verified: `import skia` fails) | **ADOPT as the history/documentary-board scene engine** (25–35% "2.5D animated documentary scenes" = literally its design brief; "Vox-style" ↔ our long-form). Install = `pip install skia-python` when approved. CPU-only by design. |
| **huashu-art-motion** v1.3.2 (323 files) | A production system with **9 explainer-animation grammars** (`t1_3b1b`, `t2_keynote_ui`, `t3_finance_chart`, `y1_kurzgesagt`, `y2_vox`, `y3_whiteboard`, `y4_storytime`, `y5_kinetic_type`, `y6_presenter_explainer`), a parametric clip engine (playwright + `engine.js`, JSON specs, ≤8 s per parametric segment), scene/era table with transitions, storyboard lint + `film_gate` + `deliver.py` red-light gates, 36 implemented styles + 16 research recipes, and a hard-won "six failure modes" doctrine (failure #1 = **slideshow PPT** — the exact thing we're escaping) | ✅ code present (playwright-driven) | **GRAMMAR COOKBOOK + QA PHILOSOPHY.** Extract the 9 grammars as our spec templates; borrow lint/gate design wholesale. Its render engine is landscape-first & foreign to our stack — do NOT adopt as renderer. |
| **lemo-opuscar** (101 style folders) | A full code-film pipeline (timeline → headless-Chrome frames → ffmpeg mux; procedural music/foley synthesis (`pluck.py`, `sampler.py`, `sfx.py`); `three/post.js`; 99 proven demo styles; MY-STYLES forking workflow) | ✅ core code present (deps tiered; core tier ≈350 MB incl. browser) | **STYLE R&D BENCH + audio synth + pipeline patterns.** Its styles are its own identity — mine craft (DIRECTOR.md, TECHNIQUE.md, timing/audio) not looks. Its own docs state 3D/shader-heavy styles want a GPU `[X-from-docs]`. |
| **stick-scene** (MIT) | Canvas stick-figure widget runtime (pose rig, easing, prop kit) + **contact-sheet frame renderer + motion glitch detector** (jump / arm-through-face / squash / start-pop taxonomy) | ✅ (needs playwright npm) | **PARTIAL.** Character focus = out of scope per brief. **Extract:** the motion-glitch taxonomy + contact-sheet QC pattern into our QC; rig/easing code as reference for prop rigs. |
| **algorithmic-art** | ⚠️ **Only a repo README exists in the workspace — the skill implementation is ABSENT** `[V]` (correction to my earlier inventory) | ❌ | **NOT AVAILABLE.** If wanted, re-fetch explicitly (external, audit first). |

Claude-side systems (hyperframes/Three.js cutaways, Remotion skills, ffmpeg skill, map/route skills, channel-motion-spec): `[U]` — not inspectable from this lane. Treat as complementary review/tooling lanes, not load-bearing architecture.

## 3.2 Local stack — roles in the new system (preserve, don't replace)
| Component | Role going forward |
|---|---|
| **Remotion 4.0.231** `[V]` | **PRIMARY 2D/2.5D scene engine host** (see 3.3). Upgrade path to 4.0.537 exists (Oct 2026) `[X]`. License: free for individuals/companies ≤3 people `[X]` — we qualify today; re-check if the team grows. |
| **reelforge 7.4** | Final assembly: beat spec → mux with VO-as-clock, audio law, transitions. Extended (not replaced) with physical-scene beats. |
| **FFmpeg (imageio v9.0.2)** | Mux/encode/grade + **compositing target for multi-pass renders** (Part 5). |
| **Python (PIL/numpy/cv2/scipy/skimage/librosa)** | Asset foundry + **Python frame-bake engine** (Part 4.3) + QC. |
| **Chrome Headless Shell** | The renderer for all browser-based engines (Remotion, anatomy figures, anidoodle). |
| **Image generation (built-in)** | The asset foundry's brush — used *smarter*, not *more* (Part 4.2). |
| **build_check / video-analysis** | Extended with animation-class + motion-quality gates. |

## 3.3 Engine landscape — evaluated against OUR constraints (2 vCPU / 1.98 GB / no GPU / turn-scoped processes)

| Candidate | What it is | Fit verdict |
|---|---|---|
| **Remotion + new Motion Kernel** `[P]` | Frame-pure React; we add rig/physics/deform primitives as TS modules | **RECOMMENDED PRIMARY.** Reasons: proven on our box (2,133 frames/390 s `[M]`); frame purity = trivially shardable across workers `[X]`; SVG+CSS3D+Canvas covers rigging/deform/camera math with zero new runtimes; our QC/typing/fonts already integrate. Remotion's declarative model is exactly "any frame independently renderable" — the property Compute Manager needs. |
| **Motion Canvas / forks (Canvas Commons, Revideo)** | TS generator-driven vector animation; editor-centric | **NOT NOW.** Core dormant since 3.17.2 (Dec 2024) `[X]`; no headless render in core `[X]`; Revideo (MIT) adds headless+parallel `[X]` but ships telemetry-on `[X]`. Elegant yield-style choreography — **borrow the idea** (step scripts compiled into our spec) rather than the platform. |
| **anatomy kit (iso-kit/lathe/tube)** `[V]` | Isometric mechanism figures w/ audit tooling | **ADOPT as a scene engine (technical/mechanical family).** Its depth-sort + "record true shape → settle → audit" discipline upgrades our rig QC. |
| **anidoodle engine (canvas-core + mechanismKit + three-core)** `[V]` | Deterministic paint pipeline, style adapters, 3D mechanisms, SFX | **ADOPT as a scene engine (painterly/hand-drawn family)** after provisioning + audit. Determinism gates = QC-ready. |
| **cinematic Skia engine** `[V]` | Documentary board + continuous camera | **ADOPT as the history/long-form scene engine** (after skia-python install). Its "one camera over one world" solves scene-to-scene continuity (brief §3B) natively. |
| **Three.js (in Chrome headless, SwiftShader)** | CPU WebGL | **USE SELECTIVELY** (≤10%): short toon/flat-shaded segments, mechanical turntables, cutaways. Estimate `[E]`: SwiftShader ≈ 5–20× slower than GPU → budget ~1–4 s/frame at 1080p with simple materials; fine for 3–6 s segments, wrong for minutes. (anatomy's WebGL FX layers already run this way.) |
| **Blender (CPU)** | Cycles renders headless **geometry-only** fine; **Grease Pencil/Workbench/EEVEE all require OpenGL** → headless no-GPU fails without MESA software-GL `[X]` (blender devtalk/T75952); a Nov-2026 third-party eval found scripted GP output visually flat/faceted `[X]` | **OPTIONAL OFFLINE BAKER only** (Cycles CPU + toon shaders for geometry cutaways). ~300 MB portable install; defer until a demo demands it. GP = not viable on this hardware. |
| **Synfig / Godot / OpenToonz** | Free 2D engines w/ headless-ish render paths | **NOT RECOMMENDED** now: GUI-anchored authoring, weak fit for code/spec-driven pipelines, new runtime sprawl. Their *ideas* (bones, morph layers) are implementable in our Kernel at less cost. `[E]` |
| **Spine/pixi-spine, Rive, Lottie** | Skeletal runtimes | **NOT NOW:** authoring requires GUI tools (Rive editor, AE/Spine) we can't operate; we implement the *rig math* ourselves in TS. `[E]` |
| **GSAP / Theatre.js** | Timeline/curve libraries | **MINOR BORROW:** easing/curve vocabulary only; Remotion's frame model remains the clock. |
| **skia-python (via cinematic engine)** | CPU 2D raster w/ rich text/shader | **ADOPT** with cinematic engine. Note its documented CPU gotchas (shader-under-rotation 70× slow) `[X-from-source]`. |
| **Node canvas / p5.js** | JS 2D | Coverable by our Canvas2D baking inside Remotion or the python baker; skip extra deps. `[E]` |

**One-line answers to brief §13.6/§13.7/§13.8:** most practical **2D engine = Remotion + Motion Kernel (our own rig/physics layer), with anidoodle/anatomy as specialized renderers**; most practical **2.5D engine = Remotion projection-camera + CSS3D/matrix3d geometry, with the cinematic Skia board for documentary environments**; **3D = Three.js short segments (SwiftShader) + optional Cycles-CPU bake; GPU not required for the target mix** (see Part 8).

## 3.4 Image generation → animation-ready artwork (brief §6)

The generator's unit changes from *composition* to *part*. Pipeline `[P]`:

1. **Generate for decomposition:** parts/props on plain cream backgrounds (keyable), consistent register anchors in every prompt ("Victorian engraved plate, warm ivory, isolated object, no text"), masks requested as companion shots (same prompt + "flat silhouette shading"). Content-filter lesson stands: rephrase to naturalist-plate register.
2. **Key & segment:** proven white-key/flood-fill alpha (PIL); cv2 GrabCut/contours for part separation; `sprite-bake` extended to *multi-part* bakes (each part = own alpha + anchor point + bbox).
3. **Vectorize for rigging** `[P-new]`: cv2 contour extraction → SVG path groups (approxPolyDP → smooth curves). Vector parts accept **deformation and pivot rigs** that raster layers cannot (gear teeth that mesh, leaves that bend). Quality note: vectorize structure, then re-fill with generated *texture crops* (engraving hatching from generated plates) to keep the hand-made look.
4. **Part registry** (new, `assets/parts/` + manifest): id, anchor, pivot, licence, style tag, deformation class (rigid/hinge/soft), matching texture refs. Registered parts are reused across scenes = consistency + speed.
5. **Programmatic art for the small stuff** (saves image-gen budget and solves consistency): paper textures (numpy multi-octave noise + fiber streaks — proven class of approach), torn edges, tape, ink hatching (SVG patterns), watercolour wash blobs (layered radial gradients + turbulence), stamps, rules/frames. Generated images stay reserved for *hero subjects*.
6. **Inpaint/repair** (cv2.inpaint) for occluded regions revealed by motion (behind a lifted page, an opened cover).
7. **Asset bible per reel:** 3–5 style-reference frames (existing law) + the part registry = the anchors every generation round reuses.

---

# PART 4 — PROPOSED ANIMATION ARCHITECTURE

## 4.1 System overview

```
┌─ ASSET FOUNDRY (python) ─────────────────────────────────────────┐
│ generate_image (parts/plates/masks/refs) → key & segment (PIL/cv2)│
│ → vectorize (cv2→SVG) → part registry → programmatic textures    │
└──────────────────────────┬───────────────────────────────────────┘
                           ▼
┌─ MOTION KERNEL (TypeScript, on Remotion) [P] ────────────────────┐
│ RIGS      hinge/pivot · gear/crank/cam · 2-bone IK · path-follow │
│ DYNAMICS  verlet cloth/paper · springs · particles · pendulums   │
│ DEFORM    strip-mesh page-curl · bend/twist · squash/stretch     │
│           corner-pin (homography) morphs                         │
│ CAMERA    projection camera (pinhole over depth-correct layers)  │
│ SPEC      motion-spec v3: physical elements + ANIMATION-CLASS    │
│           tags + budget governor (articulation/particles per beat)│
└───┬──────────┬──────────┬──────────┬──────────┬──────────────────┘
    ▼          ▼          ▼          ▼          ▼
 SCENE ENGINES — chosen per scene family (multi-engine, one spec language)
 [A] Remotion "animo" scenes ......... 2D/2.5D workhorse (target 50–55%)
 [B] Mechanism figures (anatomy kit / anidoodle mechanismKit) ... machines
 [C] Python frame-bake (numpy/PIL) ... phenomena, heavy deform, textures
 [D] Documentary board (cinematic Skia) .... history/long-form 2.5D worlds
 [E] Three.js short segments (SwiftShader) .................. selective 3D
    ▼
┌─ ASSEMBLY (existing) ────────────────────────────────────────────┐
│ reelforge/ffmpeg: concat → grade (sat+vignette+unsharp+grain)    │
│ → VO mux law → foley synth (anidoodle/cinematic SFX modules)     │
└──────────────────────────┬───────────────────────────────────────┘
                           ▼
┌─ QC GATE (extended) ─────────────────────────────────────────────┐
│ build_check (existing) + motion-glitch taxonomy (stick-scene)    │
│ + geometry audit (anatomy discipline) + DISTRIBUTION VALIDATOR   │
│ (50-55/25-35/≤10 per video from beat metadata) + style QC        │
└──────────────────────────────────────────────────────────────────┘
```

## 4.2 The Motion Kernel — the 12 primitives that unlock brief §3
Everything below is implementable in TS/Canvas/SVG/CSS3D on our box `[P]`:
1. **Pivot/hinge rig** — parts rotate around registered anchors (cover on spine, needle on dial, lever on fulcrum).
2. **Gear train** — involute-ish teeth generated parametrically; rotation coupled by tooth ratio + phase; chains/belts as staggered link paths. (anatomy's lathe/tube + arcade-cabinet coin physics prove the craft pattern `[V]`.)
3. **Crank-slider / linkage** — pistons, valves, pumps (closed-form trig, no solver).
4. **2-bone IK** — robotic arms, legs-on-mechanisms, lamp heads.
5. **Path motion + follow-orientation** — particles on rails, smoke along a curl.
6. **Springs & exponential follow** — proven motion law ("calm eased motion") becomes a primitive.
7. **Verlet cloth/paper** — 2D particle-mesh with distance constraints: flags, wrapping paper, crumple, hanging cloth. CPU-cheap (tens of nodes).
8. **Strip-mesh deform (the page-curl engine)** — a page = N vertical strips; cylindrical bend solved per-frame in math; each strip drawn as a quad with Lambert-ish shading + soft contact shadow. No GPU needed; this is how page-flips are done in serious 2D engines.
9. **Corner-pin / homography morph** — CSS `matrix3d` 4-point perspective: the page-fills-screen→flattens-to-illustration move (brief §4, step 9–10). Risk `[E]`: naive homography lerping warps mid-way → use two-phase (approach + flatten) with eased corner paths.
10. **Projection camera** — true pinhole model over depth layers: scale/offset from `f/(f+z−camZ(t))`, with per-layer occlusion masks. This upgrades linear parallax into brief §3B's "camera moves through an environment".
11. **Particle systems** — dust motes, bubbles, rain, embers, ink specks (Canvas2D; budgeted counts).
12. **Liquids/phenomena as layered approximations** — water = 2–3 sine-noise contour layers + caustic overlay; heat = displacement strips; flame = procedural noise billboards. Python-baked when heavy (engine [C]).

## 4.3 The four scene engines and when to use which
| Engine | Use when | Why |
|---|---|---|
| **[A] Remotion animo** | default for Shorts scenes: rigs + typography + VO-paced staging | one runtime, our QC/fonts/laws already live here |
| **[B] Mechanism figures** | a machine *is* the explanation (valves, engines, locks, instruments) | anatomy/anidoodle already solved depth-sort + part truth + explode |
| **[C] Python frame-bake** | deform/phenomena-heavy shots, texture animation, anything that fights the browser | zero browser RAM; numpy/PIL frames → ffmpeg; escapes the 1.98 GB ceiling per process |
| **[D] Documentary board** | history/archival worlds: one continuous camera over maps, documents, photos (WW1!) | cinematic engine = built for exactly this; our Victorian register plugs into its board/finish system |

Multi-engine, **one spec language** (motion-spec v3) so reelforge stays the assembler regardless of which engine rendered a beat.

## 4.4 Spec language v3 `[P]`
Extend the proven build-spec JSON with: `class: "2d-anim" | "scene25d" | "3d-sel" | "support"` (feeds the distribution validator) · `rigs[]` (hinge/gear/ik/path with part ids) · `dynamics[]` (verlet/springs/particles with budgets) · `deform[]` (curl/bend/homography) · `camera: projection|dolly|orbit` · `budget: {articulations, particles, strips}`. `spec-tool.mjs` validates 0-error + **budget governor** (a beat that exceeds its articulation/particle budget fails the gate → scene redesign, not bigger hardware).

## 4.5 Style system — identity core + register swatches (answers brief §5)
- **Frozen identity core:** palette (PAPER #F5EAD4 / INK #302B26 / RED #AD4032 emphasis-only / SAGE #566C5B), paper texture family, engraved-ink + dimensional watercolour rendering hand, editorial typography, captions law, torn/scrapbook dressing. `[V: ART-STYLE.md]`
- **Register swatches (new, per scene family):** *Atlas Plate* (default science) · *Field-Journal Note* (pencil + margin notes) · *Blueprint Derivation* (maths/logic — borrowed from huashu t1/t3 grammar with our palette) · *Archival Wall* (history — cinematic engine's wall/slate finish, sepia-graded) · *Sepia Photo-Etching* (real-photo subjects). Each swatch = a constrained variant of the core (same palette authority, paper family and type), so nothing can drift into "AI slop" registers. This is how "don't force every subject into one treatment" is satisfied **without** breaking channel identity.
- **Mascot/character:** removed from direction (your §2); nothing character-dependent enters the rig library.

## 4.6 Assembly & audio (preserved laws)
VO untouched (never loudnorm) `[law]`; word-timed cue grid (anidoodle/lemo both do word-timed hits — pattern aligns `[V]`); procedural foley modules from anidoodle SFX + cinematic `build_sfx.py` (synth, license-free) at whisper level; grade recipe unchanged (proven blur cure).

---

# PART 5 — COMPUTE ARCHITECTURE

## 5.1 Workload taxonomy (what runs where) `[P]`
| Workload | Shape | Where |
|---|---|---|
| Dev, preview stills, QC frames, asset foundry | interactive, small | **Local (Arena)** |
| Scene render (10–60 s animated scene) | one CPU-bound job, 0.5–2 GB peak | Local OR any worker |
| Long-form (15–25 min) | ~20–40 scene jobs + assembly | **Workers parallelize scenes**; assembly local |
| Batch regeneration / style A/B tests | many small jobs | Workers |
| Heavy deform bake > 2 GB working set | split into passes first (below); else | rented bigger box (paid, rare) |
| 3D segments | slow-but-small CPU jobs | Local or worker (same speed class) |

## 5.2 The three principles that fit big scenes into small machines
1. **Frame purity** (Remotion's core property `[X]`): any frame renders independently → scenes shard with `--frames=a-b` across N workers with zero coordination. We already proved segmented rendering locally (3 segments → concat, absolute paths `[V]`).
2. **Multi-pass rendering** `[P]` (the answer to "4×2 GB ≠ 1×6 GB"): render a scene as passes (background / mid-ground / mechanism / foreground / grade) each ≤1.2 GB peak, composite with ffmpeg overlay/blend. Memory scales with *one layer*, not the scene. This removes most "needs 6 GB" cases without bigger hardware.
3. **Budget governor + engine routing**: if a scene can't fit even as passes, it's designed wrong for our tier — route heavy deform to the Python baker or simplify geometry. Explicit, spec-enforced, not heroic.

## 5.3 Railway workers — when and how (answers brief §10)
- **Verdict: worthwhile, but as Scene-Farm v1 — built AFTER PoC profiling (Stage 5), not before.** PoC data (render times, RAM traces) decides. The fleet design already exists (`productions/compute-manager/STRUCTURE.md`, incl. §8.0 secret-flow law): manager on one Free workspace, ephemeral 2 vCPU/2 GB sandbox workers (10 concurrent/account `[X: docs]`), job-scoped bearer tokens, artifacts via Drive/bucket, per-job budget caps. Capacity math unchanged: ≈54 sandbox-h/mo across 3 accounts ≈ hundreds of Shorts `[E/P]`.
- **What distributes trivially:** scene shards, frame batches, QC scans, asset processing. **What does not:** anything needing >2 GB in one process (use multi-pass), and long single scenes that can't shard (make them shardable — spec-level scene splitting is a design rule).
- **What needs a larger single machine instead:** only scenes that fail multi-pass decomposition (expected: rare). For those: a few dollars of paid sandbox/VM time or a rented GPU box is the honest fallback — do not redesign the farm for it.
- **GPU on Railway: none exists on Free `[X: docs]`** — and per Part 8, the target mix does not need one.

## 5.4 Constraints we design around (observed, not theoretical)
Turn-scoped processes (the #1 local pain — remote workers permanently fix this) `[V]` · JuiceFS latency (stage in /tmp) `[M]` · Chrome cold-start timeout on network fs (warm cache + worker-local disk) `[M]` · 100 MB upload cap (chunk/zip) `[V]` · workspace 128 MB snapshot diet `[V]` · 10 images/turn gen cap (foundry runs across turns; registry prevents rework) `[V]`.

---

# PART 6 — ANIMATION DEMONSTRATION PLAN (brief §12)

Five demos = five risk retirements. Each is a *scene*, rendered at 1080×1920 (or 1080×1920 crop of 16:9 for board-style), ≥8 s, with the specified genuine animation, instrumented (render time, peak RAM, CPU, asset-prep hours, reusable components extracted).

| # | Demo | Genuine animation required | Engine | Retires which risk | Success criteria |
|---|---|---|---|---|---|
| **D1** | **Antique book** (the reference scene, full 11-step choreography) | cover hinging on spine; page strip-mesh curl/turn w/ shadow; camera approach + follow + flatten-to-illustration (homography) | [A] + Kernel (hinge, curl, projection cam, corner-pin) | the entire 2.5D physical-scene claim | continuous scene, no crossfades; believable page timing (soft-in/out, 0.5–0.9 s/turn `[E]`); flatten lands pixel-sharp; RAM < 1.2 GB; render ≤ 3× realtime |
| **D2** | **Mechanism**: e.g. steam-engine indicator / gramophone / valve gear | gears meshing (tooth-phase coupled), piston on crank, governor spinning, needle on dial | [B] anatomy-style iso figure + Kernel gear/crank | mechanical interaction + part truth | every part's motion physically coupled (no independent spins); audit-clean depth order; ≥15 animated parts |
| **D3** | **Phenomenon**: e.g. rain on glass→wrinkly-finger OR convection cell OR ink-in-water | continuous fluid-ish motion, particles, cause→effect chain | [C] python bake + [A] compositing | non-rigid phenomena without GPU | 60 s of motion with zero frozen runs (MOTION.md metric `[V]`); organic motion reads (no loops visible) |
| **D4** | **Spatial environment**: e.g. Victorian study / trench map crossing | camera *through* an environment with occlusion, depth, dressed world | [D] board engine (or [A] projection cam) + register swatch | documentary 2.5D scenes (the 25–35% bucket) | perspective-correct camera; occlusion visible; items per board ≥ 20; continuous ≥ 20 s |
| **D5** | **Scene→illustration transition** (book→full-screen scientific illustration→animated diagram) | physical scene transforms into the explanation itself | [A] homography + Kernel | the "animated documentary" continuity promise | transition is motivated & continuous; illustration then animates (D1's last 2 steps + a D2-style inset) |

**Demo evaluation sheet (per demo):** visual quality · movement quality · physical believability · temporal continuity · style consistency · render time `[M]` · peak RAM `[M]` · asset-prep complexity (hours) · reusable components extracted (counted into the registry) · verdict on "would ship in a Short".

---

# PART 7 — IMPLEMENTATION ROADMAP

| Stage | Content | Depends on | Success criteria (gate) | Rough effort `[E]` |
|---|---|---|---|---|
| **0 — Decision** | This proposal reviewed; scope/demos/registers approved | — | your approval; open questions closed (Part 9.3) | — |
| **1 — Kernel + Foundry MVP** | Motion Kernel primitives 1,2,6,8,9,10 (hinge, gear, spring, strip-curl, homography, projection cam); foundry v1 (part-gen, key, vectorize, registry); spec v3 skeleton + class tags | Stage 0 | **D1 book demo** passes §6 criteria; 3+ registry parts reusable | 1–2 wk |
| **2 — Mechanisms & phenomena** | Kernel 3,4,7,11,12; anatomy extraction (iso/lathe/tube/audit); python bake harness; foley module | Stage 1 | **D2 + D3** pass; mech-kit ≥10 components; motion-glitch QC integrated | 1–2 wk |
| **3 — Documentary engine + registers** | cinematic engine provisioned (skia-python) + Victorian register swatch; board-world building; register system documented in ART-STYLE addendum | Stage 1 (parallel w/ 2) | **D4 + D5** pass; register spec signed off | 1–2 wk |
| **4 — Production integration** | reelforge physical beats; build_check distribution validator + budget governor; template reel produced IN the new system (full Short, user topic + VO); QC pack | Stages 1–3 | one full Short at target distribution (50–55/25–35/≤10), all gates green, user-approved as publishable | 1–2 wk |
| **5 — Compute farm (conditional)** | Compute Manager build ONLY if Stage 4 profiling shows need (long-form plan or iteration load); worker smoke tests; sharder | Stage 4 data + your go | one scene rendered on a worker end-to-end; cost ≤ $0.05/Short `[E]` | ~1 wk |
| **6 — Long-form engine** | WW1 pilot in the new system (board engine + mechanisms + maps); chapter/curiosity-loop structure (existing briefs) | Stages 3–5 | 8:30–9:00 pilot assembled | 2–4 wk |

Parallel track throughout: Claude lane = motion-spec reviews + animation criticism (per role division); second Claude = independent demo review; user = VO + approvals. Skills provisioning (anidoodle npm i, skia-python) happens **inside Stage 1/3 with your explicit approval** and third-party code audit.

---

# PART 8 — HONEST FEASIBILITY ASSESSMENT

**Will work (high confidence):**
- The 2D/2.5D target (≈80% of runtime) on current hardware: rig math, strip-mesh curl, homography, projection camera, verlet, particles are all CPU-light and proven-class techniques. Remotion renders we've already measured (5.4 fps `[M]`) will slow to an estimated 2–4 fps `[E]` with Kernel scenes — still ~25–45 min per finished minute, shardable.
- The book demo (D1) at genuinely good quality — it is a geometry/shading problem, not a compute problem.
- Mechanisms at anatomy's quality bar — the hard part is part design (craft), not technology.
- Distribution discipline via spec tags + validator.

**Difficult but tractable (medium confidence):**
- *Believable* soft-body/cloth/liquid — verlet + layered approximations get to "convincing illustration", not simulation grade. Expect iteration on D3. `[E]`
- Style consistency of rigged parts from generated art — solved by registry + anchors + programmatic textures, but expect 2–3 rounds per new asset family. `[E]`
- Page-curl *shading* quality (the difference between "clever" and "beautiful") — this is where craft time concentrates.
- Long-form wall composition (D4) discipline — the cinematic engine's rules help, but our first board worlds will need curation.

**Uncertain (needs the demos to decide):**
- Anidoodle engine's painterly look under *our* style laws (adapters exist — adaptScrapbook `[V]` — but never run here). `[E]`
- SwiftShader 3D segment cost (est. 1–4 s/frame `[E]` — measure in Stage 2/3).
- Whether Skia CPU performance suits 1080×1920 portrait boards at our density (their engine is measured at 4K landscape `[V]` — promising, unproven portrait).

**Not worth pursuing (recommendation):**
- Photoreal or Eevee-class 3D on this hardware (GPU path; also wrong for the identity).
- Blender Grease Pencil as a pipeline stage (OpenGL-bound headless `[X]`; scripted look judged weak `[X]`).
- Motion Canvas adoption (dormant core `[X]`); Rive/Lottie/Spine (GUI authoring).
- Replacing Remotion/reelforge (no demonstrated advantage — brief rule respected).
- Any always-on local worker model (turn-scoped processes `[V]`).

**What needs paid compute or GPU (answers brief §12):** only (a) GPU-rendered 3D if the 3D share grows beyond ~10% or demands photoreal — explicitly not our target; (b) rare scenes that fail multi-pass decomposition (rent briefly); (c) burst capacity beyond 3 free workspaces for long-form crunch (optional, dollars per month `[E]`).

---

# PART 9 — INDEPENDENT RECOMMENDATIONS

## 9.1 Ideas not previously on the table (my own, from this analysis)
1. **Python frame-bake as a first-class scene engine [C].** Nothing in our history treats the browser-less path as an engine. It sidesteps the RAM ceiling entirely and is ideal for phenomena/deform. Cheap to build (we already bake sprites/sub-anims).
2. **Raster→vector rigging:** auto-vectorize generated art (cv2 contours→SVG), then rig the *paths*. Generated art becomes articulable (bends, meshing teeth) instead of sliding as a plate. The texture stays hand-made (fill vectors with generated texture crops).
3. **Multi-pass layered rendering + ffmpeg compositing** as the structural answer to memory limits — "4 workers ≠ 6 GB" becomes irrelevant for ~all scenes.
4. **Budget governor in the spec tool** (articulations/particles/strips per beat, enforced at gate): turns "can we render it?" into a design-time constraint. Prevents both over-ambition and hardware excuses.
5. **Animation-class distribution validator** (50–55/25–35/≤10 measured per video from beat metadata): your target mix becomes a *checked gate*, not a hope.
6. **Register-swatches on a frozen identity core** (Part 4.5): solves "not every subject in one treatment" without reopening style drift — and neatly settles the pending style-change direction: *keep the identity, animate it, add registers.*
7. **Anatomy's geometry-audit discipline ported into our QC** (clearance, depth-order, line-ends, "no stand-in shapes") — for mechanisms this catches the visual bugs our stills-QC can't.
8. **Synthesized foley as a system** (anidoodle SFX physics/typing + cinematic cue-list SFX): license-free, word-timed, consistent across videos.
9. **Spec-level scene splitting** so long continuous scenes are *born* shardable (worker-ready by construction).
10. **Use Remotion's frame purity as the Compute Manager contract** (frames as the job unit, not videos) — the farm becomes trivial; upgrade Remotion along the way (license stays free at our size `[X]`).

## 9.2 What I deliberately did NOT recommend (per your rules)
No replacement of working systems · no 3D-first thinking · no character animation · no complexity for its own sake · no "AI slideshow+" proposals · no installs/deploys performed.

## 9.3 Decisions we need from you (to close Stage 0)
1. **Approve the demo slate** (D1 book first — it is the riskiest claim and the identity statement).
2. **Approve provisioning** when reached: `npm i` in anidoodle engine + `pip install skia-python` (both third-party: audit first) — now, or gated behind D1 success?
3. **Confirm the identity-core + register-swatches direction** (this supersedes the earlier style-change question: *major look stays, physics moves in*).
4. **Railway timing:** build the farm at Stage 5 conditioned on profiling (my recommendation) vs. immediately.
5. **Sequencing:** Shorts-first with the new system (my recommendation — fastest feedback) vs. WW1 long-form first.

---

## APPENDIX A — Your 14 questions → where answered
| §13 question | Part |
|---|---|
| 1 final system shape | 4.1 diagram |
| 2 preserve which components | 3.2 |
| 3 exploit which skills | 3.1 verdicts |
| 4 new tech to investigate | 3.3 |
| 5 capabilities to develop | 4.2 (12 primitives) |
| 6 practical 2D engine | 3.3 + 4.3 [A]/[B] |
| 7 practical 2.5D engine | 4.3 [A]+[D] |
| 8 selective 3D | 3.3 (Three.js/Cycles-CPU), 8 |
| 9 image-gen → animation system | 3.4 |
| 10 Railway incorporation | 5.3 |
| 11 possible with current resources | 8 (will-work list), 6 (demos) |
| 12 needs paid compute/GPU | 8 (paid list) |
| 13 first proof-of-concept | 6 (D1), 7 (Stage 1) |
| 14 PoC → reusable system | 7 (Stages 1–6) |

## APPENDIX B — External sources (evaluated 2026-12-14)
- [1] [Remotion vs Motion Canvas — metavert.io](https://metavert.io/compare/remotion-vs-motion-canvas) · [2] [snapcn comparison](https://snapcn.dev/remotion-vs-motion-canvas) · [3] [devmotion comparison](https://devmotion.app/blog/remotion-vs-motion-canvas) · [4] [metavert Motion Canvas](https://metavert.io/motion-canvas) · [5] [snapcn Remotion vs Revideo](https://snapcn.dev/remotion-vs-revideo) — framework landscape, licensing (Remotion free ≤3 people), Motion Canvas dormancy, Revideo/Canvas Commons forks.
- [6] [Blender devtalk: GP headless requires OpenGL](https://devtalk.blender.org/t/rendering-grease-pencil-objects-on-headless-no-gpu-render-farm-machines-in-blender-2-8/10194) · [7] [Blender issue #75952](https://projects.blender.org/blender/blender/issues/75952) · [8] [Blender 5.3 CLI render manual](https://docs.blender.org/manual/en/latest/advanced/command_line/render.html) · [9] [third-party GP eval (Nov 2026)](https://github.com/RijulBhardwaj/engineering-operating-system/pull/49) — 3D feasibility verdicts.
- Skill-repo facts: verified from local source (Part 3.1); Railway limits: from TECH-CONTEXT-REPORT §7 (docs.railway.com).

*End of proposal. Nothing was implemented, installed, deployed, or modified in producing it.*
