#!/usr/bin/env python3
"""spec_coverage.py — finds spec keys that NO source file ever reads (declared-but-ignored fields).
The spec says 'punch_in_word'; if no renderer code mentions it, the video will not do it, and nobody is told.
usage: python spec_coverage.py spec.json src1.ts src2.tsx ... [--fail]   (--fail = exit 1 when any key is unread)"""
import json,re,sys
def keys(o,path=''):
    if isinstance(o,dict):
        for k,v in o.items(): yield k,(path+'.'+k).lstrip('.'); yield from keys(v,path+'.'+k)
    elif isinstance(o,list):
        for v in o: yield from keys(v,path+'[]')
def main():
    a=[x for x in sys.argv[1:] if not x.startswith('--')]; spec=json.load(open(a[0])); src=''.join(open(f,encoding='utf8',errors='ignore').read() for f in a[1:])
    seen={}
    for k,p in keys(spec): seen.setdefault(k,set()).add(re.sub(r'\[\]','',p))
    unread=[]
    for k,ps in sorted(seen.items()):
        if not re.search(r'(?<![A-Za-z0-9_])'+re.escape(k)+r'(?![A-Za-z0-9_])',src): unread.append((k,sorted(ps)[0]))
    print(f'{len(seen)} distinct spec keys, {len(unread)} never mentioned in {len(a)-1} source file(s):')
    for k,p in unread: print(f'  UNREAD  {k:28s} e.g. {p}')
    if '--fail' in sys.argv and unread: sys.exit(1)
main()
