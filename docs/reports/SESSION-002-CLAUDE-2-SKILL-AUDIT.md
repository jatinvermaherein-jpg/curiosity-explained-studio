SKILL-AUDIT PART 1/3 — SUMMARY + LICENCE BLOCKERS (claude-b, SESSION-002 lane 2)
Method: read real files under /mnt/skills/plugin-files/arena-skills (read-only copy as uploaded). Nothing installed, nothing executed except grep/ls/cat. Labels: VERIFIED = seen in a file here; SUGGESTION = my judgement. Provenance tags: [Verified] [Estimated] [Proposed] [Unknown].
Scope caveat: this is the repacked upload, not upstream. Some folders differ from what READMEs describe (see PART 2). I did NOT compare against GitHub. Nothing below is "validated" by running; all is source-inspected.

0. ONE-LINE VERDICTS
- algorithmic-art: VAPOURWARE. 361-byte SKILL.md stub + a copy of Anthropic's generic skills-repo README. No engine, no templates, no p5.js. Your earlier assessment is CONFIRMED. [Verified]
- anatomy: real, MIT. Isometric SVG/WebGL figure kit + audit scripts. Examples folder missing in this copy. Low fit for our paper-plate style.
- anidoodle: real, Apache-2.0. Node + three.js + headless Chromium (Playwright) + ffmpeg. NOT Skia (correction to the brief, see PART 2 section 2.3).
- cinematic-skill: real, MIT. Python + skia-python + ffmpeg. Two blockers: unsafe font-download host, and a mixer that processes the voice.
- huashu-art-motion: real, MIT (+OFL fonts). Python/uv + Playwright + OpenCV. Chinese-language instructions. Cloud voice-clone path to reject.
- lemo-opuscar: real but MIXED LICENCE. Docs are NON-COMMERCIAL. This is the main licence blocker.
- stick-scene: real, MIT, tiny (one JS runtime). Wrong aesthetic for us (stick figures).

