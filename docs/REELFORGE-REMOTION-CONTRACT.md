# REELFORGE ↔ REMOTION INTEGRATION CONTRACT (MK-5, 2026-12-14)

_Binding interface between the scene host (Remotion kit) and the assembler (reelforge). Written because lane-1 finding B7 proved the "reelforge is the assembler" rule (ADR-0002) had no contract. Both engines remain in service: Remotion owns scene composition; reelforge owns assembly, mux and the QC gate._

## 1. Segment handoff (Remotion → assembler)

A render batch = N silent segments + ONE sidecar.

- **Video:** H.264 (`libx264`, crf ≤ 18), `yuv420p`, fixed WxH (1080×1920 for Shorts; declared in sidecar), constant fps (30), **no audio track**. File names `seg-<from>-<to>.mp4` with frame numbers inclusive of `from`, exclusive of `to`.
- **Sidecar** `segments.json`:
```json
{
  "specHash": "sha256 of the motion-spec the segments were rendered from",
  "kit": "airplane-remotion-kit", "kitVersion": "…",
  "size": [1080, 1920], "fps": 30, "pix_fmt": "yuv420p",
  "voSha256": "sha256 of the VO wav that the timings were built against",
  "segments": [ {"file": "seg-0-180.mp4", "from": 0, "to": 180} ]
}
```
- Frame ranges must tile `[0, totalFrames)` with no gaps/overlaps (except deliberate transition overlaps, declared `"overlap": <frames>` on the later segment).

## 2. Assembler duties (reelforge)

1. Verify sidecar: every file exists, hashes match, ranges tile, formats match the declared values. **Fail loudly on any mismatch** (MK-4).
2. Concatenate video (stream-copy concat when all segments share format; else one re-encode at crf ≤ 18).
3. **Mux the VO exactly once** through `audio_mix` — with no foley this is a byte-identical passthrough (MK-6); AAC encode happens once; downstream copies use `-c:a copy` (stream-copy law).
4. Optional canonical grade (`pipeline.sh` v4.2 recipe) as a separate step on video only.
5. Run `build_check.py` as the gate and honour its **exit code** (MK-7 backlog: pipeline.sh must not discard it).
6. Run `audio-verify.py` (passthrough + stream-copy checks) and record outputs.

## 3. Parity rules (both engines)

- Transition vocabulary is closed: `zoom_through | push | slide | ink_bleed | crossfade | hard_cut`. Unknown = rejected by spec-tool AND reelforge SpecError. **Known divergences (backlog MK-P):** `zoom_through` and `ink_bleed` currently render differently in the two engines (lane-1 B8) — until unified, the SEGMENT engine (Remotion) owns what a transition looks like; reelforge only assembles.
- Motion-spec is the single source of scene truth. `spec-tool.mjs` = the grammar gate (ADR-0017: only implemented fields exist).
- Determinism: same spec + assets + sidecar ⇒ frame-identical segments (double-render + shard-split hash check, MK-9).

## 4. Status

Contract v1 accepted as engineering pre-work (Session-003). Implementation of the sidecar emitter (Remotion side) and the verifying assembler (reelforge side) = MK-5b, scheduled with D1 build-out. Until then, whole-clip reelforge renders and kit renders remain independent (as validated in Session-002).
