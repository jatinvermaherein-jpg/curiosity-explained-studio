# EXTERNAL INPUTS — everything the repo needs from outside itself (lane-1 finding E20)

_Rebuild recipes depend on these. Verify SHA-256 before use. Drive IDs cited per NAME+ID law. Status [Measured] = hashed 2026-12-14._

| Input | Where | Identity | Status |
|---|---|---|---|
| wrinkly-artwork.zip (68,859,222 B) | Drive Reel Packs | `1x8fu_9sC9s-JiKiryQka1UXiENDC9vLB` (note: canonical ID `1x8fu_9sC9s-JiKiryQka1UXiENDc9vLB`) | [Verified] restored 2026-12-14, 72 artwork + shared files match zip |
| wrinkly-plates.zip (46,221,932 B) | Drive Reel Packs | `17t4dr5cmZLOT-Zzbp0bHnrL0E35Zsu7V` | [Verified] 14 plates restored |
| wrinkly-sources.zip (2,129,983 B) | Drive Reel Packs | `1-tqK2b6eBn2E-3FuSKeeqVO8qacfAJfZ` | [Verified] top-level sources re-extracted |
| vo.wav (2,587,244 B) | `productions/wrinkly-fingers/` + Drive | `15_lEjBHI3fZf-GIeT5PsVgh6hl0fgUda` | sha256 `ce5307173fd71e789…` [Measured] |
| shipped build-spec.json | inside sources zip + production folder | sha256 `4da925d1942b983a…` [Measured] — CANONICAL (regen differs, register D1) |
| shared-kit fonts (Anton, Bree Serif, Caveat, LilitaOne, STIX Two Math, …) | `productions/reference/shared-kit/fonts/` | legacy shared-kit extraction | [Verified] staged for reelforge |
| Legacy node_modules + public/ + tsconfig/package.json | `productions/airplane-remotion-kit/` | T3 kit runtime | [Verified] symlinked for Remotion runs |
| imageio-ffmpeg 3.1.2 + bin/ffmpeg 8.1.1 | `/home/user/.pydeps` + `/home/user/bin` | PYTHONPATH/PATH activation (ONBOARDING §7b) | [Measured] |
| Reel 08 FINAL (74,096,464 B) | Drive Reel Packs | `1x5jCoBRfnFlUBL-wMPpnQfglG7xksttP` | [Verified] comparison reference; audio md5 `e0cf63e6…` |
| review-materials-session-002.zip (535,389 B) | Drive | `1WbQWVe25AUaZ_7whB7-toNb7qyAbbpba` | [Verified] review snapshot |

**Rule (MK-8 companion):** a future `rebuild.sh` must hash-check these before touching anything; gen-spec must write to `--out`, never in-place.

## 2026-12-19 — Claude 1 deliveries + owner-accepted briefs (folder 1sgwkus9QgZBB8f24ud_Bv5GUlelG7qHl)
- demoA-pack.zip `1L8GCUBF0HB82n5HaHOKh-otFkzpe2NKb` (622,149 B) — Demo A ManimCE cartoon pipeline → VERIFIED (§AF) → docs/MANIMCE-ILLUSTRATION-WORKFLOW.md committed.
- CABINET-OF-CURIOSITIES-BRIEF.md `1CzR0z8wfEAHX0sOQTsbmfzt7IqMBOtyv` (5,295 B) — **USER-ACCEPTED direction** → docs/briefs/.
- SOUND-DESIGN-BRIEF.md `15MqjcMFLG9xcvIMviz-Zn3MP8xF62JjF` (5,914 B) — **USER-ACCEPTED direction** → docs/briefs/.
- ww1-pack-lite.zip `1GGLZ8QhAn3qpq5ABBVNBZ27UQr1AV7Q5` (52,260 B) — WW1-V2-PRODUCTION-BIBLE.md + script-v2.5-proposed.txt (Belgium-4-Aug fix) + art-kit generators → docs/briefs/ (bible+script); full generators in google_drive/ww1-lite/.
- studio-look-pack.zip `10RW9nukzQuAt3FBnxoifRPxLq38bpg18` (6,003,454 B) — synth_sfx.py + 13 WAVs [UNAUDITIONED] + cabinet_concept.png + cabinet.py + look_pass/engrave/seam_audit. NOT yet re-downloaded (partial local copy at /home/user/studio-look-pack/).
- STUDIO-LOOK-BRIEF.md `1XCwhcLph_PPVygjZ5T-D2TXooVcSBuQ7` — already in docs/STUDIO-LOOK-BRIEF.md.
- Owner-accepted suggestions (via Claude 1, binding): (a) no new engine/kit until a video needs it; (b) phone-viewer priority: big shapes, motion clarity, first 2 s, sound; (c) sound = cheapest studio upgrade.
