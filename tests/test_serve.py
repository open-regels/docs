import contextlib
import io
import json
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from unittest import mock

from scripts import build, serve
from scripts.serve import Preview, snapshot


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


class Serve(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.write("site/index.html", "<html><body>Home</body></html>")
        self.write("site/nl/contributing/index.html", "<html><body>Bijdragen</body></html>")
        self.write("site/404.html", "<html><body>Niet gevonden</body></html>")
        self.write("site/app.js", "let a;")
        headers = {"globalHeaders": {"content-security-policy": "default-src 'self'"}}
        self.write("staticwebapp.config.json", json.dumps(headers))
        self.write("secret.txt", "outside the site")
        self.preview = Preview(self.root, port=0)
        threading.Thread(target=self.preview.serve_forever, daemon=True).start()
        self.addCleanup(self.preview.server_close)
        self.addCleanup(self.preview.shutdown)

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def get(self, path):
        url = f"http://127.0.0.1:{self.preview.server_port}{path}"
        try:
            with urllib.request.build_opener(NoRedirect).open(url, timeout=5) as response:
                return response.status, response.headers, response.read().decode()
        except urllib.error.HTTPError as error:
            with error:
                return error.code, error.headers, error.read().decode()

    def test_serves_both_languages(self):
        self.assertIn("Home", self.get("/")[2])
        self.assertIn("Bijdragen", self.get("/nl/contributing/?x=1")[2])

    def test_folder_without_a_slash_redirects(self):
        status, headers, _ = self.get("/nl/contributing")
        self.assertEqual((status, headers["Location"]), (301, "/nl/contributing/"))

    def test_missing_page_shows_the_404_page(self):
        status, _, body = self.get("/nl/nope/")
        self.assertEqual(status, 404)
        self.assertIn("Niet gevonden", body)

    def test_nothing_outside_the_site_is_served(self):
        for path in ("/../secret.txt", "/%2e%2e/secret.txt", "/..%5csecret.txt"):
            with self.subTest(path=path):
                self.assertNotIn("outside the site", self.get(path)[2])

    def test_sends_the_headers_of_the_real_site(self):
        self.assertEqual(self.get("/")[1]["content-security-policy"], "default-src 'self'")

    def test_scripts_have_a_script_type(self):
        self.assertIn("javascript", self.get("/app.js")[1]["Content-Type"])

    def test_pages_reload_after_a_build(self):
        self.assertIn("/_reload", self.get("/")[2])
        self.assertNotIn("/_reload", self.get("/app.js")[2])
        before = self.get("/_reload")[2]
        self.assertEqual(self.get("/_reload")[2], before)
        self.preview.built()
        self.assertNotEqual(self.get("/_reload")[2], before)


class Snapshot(unittest.TestCase):
    def test_sees_sources_and_ignores_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("docs/en/a.md", "overrides/main.html", "zensical.en.toml", "site/a.html"):
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_text("1", encoding="utf-8")
            before = snapshot(root)
            (root / "site/a.html").write_text("changed", encoding="utf-8")
            (root / "_build.en.toml").write_text("generated", encoding="utf-8")
            self.assertEqual(snapshot(root), before)
            for name in ("docs/en/a.md", "overrides/main.html", "zensical.en.toml", "docs/nl/new.md"):
                with self.subTest(name=name):
                    before = snapshot(root)
                    (root / name).parent.mkdir(parents=True, exist_ok=True)
                    (root / name).write_text("changed", encoding="utf-8")
                    self.assertNotEqual(snapshot(root), before)


class WithoutZensical(unittest.TestCase):
    """Outside the virtual environment: say so, instead of a failed build."""

    def test_both_scripts_stop_and_name_the_way_out(self):
        for script in (build, serve):
            out = io.StringIO()
            out.reconfigure = lambda **_: None
            with (
                self.subTest(script=script.__name__),
                mock.patch("scripts.build.find_spec", return_value=None),
                mock.patch("sys.argv", ["script"]),
                mock.patch.object(script, "build") as started,
                contextlib.redirect_stdout(out),
            ):
                self.assertEqual(script.main(), 1)
                started.assert_not_called()
            self.assertIn("source venv/Scripts/activate", out.getvalue())
            self.assertIn("pip install -r requirements.txt", out.getvalue())


if __name__ == "__main__":
    unittest.main()
