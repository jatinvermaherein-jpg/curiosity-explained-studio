#!/usr/bin/env python3
"""production/engine/pipeline.py — Stage-7 ⑧ integration pipeline (run from repo root).

Subcommands:
  verify              every source asset in production/registry/assets.json exists,
                      sha256 matches, frame counts match (frozen-asset law ADR-0013)
  render <comp-id>    render a registered composition TWICE (SERIAL, retry ladder)
                      and gate on byte-identical sha256
  baseline <comp-id>  record the current output sha into production/registry/baselines.json
  check               verify sources (assets.json) + outputs (baselines.json) — the
                      regression baseline gate

Composition table maps comp-id → remotion project + entry + comp id + output path.
"""
import hashlib, json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
REG = ROOT / "production" / "registry"
ASSETS = json.loads((REG / "assets.json").read_text())
BASELINES = REG / "baselines.json"
import os, shutil
FFMPEG = os.environ.get("STUDIO_FFMPEG") or shutil.which("ffmpeg") or "/home/user/bin/ffmpeg"

COMPOSITIONS = {
    "science-program-v2": {
        "cwd": "production/kits/manim-science-kit/fusion/remotion-demo",
        "entry": "src/index.ts", "comp": "science-program-v2",
        "out": "production/kits/manim-science-kit/fusion/remotion-demo/out/science-program-v2.mp4",
    },
    "science-program-v2-1": {
        "cwd": "production/kits/manim-science-kit/fusion/remotion-demo",
        "entry": "src/index.ts", "comp": "science-program-v2-1",
        "out": "production/kits/manim-science-kit/fusion/remotion-demo/out/science-program-v2.1.mp4",
    },
    "a5-spike": {
        "cwd": "production/kits/component-spikes",
        "entry": "src/index.ts", "comp": "a5-spike",
        "out": "production/kits/component-spikes/out/a5-spike.mp4",
    },
}

# ⑨ spec-driven assembly: registry entries (written by unified.py emit) extend the
# table — "Short-spec in, program out" (STAGE7-8-INTegration-report). Registered
# python-unified comps render via studio-look/unified_demo.py + battery_chain.py.
_COMPS_JSON = REG / "compositions.json"
if _COMPS_JSON.exists():
    for cid, row in json.loads(_COMPS_JSON.read_text()).get("compositions", {}).items():
        if row.get("kind") == "python-unified" and cid not in COMPOSITIONS:
            COMPOSITIONS[cid] = {
                "cwd": "production/tools/studio-look",
                "entry": "unified_demo.py", "comp": cid,
                "out": row.get("out", f"production/out/{cid}.mp4"),
                "program": row.get("program"),
            }


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def frames_of(p: Path) -> int:
    r = subprocess.run([FFMPEG, "-nostdin", "-i", str(p), "-map", "0:v:0", "-c", "copy", "-f", "null", "-"],
                       capture_output=True, text=True)
    return int(r.stderr.strip().rsplit("frame=", 1)[-1].split()[0])


def verify() -> None:
    ok = True
    for s in ASSETS["sources"]:
        p = ROOT / s["file"]
        if not p.exists():
            print(f"  FAIL {s['id']}: missing {p}"); ok = False; continue
        sha = sha256(p)
        good = sha == s["sha256"]
        frames_note = ""
        if "frames" in s:
            n = frames_of(p)
            frames_note = f" frames={n}"
            good = good and n == s["frames"]
        print(f"  {'PASS' if good else 'FAIL'} {s['id']} sha={sha[:16]}{frames_note}")
        ok &= good
    print("verify:", "PASS" if ok else "FAIL")
    if not ok:
        sys.exit(1)


def render(comp_id: str) -> None:
    c = COMPOSITIONS[comp_id]
    out = ROOT / c["out"]
    out.parent.mkdir(parents=True, exist_ok=True)
    if c.get("kind") == "python-unified" or c.get("program"):
        # ⑨ dispatch (Builder Brief P2-10): python-unified comps render through the
        # studio-look battery chain — render x2 + PNG-manifest DET gate (byte-identical
        # frames, stronger than mp4-level) + grade + QC strip, all inside battery_chain.
        spec = ROOT / c["spec"] if c.get("spec") else ROOT / c["program"]
        workdir = ROOT / "production" / "out" / f"{comp_id}-chain"
        workdir.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(ROOT / "production/tools/studio-look/battery_chain.py"),
               str(ROOT / "production/tools/studio-look/unified_demo.py"), str(spec),
               str(workdir), comp_id]
        r = subprocess.run(cmd, capture_output=True, text=True)
        print(r.stdout[-2000:])
        if r.returncode != 0:
            print(r.stderr[-1500:])
            sys.exit(f"render failed: {comp_id}")
        import shutil as _sh
        _sh.copyfile(workdir / f"{comp_id}-FINAL.mp4", out)
        print(f"det x2 gate: PNG manifests identical ({workdir}/frames-a.txt == frames-b.txt)")
        print(f"output sha256: {sha256(out)}")
        return
    base = ["node_modules/.bin/remotion", "render", c["entry"], c["comp"], str(out),
            "--crf=17", "--timeout=90000"]
    shas = []
    for run in (1, 2):
        print(f"render {comp_id} run {run}/2 …")
        r = None
        for attempt in (1, 2, 3):
            r = subprocess.run(base, cwd=ROOT / c["cwd"], capture_output=True, text=True)
            if r.returncode == 0:
                break
            print(f"  attempt {attempt} failed — retrying")
        if r is None or r.returncode != 0:
            print((r.stdout if r else "")[-1500:]); print((r.stderr if r else "")[-1500:])
            sys.exit(f"render failed: {comp_id} run {run}")
        shas.append(sha256(out))
        print(f"  run{run} sha={shas[-1][:16]}")
    if shas[0] != shas[1]:
        sys.exit(f"DETERMINISM FAIL: {comp_id} {shas[0][:16]} != {shas[1][:16]}")
    print(f"determinism: PASS ({comp_id} byte x2)")


def baseline(comp_id: str) -> None:
    c = COMPOSITIONS[comp_id]
    p = ROOT / c["out"]
    if not p.exists():
        sys.exit(f"no output to baseline: {p}")
    data = json.loads(BASELINES.read_text()) if BASELINES.exists() else {"baselines": {}}
    data["baselines"][comp_id] = {"file": c["out"], "sha256": sha256(p)}
    BASELINES.write_text(json.dumps(data, indent=2))
    print(f"baseline recorded: {comp_id} = {data['baselines'][comp_id]['sha256'][:16]}")


def check() -> None:
    ok = True
    for s in ASSETS["sources"]:
        p = ROOT / s["file"]
        good = p.exists() and sha256(p) == s["sha256"]
        print(f"  {'PASS' if good else 'FAIL'} source {s['id']}")
        ok &= good
    if BASELINES.exists():
        for bid, b in json.loads(BASELINES.read_text())["baselines"].items():
            p = ROOT / b["file"]
            good = p.exists() and sha256(p) == b["sha256"]
            print(f"  {'PASS' if good else 'FAIL'} output  {bid}")
            ok &= good
    else:
        print("  FAIL no baselines.json"); ok = False
    print("check:", "PASS" if ok else "FAIL")
    if not ok:
        sys.exit(1)


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    cmd, rest = args[0], args[1:]
    if cmd == "verify":
        verify()
    elif cmd == "render" and rest:
        render(rest[0])
    elif cmd == "baseline" and rest:
        baseline(rest[0])
    elif cmd == "check":
        check()
    else:
        sys.exit(__doc__)
