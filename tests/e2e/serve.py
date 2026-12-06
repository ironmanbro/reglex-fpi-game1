"""Static server for tests. Sends the same headers as production (reads ../../_headers), so a CSP break fails the tests."""
import http.server, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
H, cur = [], None
for line in open(os.path.join(ROOT, "_headers")):
    if line.startswith("/*"): cur = "all"; continue
    if line.startswith("/"): cur = None; continue
    if cur == "all" and ":" in line:
        k, v = line.strip().split(":", 1); H.append((k, v.strip()))
class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw): super().__init__(*a, directory=ROOT, **kw)
    def end_headers(self):
        for k, v in H: self.send_header(k, v)
        super().end_headers()
    def log_message(self, *a): pass
http.server.ThreadingHTTPServer(("", int(sys.argv[1]) if len(sys.argv) > 1 else 8771), Handler).serve_forever()
