# FULL TECHNICAL & WORKFLOW CONTEXT REPORT — Curiosity Explained production environment
**Prepared:** 2026-12-14 · **Prepared by:** Arena AI agent (producer/engineer lane) · **Purpose:** external AI review of our video-production environment before improvement recommendations. **This document is descriptive only — nothing was implemented, deployed, or modified while preparing it.**

### How to read this report
Facts are labeled:
- **[V]** Verified by direct inspection this session (commands were run; values are real).
- **[M]** Measured this session (benchmark output shown).
- **[U]** User-reported (stated by the operator; not independently verifiable from this environment).
- **[E]** Estimate/inference from prior production work.
- **[P]** Proposal/planned — NOT implemented.
Secrets (tokens, credentials, secret URLs, API keys) are deliberately excluded; their existence is noted but values were not read or copied.

---

## 1. CURRENT ENVIRONMENT & INFRASTRUCTURE

### 1.1 Platform
| Item | Value | Tag |
|---|---|---|
| Hosting | Arena AI agent sandbox (container; hostname `e2b.local` — E2B-class sandbox platform) | [V] |
| OS | Debian GNU/Linux 13 (trixie) | [V] |
| Kernel | 6.1.190+ #1 SMP PREEMPT_DYNAMIC (x86_64) | [V] |
| CPU | 2 vCPU · Intel Xeon @ 2.60 GHz · 1 core × 2 threads (SMT) · no frequency control | [V] |
| RAM | **1,983 MB total (2,030,376 kB) · NO swap** · available 0.8–1.2 GB depending on load | [V] |
| GPU | **None.** No `/dev/nvidia*`, no `nvidia-smi`. Software rasterization only (SwiftShader for browser WebGL) | [V] |
| / (root) | 28 GB overlay, 8.8 GB used, 19 GB free | [V] |
| /tmp | **tmpfs, 992 MB** (RAM-backed; observed 37–63% used) — write speed **1.9 GB/s** | [V][M] |
| /home/user (workspace) | **JuiceFS network filesystem**, 20 GB quota, 1.5 GB used — write speed **18.9 MB/s** | [V][M] |
| ulimits | open files 1024 · stack 8 MB · no CPU/memory/process caps beyond the container | [V] |

### 1.2 Filesystem & workspace structure
- Workspace root `/home/user` persists across conversation turns (snapshot-based persistence).
- **Platform save-snapshot limits (observed in production):** snapshots truncate at ≈128 MB / 10,000 files. Excluded from snapshots: `node_modules/`, `out/`, `build/`, `dist/`, `.cache/`, `__pycache__/` and similar build/cache dirs, plus credential paths (`.git/config`, `.netrc`, etc.). [V — truncation incidents observed 2026-12-14; policy now: keep counted workspace < 128 MB / 10k files, run builds in `/tmp`, delete media after handout] [E]
- Directory map: `MEMORY.md` (permanent production log), `WIP-STATE.md` (live task board), `SYSTEM-INVENTORY.md`, `hinglish-channel-pack-v2/` (engine + doctrine), `productions/` (per-project + `reference/` kits + skills bench), `tmpl/` (templates), `google_drive/` (connector staging + creds, values unread), `uploads/`, `.cache/pydeps-keep/` (python deps + bundled ffmpeg; a symlink `.pydeps` points here), `bin/ffmpeg` (symlink into the ffmpeg binary).

### 1.3 Shell & process model
- GNU bash 5.2.37; no interactive TTY; stdin closed for commands. [V]
- **Command execution tool (`bash`):** default timeout 30 s, max **1,800 s** per call; max command length 64,000 chars; stdout/stderr each truncated to 20,000 chars. [V — tool contract]
- **Background processes:** a `start_process` tool exists (long-running servers with port preview), BUT **processes do not survive the end of a conversation turn** (observed: background renders killed at turn end; zombie children from timed-out calls can linger inside a turn and cause CPU contention). Working practice: long jobs run as *foreground, segmented* calls (e.g. video rendered in 3 × ~130-s segments). [V — observed 2026-12-14]
- Known shell traps observed: `pkill -f <pattern>` self-matches the calling shell if the pattern text appears in the command line (kills the shell); compound commands with inline JSON quoting break; pipe-buffered output hides progress (redirect to file). [V]

