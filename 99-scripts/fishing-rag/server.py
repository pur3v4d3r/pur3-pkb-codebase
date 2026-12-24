#!/usr/bin/env python3
"""server.py - tiny local HTTP bridge so Obsidian (QuickAdd script) can ask the vault.  Listens on 127.0.0.1:8765 ONLY.
POST /ask {"question": "...", "verify": false}  ->  {"answer_md": "...", "flags": [...], "conditions": {...}}
GET  /health. Index is loaded once; rebuild with build_index.py then restart. Run: python server.py"""
import json
import os
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

import ask as A
from retrieve import Index

IX = Index()
IDLE_EXIT_S = 3 * 3600  # exit after 3 h without a request so an auto-started helper does not linger
LAST = [time.time()]


def _watchdog():
    while True:
        time.sleep(60)
        if time.time() - LAST[0] > IDLE_EXIT_S:
            os._exit(0)


class H(BaseHTTPRequestHandler):
    def _send(self, code, obj):
        LAST[0] = time.time()
        b = json.dumps(obj, ensure_ascii=False).encode("utf8")
        self.send_response(code); self.send_header("Content-Type", "application/json; charset=utf-8"); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)

    def do_GET(self):
        self._send(200, {"ok": True, "chunks": len(IX.chunks)} if self.path == "/health" else {"error": "not found"})

    def do_POST(self):
        if self.path != "/ask":
            return self._send(404, {"error": "not found"})
        try:
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
            q = str(body.get("question", "")).strip()[:1500]
            if not q:
                return self._send(400, {"error": "empty question"})
            r = A.ask(q, ix=IX, verify=bool(body.get("verify")))
            md = r["answer"] + "\n\n**Sources**\n" + r.get("sources_md", "")
            self._send(200, {"answer_md": md, "flags": r["flags"], "conditions": r["cond"]})
        except Exception as e:
            self._send(500, {"error": str(e)[:200]})

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    threading.Thread(target=_watchdog, daemon=True).start()
    print("fishing vault RAG on http://127.0.0.1:8765 (Ctrl+C to stop; exits by itself after 3 h idle)")
    HTTPServer(("127.0.0.1", 8765), H).serve_forever()
