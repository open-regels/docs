"""End-to-end builds in a temporary copy of the project."""

import contextlib
import html
import io
import json
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts.build import build

ROOT = Path(__file__).resolve().parent.parent
COMMITTED = ROOT / "docs" / "data" / "versions.json"
FIXTURE = ROOT / "tests" / "fixtures" / "versions-pa.json"


class ProjectCopy:
    """A copy of the project that a test may change and build."""

    def __init__(self, case):
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        (case.addClassCleanup if isinstance(case, type) else case.addCleanup)(tmp.cleanup)
        self.root = Path(tmp.name)
        for name in ("docs", "overrides"):
            shutil.copytree(ROOT / name, self.root / name)
        for name in ("zensical.en.toml", "zensical.nl.toml", "staticwebapp.config.json"):
            shutil.copy(ROOT / name, self.root / name)

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def append(self, name, text):
        self.write(name, (self.root / name).read_text(encoding="utf-8") + text)

    def add_page(self, name, text):
        """A page in both languages, listed first in both navigations."""
        for lang in ("en", "nl"):
            self.write(f"docs/{lang}/{name}", text)
            config = f"zensical.{lang}.toml"
            before = (self.root / config).read_text(encoding="utf-8")
            after = before.replace("nav = [\n", f'nav = [\n  {{ "Probe" = "{name}" }},\n', 1)
            assert before != after, f"no nav found in {config}"
            self.write(config, after)

    def only_apps(self, *keep):
        """Pages of any other application lose their `app`, as a record without it requires."""
        for path in (self.root / "docs").glob("*/**/*.md"):
            text = path.read_text(encoding="utf-8")
            found = re.match(r"---\napp: (\w+)\n---\n", text)
            if found and found.group(1) not in keep:
                path.write_text(text[found.end() :], encoding="utf-8")

    def build(self, versions=COMMITTED):
        """The exit code and everything the build printed."""
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = build(self.root, versions, built="2026-12-11")
        return code, re.sub(r"\x1b\[[0-9;]*m", "", out.getvalue())  # without colours

    def html(self, name):
        return html.unescape((self.root / "site" / name).read_text(encoding="utf-8"))


class CommittedSite(unittest.TestCase):
    """What a build of the project as it stands produces."""

    @classmethod
    def setUpClass(cls):
        cls.project = ProjectCopy(cls)
        cls.code, cls.output = cls.project.build()

    def test_full_build_keeps_both_languages(self):
        self.assertEqual(self.code, 0, self.output)
        self.assertIn('<html lang="en"', self.project.html("index.html"))
        self.assertIn('<html lang="nl"', self.project.html("nl/index.html"))

    def test_unpublished_folders_stay_out(self):
        site = self.project.root / "site"
        names = {part for path in site.rglob("*") for part in path.relative_to(site).parts}
        self.assertIn("contributing", names)
        self.assertFalse(names & {"superpowers", "data", "versions.json"})


    def test_both_languages_have_the_stylesheet(self):
        for prefix in ("", "nl/"):
            self.assertIn("stylesheets/or.css", self.project.html(f"{prefix}index.html"))
            self.assertIn(".or-badge--acc", self.project.html(f"{prefix}stylesheets/or.css"))

    def test_images_are_served_once_for_both_languages(self):
        site = self.project.root / "site"
        for image in (ROOT / "docs" / "images").rglob("*.png"):
            name = image.relative_to(ROOT / "docs").as_posix()
            self.assertTrue((site / name).is_file(), name)
        self.assertFalse((site / "nl" / "images").exists())

    def test_status_table_is_on_home_only(self):
        self.assertNotIn("or-doc-status", self.project.html("contributing/index.html"))

    def test_status_table_is_just_above_the_applications(self):
        for name, title in (("index.html", "The applications"), ("nl/index.html", "De applicaties")):
            page = self.project.html(name)
            self.assertEqual(page.count("or-doc-status"), 1)
            start = page.index('<div class="admonition info or-doc-status">')
            between = page[start:].split("</div>", 1)[1].split("<h2", 1)
            self.assertEqual(between[0].strip(), "", name)
            self.assertIn(title, between[1].split("</h2>")[0])

    def test_every_page_has_the_social_card_of_its_language(self):
        site = self.project.root / "site"
        for path in site.rglob("*.html"):
            name = path.relative_to(site).as_posix()
            lang, prefix = ("nl", "nl/") if name.startswith("nl/") else ("en", "")
            card = f"{prefix}assets/images/social-card-{lang}.png"
            with self.subTest(page=name):
                self.assertIn(
                    f'<meta property="og:image" content="https://docs.open-regels.nl/{card}">',
                    self.project.html(name),
                )
                self.assertTrue((site / card).is_file(), card)

    def test_home_is_shared_under_the_name_of_the_site(self):
        for name, title in (
            ("index.html", "Open Regels documentation"),
            ("nl/index.html", "Documentatie Open Regels"),
        ):
            self.assertIn(
                f'<meta property="og:title" content="{title}">', self.project.html(name)
            )

    def test_alternate_links_keep_the_page(self):
        def selector(name):
            return re.findall(r'<a href="([^"]+)" hreflang="(\w+)"', self.project.html(name))

        for prefix in ("", "nl/"):
            for path in ("", "contributing/", "contributing/building/"):
                with self.subTest(path=prefix + path):
                    self.assertEqual(
                        selector(f"{prefix}{path}index.html"),
                        [(f"/{path}", "en"), (f"/nl/{path}", "nl")],
                    )

    def test_404_is_bilingual(self):
        page = self.project.html("404.html")
        for text in ("Page not found", "Pagina niet gevonden", 'href="/"', 'href="/nl/"'):
            self.assertIn(text, page)


    def test_site_carries_the_swa_config(self):
        path = self.project.root / "site" / "staticwebapp.config.json"
        config = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(config["responseOverrides"]["404"]["rewrite"], "/404.html")
        policy = config["globalHeaders"]["content-security-policy"]
        self.assertIn("default-src 'self'", policy)
        self.assertNotIn("unsafe-eval", policy)

    def test_policy_allows_every_external_file_the_pages_load(self):
        config = json.loads((ROOT / "staticwebapp.config.json").read_text(encoding="utf-8"))
        policy = config["globalHeaders"]["content-security-policy"]
        loaded = set()
        for path in (self.project.root / "site").rglob("*.html"):
            page = html.unescape(path.read_text(encoding="utf-8"))
            for tag in re.findall(r"<(?:script|img|iframe)\b[^>]*|<link\b[^>]*stylesheet[^>]*", page):
                loaded.update(re.findall(r'(?:src|href)="(https?://[^/"]+)', tag))
        for host in loaded:
            self.assertIn(host, policy)