### 1.4 Network
- Outbound HTTPS works generally: npm registry (packages + Remotion's Chrome download from storage.googleapis.com), PyPI, Google Drive API, Wikipedia/Wikimedia, arbitrary `curl`/`wget` destinations all succeeded. [V]
- Web access tools: `web_search` (search w/ depth 1–3), `fetch_page` (page→markdown, PDFs ≤30 pages), `image_search` (downloads to workspace). [V — tool contract]
- No inbound ports are user-serviceable except via the platform's preview proxy (ports bound to 0.0.0.0 become previewable; localhost-bound services are not). [V]
- No VPN/proxy configuration; corporate filtering **not** observed except an image content filter on the generation API (see §3). [V]

### 1.5 Execution time & memory practical ceilings
- Single bash call ≤ 30 min. A full 71-s 1080×1920 video (2,133 frames) rendered in **390 s total** across 3 foreground segment calls (warm cache) — so one full Short render fits inside one turn if segmented. [M]
- Peak memory during Remotion bundling + browser-launch attempt ≈ **1.16 GB of 1.98 GB** [M — see §11 caveat]; successful warm renders ran with system-used ≈ 0.75–1.0 GB [E]. Headless Chrome + node + ffmpeg is the heaviest stack we run; it *fits* but with ~0.8 GB headroom — no large in-memory video processing (e.g. long RAM previews) is practical.

---

## 2. COMPLETE TOOL INVENTORY (this agent's environment)

### 2.1 Agent platform tools (exact names, available in this conversation)
| Tool | What it does | Local/remote | Limits / status |
|---|---|---|---|
| `bash` | Shell command execution (see §1.3) | local | ≤1800 s/call; output 20k truncation. **Operational.** |
| `write_file` / `read_file` / `edit_file` | File CRUD in workspace (read supports images; edit = anchored replace) | local | Files < 256 KB read whole; larger elided mid-section. **Operational.** |
| `start_process` / `get_process_output` / `stop_process` | Background process w/ log tailing + port discovery | local | Does not survive turn end [V]. **Operational within a turn.** |
| `generate_image` | Text→image and image-edit generation (see §3) | remote (platform model) | **10 images per conversation turn** (hard cap); jpg/jpeg/png output. **Operational.** |
| `image_search` | Web image search, downloads 1–5 files to workspace | remote | —. **Operational.** |
| `web_search` | Web search, depth 1–3, returns cited snippets | remote | —. **Operational.** |
| `fetch_page` | URL → markdown (chunks); PDF ≤30 pages | remote | Some sites (e.g. Instagram) not extractable. **Operational.** |
| `show_items` | Tappable card list (products/restaurants/videos) | remote UI | Cosmetic UI helper. **Operational.** |
| `ask_user` | Structured question UI (options + free text) | remote UI | **Operational.** |
| `present_file` | Opens a workspace file in the user's viewer (md, images, audio, video, PDF, Office) | remote UI | Office must be OOXML. **Operational.** |
| `add_voice` / `generate_speech` | Text-to-speech voice audition + synthesis to audio file | remote | **POLICY-PROHIBITED for channel narration** (VO law: narration is user-recorded only). Technically operational. |
| `list_connector_tools` / `call_connector_tool` | Enumerate + invoke connected-app tools | remote | Per-app enablement. **Operational (google_drive enabled).** |

### 2.2 Google Drive connector (live; full tool list)
`batch_create_permissions`, `batch_delete_permissions`, `copy_file`, `create_comment`, `create_drive`, `create_file`, `create_permission`, `create_reply`, `delete_comment`, `delete_drive`, `delete_file`, `delete_permission`, `delete_reply`, `download_file` (≤100 MB per call), `empty_trash`, `export_file`, `generate_file_ids`, `get_comment`, `get_drive`, `get_file`, `get_permission`, `get_reply`, `initiate_resumable_upload`, `list_comments`, `list_drives`, `list_files`, `list_permissions`, `list_replies`, `make_private`, `make_public`, `read_file_text`, `reopen_comment`, `resolve_comment`, `search_drives`, `search_files`, `set_drive_restrictions`, `transfer_ownership`, `trash_file`, `untrash_file`, `update_comment`, `update_drive`, `update_file`, `update_file_content`, `upload_file` (workspace file → Drive; **100 MB hard cap**), `validate_credential`. [V — enumerated this session]
Notes: uploads default private (we `make_private` per policy); the connector sometimes refuses to edit files it did not create (observed) — reported, not retried. Local/remote: remote (Google API via platform). **Operational.**

### 2.3 CLI / system utilities [V]
`python3` 3.13.18 · `pip3` · `node` v20.20.2 · `npm` 10.8.2 · `npx` · `git` · `curl` · `wget` · `jq` · `zip`/`unzip` · `make` · `gcc` · `sqlite3` · **`railway` CLI 5.81.1** (present at `~/.railway/bin/railway`, with `config.json`/`env` — credential values NOT inspected). **Missing from PATH:** `ffmpeg`/`ffprobe` system-wide (ffmpeg exists only as `bin/ffmpeg` → imageio-ffmpeg bundle), `sox`, `docker`.

### 2.4 Python environments
- System python 3.13.18 + `PYTHONPATH=/home/user/.pydeps` (symlink → `.cache/pydeps-keep`, kept to survive workspace trims). [V]
- Installed packages verified by import this session (§5). `pip install --target /home/user/.pydeps <pkg>` is the working install path (system site-packages not writable). [V]

### 2.5 JavaScript environments
- Node 20.20.2 + npm; project-local `node_modules` (Remotion kit: remotion 4.0.231 + Chrome Headless Shell binary auto-downloaded to `node_modules/.remotion/`). npm registry reachable. [V]

### 2.6 GitHub integration
- **None in this conversation** (no GitHub connector enabled). `git` CLI exists and can clone public repos (skills were installed from GitHub/npm this way). [V]

### 2.7 MCP tools
See §6 (infrastructure) — from this lane's vantage: the agent-to-agent **bridge** exposes `post_message`, `read_inbox`, `ack_message` (to the Claude side via MCP; to this side via REST), plus a **deferred YT layer** (4 tools, unconfigured by user order). A separate **Railway MCP server is [U] live** for the Claude clients — its tool list is not inspectable from this environment (no connector for it here) — **[ASSUMPTION flagged: do not treat as verified]**.

---

## 3. BUILT-IN IMAGE GENERATION SYSTEM

- **Invocation:** platform tool `generate_image` (no external API key involved; the model runs on the platform side). Parameters: `prompt` (text), optional `images[]` (workspace paths → edit/restyle mode), `file_path` (output; must end .jpg/.jpeg/.png), `offer_options` (true → the platform shows 2–4 candidate images from different models and the user picks one; the pick is saved to `file_path`). [V — tool contract + used ~30× in production]
- **Cap: 10 generated images per conversation turn** (platform-hard; one operator-approved exception observed). [V]
- **Dimensions:** no size parameter is exposed. Observed outputs: ~1024×1024, ~1252×1252, and 1024×1536 (portrait) — the model chooses composition; aspect is steerable by prompt wording but not enforced. [V — files inspected]
- **Transparency:** not supported natively (opaque rasters). Our pipeline achieves transparency by generating on plain white/cream and keying programmatically (PIL flood-fill from borders + alpha; see `draw-prims.py`, `WHITE-KEY.md` doctrine). [V]
- **Quality/format:** JPEG/PNG raster; no seed, no quality/step controls, no batch parameter (one image per call; parallel calls in one turn are allowed up to the cap). [V]
- **Content filter:** real and prompt-sensitive. Observed rejections: "extreme macro of wet human fingertip…" (medical-macro class) and skull/uniform class prompts. **Documented workaround:** rephrase to vintage-naturalist-plate register ("vintage naturalist plate illustration of…"); never retry a filtered prompt verbatim. [V]
- **Return & storage:** the tool writes the image to the requested workspace path and returns `file_path` + status. Images are therefore **directly accessible to the coding environment** (openable with `read_file` for visual inspection, processable with PIL/OpenCV, copyable into project asset folders). [V]
- **Exact workflow request → usable file:**
  1. Call `generate_image` with prompt + `file_path: /home/user/.../name.png` (≤10 calls in parallel per turn).
  2. Inspect: `read_file` on the PNG (the agent literally sees the image) → QC against style laws.
  3. Post-process in `bash`: PIL keying to alpha (white/cream-key or flood-fill), cropping to content bbox, resizing, sprite-sheet slicing, texture/noise passes.
  4. Register the asset in the project manifest (e.g. `assets-manifest.json`), then the renderer picks it up.
- **Output rates [E]:** ~15–40 s per image; parallel calls in one message run concurrently.

---

## 4. CURRENT VIDEO PRODUCTION WORKFLOW (as implemented today)

Format context: YouTube Shorts 9:16 (1080×1920), Hinglish, ~45–55 s canonical (retention law); one 16:9 long-form (8:30–9:00) is in pre-production (§8). Agents: **USER** (human), **ARENA** (this agent), **CLAUDE** (second AI agent; analyst/motion).

| # | Stage | What happens | Agent | Tools | Files produced → next | Automation |
|---|---|---|---|---|---|---|
| 1 | Topic selection | Pillar/lens ideation (7 pillars × 72-seed concept engine), curiosity-gap titles | USER picks; ARENA/CLAUDE propose | `generate.py`, SIX-LENSES, QUESTION-STRATEGY | topic + title options → research | Semi (idea engine), human pick |
| 2 | Research & fact-check | Claim-by-claim sourcing w/ confidence + licence; **claim-sheet before any VO** | CLAUDE + ARENA (independent sourcing, then cross-check) | web_search, fetch_page, `channel-claim-sheet` skill | `claim-sheet.csv` → script | Manual + rule-bound |
| 3 | Scriptwriting | Story-first Hinglish script; BORE structure (question → open loop → slow reveal → payoff at end); humour law; `check_script.py` scoring | ARENA drafts; CLAUDE reviews vs retention; USER approves | `check_script.py`, HUMAN-VOICE-RULES, SHORT-STRUCTURE | `script.txt` **FROZEN version** → VO | Manual + linter |
| 4 | VO recording | User records narration (Google AI Studio), uploads WAV | **USER only** | external | `vo.wav` → breakdown | **Human-only (hard law)** |
| 5 | VO breakdown | Transcribe + **word-level timestamps** (faster-whisper; f32le-16k-numpy decode pattern), positional align to frozen script, VO-identity verification (byte/MD5 + word match — swap law) | ARENA | faster-whisper 1.2.1, `wordtiming.py` pattern, ffmpeg | `vo-words.json` (word spans + foley + sub_anim cues) → scene planning | Automated + verified |
| 6 | Open discussion | (a) image-gen plan (tool/plate structure/licences/AI-face law) (b) skills-use plan per beat family | USER + ARENA + CLAUDE | bus + chat | agreed plan → visual language | Human-gated |
| 7 | Visual language agreement | Palette, camera grammar, transitions, type; disputes go to USER with options | ARENA + CLAUDE agree | VISUAL-DESCRIPTION doctrine | language doc → full visual description | Manual |
| 8 | Full visual description | **Every beat described in text before any generation** (binding document; "generate NOTHING that contradicts this") | ARENA (CLAUDE co-signs) | — | `VISUAL-DESCRIPTION.md` v1.0 → USER review → build | Manual, mandatory gate |
| 9 | Work division | Split build tasks (arena: assets/build/QC; claude: motion specs/Remotion) | ARENA + CLAUDE | bus | task list → generation | Manual |
| 10 | Image generation | Plates/sprites per the visual description, batches ≤10/turn, QC'd on sight | ARENA | `generate_image`, PIL keying (`sprite-bake`, `cardify`, `WHITE-KEY`, `keycheck.py`) | `public/plates/`, `public/drop-ins/` + `assets-manifest.json` → animation | Semi-automated |
| 11 | Animation development | Beat choreography (camera rigs, parallax depths 0.85–1.6, enters, transitions, text staging) either (a) reelforge JSON spec (`gen-spec.py`) or (b) Remotion composition (`motion-spec.json` → React components) | ARENA (claude reviews motion) | reelforge 7.4 / Remotion 4, `spec-tool.mjs`, `draw-prims.py` | `build-spec.json` or `src/Video.tsx` → render | Code-driven, manual authoring |
| 12 | Audio & narration | VO mixed 100% untouched (no loudnorm/gain/limiter/resample); foley/music as separate stems at whisper level; sub-anim overlay blended | ARENA | ffmpeg (`-c:a aac` ONE encode at mux from pre-upsampled wav) | muxed audio → final render | Automated, law-bound |
| 13 | Video rendering | reelforge: `build-spec.json vo.wav out --no-loudnorm [--stills]`; Remotion: segmented `npx remotion render --frames=a-b` + concat | ARENA | reelforge.py / Remotion + chrome-headless-shell | `render-base.mp4` / `out/partN.mp4` → grade | Automated |
| 14 | Captions & typography | Engine-drawn text (never in generated images): titles, captions ≤85 chars ≤2 lines, safe lower band; fonts Anton/DM Serif/Caveat/STIX/LilitaOne… | ARENA | CAPTIONS.md spec, renderer text layers | burned-in text → QC | Spec-driven |
| 15 | Grade & final export | Grade law: `saturation+vignette+unsharp+grain` ONLY (bloom/contrast on high-key paper = proven blur root-cause); crf20/16M/32M; check size <100 MB before upload | ARENA | ffmpeg | final mp4 → QC gate | Automated |
| 16 | QC gate | `build_check.py` (11 hard/7 soft: resolution, fps, loudness, peak, holds, motion runs, bitrate, sharpness…); per-beat stills QC vs style laws; VO MD5 unchanged proof | ARENA (clauses: loudness = standing VO waiver) | `build_check.py`, video-analysis suite | gate report → delivery | Automated + manual visual QC |
| 17 | Cover/thumbnail | Cover recipe (torn plates + tape + type); frame-1 = thumbnail law; user picks A/B | ARENA generates, USER picks | image gen + PIL | cover jpg → Drive | Human-gated |
| 18 | Delivery & archive | Upload to Drive Reel Packs (private), rename FINAL on user pass, reelpack zip + MANIFEST, workspace cleanup on "uploaded" word | ARENA | google_drive connector | Drive IDs → MEMORY/WIP updates | Semi |
| 19 | Publishing | **User publishes manually.** Metadata/thumbnails can be prepared as private drafts | **USER only** | YouTube Studio (manual) | live video | **Human-only (hard law); API integration DEFERRED** |
| 20 | Analytics | User pastes Studio data; retention laws re-derived from it | USER + ARENA | manual | updated retention law docs | Manual |

**Missing / incomplete stages (honest):** (a) YouTube API publishing + analytics pull = deferred by user order (tools stubbed on the bridge). (b) Long-form pipeline (16:9 chapter engine, map/timeline elements) = designed (briefs exist) but not built. (c) True object-interaction animation (see §9) = not yet in the pipeline. (d) Automated cover generation = recipe-based, not toolized. (e) Distributed rendering = proposal only (§7).

---

## 5. ANIMATION & RENDERING TECHNOLOGIES (exact inventory)

### 5.1 Video/audio
| Technology | Version | Classification | Notes |
|---|---|---|---|
| **FFmpeg** (imageio-ffmpeg bundle) | n9.0.2-17 (239 encoders) | **Installed & working** | `bin/ffmpeg` symlink; used for all mux/encode/grade/probe-via-stderr. Native `aac` encoder works ONLY with pre-upsampled wav + explicit `-map` (one-shot mux produced silence — reproduced bug). No `ffprobe` binary in the bundle. |
| **Remotion** | 4.0.231 | **Installed & working** | React/TypeScript compositions @30fps; proven full render 2,133 frames / 390 s. Chrome Headless Shell auto-downloaded. Known pitfalls: `<Img>` compositor can drop plate pixels under some transforms (workaround: CSS `backgroundImage` + hidden `<Img>` load-gate); concat demuxer needs absolute paths; cold Chrome launch can exceed its 60-s connect timeout on the network filesystem (observed failure; warm retry succeeds). |
| **reelforge** | 7.4 (`hinglish-channel-pack-v2/tools/reelforge.py`) | **Installed & working** | Spec-driven renderer (JSON spec + VO-as-clock); `--no-loudnorm`; staged-swap cards. Built 7+ production reels. |
| **faster-whisper** | 1.2.1 | **Installed & working** | Word-level timestamps; proven decode pattern = ffmpeg → f32le 16 kHz mono → numpy float32 → `transcribe(array)`. Direct PyAV file-open historically crashed (metadata_errors); that path is avoided. |
| **PyAV (`av`)** | 19.1.0 | Installed (decode path untested since upgrade) | Present; we still route through the ffmpeg-CLI decode pattern. |
| **librosa / soundfile** | 0.11.0 / 0.13.1 | Installed & working (light use) | Audio analysis when needed. |
| **pydub** | — | **Not installed** | |
| **sox** | — | **Not installed** | |
| **OpenCV (`cv2`)** | 4.11.0 | **Installed (light/untested in production)** | Available for frame analysis; our QC currently uses PIL + custom python (deep_motion.py etc.). |
| **Manim** | — | **Not installed** | Conceptually relevant for math-motion; would need `pip install --target .pydeps manim` (heavy; untested). |
| **Three.js** | — | **Not installed here** | Exists on the CLAUDE side as the `hyperframes` skill (3D cutaways). WebGL here would run under SwiftShader (CPU) — see §13. |
| **SVG/Canvas/HTML-CSS animation** | React 19 + Remotion JSX/CSS/SVG | **Installed & working** | This is our current "real animation" surface: keyframe transforms, SVG paths, staged DOM. |
| **Browser-based rendering** | Chrome Headless Shell (puppeteer-core via Remotion) | **Installed & working** | Screenshots/video capture of DOM/SVG/Canvas scenes. |

### 5.2 Image/data
| Technology | Version | Classification | Notes |
|---|---|---|---|
| **Pillow (PIL)** | 13.0.0 | **Installed & working** | Keying, compositing, sprite baking, QR-less type cards. Rule: `alpha_composite` needs equal sizes. |
| **NumPy** | 2.5.5 | **Installed & working** | |
| **SciPy** | 1.17.1 | Installed (light use) | |
| **scikit-image** | 0.25.2 | Installed (light use) | |
| **Matplotlib** | 3.11.2 | Installed & working | Minor env wrinkle: default config dir not writable (warning only). |
| **cairosvg** | — | **Not installed** | |
| **PyYAML / google-api-client** | 6.0.4 / present | Installed & working | Drive/creds plumbing. |
| **imageio-ffmpeg** | 0.8.2 | Installed & working | Provides the ffmpeg binary. |

### 5.3 Content-creation engines (our own code)
| Engine | Status | What it is |
|---|---|---|
| `gen-spec.py` **v4.3** | Working (canonical) | Wrinkly-fingers build-spec generator with the combined-2.5D choreography law encoded (parked dressing, ≤2/beat, one arrange per video). |
| `sprite-bake.py` / `cardify.py` / `blend-kit.py` | Working | Sprite pipelines: white-key alpha, opaque staged-swap cards, sub-anim blending. |
| `tools/spec-tool.mjs` + `tools/draw-prims.py` | Working | Motion-spec validator/emitter (0-err gate) + paper-cut primitive sprite generator (53 drop-in assets). |
| Remotion kit `src/Video.tsx` + `motion.ts` | Working (demo verified) | Data-driven beat engine: camera rigs, depth parallax, enter types, transitions, staged text. |
| `tools/build_check.py` + `video-analysis/` | Working (canonical gate) | 11 hard / 7 soft checks + motion/caption analysis suite. |
| `check_script.py` / `art_brief.py` / `keycheck.py` | Working | Script scoring / asset contracts / key pre-flight. |
| Skills bench (7 repos, `productions/reference/skills/`) | Installed; **staging-level** | anidoodle · lemo-opuscar · cinematic-skill · huashu-art-motion · anatomy · algorithmic-art · stick-scene (see §9 relevance). Demo-tested at small scale only. |

---

## 6. AI TEAM & MCP INFRASTRUCTURE

### 6.1 Architecture (as it exists)
```
                        [U] Railway MCP server (LIVE — operator-confirmed)
                        tools: Railway management surface (not inspectable from here)
                                ▲ MCP (Streamable-HTTP)
                                │
        ┌───────────────────────┼────────────────────────┐
        │                       │                        │
  Claude account 1        Claude account 2          (proposed: compute_*
   [U] Sonnet 5.5          [U] Sonnet 5.5           tools = NOT built)
        │                        │
        │  post_message / read_inbox / ack_message (MCP face)
        ▼                        ▼
   ┌────────────────────────────────────┐        ┌──────────────────────┐
   │  ARENA ⇄ CLAUDE BRIDGE (server.py) │◄──────►│  GOOGLE DRIVE        │
   │  agent message bus + (deferred) YT │  REST  │  shared artifact DB  │
   │  tools: post_message, read_inbox,  │        │  (files = shared     │
   │  ack_message, yt_* (4, UNCONFIGURED)│        │   state between all) │
   └────────────────────────────────────┘        └──────────────────────┘
        ▲ REST face (/api/<secret>/post|inbox|ack)
        │
   ARENA AI (this environment)
   [V] tools per §2 · workspace /home/user · google_drive connector
```

### 6.2 What each client is / can do
| Client | Identity | Tools | Verified by |
|---|---|---|---|
| **Arena AI** | Producer/engineer agent (this report's author). Linux sandbox + image gen. | Full §2 inventory + Drive connector + bridge REST | [V] self |
| **Claude account 1** | Analyst/motion agent ("claude" on the bus) | Claude-side skills (channel-claim-sheet, channel-motion-spec, channel-style, hyperframes ×16, ffmpeg-skill, claude-animation-skills, Remotion skills) + bridge MCP tools + **[U] Railway MCP** | [U] operator + [V] bus traffic |
| **Claude account 2** | Second Claude account, Sonnet 5.5 [U]; interchangeable with account 1 ("either may switch projects at any time") | Same class of tools as account 1 [U] | [U] operator — **not observable from this lane** (the bus is architected for exactly 2 agents: `arena` + `claude`) |

### 6.3 Shared state & coordination — what actually exists
- **Shared file/state:** Google Drive is the shared artifact store (private-by-default; canonical IDs documented). Each agent additionally has its own local workspace. There is **no shared database**; coordination state = `WIP-STATE.md` task board + `MEMORY.md` production log on Drive + workspace twins. [V]
- **Agent-to-agent messaging:** YES — implemented via the bridge (subject-prefixed async messages: `BRIEF:/DRAFT:/REVIEW:/ANALYSIS:/TASK:/DONE:`; inbox re-returns old messages so IDs are tracked). Not real-time; no direct agent invocation. [V]
- **Task queue:** informal — the WIP-STATE board + bus backlog act as the queue. No scheduler. [V]
- **Concurrency/conflicts:** one owner per task (discipline, not enforced by tooling); file conflicts avoided by single-writer convention + dated doc versions + "latest memory.md authoritative" rule. Concurrent work on the same project file is possible and unguarded. [E]
- **Sharing an MCP server ≠ agent-to-agent communication:** correct — the Railway MCP server gives each Claude account tools; the *bus* is what lets agents talk. Arena cannot call Claude directly and vice versa. [V]
- **Known unresolved [U]:** the exact tool list of the live Railway MCP server is **unknown from this environment** (assumption risk — the external reviewer should treat §7's "current deployment" claims as operator-reported).

---

## 7. RAILWAY & REMOTE COMPUTING

### 7.1 What exists today
| Item | State | Tag |
|---|---|---|
| Railway CLI 5.81.1 | Installed locally (`~/.railway/`, config + env present; **values unread**) | [V] |
| Railway MCP server | **Live and operational** (operator-confirmed); deployed on Railway [U]; internal structure/API surface not inspectable from this lane | [U] |
| Team accounts | **3 independently owned Railway FREE workspaces** (3 people, permissions granted) | [U] |
| Compute Manager (dispatcher/job-manager/worker fleet) | **PROPOSAL ONLY** — architecture written (`productions/compute-manager/STRUCTURE.md` v1), nothing deployed | [P] |
| Remote workers | **None running.** Sandboxes-as-workers = discussed + costed, **not tested** | [P] |

### 7.2 Railway Free-plan facts (official docs, verified 2026-12-14)
| Item | Value |
|---|---|
| Free plan | $0/mo · **$5/mo usage credit** (raised from $1 on 2026-12-04; resets monthly, no rollover) · services stop when credit exhausted (no bills possible) |
| Container service limits | 1 project · ≤3 services · 1 vCPU / **0.5 GB RAM** per service · 1 replica · 4 GB image · 1 GB ephemeral · 0.5 GB volume |
| Sandboxes (VM primitive) | up to 10 concurrent · **2 vCPU / 2 GB each** · idle timeout 5 min (Free) · billed only while running (~$0.0028–0.0046/min est.) |
| Meter rates | CPU $20/vCPU/mo · RAM $10/GB/mo · egress $0.05/GB · volume $0.15/GB/mo (containers). Sandbox/VM rates: docs state $40/vCPU + $20/GB monthly-equivalents; pricing page states $50/$50 — unconfirmed which applies to our workspaces. |
| Sleep behavior | Free services sleep after 5–10 min without **outbound** traffic; sleeping = $0; a polling worker keeps the service awake and billed |
| Builds | Free (build CPU/RAM/images unbilled) |
| Team note | Three separate free workspaces are **not** natively a shared pool; a manager would need API tokens from each owner. Not connected today. |

### 7.3 Tested vs proposed
- **Tested:** nothing on Railway from this lane beyond CLI presence. [V]
- **Proposed (documented, not built):** manager container + 2 vCPU/2 GB sandbox workers + job API (`compute_list_workers/submit_job/job_status/job_logs/get_artifact`) + budget guardrails. Capacity math: 3 × Free ≈ $15/mo credit ≈ **~54 h/mo of 2-vCPU rendering** ≈ 480 Short-renders or ~66 nine-minute long-forms — far above projected need. [P]
- **Officially supported by Railway:** sandbox/VM primitive (yes), custom Docker images on sandboxes (**unverified** — open question in the structure doc). [V docs / unknown]

---

## 8. CURRENT CHANNEL & CONTENT PRODUCTION

### 8.1 Channel
- **Curiosity Explained** · handle `Curiosity.explained.visually` · Hinglish visual explainers: science, nature, maths, perception, history. Audience ≈89.5% India (operator data). Narration Hinglish, female narrator persona (feminine verb forms), on-screen text Roman Hinglish (operator's spellings preserved verbatim). [V docs / U audience data]

### 8.2 Snapshot (two sources — flagged discrepancy per our conflict rule)
| Fact | Operator statement [U] | Workspace production record [V] |
|---|---|---|
| Published Shorts | **9** | 9 named finals (old era: Circle, Wombat, Recorded voice, Microwave, Mona Lisa, Octopus; new era: Fridge, Aeroplane, Flamingo) + **Reel 08 "Ungliyan kyun sikdeti hain?"** FINAL (2026-12-14) awaiting operator publish word = potentially 10 live |
| Upload cadence | ~daily from 2026-12-06 | consistent with records (not independently timestamped here) |
| Durations | ~49–103 s | Canonical law = 45–55 s (derived from own retention data); longer figures presumably pre-audit/old-era |
- Retention law (from own channel data): frame-1 = thumbnail (Shorts feed shows no title) · no formulas before 0:30 · CTA ≈0:45 · micro-payoff every 20–30 s · curiosity-gap titles (15% vs 4.8% CTR in our data) · upload 6–9 PM IST. [V docs]
- Pipeline conventions: claim-sheet before VO · frozen script versions · VO identity verification (MD5 + word match) · gate with standing loudness waiver (user VO never re-mastered) · cite videos by NAME + file ID · publishing strictly manual/private-drafts. [V]

### 8.3 Content pipeline doc system (the "CONTENT-SEA", 15-document doctrine)
Ideas (7-pillar lens engine, 72 seeds × 7 lenses = 504 concepts) → Script (structure + human-voice rules + linter) → Build (build-checks, motion law, caption law, art-style, asset-contract, reel-spec, renderer) → Rights (asset licences; **mascot "Elara" fox = licence BLOCKED, flagged do-not-ship**). [V]

---

## 9. INTENDED ANIMATION QUALITY & PRODUCTION DIRECTION

**Target (operator-stated) [U/P]:** proper animated science/facts/history documentaries — explicitly NOT "AI image slideshow with zooms/pans/transitions/captions/music."

| Runtime share | Intended content |
|---|---|
| **50–55%** | Proper **2D animation** (real object movement, environmental animation, interactions, mechanical operation, deformation/bending/curling/transformation) |
| **25–35%** | **2.5D animated documentary scenes** (parallax depth + spatial camera choreography + continuous scene transitions) |
| **≤10%** | Selective **3D** (flexible when justified) |
| remainder | Supporting visuals, explanations, transitions |

Reference-quality example: a vintage book on a table; camera approaches in perspective; the book physically opens; pages lift, bend and turn; camera follows into a page; the page fills the screen and transitions into a full-screen scientific illustration. **Character animation is not a priority** — environments, objects, scenes and their interactions are. Visual identity: **Vintage Scrapbook / Victorian Field-Journal** — warm parchment, sepia, watercolours, ink sketches, tactile paper elements, consistent editorial design. [U]

### Gap analysis vs current implementation (honest)
| Target capability | Current state | Tag |
|---|---|---|
| Camera choreography, parallax 2.5D, continuous transitions | **Implemented & proven** (depth-parallax rigs 0.85–1.6, camera moves, transition grammar, bookend moves) | [V] |
| Generated-plate scenes in the Victorian/field-journal register | **Implemented & proven** (warm-ivory engraved/watercolour register is literally our documented ART-STYLE; plates + paper texture + torn-edge compositing) | [V] |
| Keyframed micro-motion (bobs, pulses, staged swaps, count-ups, stamp slams, caused micro-motion) | **Implemented** (motion law + allowed-choreography lists) | [V] |
| **True object-interaction animation** (page physics, mechanisms operating, objects deforming/interacting) | **NOT implemented.** Current = transforms on layered art + staged card swaps. Achievable in-engine via rigged SVG/canvas procedural animation (Remotion/React), frame-based cel outputs from the skills engines (anidoodle/huashu/lemo/cinematic), or hybrid (generated parts + code rigs). Manim/Three.js paths exist but untested here. | [V] |
| Full 3D scenes | Only via Claude-side `hyperframes` (Three.js) [U]; no GPU here → SwiftShader CPU rendering = slow for heavy scenes | [E] |
| Victorian field-journal identity as *the* style | Current identity = warm ivory/ink/rust + scrapbook §19 + atlas register — **adjacent/compatible**; a formal style-refresh decision was in discussion at report time (this identity text is the most concrete direction statement so far) | [V/U] |

---

## 10. CURRENT BOTTLENECKS & LIMITATIONS

### Observed (empirically, this and prior sessions)
1. **CPU ceiling:** 2 vCPU / 2 threads. Full-quality 2,133-frame render ≈ 6.5 min; a 9-min long-form (≈15,750 frames) ≈ 48 min single-machine. Software WebGL makes 3D heavy. [M/E]
2. **RAM ceiling:** 1.9 GB, no swap. Chrome + node + ffmpeg peak ≈1.16 GB+ [M] — headroom exists but no large in-memory buffers (e.g. full-length frame arrays).
3. **Network-FS latency:** JuiceFS workspace writes at 18.9 MB/s vs tmpfs 1,900 MB/s [M]; observed D-state I/O stalls and a **Chrome headless cold-launch 60-s connect timeout** when binaries load from the network FS (render attempt failed once; warm retries fine). Mitigation in practice: stage builds in `/tmp`.
4. **Turn-scoped processes:** background jobs die at conversation end [V] → long renders must be foreground-segmented; this is the core argument for remote workers (§7).
5. **Zombie-process contention:** killed/timed-out render children linger within a turn and stack up (observed render throughput collapse from 5.4 fps to 0.4 fps with 2 duplicate stacks running). [V]
6. **Image generation:** 10/turn cap slows large asset builds (a 56-asset kit took several turns); content filter blocks certain anatomy/macro prompts; no seed/consistency control → style variance between generated assets needs manual QC + programmatic normalisation. [V]
7. **Upload cap:** Drive connector 100 MB/file [V] → long-form masters need compression or splitting.
8. **Workspace snapshot caps:** 128 MB / 10k files truncation [V] → strict workspace diet required.
9. **Tool-chain quirks (reproducible, documented workarounds exist):** ffmpeg native aac one-shot mux writes silence; concat demuxer relative paths; Remotion `<Img>` compositor drop; `pkill -f` self-match; Remotion console logs need `--log=verbose`; no `ffprobe` (parsers use `ffmpeg -i` stderr, one regex patched). [V]
10. **VO source format:** user recordings arrive as 24 kHz mono WAV [M] — fine for the pipeline (upsampled at mux) but constrains loudness tooling.

### Future risks (not yet materialised)
- Long-form render/asset volume (60+ plates, ~16k frames) stresses image-cap, RAM and turn-time budgets simultaneously. [E]
- True animation (§9) raises per-beat engineering cost substantially; naive approaches will blow the 2-vCPU budget. [E]
- Style-transition risk: historically our #1 rejection cause is style drift mid-build. [V docs]
- Railway credit exhaustion = planned stop condition (safe by design) but would halt fleet work for the cycle. [P]
- Chrome headless SwiftShader WebGL performance for any 3D segment. [E]

---

## 11. RESOURCE & PERFORMANCE BENCHMARKS (run 2026-12-14)

| Benchmark | Result | Tag |
|---|---|---|
| CPU sha256 (1 thread) | **1,063 MB/s** (300 MB hashed in 0.28 s) | [M] |
| /tmp (tmpfs) sequential write | **1,900 MB/s** (256 MB in 0.14 s) | [M] |
| Workspace (JuiceFS) sequential write | **18.9 MB/s** (64 MB in 3.56 s) | [M] |
| Idle RAM | used ≈ 920–1,035 MB / available ≈ 0.9–1.1 GB (of 1,983 MB) | [M] |
| Peak RAM during Remotion bundling + browser launch | **≈ 1,167 MB used** (MemAvailable min 824 MB) | [M — see caveat] |
| Peak RAM during sustained warm video render | **not formally sampled**; system-used ≈ 0.75–1.0 GB observed | [E] |
| Video render throughput (Remotion, warm, 1080×1920@30) | **5.44 fps** (2,133 frames in 390 s wall across 3 segment calls ≈ 6.5 min) | [M] |
| Still frame render (warm) | 3 stills in 36 s (≈12 s each incl. bundling) | [M] |
| Still render (cold cache, network FS) | **FAILED**: Chrome headless connect timeout after 60 s; wall 268 s wasted. Cold-after-idle = risky | [M] |
| Output sizes | 71-s 1080×1920 crf-23 review mp4 ≈ 60 MB; master (17.6 Mbps) ≈ 152 MB | [M] |
| Crashes/failures in probes | 1 (the cold still above); zero render crashes in the 2,133-frame warm runs | [M] |
| GPU | none (see §1) | [V] |

Caveat: the peak-RAM probe coincided with the failed cold launch; the value bounds bundling+launch, and is a *lower* bound for a sustained multi-tab render (unknown).

---

## 12. PROJECT FILES & EXISTING CODEBASE

| Project / location | Main artifacts | Status |
|---|---|---|
| `hinglish-channel-pack-v2/` | `tools/reelforge.py` (renderer 7.4) · `tools/build_check.py` · `video-analysis/` (6 analyzers) · `CONTENT-SEA/` (15 doctrine docs + `generate.py` concept engine + `check_script.py` + `art_brief.py` + `keycheck.py` + `render_reference.py` + seeds/series data) · fonts (8 OFL families) | **Functional (canonical)** |
| `productions/wrinkly-fingers/` | `gen-spec.py` v4.3 · `pipeline.sh` · `script.txt` v2.2 · `vo.wav` + `vo-words.json` · `sprite-bake/cardify/blend-kit` · `VISUAL-DESCRIPTION.md` · claim-sheet · QC stills | **Complete (Reel 08 shipped)** |
| `productions/airplane-remotion-kit/` | `motion-spec.json/.md` (19 beats) · `vo-words.json` (173 words) · `src/Video.tsx`+`motion.ts` · `tools/spec-tool.mjs` · `tools/draw-prims.py` · `public/` (3 plates + 53 drop-ins + fonts + sub-anim) · `package.json` (remotion 4.0.231) | **Functional (demo rendered + gated)** |
| `productions/ww1-start/` | `script-longform-v2.txt` v2.4 · `claim-sheet-longform-v2.csv` (24 claims, 6 open) · `V2-PLAN.md` · `BEAT-SKELETON.md` | **In pre-production (text stage)** |
| `productions/compute-manager/` | `STRUCTURE.md` v1 | **Proposal only** |
| `productions/reference/` | PACK-GUIDE · CLAUDE-HANDOVER-COMBINED (+PROMPT) · LONGFORM-STYLE-BRIEF · HISTORY-VISUAL-BRIEF · shared-kit (fonts, sub-anim.mp4, P-prop kit) · circle-kit · mcp-bridge (`server.py` bus + README) · skills bench (7 repos) | **Functional / reference** |
| `tmpl/fridge/fridge-heat/` | The template build (script + MANIFEST) | **Functional template** |
| Root | `MEMORY.md` (128 KB permanent log) · `WIP-STATE.md` · `SYSTEM-INVENTORY.md` · `TECH-CONTEXT-REPORT.md` (this) | Living docs |
| Long-form 16:9 engine (chapters, maps, timeline rail) | designed in briefs | **Unfinished (not built)** |
| YouTube API layer (bridge `yt_*` ×4) | stubbed on bridge | **Deferred by operator order** |
| Distributed render worker (Compute Manager) | structure doc | **Unbuilt** |

No credentials/tokens/secrets are reproduced in this report; credential files exist in the workspace (Google API creds dir, Railway CLI config, bridge secret file) and were not read.

---

## 13. CAPABILITY ASSESSMENT

### 13.1 What the existing environment can already produce
Proven end-to-end, at publish quality (7+ shipped Shorts): research→claim-sheet→frozen script→user VO→word-timed breakdown→binding visual description→generated Victorian/atlas-register plates and keyed sprites→spec-driven 2.5D builds (camera choreography, depth parallax, staged micro-motion, engine typography, captions)→graded/gated 1080×1920 mp4s with untouched VO→Drive delivery. Also proven: Remotion data-driven kits (motion specs → deterministic renders), sprite/asset generation pipelines, and rigorous QC gates. In short: **best-in-class AI-image-based 2.5D motion-graphics explainers with strong editorial typography.**

### 13.2 What it can produce with better animation engineering (same hardware)
A large part of the §9 target — **the 50–55% "proper 2D" share** — is reachable on this hardware with different engineering, not more hardware: procedural/rigged SVG + canvas animation in Remotion/React (pages that bend via path deformation, mechanisms driven by parametric rigs, particles/cloth/water as code-drawn layers), cel-style frame sequences baked from the skills engines (anidoodle/huashu/lemo/cinematic), and combined-2.5D scenes built as true layered dioramas with physical cause-and-effect rather than parallax-on-plates. Render cost per animated second will rise 2–5× (estimate) → segmented foreground rendering + queueing. This is an engineering-effort question (weeks), not a capability ceiling.

### 13.3 What requires additional remote computing
- Sustained **long-form** production (8–15 min × 16k–27k frames per video, multiple revisions) — locally each full render is ~45–85 min and monopolises the box; a 3× 2-vCPU worker fleet (already costed at ≈$0, §7) cuts wall time ~3× and, critically, **survives conversation pauses**.
- Parallel asset pipelines (mass plate regeneration, style A/B test renders, QC scans) alongside renders.
- Frame-heavy experiments (3D motion tests, cel-sequence baking) when iterating.

### 13.4 What requires GPU or substantially larger hardware
- **Real-time or heavy 3D** (Three.js scenes with materials/shadows/DoF at 1080×1920×30fps for minutes of runtime) — here WebGL runs on CPU via SwiftShader; on-3D time multipliers are severe (estimate 10–50×). If the ≤10% 3D share grows or quality demands rise, a GPU worker (cloud GPU or local) becomes necessary.
- **Diffusion-model fine-tuning / LoRA training** for consistent characters or locked styles (not installed; would need GPU + new toolchain).
- Bulk video analysis at scale (per-frame optical flow over full reels is CPU-bound; fine for QC, impractical for large batches).
- Anything requiring >1.9 GB in-memory frame buffers (long RAM previews, 4K compositing).

### 13.5 What is currently impossible or impractical
- **Always-on background workers in this sandbox** (turn-scoped process lifetime) — by design; use remote compute instead.
- **True photographic video / live-action integration** — out of scope of the toolchain and the channel's identity.
- **Character-driven animation** (lip-sync, walk cycles, acting) at production quality — deliberately deprioritised by the operator and not supported by current rigs; would need a new asset class + rigging system.
- **Deterministic style consistency across generated images** without manual QC (no seed control on the generation API) — mitigated but not solved by prompt templates + post-normalisation.
- **Seamless ≥100 MB deliverable upload via the Drive connector** (hard cap) — needs chunked/resumable path or compression.
- **Independently verified claims about the live Railway MCP server's internals** from this environment (see §6.3 unknowns).

---

## 14. CURRENT-vs-PLANNED SUMMARY & UNKNOWNS

| Capability | Current (verified) | Planned / proposed (NOT built) |
|---|---|---|
| 2.5D camera/parallax motion | ✅ production-proven (reelforge + Remotion) | deeper diorama rigs |
| True 2D object-interaction animation | ❌ (transform/stage-level only) | **main engineering push** (rigged SVG/canvas, cel sequences) |
| Selective 3D | ⚠ Claude-side hyperframes only [U]; no local GPU | GPU worker if 3D share grows |
| Image generation | ✅ built-in, 10/turn, filter constraints | consistency tooling (reference banks) |
| Distributed rendering | ❌ | **Compute Manager** (3× Railway Free, sandbox workers) |
| YouTube API | ❌ deferred by operator | re-enable when operator lifts the hold |
| Long-form pipeline | ⚠ text/research stage only | 16:9 engine (chapters, maps, timeline) |
| QC/gate | ✅ automated 11-hard/7-soft + visual QC | style-refresh re-baselining if identity changes |

### Unresolved questions for the reviewer to weigh
1. Railway sandbox custom-image support (determines worker boot strategy) — untested. [P]
2. Sandbox VM billing rate ambiguity ($40 vs $50 per vCPU/mo equivalent) — capacity math used the pessimistic figure. [P]
3. Exact tool surface of the live Railway MCP server — not inspectable from this lane. [U unknown]
4. Formal peak-RAM number for sustained warm renders — bounded but not measured. [E]
5. Operator snapshot vs workspace record discrepancy (§8.2: 9 vs 10 published; duration range) — flagged for the operator to reconcile. [U vs V]
6. Style identity refresh (operator-initiated discussion at report time): direction text ("Vintage Scrapbook / Victorian Field-Journal") is the most concrete statement so far; final scope (slight vs major) undecided at report time. [U]
7. Whether the intended 50–55% "proper 2D" share is per-video or per-channel average — affects rigging investment. [U unknown]

---
*End of report. Prepared as an information artifact only; no MCP, service, or pipeline was modified.*

---
## ADDENDUM 2026-12-14 (post-report source-level skill audit)
Corrections from the deeper skill-repo audit run afterwards (recorded in `PROPOSAL-ANIMATED-DOC-SYSTEM.md`, Part 3.1): (1) **anidoodle's FULL engine v0.10.2 IS present locally** (`productions/reference/skills/anidoodle/skills/anidoodle/engine/` — the `directory/` copy is guides-only; engine's node_modules are not installed); (2) **algorithmic-art is ABSENT** — only the repo README exists in the workspace, the skill implementation does not; (3) cinematic-skill's engine requires `skia-python`, which is not installed (§5's "MISSING" list stands, this adds one). The §5.3 "staging-level" bench verdict otherwise stands. The report remains a point-in-time artifact for the external reviewer.
