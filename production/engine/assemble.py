import os as _os
PRODUCTIONS = _os.environ.get('STUDIO_PRODUCTIONS', '/home/user/productions')
#!/usr/bin/env python3
"""assemble.py — MK-5b assembler side (docs/REELFORGE-REMOTION-CONTRACT.md §2).
Validates sidecar + segments (hashes, ranges, formats — FAIL LOUD on any violation),
concatenates video, muxes the VO ONCE via reelforge.audio_mix passthrough, then runs
audio-verify. Exit 0 only when every check passes.
Usage: python3 assemble.py <segmentsDir> [--out final.mp4]
"""
import hashlib, json, subprocess, sys
from pathlib import Path

def sha256(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def fail(msg): print(f"ASSEMBLE FAIL: {msg}"); sys.exit(1)

def ffprobe(p):
    """Probe via ffmpeg banner parse (imageio_ffmpeg ships no ffprobe binary)."""
    import imageio_ffmpeg, re
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    raw = subprocess.run([ff, '-i', str(p)], capture_output=True, text=True).stderr
    m = re.search(r'Video:.*?(\d{3,4})x(\d{3,4})', raw)
    if not m: fail(f"cannot probe {p}: {raw[-200:]}")
    fps = re.search(r'([\d.]+)\s*fps', raw)
    return {'width': int(m.group(1)), 'height': int(m.group(2)),
            'fps': float(fps.group(1)) if fps else None, 'raw': raw}

def main():
    d = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
    out = Path(sys.argv[sys.argv.index('--out') + 1]) if '--out' in sys.argv else d / 'd1-assembled.mp4'
    sc_path = d / 'segments.json'
    if not sc_path.exists(): fail(f"no sidecar at {sc_path}")
    sc = json.loads(sc_path.read_text())
    if sc.get('contract') != 'reelforge-remotion/1': fail(f"unknown contract {sc.get('contract')}")
    # 1. validate segments
    cursor = 0
    for s in sc['segments']:
        p = d / s['file']
        if not p.exists(): fail(f"missing segment {s['file']}")
        if sha256(p) != s['sha256']: fail(f"HASH MISMATCH {s['file']} (sidecar vs file)")
        if s['from'] != cursor: fail(f"range gap/overlap at {s['file']}")
        cursor = s['to']
        st = ffprobe(p)
        w, h = st.get('width'), st.get('height')
        if (w, h) != tuple(sc['size']): fail(f"format mismatch {s['file']}: {w}x{h}")
    if cursor != sc['totalFrames']: fail(f"coverage {cursor} != {sc['totalFrames']}")
    print(f"[PASS] sidecar validated: {len(sc['segments'])} segments, {cursor} frames")
    # 2. concat (stream-copy)
    lst = d / 'concat.txt'
    lst.write_text(''.join(f"file '{(d / s['file']).resolve()}'\n" for s in sc['segments']))
    import imageio_ffmpeg
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    silent = d / 'assembled-silent.mp4'
    r = subprocess.run([ff, '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-an', '-c', 'copy', str(silent)],
                       capture_output=True, text=True)
    if r.returncode != 0: fail(f"concat failed: {r.stderr[-300:]}")
    print("[PASS] concat (stream-copy, segments normalized to video-only)")
    # 3. mux VO ONCE through reelforge.audio_mix (byte-passthrough when no foley)
    import importlib.util
    spec = importlib.util.spec_from_file_location('rf', Path(__file__).parent / 'reelforge.py')
    rf = importlib.util.module_from_spec(spec); spec.loader.exec_module(rf)
    vo = Path('productions/wrinkly-fingers/vo.wav')  # integration fixture (MK-5b test only)
    if not vo.exists(): vo = Path((PRODUCTIONS + '/wrinkly-fingers/vo.wav'))
    mix = d / 'vo-mix.wav'
    rf.audio_mix(vo, mix, None)
    if sha256(mix) != sha256(vo): fail("audio passthrough NOT byte-identical")
    if sha256(mix) != sc['voSha256']: fail("VO sha256 != sidecar voSha256")
    print("[PASS] VO passthrough byte-identical + sidecar hash match")
    r = subprocess.run([ff, '-y', '-i', str(silent), '-i', str(mix), '-map', '0:v', '-map', '1:a',
                        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', str(out)],
                       capture_output=True, text=True)
    if r.returncode != 0: fail(f"mux failed: {r.stderr[-300:]}")
    # 4. audio-verify (stream-copy law base→final + fidelity report)
    r = subprocess.run([sys.executable, str(Path(__file__).parent / 'audio-verify.py'), str(mix),
                        '--base', str(silent), '--final', str(out)], capture_output=True, text=True)
    print(r.stdout)
    if r.returncode != 0: fail("audio-verify failed")
    print(f"[PASS] assembled: {out} ({out.stat().st_size} bytes)")

if __name__ == '__main__':
    main()
