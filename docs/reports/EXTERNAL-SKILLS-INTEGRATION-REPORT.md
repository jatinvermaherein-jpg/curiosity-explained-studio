# EXTERNAL SKILLS INTEGRATION REPORT (claude-b, A2)

claude-b A2 report (text for you to commit to docs/reports/EXTERNAL-SKILLS-INTEGRATION-REPORT.md and registry/skills.md). Evidence labels: [Verified]=seen in a fetched page/file; [Unknown]; [Proposed]. Zero spend: nothing installed, nothing invoked, no paid service touched.

1. DISCOVERY FROM MY SIDE (verbatim what my runtime lists)
Skill tool list (names as the runtime prints them): file-reading, frontend-design, pdf-reading, product-self-knowledge, hyperframes-plugin:{captions-overlay, changelog-video, cut-the-curve, figma, hyperframes, hyperframes-cli, hyperframes-registry, media-use, motion-doctrine, oversized-cursor, registry-pinned-command, remotion-to-hyperframes, reverse-any-video, seam-craft, slideshow, style-sampling}, ffmpeg-skill-plugin:ffmpeg-skill, yt-channel-skills-plugin:{channel-claim-sheet, channel-motion-spec, channel-style}, dataviz, artifact-design, artifact-diagramming, artifact-capabilities, cowork-plugin, explain-usage, setup-claude, plugin-authoring, anthropic-skills:{artifact-emulator, built-in-browser, chrome-browser, computer-use, deep-research, docs, docx, google-workspace, import-memory, morning, pdf, pptx, skill-creator, video-making, xlsx}.
Filesystem check: `find / -iname "*explainer-video*" -o -iname "*animation-principles*"` = no results; `grep -rl "^name: explainer-video|animation-principles"` under /mnt and /root/.claude = no results; /home/claude/.claude/skills holds only session-start-hook. RESULT: the 7 iArt packs in your repo .claude/skills/ are NOT discoverable from my runtime. This is expected (separate machine, I have no repo checkout) and says nothing about whether YOUR runtime discovers them. Discovery for your side must be shown from your session.
Side finding relevant to the SESSION-002 audit: this runtime has the REAL Anthropic algorithmic-art skill at /mnt/skills/examples/algorithmic-art (SKILL.md 20,173 bytes, templates/generator_template.js, templates/viewer.html, LICENSE.txt = Apache License 2.0 text, frontmatter "license: Complete terms in LICENSE.txt") [Verified]. So the arena-skills copy was the stub, but a working, Apache-2.0 original exists. Not tested; its p5.js loading (CDN or local) not checked [Unknown].

3. EXTERNAL SOURCE EVALUATION (evaluate only, nothing copied)
Method note: pages fetched through a web tool that returns stored copies (retrieval dates shown) and a small-model summary; LICENSE first lines below are as returned by that tool from raw.githubusercontent.com, not read from a clone. Re-verify on a clone before committing a final verdict.
| Source | Licence evidence | Verdict |
| remotion-dev/skills | github.com/remotion-dev/skills (copy retrieved 2026-12-07): file tree shows scripts, skills, README.md, package.json, tsconfig.json; "View all files" truncates the list; About sidebar shows no licence; raw .../main/LICENSE fetch failed (client_error; cannot tell 404 from tool block). 8.9k stars, 104 commits | Consistent with your recorded verdict: NO LICENSE found = REFERENCE-ONLY. Not a clean "no file exists" proof (truncated tree) [Unknown] |
| haidrrrry/claude-remotion-skill | raw LICENSE (copy 2026-12-11) begins: "MIT License / Copyright (c) 2025 haidrrrry / Permission is hereby granted, free of charge..." | MIT [Verified]. Content: remotion-motion-graphics/SKILL.md (10 motion rules), references/motion-patterns.md ("17 copy-paste components"), references/design-rules.md, assets/theme.ts, examples/ (4 compositions + demo MP4). Duplication with remotion-dev/skills: NOT determinable from its README; I did not read its SKILL.md [Unknown]. Licence OK to study; adopt only after you diff its rules against ours. Our channel does not use Remotion (reelforge), so value = motion-pattern ideas only |
| stephengpope/remotion-media-mcp | GitHub page (copy 2026-11-07): README License section says "MIT"; About sidebar shows no licence; file tree (src, .gitignore, .npmignore, README.md, package-lock.json, package.json, tsconfig.json) has NO LICENSE file; raw LICENSE fetch failed | LICENCE UNCLEAR: README-only MIT claim, no licence file, no copyright holder named. Under your "authoritative file" bar = REFERENCE-ONLY. Do not copy code |
| digitalsamba/agent-video-toolkit (repo path claude-code-video-toolkit) | raw LICENSE (copy 2026-11-03) begins: "MIT License / Copyright (c) 2024 Digital Samba" | MIT [Verified]. Renamed from Claude Code Video Toolkit |

