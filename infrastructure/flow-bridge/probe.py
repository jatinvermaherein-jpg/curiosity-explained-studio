#!/usr/bin/env python3
"""flow-bridge M1 probe — connectivity + auth proof FROM THIS SANDBOX.

Reads endpoint + token from workspace files (never from argv/env in logs):
  ~/.flow-bridge-endpoint   e.g. https://flow-bridge-xxxx.up.railway.app
  ~/.flow-bridge-token      bearer token (owner-written; never in chat)

Usage: python3 probe.py            # full M1 matrix
Exits 0 iff: /health reachable AND /v1/echo 200 with token AND 401 without token.
"""
import json
import os
import sys
import urllib.request
import urllib.error

ENDPOINT_F = os.path.expanduser('~/.flow-bridge-endpoint')
TOKEN_F = os.path.expanduser('~/.flow-bridge-token')


def req(url, token=None, method='GET', body=None, timeout=20):
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(url, data=data, method=method)
    r.add_header('User-Agent', 'flow-bridge-probe/M1')
    if data:
        r.add_header('Content-Type', 'application/json')
    if token:
        r.add_header('Authorization', 'Bearer ' + token)
    try:
        with urllib.request.urlopen(r, timeout=timeout) as resp:
            return resp.status, resp.read(4096).decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        return e.code, e.read(4096).decode('utf-8', 'replace')
    except Exception as e:
        return None, str(e)


def main():
    if not (os.path.isfile(ENDPOINT_F) and os.path.isfile(TOKEN_F)):
        print('M1 NOT READY: missing endpoint/token files '
              '(owner writes them after deploy; never paste into chat)')
        return 2
    base = open(ENDPOINT_F).read().strip().rstrip('/')
    token = open(TOKEN_F).read().strip()
    results = []

    code, body = req(base + '/health')
    results.append(('GET /health (open)', code))
    print('health:', code, body[:120])

    code, body = req(base + '/v1/echo')
    results.append(('GET /v1/echo (no token -> expect 401)', code))
    print('echo no-token:', code)

    code, body = req(base + '/v1/echo', token=token)
    results.append(('GET /v1/echo (token -> expect 200)', code))
    print('echo token:', code, body[:120])

    code, body = req(base + '/v1/echo', token='wrong-token')
    results.append(('GET /v1/echo (bad token -> expect 401)', code))
    print('echo bad-token:', code)

    ok = (results[0][1] == 200 and results[1][1] == 401
          and results[2][1] == 200 and results[3][1] == 401)
    print('M1 MATRIX:')
    for name, code in results:
        print(f'  {name}: {code}')
    print('M1', 'PASS' if ok else 'FAIL')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
