# EXTERNAL RESOURCE EVALUATION REGISTER (permanent)

_Audit date: 2026-12-14 (Session-003 D1 kickoff). Rule: public ≠ open source; every entry records licence + maintenance + inspection status + decision. Adding a candidate does NOT authorize installation. Columns: # · Source · What it does · Why us · Licence/commercial · Maintenance · Dependencies · Env fit · Limits · Inspection · Decision._

## A. Official AI-agent skills

**A1. Remotion Skills** — https://github.com/remotion-dev/remotion/tree/main/packages/skills
Official Remotion agent skills (code generation, composition construction, rendering, project validation). Relevant to kit authoring + validation workflows. Licence: Remotion repo licence (remotion licence — free ≤3 company size; NOT permissive OSS for larger use; our studio = 1-person → free tier applies, but note the trigger terms). Maintenance: active (Remotion 4.x, frequent releases). Deps: Node 18+, Remotion project. Env fit: HIGH (our stack). Inspected: repo path documented this audit; skill files not yet read → **Benchmark/adopt-on-use**: install into D1 dev only when authoring help needed; never into stable pipeline unprompted. **Status: BENCHMARK.**

**A2. GSAP Skills** — https://github.com/greensock/gsap-skills — _licence VERIFIED 2026-12-14 (gsap.com/community/standard-license, effective 2025-04-30, last modified 2025-05-30): proprietary "Standard No-Charge GSAP License" — NOT open source. All ex-Club plugins (SplitText, MorphSVG, DrawSVG, MotionPath…) free incl. commercial use. Prohibited: use in visual no-code animation builders competing with Webflow; reverse engineering for competitors; removing branding. AI-generated GSAP code explicitly permitted. Webflow may amend terms unilaterally. Status unchanged: REFERENCE ONLY — any future adoption requires a written decision + fresh terms review._
Agent skills for GSAP timelines, SVG animation, MorphSVG, MotionPath, choreography. GSAP itself: since Webflow acquisition (Oct 2024) all plugins free incl. former Club plugins — BUT licence = GSAP Standard ("no charge" terms, **not OSI-open-source**; trademark rules; no redistribution-as-library in competing products). Must verify current text (grep LICENSE in repo — pending). For us: orchestration layer candidate (timeline authoring), NOT a renderer (canvas scene = our kernel). MorphSVG/MotionPath could later serve diagram motion. Env fit: MEDIUM (web DOM/timeline; our output is frame-pure canvas — GSAP would be a dev-side choreography tool only). Inspected: documented; licence text fetch pending → **Status: REFERENCE ONLY** (revisit if diagram-motion workload appears; licence review mandatory before any adoption).

**A3. PixiJS Skills** — https://github.com/pixijs/pixijs-skills
Agent skills for PixiJS scene/mesh/sprite work. Pairs with B4. Maintenance: follows PixiJS v8. Licence: MIT (repo). Env fit: MEDIUM (needs WebGL; headless = software GL). **Status: BENCHMARK** (with Experiment B).

## B. Animation & deformation engines

**B4. PixiJS** — https://github.com/pixijs/pixijs — **MIT** (commercial OK).
WebGL/WebGPU 2D renderer. Relevant: MeshSimple (custom vertex buffers), MeshPlane (image mesh w/ perspective subdivision), PerspectiveMesh (in pixi-projection? verify), texture-based deformed quads. Why us: Experiment B candidate for textured page deformation; could power a future canvas replacement. Deps: browser/WebGL context (headless via software GL possible; CPU fallback absent). Limits: WebGL requirement in our headless pipeline; determinism = WebGL raster is implementation-defined across GPUs (same-binary same-machine OK). Maintenance: very active (v8.x). Env fit: MEDIUM (Remotion renders in headless Chrome w/ SwiftShader — workable but slower). Inspection plan: MeshPlane source + vertex math benchmark (Exp B). **Status: BENCHMARK.**