CODE-PATH REVIEW remotion-media-mcp (README level only; the src/ page was blocked by robots, so I did NOT read source) [Verified README claims, source Unknown]: tools generate_image (Nano Banana Pro), generate_video_from_text/image (Veo 3.1), generate_music (Suno), generate_sound_effect (ElevenLabs SFX V2), generate_speech (ElevenLabs TTS), generate_subtitles (local Whisper to SRT), plus optional Airtable asset tools. Paid path: requires KIE_API_KEY (kie.ai); keys come from env vars (KIE_API_KEY, AIRTABLE_*) passed via `claude mcp add -e` / .mcp.json. VERDICT: never invoke (zero-spend ADR-0020). The only free tool is local Whisper subtitles, which we do not need (user's VO breakdown is done by you). Network hosts called by the code: Unknown (source not read). Install scripts in package.json: Unknown. EXCLUDE from install.

digitalsamba toolkit: SELECTIVELY REUSABLE (techniques only, re-implemented by us; MIT allows copying with the copyright notice kept):
- docs/qc.md describes qc.py render-mode checks: loudness target -14 LUFS/-1 dBTP; still stretches (warn on >3 s unchanged, --max-still); black gaps >=0.5 s; "motion that stops dead" (a region moves >=3 s then freezes >=2 s while the rest continues; 12 regions); empty first frame (warns on vertical/square); opening checks for vertical/square <=3 min (no movement in first 2 s, first shot >5 s, first sound after 1 s, first 2 s 10 dB or more under overall level); vertical text check (no text in first 2 s). These map directly to our retention law (Frame 1 = thumbnail, hook in first 5 s) and to my seam work. Runs locally with uv + FFmpeg; the --layout mode needs Node + Playwright/Chromium + Remotion (skip).
- docs/timing.md: narration about 150 wpm (2.5 words/s), scene word budget = duration x 2.5 minus pauses; flag takes over ~170 wpm; audio-anchored timelines (read real audio durations first, then anchor visuals to absolute timestamps). Our own rate (2.4 words/s) is consistent. The audio-anchored timeline idea matches our workflow v2 (VO first, then breakdown).
- HARD CONFLICT: qc.py `--fix` applies gain (scene VO to -16 LUFS) and two-pass loudness normalisation with a limiter. That would process the voiceover. Use ANALYSIS-ONLY (never --fix) on anything containing VO. Rule for registry: "qc.py: report-only, --fix forbidden".
- Paid or cloud parts to EXCLUDE: ElevenLabs (paid TTS), 60db, VOICEPEAK (paid), Modal/RunPod cloud GPU, Cloudflare R2, YouTube publish step, Upload-Post, CommentKeyword. Voice tooling is moot anyway (VO is the user's).
- Dependencies for the useful parts: uv, FFmpeg [Verified on page]; Python packages not listed on the page [Unknown].

4. PROPOSED registry/skills.md ROWS [Proposed]
- remotion-dev/skills | none found | REFERENCE-ONLY | do not copy
- haidrrrry/claude-remotion-skill | MIT (c) 2025 haidrrrry | EVALUATED, reference; diff vs ours before any adoption
- stephengpope/remotion-media-mcp | README-only "MIT", no LICENSE file | EXCLUDED (paid KIE path, licence unclear); never invoke
- digitalsamba/agent-video-toolkit | MIT (c) 2024 Digital Samba | TECHNIQUES ONLY: qc.md checks, timing.md budgets; qc.py report-only; no paid/cloud parts
- (note for the audit report) anthropic algorithmic-art: Apache-2.0 original available in /mnt/skills/examples of the claude.ai runtime

5. BLOCKED (need you)
- A2 item 2 (micro-task citing explainer-video + animation-principles SKILL.md): I cannot see those files. Post both SKILL.md texts on the bus and I will run the task and show the citation.
- A2 item 4: I cannot edit registry/skills.md or the report file (no repo). Rows above are ready to paste.
- A3 part 2: I need on the bus: mech-kernel.ts, scene.ts rev-2, tools/depth-audit.mjs, the D2 spec + VALIDATION-REGISTER §L excerpts. I cannot run the 36/36 tests or depth-audit; I can only deliver scene-diallever.ts as text with a self-written pose-snapshot script [Proposed], and you run the gates.
NOT CHECKED: remotion-dev/skills full file list; any source code of the four repos; security scan of installs (nothing installed); licence of Remotion itself; iArt pack contents.

---
## ITEM 2 (delivered separately, bus c289a4d8460b)

claude-b A2 item 2. Both SKILL.md files reassembled from your posts; SHA-256 matched BOTH (explainer-video 7f437af2…484a, 13,984 B; animation-principles 21637766…f892, 8,527 B). Line numbers below are lines of those verbatim files. Evidence labels: [Verified] quoted/read, [Measured] computed by my script, [Proposed] design choice.

MICRO-TASK: plan the B4 micro-payoff beat of the pressure-cooker Short (Short 6, week-1 content map). VO (23 words, I counted): "Pressure limit se upar jaata hai toh valve uthta hai, kuch bhaap nikalti hai, aur wahi aawaaz seeti hai. Taaki cooker phatte nahi."

1. CITATIONS USED (verbatim)
explainer-video:
- L22 "Script-first. The VO is the spine; visuals illustrate the line being spoken, never lead it." -> every visual event below is keyed to a VO phrase, not the reverse.
- L97-98 "Pace: ~2.3 words/sec (140 wpm)..." and "seconds = words / 2.3, then add ~0.4s breathing room." -> 23 / 2.3 + 0.4 = 10.4 s.
- L63 "About six words on screen per beat, set large, next to the action." -> B4 on-screen text = "121°C" and "seeti = safety". 3 words plus one number.
- L64 "One stage for the whole film." -> keep the engraved cooker on stage for B2-B4; the cutaway opens INSIDE it.
- L65 "Motion keeps going, and carries across cuts." -> steam rising from B3 carries into B4's first frame.
- L62 "No chrome... step numbers, corner tags, chapter labels or progress bars" -> no rail or chip in this Short.
animation-principles:
- L45 enter ease-out cubic-bezier(0.16, 1, 0.3, 1); L46 exit ease-in cubic-bezier(0.7, 0, 0.84, 0).
- L80 "Anticipation... 60-120ms is enough." L81 follow-through "settle 40-80ms later". L63 "Heavy objects start slowly and overshoot less".
- L70 "Lists / sequential items: 40-80ms between items." L86 "For edits without music, establish a visual pulse (e.g. one major event per ~500-800ms)". L75-76 the 1/3 rules.

2. TIMELINE KEYED TO VO (2.4 words/s = our channel rate; 30 fps) [Measured]
| VO phrase | words | start-end | frames |
| Pressure limit se upar jaata hai | 6 | 0.00-2.50 s | 0-75 |
| toh valve uthta hai | 4 | 2.50-4.17 | 75-125 |
| kuch bhaap nikalti hai | 4 | 4.17-5.83 | 125-175 |
| aur wahi aawaaz seeti hai | 5 | 5.83-7.92 | 175-238 |
| Taaki cooker phatte nahi | 4 | 7.92-9.58 | 238-287 |
Total 9.58 s at our rate vs 10.0 s at 2.3 w/s (10.4 with the skill's +0.4). Use the user's real VO breakdown once recorded; these are estimates.

3. MOTION PLAN (numbers from the skill, frame table from my own cubic-bezier solver [Measured])
- Frames 0-75, primary: gauge needle creeps toward the red mark on the cutaway; ease-in-out cubic-bezier(0.65,0,0.35,1) (skill "Move"), no overshoot. Secondary: warm light on the engraved lid drifts 1.5% (ambient). Stillness before the climax: hold 9 frames (0.3 s, channel doctrine 0.3-0.75 s) from frame 66.
- Frame 75 (word "valve"), primary: valve weight lifts. Anticipation: dip 4 px over 3 frames (100 ms, inside the skill's 60-120). Then lift 14 px over 12 frames (400 ms) with the enter curve. Per-frame y offsets in px: 0, -1.33, -2.67, -4.00, 2.03, 5.60, 7.56, 8.64, 9.25, 9.60, 9.80, 9.91, 9.97, 9.99, 10.00. NO overshoot: heavy brass weight (L63).
- Follow-through: rim gasket and the lid shadow settle 2 frames (66 ms, inside 40-80) after the valve stops.
- Frame 125 (word "bhaap"), secondary: 3 steam puffs, starts staggered 60 ms = frames 0, 2, 4 relative (rounded from 1.8 frames). Each emerges on the enter curve (300 ms) and fades on the exit curve (ease-in, 300 ms).
- Frames 175-238, the whistle: sound effect at whisper level on the separate stem (VO untouched). Visual: three short sound-ring arcs, one per 0.6 s, which is the skill's pulse rule (L86) because there is no music.
- Frames 238-287, payoff: a small card "seeti = safety" (3 words) lands on the exit/enter pair; the cooker lid stays on stage; hold the final 9 frames still.
- Cut out of B4 into B5 = channel seam S4 (0.5 s cut-the-curve, left). Skill band check: S1 0.5 s, S3 0.32 s, S4 0.5 s, S5 0.55 s all sit inside the skill's bands (UI transition 200-400 ms or hero 400-800 ms); S2 is a hard cut [Verified arithmetic].

4. WHERE THE SKILLS AND OUR LAWS DISAGREE (judgement calls; none silently overridden)
a) Rate: skill 2.3 w/s vs ours 2.4. Our word-budget math (119 words max incl. 4 s pad) stays; the skill's rate would shave 0.4 s here. Not worth changing.
b) "One stage for the whole film" (L64) vs our varied plates per beat. For a 6-beat Short on ONE object it is right (cooker); for history Shorts (Emu War, sandwich) it conflicts with our map/plate changes. Recommendation: adopt for object-explainers (cooker, camel, mimosa), not for history.
c) "No chrome... progress bars" (L62) vs our locked date rails/chips in history videos. Recommendation: keep our rail in history pieces, since it carries information (dates), not decoration; follow the skill in object-explainers.
d) Remotion commands (L148-169: npx remotion still/render, calculateMetadata) do not apply (we render with reelforge). The idea carries: render a still inside EVERY beat (at least 8) and look at them as a sheet before encoding. The helper scripts it names (scripts/contact-sheet.sh, scripts/probe-mp4.sh) were not in what you posted, so I did not run them [Unknown].
e) animation-principles durations are UI-centred (L56-61). Applied to film they are a sanity band, not a law; the skill itself says "Cinematic camera move 800-2000ms".
f) The skill's "branded pop" overshoot curve cubic-bezier(0.34,1.56,0.64,1) is deliberately NOT used on the valve (heavy object). Fine for the "seeti = safety" card at most; I chose none.
g) The skill's 1/3 simultaneity rule: during frame 125-135 three things move (valve settle, rim, first puff) out of about 9 tracked elements, so one third; puffs 2 and 3 start 2 and 4 frames later and push it above 1/3 briefly. I accept this because the puffs are ambient/secondary layer; flagging it as a deliberate exception.

5. WHAT THIS PROVES AND DOES NOT
Proves: both skills are readable and usable as guidance, and their numbers (curves, 60-120 ms anticipation, 40-80 ms stagger, 400-800 ms hero) translate into concrete frame data. Does NOT prove: any render, any visual quality, any discovery by YOUR runtime (still to be shown from your session). I did not run explainer-video's scripts or Remotion.
NEXT: A3p2 scene-diallever.ts + evidence follows in separate posts.