1. LICENCE TABLE (priority 1)
| Repo | Declared licence [Verified source] | Blocker? |
| algorithmic-art | none declared; README is Anthropic's repo README ("many skills Apache 2.0"), no LICENSE file here | Unknown licence, but moot: nothing to use |
| anatomy | MIT (LICENSE; SKILL.md frontmatter "license: MIT"), (c) 2026 Ryan | No |
| anidoodle | Apache-2.0 (LICENSE + NOTICE), (c) 2026 Alex Greenshpun; vendored three.js 0.170.0 MIT; optional sound pack: instruments CC0 (VCSL), rooms CC BY 4.0 (OpenAIR, York) | No blocker. Duty: if a film uses an OpenAIR room, carry the CC BY 4.0 credit (text in references/music/sounds-licenses.md). Apache NOTICE must travel if we redistribute the code |
| cinematic-skill | MIT, (c) 2026 exploraX | No licence blocker, but PROVENANCE MISMATCH: scripts and install.sh point to github.com/Moh4696/cinematic-skill; LICENSE names exploraX [Unknown whether same person/org]. skia-python licence is not in these files [Unknown; Estimated BSD-3 from memory, confirm before relying] |
| huashu-art-motion | MIT, (c) 2026 alchaincyf; bundled fonts are NOT MIT, each SIL OFL 1.1 (LICENSES.md + OFL.txt); three.min.js carries SPDX MIT | Soft: scripts/engine/reference_films/{painted_room,rick_morty,spacex} (1.2 MB) have no licence stated and one is a Rick and Morty recreation [Unknown]. Do not reuse them. |
| lemo-opuscar | MIXED (LICENSE + REUSE.toml): code = MIT; every *.md (incl. SKILL.md, all style STYLE.md/DEMO.md, guides) and the image-generation prompts = CC BY-NC 4.0; demo films, subtitles, posters, stills = CC BY 4.0 with third-party material excluded; Clawd (Anthropic's character) and six TTS narration tracks excluded from any licence | YES, conditional (see 2) |
| stick-scene | MIT, (c) 2026 Kamran Ahmed | No. Runtime fetches Balsamiq Sans from fonts.googleapis.com (OFL) |

2. LICENCE BLOCKER A — lemo-opuscar docs are CC BY-NC 4.0 [Verified: LICENSE rule 2, REUSE.toml table 2]
What the licence lets us do: make our own films, commercial included, with no credit needed (LICENSE "FILMS YOU MAKE"). Also read/follow/copy/adapt the docs to make our films and put them in "the project files you deliver for that film" (ADDITIONAL PERMISSION).
What it does NOT let us do: share docs or adapted versions beyond the people on the film and those project files; sell them; or put them (whole, part or adapted) "into a product or service run for commercial advantage, paid or not" without a commercial licence (email in LICENSE: lemomo.studio@gmail.com).
Why it matters: our channel is monetised. A studio "parts registry" or "Animation Lab" that stores adapted lemo style docs and prompts as reusable assets is not clearly inside the permission. SUGGESTION: treat lemo docs as read-only reference; re-derive any technique in our own words/code; do not copy style docs or prompts into the registry. Anything we want to adopt verbatim = ask the user whether to request a commercial licence (his decision; zero-budget rule applies). The MIT code in core/ tools/ styleboard/ is free to reuse.
Also: LICENSE says full texts live in LICENSES/, but that folder is ABSENT in this copy [Verified: ls]. Only core/tts/LICENSE-Apache-2.0.txt is present. We could not check the CC texts locally.
Other exclusions to remember: Clawd character (Anthropic-owned) appears in some demo code/films, do not reuse; Microsoft Edge TTS and Doubao TTS narration tracks carry no licence.

3. LICENCE / SAFETY BLOCKER B — lookalike download host [Verified present in files; cause Unknown]
The string https://rawgithubusercontent.com/ (no dot between "raw" and "github"; the real host is raw.githubusercontent.com) appears in:
- cinematic-skill/skills/cinematic-film/scripts/get_fonts.py lines 23-24: downloads Bebas Neue and Homemade Apple .ttf and writes them into the project with NO checksum. Font files are parsed by Skia/FreeType, so a swapped file is a real risk.
- cinematic-skill/README.md line 71: `curl -fsSL https://rawgithubusercontent.com/Moh4696/cinematic-skill/main/install.sh | bash` (pipe-to-shell). Note install.sh line 5 comment has the correct host.
- lemo-opuscar/styleboard/fonts/fetch.py line 19 (this one pins a commit AND sha256 per font, so a wrong host would fail the hash check, if verification is enforced).
- huashu README banner images (4 languages): cosmetic.
Possible causes: upstream typo, or a rewrite done when these folders were repacked for claude.ai. The pattern across three unrelated authors suggests a packaging artifact, but I cannot prove it. Treat as BLOCKER until arena confirms against the upstream repos: do not run get_fonts.py or the curl|bash line. SUGGESTION: supply OFL fonts from a local, hash-checked copy instead (the channel needs Devanagari-capable and Roman Hinglish faces anyway).
(Parts 2/3 and 3/3 follow.)

SKILL-AUDIT PART 2/3 — PER-REPO: CODE vs README, DEPENDENCIES, REUSABLE PARTS (claude-b)
ENV SPEC used: Debian 13 x86_64, 2 vCPU, 1982 MB RAM, no swap, no GPU, no admin, Python 3.13.18, Node 20.20.2, /tmp 992 MB fast, network FS 18.9 MB/s, zero budget.
Rule of thumb for this env: any renderer worker above ~0.9 GB risks the OOM killer (no swap). Run ONE worker.

2.1 algorithmic-art
1) Code vs README: SKILL.md is 361 bytes: "Read README.md and the other included reference files" but there are none. README.md is the generic Anthropic skills-repo README (marketplace commands, disclaimer). No generator, template, viewer or p5.js file exists. VAPOURWARE as shipped. [Verified: 2 files total]
2) Licence: none shipped. Unknown. 3) Deps: none. 4) Reusable: nothing. SUGGESTION: REJECT; if we want generative art, write our own small canvas/Skia generator rather than wait for this one.
5) Provisioning: n/a.

