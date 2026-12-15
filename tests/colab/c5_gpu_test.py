"""C5 bounded GPU asset op — tiny image processing on CUDA. Fails loud if GPU unusable."""
import json, os, subprocess, sys, time, hashlib
t_boot = time.time()
info = {}
import torch  # preinstalled on standard Colab images
info['torch'] = torch.__version__
info['cuda_available'] = torch.cuda.is_available()
assert info['cuda_available'], 'NO CUDA — fail closed'
info['gpu_name'] = torch.cuda.get_device_name(0)
t_load = time.time(); info['model_load_s'] = round(t_load - t_boot, 2)   # torch+cuda init
dev = 'cuda'
# synthetic 256x256 RGB image -> gaussian blur (conv2d) = small image-processing op
torch.manual_seed(20261214)
img = torch.rand(1, 3, 256, 256, device=dev)
k = torch.tensor([[1,2,1],[2,4,2],[1,2,1]], dtype=torch.float32, device=dev)
k = (k / k.sum()).expand(3, 1, 3, 3)
torch.cuda.synchronize(); t0 = time.time()
out = torch.nn.functional.conv2d(img, k, padding=1, groups=3)
torch.cuda.synchronize(); info['exec_ms'] = round((time.time() - t0) * 1000, 2)
info['gpu_mem_alloc_mb'] = round(torch.cuda.max_memory_allocated() / 2**20, 1)
info['gpu_mem_reserved_mb'] = round(torch.cuda.max_memory_reserved() / 2**20, 1)
try:
    smi = subprocess.run(['nvidia-smi','--query-gpu=name,memory.total,memory.used,utilization.gpu','--format=csv'], capture_output=True, text=True, timeout=30)
    info['nvidia_smi_csv'] = smi.stdout.strip().splitlines()[-1]
except Exception as e:
    info['nvidia_smi_err'] = repr(e)
info['sys_mem_mb'] = round(os.sysconf('SC_PAGE_SIZE') * os.sysconf('SC_PHYS_PAGES') / 2**20)
# deterministic artifact: save output stats + downsampled pixel checksum
vals = out[0, :, ::64, ::64].flatten().tolist()
info['sample_checksum'] = hashlib.sha256(json.dumps([round(v, 6) for v in vals]).encode()).hexdigest()
outdir = '/content' if os.path.isdir('/content') else os.getcwd()
open(os.path.join(outdir, 'c5_result.json'), 'w').write(json.dumps(info, indent=1))
print(json.dumps(info, indent=1))
print('C5_DONE')
