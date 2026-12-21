#!/usr/bin/env python3
"""silent_fail_scan.py — static scan for the code habits that hide failures. Heuristic: every hit needs a human look, but each class has caused a real bug here.
Classes: SWALLOW (empty catch / except-pass), NULLRET (component returns null when a required thing is missing), PIPEGATE (a gate's exit code discarded by a pipe),
         HARDPATH (machine-specific absolute paths), HARDDEFAULT (content defaults inside an engine), ORTRUE (|| true).
usage: python silent_fail_scan.py <dir> [--fail-on high]    exits 1 when --fail-on matches"""
import os,re,sys
R=[('SWALLOW','high',r'\.catch\(\s*\(\s*\w*\s*\)\s*=>\s*\{\s*\}\s*\)|catch\s*\(\s*\w*\s*\)\s*\{\s*\}|except[^\n:]*:\s*\n?\s*pass\b','error swallowed: failure is invisible'),
   ('NULLRET','med',r'\breturn null;','missing input renders nothing: confirm it is not a required asset'),
   ('PIPEGATE','high',r'(build_check|run-gates|audio-verify|det-harness|spec-tool|validate)[^\n|]*\|\s*(tail|head|grep|tee)\b','gate output piped: exit code lost unless `set -o pipefail`'),
   ('ORTRUE','med',r'\|\|\s*true\b','failure forced to success'),
   ('HARDPATH','med',r'["\'\s=](/home/(user|claude)/[^\s"\']+|/tmp/mkbuild[^\s"\']*)','machine-specific path: not portable, not reproducible'),
   ('HARDDEFAULT','med',r'(tail_elements|tail_formula|bas bheeg lo|W = A)','content-specific default baked into an engine')]
SKIP={'node_modules','.git','__pycache__','media','out','dist'}
def scan(root):
    hits=[]
    for d,ds,fs in os.walk(root):
        ds[:]=[x for x in ds if x not in SKIP]
        for f in fs:
            if not f.endswith(('.ts','.tsx','.js','.mjs','.py','.sh')): continue
            p=os.path.join(d,f)
            try: t=open(p,encoding='utf8').read()
            except Exception: continue
            for cls,sev,rx,why in R:
                for m in re.finditer(rx,t): hits.append((sev,cls,p,t.count('\n',0,m.start())+1,why))
    return hits
if __name__=='__main__':
    h=scan(sys.argv[1]); order={'high':0,'med':1}; h.sort(key=lambda x:(order[x[0]],x[1],x[2],x[3]))
    for s,c,p,l,w in h: print(f'{s:4s} {c:11s} {p}:{l}  {w}')
    from collections import Counter; print('\n',dict(Counter((s,c) for s,c,*_ in h)))
    if '--fail-on' in sys.argv and any(s==sys.argv[sys.argv.index('--fail-on')+1] for s,*_ in h): sys.exit(1)
