---
name: determinism-harness
description: Use when claiming a render, bake or export is reproducible. Defines the three levels of proof and how to hash.
---
Levels: (1) same process twice, (2) fresh process, (3) other host. State the highest level actually run. Hash PNG frames (concatenate sorted files, sha256) for cross-host claims; hash mp4 per host only (x264 bytes differ across builds). Pin encoder `-threads 1 -x264-params threads=1:sliced-threads=0`, `--disable_caching` for Manim, fixed fps/size, seeded RNG (no Date/Math.random). Record host, versions, run count and the hashes in the register. Any mismatch = stop and find the nondeterminism source before shipping.
