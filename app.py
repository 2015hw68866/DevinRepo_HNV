"""Web UI for the calculator app.

Serves a calculator page and a small JSON API that reuses the
logic in calculator.py. Run with: python3 app.py
"""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from calculator import calculate, parse_input

HOST = "127.0.0.1"
PORT = 8000
INDEX = Path(__file__).with_name("index.html")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self._send(INDEX.read_bytes(), "text/html; charset=utf-8")
        else:
            self._send(b"not found", "text/plain", 404)

    def do_POST(self):
        if self.path != "/api/calculate":
            self._send(b"not found", "text/plain", 404)
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length) or b"{}")
            a, operator, b = parse_input(body["expression"])
            result = calculate(a, operator, b)
            if result == int(result):
                result = int(result)
            payload = {"result": result}
        except (ValueError, ZeroDivisionError, KeyError, TypeError) as e:
            payload = {"error": str(e)}
        self._send(json.dumps(payload).encode(), "application/json")

    def _send(self, data, content_type, status=200):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print(f"Calculator UI running at http://{HOST}:{PORT}")
    ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()
