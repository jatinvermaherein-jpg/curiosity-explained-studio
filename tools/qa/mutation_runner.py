#!/usr/bin/env python3
"""mutation_runner.py — proves a test suite has teeth. For each mutation: copy the tree, apply a regex edit, run the test command; the mutation must make it FAIL.
A mutation that still passes = a SURVIVOR = a hole in the tests. config.json: {"cwd":".","test":"node verify.mjs","files_root":"../..","mutations":[{"name":"...","file":"rel/path","find":"regex","replace":"text"}]}
usage: python mutation_runner.py config.json   (exit 1 if any survivor or a mutation did not apply)"""
import json,os,re,shutil,subprocess,sys,tempfile
cfg=json.load(open(sys.argv[1])); root=os.path.abspath(cfg.get('files_root','.')); bad=0
def run_copy(mutation):
    """copy tree (big dirs symlinked back via cfg.link), optionally mutate, run test. Returns (applied, returncode)"""
    with tempfile.TemporaryDirectory() as tmp:
        dst=os.path.join(tmp,'t'); shutil.copytree(root,dst,symlinks=True,ignore=shutil.ignore_patterns('node_modules','.git','out','media'))
        for p in cfg.get('link',[]):
            d=os.path.join(dst,p); os.makedirs(os.path.dirname(d),exist_ok=True)
            if os.path.lexists(d): os.remove(d)
            os.symlink(os.path.join(root,p),d)
        if mutation:
            f=os.path.join(dst,mutation['file']); s=open(f,encoding='utf8').read(); n,c=re.subn(mutation['find'],mutation['replace'],s,count=1)
            if c==0: return False,None
            open(f,'w',encoding='utf8').write(n)
        env=dict(os.environ,**{k:v.replace('{TMP}',dst) for k,v in cfg.get('env',{}).items()})
        r=subprocess.run(cfg['test'],shell=True,cwd=os.path.join(dst,os.path.relpath(os.path.abspath(cfg.get('cwd','.')),root)),capture_output=True,text=True,env=env)
        if not mutation and r.returncode: print((r.stdout+r.stderr).strip()[-600:])
        return True,r.returncode
ok,rc=run_copy(None)   # CONTROL: the unmutated COPY must pass, otherwise every 'kill' below is meaningless (broken harness)
print('control (unmutated copy):','PASS' if rc==0 else 'FAIL -> harness/environment problem, kills would be spurious'); 
if rc!=0: sys.exit(2)
for m in cfg['mutations']:
    ok,rc=run_copy(m)
    if not ok: print(f"NOT APPLIED  {m['name']}"); bad+=1; continue
    surv=(rc==0); expect=m.get('expect','killed')
    print(('KILLED   ' if not surv else 'SURVIVED ')+m['name']+('' if (surv==(expect=='survive')) else '   <-- UNEXPECTED')); bad+= (surv!=(expect=='survive'))
sys.exit(1 if bad else 0)
