#!/usr/bin/env python3
"""flow-bridge M1 server skeleton — minimal control API (deploy target is OWNER-CHOSEN).

Run:  FLOW_TOKEN=<generated-once> python3 server_skeleton.py   (binds 0.0.0.0:8080)
This is the M1 surface ONLY: /health + /v1/echo. M2 adds assets/jobs/queue.
Token: generate with `python3 -c "import secrets;print(secrets.token_urlsafe(32))"`
on the deploy host, show ONCE to the owner, save to the workspace file. Never log it.
"""
import hmac
import json
import os

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

TOKEN = os.environ.get('FLOW_TOKEN', '')
PORT = int(os.environ.get('PORT', '8080'))


class Handler(BaseHTTPRequestHandler):
    server_version = 'flow-bridge/M1'

    def _send(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _authed(self):
        h = self.headers.get('Authorization', '')
        return h.startswith('Bearer ') and hmac.compare_digest(h[7:], TOKEN)

    def do_GET(self):
        if self.path == '/health':
            self._send(200, {'status': 'ok', 'worker': 'unknown', 'queue': 0})
        elif self.path == '/v1/echo':
            if not TOKEN:
                self._send(500, {'error': 'FLOW_TOKEN not configured'})
            elif self._authed():
                self._send(200, {'echo': 'flow-bridge M1 auth ok'})
            else:
                self._send(401, {'error': 'unauthorized'})
        else:
            self._send(404, {'error': 'not found'})

    def log_message(self, fmt, *args):
        print('[req]', self.address_string(), fmt % args, flush=True)


if __name__ == '__main__':
    if not TOKEN:
        raise SystemExit('FLOW_TOKEN env required (generate on deploy host; never commit)')
    ThreadingHTTPServer(('0.0.0.0', PORT), Handler).serve_forever()
