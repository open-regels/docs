"""The capture script against a small site of our own. Skipped without Playwright."""

import http.server
import json
import tempfile
import threading
import unittest
from pathlib import Path

from scripts.screenshots import CaptureError, browser_available, capture

PAGE = """<!doctype html><html lang="nl"><body>
<aside><p>v1 · build 009c119 · #39</p>
<label>Scenario: <select onchange="kies(this)"><option>Een</option><option>Twee</option></select></label></aside>
<main style="background:#fff"><h1 tabindex="-1">Welkom</h1><label>Naam <input></label>
<label><input type="radio" name="k"> Nee</label>
<button onclick="klaar()">Klaar</button><p id="uit"></p></main>
<script>
function kies(s){document.getElementById('uit').textContent='Keuze '+s.value}
function klaar(){const n=document.querySelector('input').value;const k=document.querySelector('[type=radio]').checked;
document.getElementById('uit').textContent='Dag '+n+' '+k;
fetch('/api/v1/feedback',{method:'POST'}).catch(()=>{})}
</script></body></html>"""


@unittest.skipUnless(browser_available(), "Playwright and its Chromium are not installed")
class Capture(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.posts = posts = []
        self.html = html = [PAGE]

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.end_headers()
                self.wfile.write(html[0].encode())

            def do_POST(self):
                posts.append(self.path)
                self.send_response(201)
                self.end_headers()

            def log_message(self, *args):
                pass

        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        self.site = f"http://127.0.0.1:{server.server_port}"
        self.image = self.root / "docs/images/pa/a.png"

    def run_capture(self, steps, build_sha="009c1192ab", width=None, **options):
        versions = {"apps": [{"id": "pa", "site_url": self.site, "build": {"sha": build_sha, "run": 39}}]}
        shots = {"pa": {"date": "2026-01-01", "build": "old",
                        "shots": [{"file": "pa/a.png", "steps": steps}]}}
        if width:
            shots["pa"]["width"] = width
        (self.root / "docs/data").mkdir(parents=True, exist_ok=True)
        self.manifest = self.root / "docs/data/screenshots.json"
        self.manifest.write_text(json.dumps(shots), encoding="utf-8")
        capture(self.root, "pa", versions, today="2026-12-18", timeout=1500, **options)

    def test_takes_the_picture_and_records_the_build(self):
        self.run_capture([["open", "/"], ["scenario", "Twee"], ["see", "Keuze Twee"]])
        self.assertEqual(self.image.read_bytes()[:4], b"\x89PNG")
        record = json.loads(self.manifest.read_text(encoding="utf-8"))["pa"]
        self.assertEqual((record["date"], record["build"]), ("2026-12-18", "v1 · build 009c119 · #39"))

    def test_the_window_is_900_pixels_unless_the_list_says_otherwise(self):
        """A page that does not fit in 900 pixels gets a wider window, for its application only."""
        for width, pixels in ((None, 900), (1280, 1280)):
            with self.subTest(width=width):
                self.run_capture([["open", "/"], ["see", "Welkom"]], width=width)
                png = self.image.read_bytes()
                # The width of the picture is in its header, at twice the size of the window.
                self.assertEqual(int.from_bytes(png[16:20], "big"), 2 * (pixels - 16))

    def test_a_build_line_in_a_span_of_the_band(self):
        """As in LVG: the band holds a paragraph, the switch, and the build line in spans."""
        self.html[0] = PAGE.replace(
            "<aside><p>v1 · build 009c119 · #39</p>",
            '<aside><p>Nagebootst kader. Geen onderdeel van de oplevering.</p>'
            '<span><a href="/">acc.example</a> · <span title="009c1192ab">v1 · build 009c119 · #39</span></span>',
        ).replace("<label>Scenario: <select", "<label>Scenario <select")
        self.run_capture([["open", "/"], ["scenario", "Twee"], ["see", "Keuze Twee"]])
        record = json.loads(self.manifest.read_text(encoding="utf-8"))["pa"]
        self.assertEqual(record["build"], "v1 · build 009c119 · #39")

    def test_the_list_keeps_each_step_on_one_line(self):
        self.run_capture([["open", "/"], ["scenario", "Twee"], ["see", "Keuze Twee"]])
        text = self.manifest.read_text(encoding="utf-8")
        steps = [step for shot in json.loads(text)["pa"]["shots"] for step in shot["steps"]]
        lines = [line.strip().rstrip(",") for line in text.splitlines()]
        for step in steps:
            self.assertIn(json.dumps(step, ensure_ascii=False), lines)

    def test_fills_and_clicks_but_never_sends_feedback(self):
        self.run_capture([["open", "/"], ["fill", "Naam", "Bram"], ["choose", "Nee"],
                          ["click", "Klaar"], ["see", "Dag Bram true"]])
        self.assertTrue(self.image.exists())
        self.assertEqual(self.posts, [])

    def test_a_missing_text_fails_and_leaves_the_old_picture(self):
        self.image.parent.mkdir(parents=True)
        self.image.write_text("old")
        with self.assertRaises(CaptureError) as caught:
            self.run_capture([["open", "/"], ["see", "Bestaat niet"]])
        self.assertIn("pa/a.png: ['see', 'Bestaat niet']", str(caught.exception))
        self.assertEqual(self.image.read_text(), "old")

    def test_another_build_than_the_record_fails(self):
        with self.assertRaises(CaptureError) as caught:
            self.run_capture([["open", "/"], ["see", "Welkom"]], build_sha="abcdef0123")
        self.assertIn("build abcdef0 · #39", str(caught.exception))
        self.assertFalse(self.image.exists())

    def test_dry_run_writes_nothing(self):
        self.run_capture([["open", "/"], ["see", "Welkom"]], dry_run=True)
        self.assertFalse(self.image.exists())
        self.assertIn("2026-01-01", self.manifest.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
