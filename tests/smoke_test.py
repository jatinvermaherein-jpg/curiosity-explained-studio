#!/usr/bin/env python3
"""Studio smoke tests — non-destructive structure & doctor checks. Run: python3 tests/smoke_test.py"""
from __future__ import annotations
import subprocess, sys
from pathlib import Path

STUDIO = Path(__file__).resolve().parent.parent
results = []

def check(name: str, ok: bool, detail: str = ""):
    results.append((name, ok, detail))
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  — {detail}" if detail else ""))

REQUIRED = [
    "README.md", "ONBOARDING.md", "AGENT-INSTRUCTIONS.md", "MEMORY.md", "MASTER-ROADMAP.md",
    "PROJECT-GOVERNANCE.md", "CURRENT_STATE.md", "WIP-STATE.md", "DECISIONS.md", "CHANGELOG.md",
    "SESSION-LOG.md", "KNOWLEDGE-INDEX.md", "PRODUCTION-STATE.md", "ANIMATION-LAB-STATE.md",
    "docs/SOURCE-OF-TRUTH.md", "docs/MIGRATION-INVENTORY.md", "docs/DEPARTMENTS.md",
    "docs/WORKFLOWS.md", "docs/EXTERNAL-SERVICES.md",
    "registry/capabilities.md", "registry/tools.md", "registry/skills.md", "registry/engines.md",
    "registry/dependencies/README.md", "registry/dependencies/core.txt",
    "registry/dependencies/production.txt", "registry/dependencies/animation-lab.txt",
    "registry/dependencies/selective-3d.txt", "registry/dependencies/remote-compute.txt",
    "tools/environment_doctor.py", "labs/animation-lab/README.md", "labs/animation-lab/DEMOS.md",
    "production/engine/reelforge.py", "production/engine/build_check.py",
    "production/engine/gen-spec.py", "infrastructure/compute-manager/STRUCTURE.md",
    "HANDOFFS/README.md", "EXPERIMENT-LOGS/README.md", "BENCHMARK-ARCHIVE/README.md",
    "FAILURE-ARCHIVE/README.md", ".gitignore",
]

def main() -> int:
    for rel in REQUIRED:
        check(f"structure:{rel}", (STUDIO / rel).exists())

    # git repo initialized
    check("git:initialized", (STUDIO / ".git").exists())

    # gitignore protects secrets & media
    gi = (STUDIO / ".gitignore").read_text()
    for pat in [".bridge-secret", ".railway/", "*.mp4", "node_modules/"]:
        check(f"gitignore:{pat}", pat in gi)

    # doctor runs and core is OK
    p = subprocess.run([sys.executable, str(STUDIO / "tools/environment_doctor.py"), "--quiet"],
                       capture_output=True, text=True, timeout=300)
    check("doctor:exit-zero", p.returncode == 0, f"exit={p.returncode}")

    # kernel acceptance suites build + run clean-checkout (Builder Brief P1-4)
    p2 = subprocess.run(["bash", str(STUDIO / "tests/run-kernel-tests.sh")],
                        capture_output=True, text=True, timeout=900)
    check("kernel-tests:pass", p2.returncode == 0, f"exit={p2.returncode}")

    # migrated engine code parses (syntax only — non-destructive)
    for rel in ["production/engine/reelforge.py", "production/engine/build_check.py",
                "production/engine/gen-spec.py", "tools/environment_doctor.py"]:
        q = subprocess.run([sys.executable, "-m", "py_compile", str(STUDIO / rel)],
                           capture_output=True, text=True, timeout=120)
        check(f"compile:{rel}", q.returncode == 0, q.stderr.strip()[:120])

    # provenance labels discipline: ADR file exists and names all 8 labels
    adr = (STUDIO / "DECISIONS.md").read_text()
    labels = ["Verified", "Measured", "User-reported", "Estimated", "Proposed", "Untested", "Deprecated", "Unknown"]
    check("governance:provenance-labels", all(l in adr or l in (STUDIO / 'PROJECT-GOVERNANCE.md').read_text() for l in labels))

    fails = [r for r in results if not r[1]]
    print(f"\n{len(results)} checks · {len(results)-len(fails)} passed · {len(fails)} failed")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
