#!/usr/bin/env python3
import subprocess, sys, resource, time, json
cmd = sys.argv[1:]
t0 = time.time()
rc = subprocess.call(cmd)
after = resource.getrusage(resource.RUSAGE_CHILDREN)
print(json.dumps({"cmd": " ".join(cmd), "rc": rc, "wall_s": round(time.time() - t0, 2), "max_rss_kb": after.ru_maxrss}))
sys.exit(rc)
