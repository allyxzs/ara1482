"""Local HTTP server: 127.0.0.1 only, stdlib only."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import analyze, demo
from .web import PAGE

PORT = 14820

class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json"):
        data = body.encode() if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        if self.path == "/":
            self._send(200, PAGE, "text/html")
        elif self.path == "/api/health":
            self._send(200, json.dumps({"ok": True, "agente": "ara1482", "porta": PORT}))
        elif self.path == "/api/demo":
            self._send(200, json.dumps(demo(), ensure_ascii=False))
        else:
            self._send(404, json.dumps({"error": "not found"}))
    def do_POST(self):
        if self.path != "/api/analyze":
            return self._send(404, json.dumps({"error": "not found"}))
        try:
            n = int(self.headers.get("Content-Length", 0))
            payload = json.loads(self.rfile.read(n) or b"{}")
            self._send(200, json.dumps(analyze(**payload), ensure_ascii=False))
        except Exception as e:
            self._send(400, json.dumps({"error": str(e)}))
    def log_message(self, *a):
        pass

def serve(port=PORT):
    srv = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"ARA 1482 Particles in Space Lab at http://127.0.0.1:{port}")
    srv.serve_forever()