**B5. Rapier** — https://github.com/dimforge/rapier — **Apache-2.0** (commercial OK, patent grant).
2D/3D physics (rigid + joints; soft-body NOT native — via rapier's node/rope or external). Why us: mechanisms (cranks/gears — DEFERRED by ADR-0016 until a D1-expressed need). User order: "Rapier belongs in later … unless D1 demonstrates a specific requirement" → D1 needs none. **Status: DEFER.**

**B6. StPageFlip** — https://github.com/Nodlik/StPageFlip — **MIT**.
HTML/Canvas book page-flip (2-triangle fold w/ CSS transforms + gradients). Why us: Experiment C reference/benchmark for page-folding UX; its deformation model = rigid fold (NOT continuous curl) → our strip-mesh curl is strictly richer; still useful for timing/UX comparison + API ideas. Maintenance: low activity (stable, small). Deps: none (vanilla). Env fit: HIGH for reference (TS/JS). **Status: REFERENCE ONLY** (+ Exp C benchmark).

**B7. Manim Community** — https://github.com/ManimCommunity/manim — **MIT**.
Math diagram animation (Python; Cairo/ffmpeg). Why us: scientific-explanation scenes (diagrams/derivations) — complementary to our Remotion scene engine; NOT for book/deformation. Deps: Python 3.11+, Cairo, ffmpeg, LaTeX optional. Env fit: MEDIUM (CPU render fine; adds Python stack to production env → keep isolated). Maintenance: active. **Status: DEFER** (candidate for diagram-show pipeline; needs own bake/test run before adoption).

**B8. Motion Canvas** — https://github.com/motion-canvas/motion-canvas — **MIT**.
TypeScript canvas animation + VO sync. Previously evaluated (Session-002 landscape): core dormant (~2y), ecosystem forking (Revideo MIT w/ telemetry). Why us: would duplicate Remotion's role. **Status: REJECT** (redundant with locked stack; no unique capability for D1).

## C. Specialist tools

**C9. OpenToonz** — https://github.com/opentoonz/opentoonz — BSD-3 (core) BUT bundles third-party (GPL/LGPL parts incl. some TIFF/scan libs — audit needed per component).
Traditional 2D animation (raster, bones, effects). Why us: optional raster-animation workflow (e.g. hand-drawn effects). Limits: GUI app; headless pipeline awkward; licence thicket. **Status: DEFER** (component-licence audit required before any use).

**C10. Rive** — https://github.com/rive-app/rive — runtime **MIT**; **editor = proprietary SaaS with its own terms**.
State-machine vector animation runtime. Why us: interactive/UI vector motion; .riv assets require the closed editor → asset pipeline lock-in. Our frame-pure deterministic pipeline dislikes authoring-format lock-in. **Status: REJECT** (runtime OSS but content creation path is closed/proprietary — contradicts source-custody doctrine).

## D. Public-domain visual resources

**D11. Met Open Access** — https://www.metmuseum.org/hubs/open-access — **CC0** (per-object verified via API `isPublicDomain`).
Why us: historical objects (books, instruments, engravings) as reference/artwork for documentary scenes. API free, no key for search. Limits: image rights = CC0 only for flagged objects; must record object ID + rights field per asset (custody rule). Env fit: HIGH (stills). **Status: ADOPT** (asset source; every asset recorded in EXTERNAL-INPUTS + per-item rights).

**D12. Smithsonian Open Access** — https://www.si.edu/openaccess — **CC0** (2D/3D via Smithsonian Open Access API; per-item rights check mandatory).
Why us: natural-history/scientific specimens, historical photos. 3D models (glTF) available = future Asset Foundry input. **Status: ADOPT** (same per-item custody rule).

## Open-ended discovery (live list — quality over quantity)
| # | Source | What | Why us | Licence | Maintenance | Deps | Env fit | Limits | Inspection | Decision |
|---|--------|------|--------|---------|-------------|------|---------|--------|------------|----------|
| X1 | github.com/benhonda/openpageflip | Maintained successor to StPageFlip/react-pageflip; DOM page-fold with FlipCalculation geometry + pixel-parity tests vs StPageFlip | Fold-geometry benchmark + API ideas for D1 page timing | MIT | active (v0.7.0, release 2026-09-23; pre-1.0) | none (vanilla TS) | HIGH (TS/JS) | DOM renderer only — canvas/WebGL explicitly out of 1.0 scope; cannot do continuous curl | source/issue-SPEC inspected | BENCHMARK |
| X2 | github.com/oguzhanT/turngl | WebGL (Three.js) PDF flipbook; subdivided plane + cylindrical vertex curl (LEAD factor, 32 segments) | Cross-checks D1's cylindrical-strip curl parameterisation | MIT | recent (2026) | three + PDF.js (CDN) | MEDIUM (WebGL headless = swiftshader) | PDF pipeline coupled; vertex-shader curl on GPU = non-portable determinism | README+API inspected | REFERENCE |
| X3 | github.com/xissburg/XBPageCurl | iOS OpenGL ES vertex-shader cylinder curl (position/axis/radius params) | THE canonical cylinder-curl model (iBooks-class) | MIT | dormant (Obj-C, last ~2021) | OpenGL ES 2 | LOW (iOS) | platform-bound; dormant | README+design inspected | REFERENCE |
| X4 | github.com/hdn-james/react-flipbook | Three.js/WebGL flipbook component (v1.1.12, 2025-12) | WebGL page-flip comparison point | MIT | maintained | three, WebGL | MEDIUM | WebGL determinism concern as X2 | package metadata + release inspected | REFERENCE |
| X5 | github.com/tuunanet/tuxbooks issue #292 | Engineering research: optimal 3D page-curl algorithm for book mode | Validates D1 approach: parametric cylindrical curl > mass-spring for reader transitions; stable bounded params; clamp radius | (issue text; repo Apache-2.0 per repo) | 2026-10 | n/a (method) | HIGH | guidance, not code | full issue text inspected | METHOD REFERENCE (adopted principles) |
| X6 | github.com/sivakanagapriyanv2145/3D-BOOK-READ | Three.js subdivided-mesh page curl w/ canvas textures | — | NONE VISIBLE (public repo ≠ licensed; default all-rights-reserved) | student project | three | — | unlicensed = legally unusable | README inspected | REJECT (licence law) |

_Entries above were discovered during D1 research (2026-12-14) and connect directly to page-turn/deformation requirements. Do not inflate the list._

## H. Compute & hosting platforms (migration survey, 2026-12-14)

**H1. Hugging Face Spaces** — https://huggingface.co/docs/hub/en/spaces-overview — _verified 2026-12 (docs + trackers)._ Docker/Gradio compute hosting. CPU Basic = 2 vCPU / 16 GB RAM / 50 GB **ephemeral** disk; 48 h idle sleep with auto-wake; per-minute billing on paid hardware only; persistent-storage setting deprecated → **Storage Buckets** (S3-like volumes; 100 GB free / 1 TB PRO). **CRITICAL: creating Gradio/Docker Spaces on cpu-basic requires a paid plan (PRO $9/mo; HTTP 402 without)**; free accounts get Static Spaces + ≤2 ZeroGPU Gradio Spaces (5 GPU-min/day, account >30 days). Env secrets supported. **Status: ADOPTED FREE-ONLY (2026-12-14, ADR-0020)** — decision = Option B: ≤2 ZeroGPU Gradio Spaces (quota-aware wrapper in `infrastructure/hf/zero-gpu-space/`); Docker Spaces excluded (paid-only); portable Docker scaffold stays dormant in-repo.

**H2. Oracle Cloud Always Free** — https://docs.oracle.com/en-us/iaas/Content/FreeTier/ — _verified 2026-12._ Ampere A1 ARM VM allowance **halved 2026-06-15 to 2 OCPU/12 GB** (enforced 2026-08-18; PAYG-upgraded accounts reportedly keep 4/24); **no GPU in free tier**; 200 GB block + 20 GB object storage + 10 TB egress; idle-reclaim rules (7-day <20% CPU/net/mem); "Out of capacity" common for free accounts (PAYG workaround). **Status: DEFER** (capacity lottery + no GPU + ARM raster ≠ x86 determinism parity); surveyed, not adopted.

**H3. Google Colab / Kaggle Notebooks** — GPU notebooks (Colab T4 16 GB free quota; L4 ≈ $0.17/hr paid CU; Kaggle ≈ 30 GPU-hrs/week free). Browser-UI driven — agent use requires a Drive-mailbox bridge cell. **Status: ADOPTED GPU LANE (2026-12-14)** — Colab free + T4 (user runtime selected) via Drive-mailbox bridge `infrastructure/colab/colab_bridge.py` (zero-secret). Kaggle remains REFERENCE. GCP Cloud Run/e2-micro discussed and **excluded by ADR-0020** (requires billing account).

_GSAP entry (A2) remains REFERENCE ONLY with verified proprietary licence. Compute entries connect to the HF-migration requirement; do not inflate._

### H4. HF Space (studio workspace) — user-created 2026-12-15
`idk-who-iam/curiosity-motion-studio` (https://huggingface.co/spaces/idk-who-iam/curiosity-motion-studio) — **PRIVATE** Gradio/Space workspace created by the user. Status [Discovered/created-by-owner]; type + free-tier eligibility (Static vs ZeroGPU) UNVERIFIED; **nothing deployed yet** (candidate payload: `infrastructure/hf/zero-gpu-space/app.py`). Zero-spend rules apply (H1): no paid CPU/Docker Space, fail-closed quota. Deploy step needs the user's HF token/credentials decision — never assume.

---
## Addendum 2026-12-16 — permanent register protocol (owner master update §3.1; append-only)
**Stage vocabulary (use exactly):** DISCOVERED · SOURCE-INSPECTED · LICENCE-VERIFIED · SECURITY-REVIEWED · APPROVED · INSTALLED · INTEGRATED · RUNTIME-TESTED · PRODUCTION-VALIDATED · DEFERRED · REJECTED · PERMISSION-RESTRICTED. Older labels normalize as: BENCHMARK → DISCOVERED (or higher per evidence) · REFERENCE ONLY → DEFERRED · DEFER → DEFERRED · ADOPTED → keep + stage suffix. Never confuse stages. Success = new useful production capabilities, NOT repositories collected. Continuous discovery cycle: `docs/ANIMATION-LAB-CHARTER.md` §3 · skill utilisation: `docs/SKILL-UTILISATION-REGISTER.md` · asset foundry: `docs/ASSET-FOUNDRY-REGISTER.md`.

**New-entry template:** Name · source URL · repository owner · description · actual capabilities · intended studio use · licence · commercial-use restrictions · dependency requirements · release/maintenance signals · security assessment · runtime compatibility · CPU/RAM needs · integration complexity · actual tested status · final adoption decision.

**Corrections (append-only):** (a) A1 remotion-dev/skills — the skills package itself carries NO licence file; the earlier inference that the Remotion repo licence covers it is SUPERSEDED → **DEFERRED** (licence unverified) until verified at adoption time. (b) Verified-status notes: google-colab-cli 0.8.1 = RUNTIME-TESTED (C1–C4/C6/C7 PASS 2026-12-16, T4 ×4, artifact hash-checked) · ManimCE 0.22.1 = RUNTIME-TESTED (bench `d1349a6a` deterministic ×2) · PixiJS = DISCOVERED (A1 benchmark assigned to Claude 1) · GSAP = DEFERRED (Standard No-Charge licence terms) · Rapier = DEFERRED (ADR-0016).

**A2 addendum (2026-12-16) — STATUS CHANGE: ENGINE-USE SANCTIONED (owner order).** GSAP 3.13.0 is now an **in-project runtime dependency** of the hybrid engine (`production/kits/manim-science-kit/fusion/`), fetched kit-local into `fusion/vendor/gsap-pkg/` + webpack alias. Licence row: **proprietary / no-charge / NEVER redistributed** — `fusion/vendor/gsap-pkg/` is **git-ignored** (never pushed; fetch recipe in A4 report). No redistribution, no republishing, no standalone deliverable. Owner order: "gsap" sanctioned for engine use 2026-12-16. Original A2 terms/timeline above preserved (append-only).

## E. Extended-animation evaluation candidates (owner directive 2026-12-16 — `docs/EXTENDED-ANIMATION-TOOLKIT-DIRECTIVE.md`)
All entries DISCOVERED 2026-12-16 (register vocabulary; TESTED requires a measured demo per Part 6). Evaluation ≠ production approval.

**E1. HyperFrames** — https://github.com/heygen-com/hyperframes — Apache-2.0. Agent-oriented HTML-to-video (CLI/core/renderer/producer/studio/player; GSAP; shader transitions; seekable anims). **Node 22.19+ required; production Node = 20.20.2 → isolated runtime only; never upgrade production Node.** No paid cloud/models/media APIs. Evaluate local OSS + official agent skills. **Status: DISCOVERED (high priority).**

**E2. Motion Canvas** — https://github.com/motion-canvas/motion-canvas — MIT. TypeScript vector animation. Reopened comparative benchmark vs Remotion (prior primary-replacement rejection stands). **Status: DISCOVERED.**

**E3. Revideo** — https://github.com/midrender/revideo — MIT. Motion-Canvas-derived programmatic video; maintenance warning (dev at Midrender, not fully upstreamed) — verify activity, pin revision, no paid hosted services. **Status: DISCOVERED.**

**E4. FastAnim 0.1.3** — https://pypi.org/project/fastanim/ (github simonhdickson/fastanim) — MIT. Rust+Vello+Typst+Python; equation/code animation. Pin 0.1.3; Python 3.13 + Rust deps to verify. **Status: DISCOVERED.**

**E5. MotionPy** — PyPI motionpy = 0.0.0 (2022, pose/robotics metadata). **IDENTITY UNCONFIRMED — DO NOT ADOPT / DO NOT INSTALL on name alone.** Identify intended repository first. **Status: REJECTED-AS-IDENTIFIED (re-opens on identity proof).**

**E6. Pycairo** — https://pycairo.readthedocs.io/ — LGPL-2.1-only OR MPL-1.1. Cairo bindings: procedural vector/SVG/PNG primitive (not a timeline engine). Native Cairo deps + licence obligations to verify. **Status: DISCOVERED.**

**E7. Gizeh** — https://github.com/Zulko/gizeh — MIT. High-level vector art over Cairo; Python 3.13 + maintenance to verify. **Status: DISCOVERED.**

**E8. OpenToonz** — https://github.com/opentoonz/opentoonz — BSD-3-Clause. Traditional 2D (X-sheet, vector levels, FX). Headless Debian feasibility unknown. **Status: DISCOVERED.**

**E9. OpenToonz MCP** — https://github.com/konkomaji/opentoonz-mcp — MIT (declared). 59 tools/214 tests = REPOSITORY CLAIMS. **Full security + functionality audit required before ANY integration** (source, filesystem, subprocess, rollback, transport, supply chain). Never expose unauthenticated file-write/render. **Status: DISCOVERED.**

**E10. Pencil2D** — https://github.com/pencil2d/pencil — **GPL-2.0** (app; distribution obligations if bundled). Traditional hand-drawn 2D; CLI exporter → PNG sequences. **Status: DISCOVERED.**

**E11. Pencil2D MCP** — https://github.com/chriz-3656/pencil2d-mcp (PyPI pencil2d-mcp) — MIT (declared), 17 tools = claim. **Security + functionality audit required**; native-vs-Pillow-fallback distinction mandatory. **Status: DISCOVERED.**

**E12. manim-voiceover** — https://github.com/ManimCommunity/manim-voiceover — MIT. Complementary WAV/word-timing workflow; owner WAV authoritative (never TTS-replace); verify SoX. **Status: DISCOVERED.**

**E13. manim-slides** — https://github.com/jeertmans/manim-slides — MIT. Optional presentation tool; never a required dependency. **Status: DISCOVERED.**
