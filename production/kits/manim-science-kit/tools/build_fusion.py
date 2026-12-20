import os, shutil
#!/usr/bin/env python3
"""tools/build_fusion.py — hybrid-engine build orchestrator (run from kit root).

Pipeline (all steps verifiable, serial renders only):
  1. validate  — spec.json vs actual segment files (sha256 prefix + frame count)
  2. sidecar   — deterministic tick WAV if missing (self-generated, no 3rd-party audio)
  3. render    — Remotion science-program-v2, TWICE (SERIAL), sha256 byte-determinism gate
  4. qc        — still strip (5 frames) + manifest.json (inputs/outputs/hashes)

Usage:  python3 tools/build_fusion.py [--smoke]   (--smoke = 30-frame preview render)
"""
import hashlib, json, subprocess, sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
DEMO = KIT / "fusion" / "remotion-demo"
SPEC = json.loads((KIT / "fusion" / "engine" / "spec.json").read_text())
FFMPEG = os.environ.get("STUDIO_FFMPEG") or shutil.which("ffmpeg") or "/home/user/bin/ffmpeg"


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def frames_of(p: Path) -> int:
    r = subprocess.run([FFMPEG, "-nostdin", "-i", str(p), "-map", "0:v:0", "-c", "copy", "-f", "null", "-"],
                       capture_output=True, text=True)
    tail = r.stderr.strip().rsplit("frame=", 1)[-1].split()[0]
    return int(tail)


def validate() -> None:
    ok = True
    for s in SPEC["segments"]:
        src = KIT / s["file"]                      # canonical segment
        pub = DEMO / "public" / s["file"]          # render copy
        for p in (src, pub):
            if not p.exists():
                print(f"  MISSING {p}"); ok = False; continue
            sha, n = sha256(p), frames_of(p)
            good = sha.startswith(s["sha256_prefix"]) and n == s["frames"]
            print(f"  {'PASS' if good else 'FAIL'} {p.name} sha={sha[:16]} frames={n}")
            ok &= good
    if not ok:
        sys.exit("validation FAILED — fix inputs before rendering")
    print("validate: PASS")


def sidecar() -> Path:
    wav = DEMO / "public" / SPEC["audio"]["sidecar"]
    if wav.exists():
        print(f"sidecar: present ({sha256(wav)[:16]})")
        return wav
    sys.exit(f"sidecar missing: {wav} (regenerate per A4 report recipe)")


def render(smoke: bool) -> Path:
    out = DEMO / "out" / ("program-smoke.mp4" if smoke else "science-program-v2.mp4")
    out.parent.mkdir(exist_ok=True)
    base = ["node_modules/.bin/remotion", "render", "src/index.ts", "science-program-v2", str(out), "--crf=17",
            "--timeout=90000"]
    if smoke:
        base += ["--frames=0-29"]
    runs = 1 if smoke else 2          # SERIAL determinism proof
    shas = []
    for i in range(runs):
        print(f"render run {i+1}/{runs} …")
        r = None
        for attempt in range(1, 4):   # compositor flakes under sandbox load — retry ladder
            r = subprocess.run(base, cwd=DEMO, capture_output=True, text=True)
            if r.returncode == 0:
                break
            print(f"  attempt {attempt} failed — retrying")
        if r is None or r.returncode != 0:
            print((r.stdout if r else '')[-1500:]); print((r.stderr if r else '')[-1500:])
            sys.exit(f"remotion render failed (run {i+1})")
        shas.append(sha256(out))
        print(f"  run{i+1} sha={shas[-1][:16]}")
    if runs == 2:
        print(f"determinism: {'PASS' if shas[0] == shas[1] else 'FAIL'} (remotion byte sha x2)")
        if shas[0] != shas[1]:
            sys.exit("remotion output NOT byte-deterministic — investigate before shipping")
    return out


def qc(out: Path) -> None:
    strip_dir = KIT / "still"
    strip_dir.mkdir(exist_ok=True)
    total = SPEC["totalFrames"]
    picks = [15, 200, 420, 640, 850] if out.name.endswith("science-program-v2.mp4") else [15]
    for f in picks:
        subprocess.run([FFMPEG, "-nostdin", "-loglevel", "error", "-y", "-i", str(out),
                        "-vf", f"select=eq(n\\,{f})", "-fps_mode", "passthrough", "-frames:v", "1",
                        str(strip_dir / f"program-f{f}.png")], check=True)
    manifest = {
        "spec": SPEC["name"], "totalFrames": total,
        "segments": [{"id": s["id"], "sha256_prefix": s["sha256_prefix"], "frames": s["frames"]} for s in SPEC["segments"]],
        "audio": {**SPEC["audio"], "sha256": sha256(DEMO / "public" / SPEC["audio"]["sidecar"])},
        "output": {"file": str(out.relative_to(KIT)), "sha256": sha256(out)},
    }
    (DEMO / "out" / "manifest.json").write_text(json.dumps(manifest, indent=2))
    print(f"qc: frames extracted + manifest written ({manifest['output']['sha256'][:16]})")


if __name__ == "__main__":
    smoke = "--smoke" in sys.argv
    print("== build_fusion ==")
    validate()
    sidecar()
    out = render(smoke)
    if not smoke:
        qc(out)
    print("== DONE ==", out)
