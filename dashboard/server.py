"""Localhost dashboard server. Standard library only, GET only, every id whitelisted.

  GET /                          the single-page dashboard
  GET /static/<app.js|app.css>   its assets
  GET /api/summary               headline figures, ranked opportunities, processes, run log summary
  GET /api/process?id=           one process: formula inputs, stalls, evidence grouped by thread
  GET /api/message?id=&quote=    one message: decoded body, quote highlights, raw file, who cites it
  GET /api/artifact?id=          one drafted artifact (Markdown)
"""
import json
import mimetypes
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from .data import MAX_QUOTE_PARAM, DashboardData

STATIC_DIR = Path(__file__).resolve().parent / "static"
STATIC_FILES = {"app.js", "app.css"}
ALLOWED_HOSTS = {"127.0.0.1", "localhost"}


def make_handler(data: DashboardData):
    class Handler(BaseHTTPRequestHandler):
        server_version = "ObservationDashboard/1.0"

        def log_message(self, fmt, *args):  # keep the console quiet; errors still surface
            return

        def do_GET(self):  # noqa: N802 (http.server naming)
            host = (self.headers.get("Host") or "").rsplit(":", 1)[0].strip("[]")
            if host not in ALLOWED_HOSTS:
                return self._send_json({"error": "forbidden host"}, HTTPStatus.FORBIDDEN)
            url = urlparse(self.path)
            params = {k: v[0] for k, v in parse_qs(url.query).items()}
            try:
                self._route(url.path, params)
            except Exception as exc:  # never leak a traceback to the page
                self.log_error("request failed: %r", exc)
                self._send_json({"error": "internal error"}, HTTPStatus.INTERNAL_SERVER_ERROR)

        def _route(self, path: str, params: dict) -> None:
            if path in ("/", "/index.html"):
                return self._send_file(STATIC_DIR / "index.html")
            if path.startswith("/static/") and path.removeprefix("/static/") in STATIC_FILES:
                return self._send_file(STATIC_DIR / path.removeprefix("/static/"))
            if path == "/api/summary":
                return self._send_json(data.summary())
            if path == "/api/process":
                return self._send_or_404(data.process(params.get("id", "")))
            if path == "/api/message":
                quote = params.get("quote")
                return self._send_or_404(data.message(params.get("id", ""),
                                                      quote[:MAX_QUOTE_PARAM] if quote else None))
            if path == "/api/artifact":
                return self._send_or_404(data.artifact(params.get("id", "")))
            self._send_json({"error": "not found"}, HTTPStatus.NOT_FOUND)

        def _send_or_404(self, payload) -> None:
            if payload is None:
                return self._send_json({"error": "not found"}, HTTPStatus.NOT_FOUND)
            self._send_json(payload)

        def _send_json(self, payload, status=HTTPStatus.OK) -> None:
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self._send(body, "application/json; charset=utf-8", status)

        def _send_file(self, path: Path) -> None:
            ctype = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
            self._send(path.read_bytes(), f"{ctype}; charset=utf-8")

        def _send(self, body: bytes, ctype: str, status=HTTPStatus.OK) -> None:
            self.send_response(status)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Security-Policy",
                             "default-src 'self'; style-src 'self'; script-src 'self'; img-src 'self' data:")
            self.end_headers()
            self.wfile.write(body)

    return Handler


def serve(port: int, data: DashboardData | None = None) -> ThreadingHTTPServer:
    return ThreadingHTTPServer(("127.0.0.1", port), make_handler(data or DashboardData()))