2.2 anatomy (MIT)
1) Claims vs code: README/SKILL promise isometric SVG figures with four-tone shading, painter's-order, audit, WebGL turn mode, PDF print sheets. Code present: kit/ (iso-kit, lathe, tube, turn, gl, canvas-painter, audit), scripts/ (capture, drive, lines, print, session, ~40 *.test.mjs), references/. GAP: SKILL.md says "Eight complete examples ship with the skill" (arcade-cabinet, raptor-engine, turning-dial...) but anatomy/examples/ is MISSING in this copy [Verified: ls]. So we have the kit but not the worked examples the method depends on.
2) Licence: MIT. 3) Deps: Node 20.10+ (ok on 20.20.2) and Chrome/Chromium for checks; scripts start headless Chrome with --allow-file-access-from-files and drive.mjs runs arbitrary JS passed to it (SECURITY.md says so): point only at our own pages. publish.mjs does `git push --force` to a GitHub repo: NEVER run (violates "no sharing/publishing"). Chromium is the heavy part [Unknown RAM; Estimated 0.5-1 GB per page].
4) Reusable: kit/audit.mjs ideas (clearance/overlap checks) and the "line ends on a stroke" lint are good QC patterns; lathe/tube for drawing machine parts (pressure-cooker cutaway). Fit: LOW for the paper-plate look; it makes crisp technical solids. SUGGESTION: REJECT as pipeline; keep as reference for a future "how it works" cutaway Short only.

