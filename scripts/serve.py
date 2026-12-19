"""Preview the site in both languages, and build it again when a file changes.

Usage: python scripts/serve.py [--port PORT]

`zensical serve` shows one language, so its language button leads nowhere. This serves what
`build.py` builds, with the headers and the 404 page of the real site. Local use only.
"""

import argparse
import json
import sys
import threading
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from scripts.build import build, has_zensical  # noqa: E402

SOURCES = ("docs/**/*", "overrides/**/*", "zensical.*.toml", "staticwebapp.config.json")

RELOAD = b"""<script>
(() => {
  let seen;
  setInterval(async () => {
    try {
      const now = await (await fetch("/_reload")).text();
      if (seen && now !== seen) location.reload();
      seen = now;
    } catch {}
  }, 1000);
})();
</script>"""


def snapshot(root: Path) -> dict:
    """Every source file with its time and size; differs when a build is needed."""
    files = {}
    for pattern in SOURCES:
        for path in root.glob(pattern):
            try:
                stat = path.stat()
            except OSError:  # removed since it was listed
                continue
            if path.is_file():
                files[path] = (stat.st_mtime_ns, stat.st_size)
    return files


class Handler(SimpleHTTPRequestHandler):
    # Not left to the Windows registry, which may call a script plain text.
    extensions_map = SimpleHTTPRequestHandler.extensions_map | {
        ".css": "text/css",
        ".html": "text/html; charset=utf-8",
        ".js": "text/javascript",
        ".json": "application/json",
        ".svg": "image/svg+xml",
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(args[2].root / "site"), **kwargs)

    def do_GET(self):
        path = urlsplit(self.path).path
        if path == "/_reload":
            self.reply(200, "text/plain", str(self.server.version).encode())
            return
        with self.server.lock:  # wait for a build that is running
            status, file = 200, Path(self.translate_path(self.path))
            if file.is_dir():
                if not path.endswith("/"):
                    self.send_response(301)
                    self.send_header("Location", "/" + path.strip("/") + "/")
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                    return
                file /= "index.html"
            if not file.is_file():
                status, file = 404, self.server.root / "site" / "404.html"
            body = file.read_bytes() if file.is_file() else b"The site is not built yet."
        if file.suffix == ".html":
            body = body.replace(b"</body>", RELOAD + b"</body>")
        self.reply(status, self.guess_type(str(file)), body)

    def reply(self, status, content_type, body):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        for name, value in self.server.headers.items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


class Preview(ThreadingHTTPServer):
    daemon_threads = True
    # On Windows, reuse would let two servers share a port without a word.
    allow_reuse_address = sys.platform != "win32"

    def __init__(self, root: Path, port: int):
        config = json.loads((root / "staticwebapp.config.json").read_text(encoding="utf-8"))
        self.headers = config["globalHeaders"]
        self.root = root
        self.lock = threading.Lock()
        self.version = time.time_ns()  # so a restart reloads open pages too
        super().__init__(("127.0.0.1", port), Handler)

    def built(self):
        self.version += 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Preview the site in both languages.")
    parser.add_argument("--port", type=int, default=8000)
    port = parser.parse_args().port
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)
    if not has_zensical():
        return 1
    try:
        preview = Preview(ROOT, port)
    except OSError:
        print(f"Port {port} is in use. Choose another: python scripts/serve.py --port {port + 1}")
        return 1

    versions = ROOT / "docs" / "data" / "versions.json"
    seen = snapshot(ROOT)
    build(ROOT, versions)
    threading.Thread(target=preview.serve_forever, daemon=True).start()
    print(f"\nEnglish  http://localhost:{port}/\nDutch    http://localhost:{port}/nl/")
    print("Watching for changes. Stop with Ctrl+C.\n")
    try:
        while True:
            time.sleep(0.5)
            now = snapshot(ROOT)
            if now != seen:
                seen = now
                with preview.lock:
                    code = build(ROOT, versions)
                if code == 0:
                    preview.built()
    except KeyboardInterrupt:
        return 0


if __name__ == "__main__":
    sys.exit(main())
