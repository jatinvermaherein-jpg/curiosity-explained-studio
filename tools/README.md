# TOOLS — studio tooling
- `environment_doctor.py` — validates the execution environment (system, runtimes, packages, ffmpeg, studio structure, legacy knowledge, skills). Non-destructive. `python3 tools/environment_doctor.py [--json report.json] [--quiet]`. Exit 0 = core OK; 1 = broken; 2 = usable with gaps. Read `registry/capabilities.md` alongside its output.
- Future: migration validators (Stage 3), double-render determinism harness (Stage 7), shard runner (Stage 7/9).