2.3 anidoodle (Apache-2.0)
1) Claims vs code: "illustrations, animations and films drawn entirely in code" with a gate/QC. Code is substantial: engine/src (~4.9 MB), tools/ (still, emit, gate, render, narrate, captions, motionscan, popscan, avsync, deadair, framecheck...), 60+ style cards, workflows (explainer, narration, long-film, review). render.mjs: seeks the page frame by frame in headless Chromium via Playwright, pipes to ffmpeg, then VERIFIES. Motion blur options, poster-frame, multi-aspect (--shapes 16x9,9x16). Plausibly real; I did not run it [source-inspected only].
CORRECTION TO THE BRIEF: anidoodle has NO Skia-Python dependency. `grep -ri skia` over the whole folder returns nothing. Skia-Python is cinematic-skill only. [Verified]
Layout note: SKILL.md is at repo root, skills/anidoodle/ has no SKILL.md here (repack flattening) [Verified]; path references inside docs may not resolve [Unknown].
2) Licence: Apache-2.0 (+ CC0/CC BY sound pack, see PART 1). 3) Deps [Verified, engine/package.json]: dependencies esbuild 0.25.12, three 0.170.0; dev playwright-core 1.63.0, typescript 5.9.3; OPTIONAL @remotion/* 4.0.522, react 19.3.0. A Chromium/chrome-headless-shell build is required (not bundled). GPU: adapter passes --use-angle=swiftshader --use-gl=angle --enable-unsafe-swiftshader --ignore-gpu-blocklist (CPU GL): works without a GPU but slow [Estimated]. ffmpeg required for encode. Narration tool needs a whisper.cpp model (~148 MB, MIT) if used: we do not (VO is the user's). Remotion: optional; its own licence terms for companies are NOT in these files [Unknown, check before use]; it also failed to install earlier in my sandbox. SUGGESTION: install with --omit=optional.
4) Reusable (top candidates): tools/gate.mjs + gaterules/framerules (frame QC), motionscan/popscan (detect pops/jumps), deadair.mjs, avsync.mjs, captions.mjs, filmshape.mjs, character-check; references/motion-grammar.md + craft-bar.md; --poster-frame (Frame 1 = thumbnail law) and --shapes 9x16 are directly useful. Style cards (woodcut, scratchboard, paperCraft, blueprint) are idea sources for plates.
Caution: anidoodle's default look is code-drawn; our locked v4 look is generated watercolour plates + parallax. We would use its QC tools and timeline ideas, not its art.

2.4 cinematic-skill (MIT)
1) Claims vs code: "one continuous camera over one world, drawn with Skia" for documentary-style films. Code real: scripts/engine.py (Skia raster, camera, text, wear), render.py (multi-worker, pipes RGB to ffmpeg, joins chunks), captions/burn_captions, make_map (TopoJSON to map), fetch_commons (Wikimedia, with credit/licence fields: matches our claim-sheet habit), build_narration/build_sfx/mix_soundtrack, check_setup, template + wright-flyer example project, tests/check.mjs. Layout: SKILL.md at root but scripts sit under skills/cinematic-film/ (no SKILL.md there) [Verified]; whether the doc's script paths resolve is [Unknown].
VOICE RULE CONFLICT [Verified, mix_soundtrack.py lines 70-90]: the mixer applies sidechain ducking, an acompressor, alimiter and two-pass loudnorm to the whole mix including the narration track. That breaks our law (VO 100% untouched: no gain, limiter, loudnorm; no ducking). build_narration.py also trims/normalises takes with ffmpeg filters (lines 53-89). RULE: do NOT use either on the voiceover. mix_soundtrack.py is only usable for a music/SFX-only stem that arena mixes separately.
Network in scripts: get_fonts.py (blocker B), make_map.py pulls TopoJSON from cdn.jsdelivr.net, fetch_commons.py from commons.wikimedia.org (fine, but allowlist in our env is [Unknown]).
2) Licence: MIT (provenance mismatch, PART 1). 3) Deps [Verified requirements.txt]: skia-python>=87.6 (tested 144.1), numpy>=1.24, pillow>=10, scipy>=1.10 (optional); ffmpeg+ffprobe with libx264, loudnorm, sidechaincompress (check_setup enforces). Python 3.13 wheel for skia-python: [Unknown]. Memory per upstream performance.md: ~0.6 GB/worker at 720p, ~0.9 GB at 1080p including encoder (measured by the authors on 16 GB, not on our box). Our 1080x1920 has about the 1080p pixel count => ~0.9 GB [Estimated]. Math: 1 worker ~0.9 GB fits 1982 MB; 2 workers ~1.8 GB plus OS and Python = OOM risk. Use --workers 1. Speed: CPU-only Skia on 2 vCPU: expect slow; the doc's own note says a 38 s draft went from 22 min to 3 min after optimisation [Verified in doc]; our rate is [Unknown], measure with a 5 s probe first.
4) Reusable: engine.py camera/parallax model (closest in spirit to our 2.5D layers), captions engine, burn_captions, make_map (sepia atlas maps for the WW1 long video), fetch_commons (licence-tracked archival images), split_takes/make_beats (VO breakdown ideas), render.py chunked-worker pattern, check_setup.py pattern. Most promising of the 7 for our channel.

2.5 huashu-art-motion (MIT + OFL fonts)
1) Claims vs code: "36 implemented styles + 16 research recipes, 9 explainer animation grammars, 8 renderable from VO parameters, VO full-film code, framing checks". Code real: scripts/engine (engine.js, transitions.js, eras.js, clip.html, render.py, audit_clip.py), qa.py (stability/efficiency/motion/smoothness numbers), film_gate.py (measures "PPT page-flip feel"), storyboard_lint.py (checks screen numbers vs VO script), subzone_gate.py, key_green.py (green-key), deliver.py (red-light gate), 55 style recipes. GAPS: SKILL says engine/examples/<grammar>.json to copy from; scripts/engine/examples/ is MISSING [Verified]. SKILL.md body is Chinese and has an "open tier" (assumes Opus 5.5 or stronger) and a "track tier" for other models; arena would need translation help [SUGGESTION].
2) Licence: see PART 1. Style recipes imitate named artists and studios (Ghibli, South Park, Rick and Morty, Kirby). SUGGESTION: only use public-domain painters (Giotto, Rembrandt, Seurat etc.); never name a living studio's look in a prompt.
3) Deps [Verified PEP 723 headers]: uv; numpy, pillow, opencv-python-headless, playwright (qa.py, render.py), fonttools (font subsetting), soundfile/scipy in places. render.py: local http server + headless Chromium + canvas readback + ffmpeg, default 60 fps, CRF 14. Cloud: openspeech.bytedance.com (Volcengine voice-clone TTS "koubo"), needs account credentials (VOLC_KOUBO_DEFAULT_SPEAKER). REJECT that path (voice is user-recorded; no paid/cloud). Memory: Chromium + OpenCV on 2 GB [Unknown; Estimated 0.8-1.2 GB]; run QA scripts one at a time.
4) Reusable: film_gate.py and storyboard_lint.py concepts are directly relevant to our retention law (flags slide-flip feel; checks on-screen numbers against VO). subzone_gate.py (caption safe zone), key_green.py (key to alpha; our white-key sprites), qa.py numbers, fetch_reference.py (pulls public-domain originals from Wikimedia Commons into a palette + contact sheet; good for archival plates with a licence trail), color-palette.md, camera-language.md.

2.6 lemo-opuscar (MIT code / CC BY-NC docs)
1) Claims vs code: library of ~100 film styles, "each style ships a prompt and a demo film made entirely in code". The skill is a launcher: setup.sh clones the library from github.com/lemomo-ai/lemo-opuscar (sparse, --depth 1) then installs tiers. This upload already contains the library (core/, styles/ with ~100 entries, tools/, styleboard/, plugin/); LICENSES/ dir missing. Demo source is "not meant to be rendered" (SKILL.md line 22): it is for reading techniques.
2) Licence: PART 1 blocker A. 3) Deps [Verified]: core tier numpy, scipy, soundfile, soxr, pillow, fonttools; voice tier kokoro-onnx (its comment says Python 3.11-3.13), edge-tts (ONLINE Microsoft service), faster-whisper, av<19; music tier numba; dev tier librosa; Node: playwright-core ^1.63, three ^0.170. Also needs Chromium and ffmpeg. fonts/fetch.py: pinned commit + sha256 but host string issue (blocker B). Kokoro model weights are downloaded separately [Unknown size].
4) Reusable (code only, MIT): core/audio (sampler, pluck: SFX synthesis), core/post, core/render, core/image, tools/. Of most interest: SFX/impact synthesis for our whisper-level sound stem. Docs = reference only. Do NOT use edge-tts or Doubao TTS for anything (online services; narration tracks are explicitly unlicensed).

2.7 stick-scene (MIT)
1) Claims vs code: a <stick-scene> canvas web component, dependency-free. Code real: runtime/stick.js (44 KB), templates, scripts/frames.mjs + motion.mjs (contact sheet and motion check via Playwright, its comment pins 1.56.1), ~20 sample scenes. It is a web-widget product for landing pages, not a video renderer.
2) Licence MIT. 3) Deps: none at runtime; fetches Balsamiq Sans from fonts.googleapis.com at runtime (line 1167): fails offline, falls back. 4) Reusable: the motion.mjs idea (check a scene frozen at several moments + page errors) is a cheap QC pattern; art style does not match ours. SUGGESTION: REJECT.
(Part 3/3 follows: provisioning, PROPOSED-COMPONENTS, appendix, not-checked.)

SKILL-AUDIT PART 3/3 — PROVISIONING (no installs), PROPOSED-COMPONENTS, APPENDIX, NOT CHECKED (claude-b)

4. PROVISIONING READINESS [all Proposed; nothing was installed or run]
4.1 cinematic-skill (Skia-Python path)
Needs: (a) pip user-site install of skia-python, numpy, pillow (scipy optional). No admin needed if a cp313 manylinux wheel exists [Unknown: confirm]. (b) ffmpeg + ffprobe with libx264, loudnorm, sidechaincompress; if absent and no admin, a static build in ~/bin [Unknown if present]. (c) Fonts from a local hash-checked copy, NOT get_fonts.py. (d) TTS (espeak-ng) is optional and irrelevant: VO is the user's.
Non-installing pre-flight checks to run first [Proposed]:
  - python3 -m pip install --dry-run --only-binary=:all: skia-python numpy pillow   (resolves wheels, installs nothing; tells us if a Python 3.13 wheel exists)
  - ffmpeg -hide_banner -encoders | grep libx264 ; ffmpeg -hide_banner -filters | grep -E "loudnorm|sidechaincompress"
  - free -m (confirm ~1982 MB, no swap)
Run plan if green: --workers 1, --size 1080x1920, 5 s probe first, measure s per frame and peak RSS (/usr/bin/time -v), then decide. Work in /tmp (992 MB); keep chunk outputs short and clean between runs; write only the final to the slow network FS. Chunk file sizes [Unknown].
4.2 anidoodle (Node + Chromium path; NO Skia)
Needs: (a) cd skills/anidoodle/engine && npm ci --omit=optional (esbuild 0.25.12 ships a prebuilt native binary; three 0.170.0; devDeps playwright-core 1.63.0 + typescript). Skip Remotion. (b) A Chromium / chrome-headless-shell build: `npx playwright-core install chromium` downloads to ~/.cache (no admin) but needs Playwright's download host on our network allowlist [Unknown] and system shared libs (libnss3, libatk, libgbm, etc.) that normally need root to install [Unknown: BIGGEST RISK]. If missing and no admin, anidoodle and huashu render/QA and anatomy checks all stall together. (c) ffmpeg as above.
Pre-flight [Proposed]: `npm view playwright-core@1.63.0 version` (network reachability); after any browser download, `ldd <chrome-headless-shell> | grep "not found"` before trusting it.
Run plan: --workers 1; GL args already select SwiftShader (CPU); expect slow; 5 s probe first.
4.3 Cheapest path (SUGGESTION): you already have reelforge v7.4. Provisioning a second renderer buys us little. The no-browser pieces are cheap and useful NOW: anidoodle motionscan/popscan/deadair import only node:child_process + ffmpeg frame grabs (greyFrames), so they run on a finished mp4 with Node + ffmpeg [Verified from imports; untested]; huashu film_gate.py/storyboard_lint.py need numpy + opencv-python-headless only, and no Chromium (deliver.py gates on a finished mp4) [Verified from headers; untested]. Start there.

5. PROPOSED-COMPONENTS (integrate / reject) — priority order
INTEGRATE (after the stated condition; all untested):
1. huashu film_gate.py + storyboard_lint.py + subzone_gate.py (MIT): slide-flip-feel metric on rendered mp4; on-screen-number vs VO-script check; caption safe-zone. Fits retention law and "engine-rendered text" law. Condition: pip user install numpy + opencv-python-headless (check wheel on 3.13 via --dry-run); translate Chinese docstrings/flags; thresholds were calibrated on 45 s+ films (FILM_GATE_MIN_S=20) so Shorts may read noisy [Verified in code comment].
2. anidoodle tools/motionscan(-core), popscan, deadair (Apache-2.0, keep NOTICE if copied): pop/jump/dead-air/dissolve scans. Condition: Node + ffmpeg only; verify on one reelforge render. Could complement my seam-gate.mjs.
3. cinematic make_map.py + fetch_commons.py (MIT): sepia atlas maps and licence-tracked archival plates for the WW1 long video (Register A maps; fetch_commons writes credit + licence per plate). Condition: Python 3 stdlib + Pillow; allowlist for commons.wikimedia.org and cdn.jsdelivr.net [Unknown]; keep PD/CC-only filter; we still hand-verify each image licence (World History Encyclopedia NC photo lesson).
4. anidoodle --poster-frame idea (frame 0 = thumbnail, dissolve into real opening by frame 6): port the idea into reelforge, not the code.
5. cinematic engine.py camera model and captions.py as design reference for the parallax/camera spec (read, do not adopt Skia unless the probe is green).
6. lemo core/audio sampler/pluck (MIT code) as SFX source for the whisper stem: LOW priority; check the sample-library licences first; numba tier rejected.
REJECT:
- algorithmic-art: vapourware (nothing to integrate).
- stick-scene: wrong aesthetic, web widget.
- anatomy as a pipeline: wrong look, examples missing, publish.mjs force-pushes to GitHub (sharing violation). Keep only as a future cutaway reference.
- lemo docs/prompts into our registry: CC BY-NC (blocker A). Reference only; re-derive in our words; any verbatim adoption needs the user to decide on a commercial licence.
- cinematic mix_soundtrack.py and build_narration.py on the VO (ducking, limiter, loudnorm, trim: breaks VO-untouched law); get_fonts.py and the curl|bash README line (host issue, blocker B, no checksum).
- huashu Volcengine voice-clone (cloud, credentials), lemo edge-tts/Doubao/kokoro for narration (VO is the user's), huashu reference_films (unlicensed, one is a recreation of an existing show).
- Remotion (optional dep; licence terms unseen; failed install earlier).
- Any style recipe or prompt that names a living studio's look (Ghibli, South Park, Rick and Morty, Kirby) or any character: our no-known-character rule.

6. APPENDIX (secondary, light)
- hyperframes-plugin (361 files): plugin.json v1.0.0 "deduped, frontmatter fixed, for claude.ai". NO LICENSE/NOTICE file in the folder [Verified: find]. Upstream licence [Unknown]; I have used its skills as doctrine only. seam-gate.mjs starts and prints usage; never run on a real project.
- ffmpeg-skill-plugin (266 files): MIT, (c) 2026 kajisho5 [Verified]. PRIVACY.md says local-only, no telemetry [Verified]. Needs FFmpeg 6.1+ and Python 3.10+, stdlib only (per its description). My 1 s test clip worked earlier.
- yt-channel-skills-plugin (5 files): our own channel-claim-sheet, channel-motion-spec, channel-style; no licence file (internal).

7. NOT CHECKED (honest list)
- I ran NO project code or tests (no render, no check_setup, no npm/pip). Everything is source reading plus grep/ls.
- I did not compare this upload to upstream GitHub, so repack differences (missing anatomy/examples, huashu engine/examples, lemo LICENSES/, SKILL.md placement in cinematic and anidoodle) could be packaging losses rather than upstream state.
- File-level licence scan was grep-based: only 4 files carry SPDX headers (two three.js builds, lemo REUSE.toml, lemo directory.py). Binary assets (images, fonts, audio) were not provenance-checked beyond the manifests named above.
- Not read in full: 55 huashu recipes, 60+ anidoodle style cards, ~100 lemo styles, most of anidoodle's 1359 files. No obfuscation or malware sweep beyond grep for network hosts, installers and eval-like patterns in the scripts named above; anidoodle's PROVENANCE.md claims a forensic scan of vendored three.js (not re-verified).
- Transitive dependency licences and CVEs: not checked (no lockfile audit run). skia-python licence and Python 3.13 wheels, Remotion licence, Playwright download host reachability, kokoro weight sizes: Unknown.
- The cause of the rawgithubusercontent.com strings (upstream typo vs repack artefact): Unknown. Please confirm against upstream before anything touches those scripts.
DONE. Draft copy of all three parts is in my scratchpad (claude-b sandbox only). I cannot write to docs/reports/ in your repo, please transcribe. - claude-b