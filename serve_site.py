#!/usr/bin/env python3
"""
Local static preview server for Advanced Clinical Genetics & AI Portal.

Fixes Windows MIME registry quirks and single-threaded http.server stalls so
Material for MkDocs Search Web Workers, JSON indices, ES modules, and fonts
load reliably across both English (/) and Vietnamese (/vi/) builds.

Usage:
    python serve_site.py
    python serve_site.py --port 8080 --host 127.0.0.1
"""

from __future__ import annotations

import argparse
import functools
import mimetypes
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DEFAULT_SITE_DIR = ROOT / "site"

EXPLICIT_MIME_TYPES = {
    ".js": "application/javascript; charset=utf-8",
    ".mjs": "application/javascript; charset=utf-8",
    ".json": "application/json; charset=utf-8",
    ".map": "application/json; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".html": "text/html; charset=utf-8",
    ".htm": "text/html; charset=utf-8",
    ".xml": "application/xml; charset=utf-8",
    ".txt": "text/plain; charset=utf-8",
    ".svg": "image/svg+xml",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".webp": "image/webp",
    ".ico": "image/x-icon",
    ".woff": "font/woff",
    ".woff2": "font/woff2",
    ".wasm": "application/wasm",
}

for ext, mime in EXPLICIT_MIME_TYPES.items():
    mimetypes.add_type(mime.split(";")[0].strip(), ext, strict=True)


class PortalHTTPRequestHandler(SimpleHTTPRequestHandler):
    """Static file handler with explicit MIME types and worker-safe headers."""

    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        **EXPLICIT_MIME_TYPES,
    }

    def guess_type(self, path: str) -> str:
        suffix = Path(path).suffix.lower()
        if suffix in EXPLICIT_MIME_TYPES:
            return EXPLICIT_MIME_TYPES[suffix]
        return super().guess_type(path)

    def end_headers(self) -> None:
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Serve the built Advanced Clinical Genetics & AI Portal cleanly."
    )
    parser.add_argument("--host", default="127.0.0.1", help="Bind address (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8000, help="Port number (default: 8000)")
    parser.add_argument(
        "--dir",
        type=Path,
        default=DEFAULT_SITE_DIR,
        help="Built site directory to serve (default: ./site)",
    )
    args = parser.parse_args()

    site_dir = args.dir.resolve()
    if not site_dir.is_dir():
        raise SystemExit(
            f"Site directory not found: {site_dir}\nRun `python build_site.py` first."
        )

    handler = functools.partial(PortalHTTPRequestHandler, directory=str(site_dir))
    server = ThreadingHTTPServer((args.host, args.port), handler)

    print(f"Serving {site_dir}")
    print(f"  English portal:    http://{args.host}:{args.port}/")
    print(f"  Vietnamese portal: http://{args.host}:{args.port}/vi/")
    print("Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