class SiteWithAnApp(unittest.TestCase):
    """The header line and the status table, for a record with one app."""

    @classmethod
    def setUpClass(cls):
        cls.project = ProjectCopy(cls)
        cls.project.only_apps("pa")
        cls.project.add_page("pa-probe.md", "---\napp: pa\n---\n\n# Probe\n")
        cls.code, cls.output = cls.project.build(FIXTURE)

    def test_app_line_renders(self):
        self.assertEqual(self.code, 0, self.output)
        for name in ("pa-probe/index.html", "nl/pa-probe/index.html"):
            page = self.project.html(name)
            line = page[page.index("or-app-meta") :].split("</p>")[0]
            for text in (
                "🧾", "PA", "2026.12.0", "or-badge--acc", "ACC", "abcdef0", "#17",
                'href="https://github.com/open-regels/pa/actions/runs/1" target="_blank" '
                'rel="noopener"',
            ):
                self.assertIn(text, line)

    def test_a_page_without_an_app_has_no_line(self):
        self.assertNotIn("or-app-meta", self.project.html("contributing/index.html"))

    def test_status_table_lists_apps(self):
        for name in ("index.html", "nl/index.html"):
            page = self.project.html(name)
            table = page[page.index("or-doc-status") :].split("</table>")[0]
            for text in (
                "PA", "2026.12.0", "or-badge--acc", "2026-12-10", ">0123456<",
                'href="https://github.com/open-regels/pa/commit/'
                '0123456789abcdef0123456789abcdef01234567"',
            ):
                self.assertIn(text, table)

    def test_links_in_the_applications_tables_open_in_a_new_tab(self):
        for name in ("index.html", "nl/index.html"):
            page = self.project.html(name)
            tables = re.findall(r"<table>.*?</table>", page, re.S)
            self.assertEqual(len(tables), 2, "the status table and the applications table")
            for table in tables:
                links = re.findall(r"<a [^>]*>", table)
                self.assertTrue(links)
                for link in links:
                    with self.subTest(page=name, link=link):
                        self.assertIn('target="_blank"', link)
                        self.assertIn('rel="noopener"', link)

    def test_last_change_is_in_the_language_of_the_page(self):
        for name, shown, other in (
            ("index.html", "A fixture record", "Een testoverzicht"),
            ("nl/index.html", "Een testoverzicht", "A fixture record"),
        ):
            page = self.project.html(name)
            self.assertIn(shown, page)
            self.assertNotIn(other, page)

    def test_last_change_is_only_the_summary(self):
        """The date is in the title of the box, and the releases are in its table."""
        for page in ("index.html", "nl/index.html"):
            with self.subTest(page=page):
                box = self.project.html(page).split("or-doc-status")[1]
                line = box.split("</p>")[1]
                self.assertRegex(line, r"</strong>: (A fixture record|Een testoverzicht)")

    def test_stable_app_without_a_build(self):
        project = ProjectCopy(self)
        project.only_apps("pa")
        project.add_page("pa-probe.md", "---\napp: pa\n---\n\n# Probe\n")
        record = json.loads(FIXTURE.read_text(encoding="utf-8"))
        record["apps"][0]["environment"] = "stable"
        del record["apps"][0]["build"], record["apps"][0]["icon"]
        project.write("stable.json", json.dumps(record))
        code, output = project.build(project.root / "stable.json")
        self.assertEqual(code, 0, output)
        page = project.html("pa-probe/index.html")
        self.assertIn("or-badge--stable", page)
        self.assertIn("STABLE", page)
        self.assertNotIn("or-build", page)


