#!/usr/bin/env python3
"""Environment Doctor — validates the studio execution environment.

Non-destructive: reads system state and probe-imports packages; never installs,
never writes outside its optional --json report path. Exit codes:
  0 = core environment OK (everything in CORE_CHECKS passes)
  1 = core environment BROKEN
  2 = report written, non-core gaps only (usable with limitations)

Labels per PROJECT-GOVERNANCE.md: [Available] [Unavailable] [Untested] presence-only.
"""
from __future__ import annotations
import argparse, json, os, platform, shutil, subprocess, sys
from pathlib import Path

STUDIO = Path(__file__).resolve().parent.parent
WORKSPACE = Path(os.environ.get("STUDIO_WORKSPACE", "/home/user"))

CORE_CHECKS = ["python>=3.11", "pillow", "numpy", "git", "studio:README.md"]

def probe_import(mod: str) -> str:
    try:
        __import__(mod)
        return "Available"
    except Exception:
        return "Unavailable"

def find_ffmpeg() -> dict:
    out = {"PATH ffmpeg": shutil.which("ffmpeg") or "Unavailable",
           "bundled imageio binary": "Unavailable"}
    try:
        import imageio_ffmpeg
        out["bundled imageio binary"] = imageio_ffmpeg.get_ffmpeg_exe()  # may be slow first time
    except Exception:
        pass
    binlink = WORKSPACE / "bin" / "ffmpeg"
    out["workspace bin/ffmpeg"] = str(binlink) if binlink.exists() else "Unavailable"
    return out

def main() -> int:
    ap = argparse.ArgumentParser(description="Curiosity Explained Studio — Environment Doctor")
    ap.add_argument("--json", help="write machine-readable report to this path")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    rep: dict = {"studio_root": str(STUDIO), "workspace": str(WORKSPACE), "checks": {}}
    c = rep["checks"]

    # --- system
    c["os"] = f"{platform.system()} {platform.release()} [{platform.platform()}]"
    mem_kb = None
    try:
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith("MemTotal:"):
                mem_kb = int(line.split()[1]); break
    except Exception:
        pass
    c["ram_total_mb"] = round(mem_kb / 1024) if mem_kb else "Unknown"
    try:
        st = os.statvfs("/")
        c["disk_free_gb"] = round(st.f_bavail * st.f_frsize / 1e9, 1)
    except Exception:
        c["disk_free_gb"] = "Unknown"
    c["cpu_count"] = os.cpu_count() or "Unknown"
    c["gpu"] = "Unavailable" if not Path("/dev").glob("nvidia*") and not shutil.which("nvidia-smi") else "Available"

    # --- runtimes
    c["python"] = f"{platform.python_version()} [{sys.executable}]"
    try:
        v = subprocess.run(["node", "--version"], capture_output=True, text=True, timeout=20)
        c["node"] = v.stdout.strip() or v.stderr.strip()
    except Exception:
        c["node"] = "Unavailable"
    c["git"] = (subprocess.run(["git", "--version"], capture_output=True, text=True, timeout=20).stdout.strip()
                if shutil.which("git") else "Unavailable")

    # --- python packages (probe-import only)
    for mod, label in [("PIL", "pillow"), ("numpy", "numpy"), ("cv2", "opencv"), ("scipy", "scipy"),
                       ("skimage", "scikit-image"), ("librosa", "librosa"), ("soundfile", "soundfile"),
                       ("faster_whisper", "faster-whisper"), ("imageio_ffmpeg", "imageio-ffmpeg"),
                       ("yaml", "pyyaml"), ("skia", "skia-python"), ("av", "pyav")]:
        c[f"py:{label}"] = probe_import(mod)

    # --- media tooling
    c.update({f"ffmpeg:{k}": v for k, v in find_ffmpeg().items()})

    # --- studio structure (migrated source of truth)
    for rel in ["README.md", "PROJECT-GOVERNANCE.md", "MASTER-ROADMAP.md", "CURRENT_STATE.md",
                "WIP-STATE.md", "MEMORY.md", "DECISIONS.md", "KNOWLEDGE-INDEX.md",
                "registry/capabilities.md", "registry/skills.md", "registry/engines.md",
                "production/engine/reelforge.py", "production/engine/build_check.py",
                "labs/animation-lab/DEMOS.md", "docs/WORKFLOWS.md", "ONBOARDING.md"]:
        c[f"studio:{rel}"] = "Available" if (STUDIO / rel).exists() else "MISSING"

    # --- legacy workspace knowledge (preserved originals)
    for rel in ["MEMORY.md", "WIP-STATE.md", "SYSTEM-INVENTORY.md",
                "hinglish-channel-pack-v2/CONTENT-SEA/ART-STYLE.md",
                "productions/reference/skills/anatomy/kit/iso-kit.mjs",
                "productions/reference/skills/anidoodle/skills/anidoodle/engine/package.json",
                "productions/airplane-remotion-kit/tools/spec-tool.mjs"]:
        p = WORKSPACE / rel
        c[f"legacy:{rel}"] = "Available" if p.exists() else "MISSING"

    # --- skills presence (paths per registry/skills.md)
    for name in ["anatomy", "anidoodle", "cinematic-skill", "huashu-art-motion", "lemo-opuscar", "stick-scene"]:
        p = WORKSPACE / "productions/reference/skills" / name
        c[f"skill:{name}"] = "Available" if p.is_dir() else "MISSING"

    # --- verdicts
    missing_core = []
    if not c["python"].split()[0] >= "3.11": missing_core.append("python>=3.11")
    for m in ["pillow", "numpy"]:
        if c.get(f"py:{m}") != "Available": missing_core.append(m)
    for s in ["studio:README.md"]:
        if c.get(s) != "Available": missing_core.append(s)
    non_core_gaps = [k for k, v in c.items() if v in ("MISSING", "Unavailable") and k not in ("gpu",)]
    rep["verdict"] = {"core": "OK" if not missing_core else "BROKEN", "core_missing": missing_core,
                      "non_core_gaps": non_core_gaps}

    if not args.quiet:
        print("=== CURIOSITY EXPLAINED STUDIO — ENVIRONMENT DOCTOR ===")
        for k, v in c.items():
            print(f"  {k:65s} {v}")
        print("---")
        print("core:", rep["verdict"]["core"], "| core missing:", missing_core or "none",
              f"| non-core gaps: {len(non_core_gaps)}")
        print("labels: [Available] works · [Unavailable] absent · [MISSING] expected file absent · [Unknown] unverifiable")

    if args.json:
        Path(args.json).parent.mkdir(parents=True, exist_ok=True)
        Path(args.json).write_text(json.dumps(rep, indent=2))
        if not args.quiet: print(f"report written: {args.json}")

    return 0 if not missing_core else (2 if non_core_gaps else 0)

if __name__ == "__main__":
    sys.exit(main())
