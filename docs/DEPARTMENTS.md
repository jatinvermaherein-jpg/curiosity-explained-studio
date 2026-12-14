# DEPARTMENTS — the studio's 16 architectural departments
One studio, organized as departments. Each has a mission, owns specific assets, and keeps its own status in the durable records. Cross-department workflows: `docs/WORKFLOWS.md`.

| # | Department | Mission | Owns | Key interfaces |
|---|---|---|---|---|
| 1 | **Studio Management** | governance, roadmap, decisions, sessions | `PROJECT-GOVERNANCE.md`, `MASTER-ROADMAP.md`, `DECISIONS.md`, `SESSION-LOG.md` | all |
| 2 | **Creative Development** | topics, concepts, curiosity-gap titles, series planning | idea engines (doctrine), `docs/doctrine/` pillars/lenses | Research, Scriptwriting |
| 3 | **Research & Editorial** | fact-checking, claim sheets, sources, licences | claim-sheet discipline, `docs/doctrine/` research laws | Scriptwriting, Studio Owner |
| 4 | **Scriptwriting & Narration** | Hinglish scripts, VO process, word timings | script law, VO breakdown tooling, `docs/doctrine/HUMAN-VOICE-RULES` | Owner (records VO), Production |
| 5 | **Art Direction** | visual identity, registers, style law | `docs/doctrine/` ART-STYLE + register system (ADR-0004/0010) | Asset Creation, Animation |
| 6 | **Asset Creation** | Asset Foundry: generation, keying, decomposition, part registry, programmatic art | foundry pipelines (`production/engine/`), asset manifests | Art Direction, Animation |
| 7 | **2D Animation** | Motion Kernel + proper 2D scenes (target 50–55% runtime) | `labs`→`production` kernel releases, rig/physics primitives | Lab, QA |
| 8 | **2.5D Animation** | spatial scenes, projection camera, deformation, scene continuity (25–35%) | kernel camera/deform primitives, scene engines | 2D/3D, Cinematography |
| 9 | **Selective 3D** | justified 3D segments only (≤10%) | Three.js segment pipeline (CPU/SwiftShader class) | 2.5D, Lab |
| 10 | **Cinematography** | camera choreography language, shot design | motion/camera law (`docs/doctrine/` MOTION) | 2D/2.5D/3D, Compositing |
| 11 | **Compositing & Post** | assembly, grade, transitions, multi-pass compositing | reelforge, FFmpeg recipes (grade law) | Audio, QA |
| 12 | **Audio** | VO integration (untouched), foley, music, loudness policy | VO laws, foley module plans (Lab backlog) | Scriptwriting, Compositing |
| 13 | **Quality Assurance** | QC gates: technical + animation quality + distribution targets | `build_check.py` + extended animation QA (roadmap Stage 7) | all production |
| 14 | **Distribution & Archive** | delivery, covers, Drive archive, manifests, publishing prep | `PRODUCTION-STATE.md`, Reel Packs discipline | Owner (publishes) |
| 15 | **Animation R&D (Curiosity Animation Lab)** | experiments, benchmarks, engine assessment, capability releases | `labs/animation-lab/`, `ANIMATION-LAB-STATE.md`, `BENCHMARK-ARCHIVE/` | 2D/2.5D/3D, Infrastructure |
| 16 | **Infrastructure & Technical Ops** | environment, dependencies, integrations, compute, CI | `tools/`, `registry/`, `infrastructure/`, `docs/EXTERNAL-SERVICES.md` | all |

**Rules:** departments are organizational, not silos — one owner per task (`WIP-STATE.md`); every department's durable state lives in the records above; nothing in a department bypasses the release gates (governance §5) or the locked laws.