class SiteWithoutApps(unittest.TestCase):
    def test_status_table_without_apps(self):
        project = ProjectCopy(self)
        project.only_apps()
        record = json.loads(COMMITTED.read_text(encoding="utf-8"))
        record["apps"] = []
        project.write("empty.json", json.dumps(record))
        code, output = project.build(project.root / "empty.json")
        self.assertEqual(code, 0, output)
        for name, label in (
            ("index.html", "No application is documented yet."),
            ("nl/index.html", "Er is nog geen applicatie gedocumenteerd."),
        ):
            page = project.html(name)
            self.assertIn("or-doc-status", page)
            self.assertIn("2026-12-11", page)
            self.assertIn(label, page)


class FailingBuilds(unittest.TestCase):
    def setUp(self):
        self.project = ProjectCopy(self)

    def test_build_stops_on_parity_failure(self):
        self.project.write("docs/nl/extra.md", "# Extra\n")
        code, output = self.project.build()
        self.assertEqual(code, 1)
        self.assertIn("only in docs/nl: extra.md", output)
        self.assertFalse((self.project.root / "site").exists())

    def test_build_stops_on_a_bad_record(self):
        self.project.write("bad.json", '{ "apps": [] }')
        code, output = self.project.build(self.project.root / "bad.json")
        self.assertEqual(code, 1)
        self.assertIn("bad.json", output)
        self.assertIn("last_patch", output)
        self.assertFalse((self.project.root / "site").exists())

    def test_build_stops_on_a_missing_image(self):
        for lang in ("en", "nl"):
            self.project.append(f"docs/{lang}/contributing/index.md", "\n![x](/images/pa/no.png)\n")
        code, output = self.project.build()
        self.assertEqual(code, 1)
        self.assertIn("there is no image docs/images/pa/no.png", output)
        self.assertFalse((self.project.root / "site").exists())

    def test_unknown_app_fails_the_build(self):
        for line in ("app: nope", "app: 'nope'", "app: nope  # why", '"app": nope', "app : nope"):
            with self.subTest(line=line):
                page = f"---\ntitle: Probe\n{line}\n---\n\n# Probe\n"
                for lang in ("en", "nl"):
                    self.project.write(f"docs/{lang}/contributing/building.md", page)
                code, output = self.project.build(FIXTURE)
                self.assertEqual(code, 1)
                self.assertIn("docs/nl/contributing/building.md: unknown app 'nope'", output)
        self.assertFalse((self.project.root / "site").exists())

    def test_strict_fails_on_broken_link(self):
        for lang in ("en", "nl"):
            self.project.append(f"docs/{lang}/contributing/index.md", "\n[x](missing.md)\n")
        code, output = self.project.build()
        self.assertEqual(code, 1)
        self.assertIn("missing.md", output)
        self.assertIn("The en build failed.", output)

    def test_strict_fails_on_broken_link_in_dutch_only(self):
        self.project.append("docs/nl/contributing/index.md", "\n[x](missing.md)\n")
        code, output = self.project.build()
        self.assertEqual(code, 1)
        self.assertIn("The nl build failed.", output)


class Repository(unittest.TestCase):
    def test_generated_configs_are_ignored(self):
        for lang in ("en", "nl"):
            command = ["git", "check-ignore", "-q", f"_build.{lang}.toml"]
            self.assertEqual(subprocess.run(command, cwd=ROOT).returncode, 0)


if __name__ == "__main__":
    unittest.main()
