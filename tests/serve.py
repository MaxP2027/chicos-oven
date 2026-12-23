"""Loopback-only static server for Playwright, including parallel asset requests."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import sys


class PreviewServer(ThreadingHTTPServer):
    # Chromium opens several connections per tab. The small default queue
    # can drop requests when phone and desktop tests start together.
    request_queue_size = 128


if __name__ == "__main__":
    docs = Path(__file__).resolve().parents[1] / "docs"
    handler = partial(SimpleHTTPRequestHandler, directory=str(docs))
    with PreviewServer(("127.0.0.1", int(sys.argv[1])), handler) as server:
        server.serve_forever()
