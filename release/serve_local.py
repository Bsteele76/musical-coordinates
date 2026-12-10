#!/usr/bin/env python3
"""Launch Musical Coordinates as a local-only static site (Python standard library)."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from pathlib import Path
from threading import Timer
import webbrowser

HERE = Path(__file__).resolve().parent
SITE = HERE / "site"
assert (SITE / "index.html").is_file(), "Missing site/index.html. Extract the entire ZIP first."

if __name__ == "__main__":
    handler = partial(SimpleHTTPRequestHandler, directory=str(SITE))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    url = f"http://127.0.0.1:{server.server_port}/index.html"
    print("Musical Coordinates v1.0.0 — local website")
    print("Only this computer can access the local server.")
    print("Open:", url)
    print("Press Ctrl+C in this window to stop.")
    Timer(0.5, webbrowser.open, args=(url,)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping local website.")
    finally:
        server.server_close()
