# CURIOSITY ANIMATION LAB — permanent R&D department
The Lab develops animation capabilities; Production uses only **Production Approved** releases (governance §5). State board: `ANIMATION-LAB-STATE.md` (repo root).

## Charter
1. Investigate animation technologies, engines, and skills — at source level, never marketing claims.
2. Build demonstration scenes that prove genuine animation (objects moving/interacting/deforming — never slideshows).
3. Measure everything: render time, peak RAM (system + process), asset-prep cost, determinism.
4. Release validated capabilities into production through the gate pipeline: **Experimental → Benchmarked → Validated → Production Approved**.
5. Maintain benchmarks (`BENCHMARK-ARCHIVE/` + `benchmarks/`), experiments (`EXPERIMENT-LOGS/` + `experiments/`), and failures (`FAILURE-ARCHIVE/`).

## Layout
```
README.md        this charter
DEMOS.md         approved D1–D5 demonstration specifications
demos/           one folder per demo (code, assets, specs, measurements) as they are built
experiments/     experiment artifacts (paired with EXPERIMENT-LOGS entries)
benchmarks/      raw benchmark outputs (paired with BENCHMARK-ARCHIVE entries)
```

## Rules
- Only develop primitives a demonstration actually requires (kickoff §4).
- Deterministic rendering is mandatory (ADR-0013): seeded randomness; double-render diffs at the Validated gate.
- Every demo package ships: source · assets · animation spec · dependencies · render commands · final video · performance measurements · visual evaluation · reusable components · known limitations.
- Measure RAM honestly: Python frame-baking does not remove the RAM ceiling; workers do not pool RAM (kickoff §6).
- Experimental code never touches the stable production pipeline.
