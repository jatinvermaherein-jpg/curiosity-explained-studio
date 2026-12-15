"""C3/C4 bounded first test — runs ON the Colab VM. Stdlib only. Writes artifact + info."""
import json, platform, struct, subprocess, sys, hashlib, os, time

t0 = time.time()
info = {
    'python': sys.version.split()[0],
    'platform': platform.platform(),
    'machine': platform.machine(),
    'cpu_count': os.cpu_count(),
}
# GPU evidence: nvidia-smi + /proc/driver/nvidia (no heavyweight deps)
try:
    smi = subprocess.run(['nvidia-smi'], capture_output=True, text=True, timeout=60)
    info['nvidia_smi_rc'] = smi.returncode
    info['nvidia_smi'] = smi.stdout[:1800]
except Exception as e:
    info['nvidia_smi_err'] = repr(e)
try:
    info['nvidia_version'] = open('/proc/driver/nvidia/version').read()[:300]
except Exception as e:
    info['nvidia_version_err'] = repr(e)
# tiny deterministic artifact: 64x64 RGB PNG via stdlib (zlib+struct)
def png_chunk(t, d):
    c = t + d
    return struct.pack('>I', len(d)) + c + struct.pack('>I', zlib.crc32(c) & 0xffffffff)
import zlib
w = h = 64
rows = b''.join(b'\x00' + bytes(v for x in range(w) for v in ((x*4) % 256, (y*4) % 256, 128)) for y in range(h))
png = (b'\x89PNG\r\n\x1a\n'
       + png_chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0))
       + png_chunk(b'IDAT', zlib.compress(rows, 9))
       + png_chunk(b'IEND', b''))
outdir = '/content' if os.path.isdir('/content') else os.getcwd()
print('CWD', os.getcwd(), 'OUTDIR', outdir, flush=True)
open(os.path.join(outdir, 'c3_artifact.png'), 'wb').write(png)
info['artifact_sha256'] = hashlib.sha256(png).hexdigest()
info['artifact_bytes'] = len(png)
info['wall_s'] = round(time.time() - t0, 2)
open(os.path.join(outdir, 'c3_info.json'), 'w').write(json.dumps(info, indent=1))
print('OUTDIR_LISTING', os.listdir(outdir), flush=True)
print(json.dumps({k: v for k, v in info.items() if k not in ('nvidia_smi',)}, indent=1)[:1200])
print('ARTIFACT_WRITTEN c3_artifact.png', info['artifact_sha256'][:16])
