#!/usr/bin/env python3
"""Local preview server that disables browser caching, so edits show up on a normal reload.

    python3 scripts/serve.py          # http://localhost:8000
    python3 scripts/serve.py 8080     # another port
"""
import functools
import http.server
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, must-revalidate")
        super().end_headers()


handler = functools.partial(NoCacheHandler, directory=str(ROOT))
with http.server.ThreadingHTTPServer(("", PORT), handler) as httpd:
    print(f"Serving {ROOT} at http://localhost:{PORT} (caching disabled)")
    httpd.serve_forever()
