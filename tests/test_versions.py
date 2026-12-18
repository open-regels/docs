import copy
import json
import tempfile
import tomllib
import unittest
from pathlib import Path

from scripts.versions import VersionsError, load_versions, render_extra_toml

ROOT = Path(__file__).resolve().parent.parent
FIXTURE = ROOT / "tests" / "fixtures" / "versions-pa.json"


def rendered(record, built="2026-12-11"):
    return tomllib.loads("[project]\n" + render_extra_toml(record, built))["project"]["extra"]


class LoadVersions(unittest.TestCase):
    def setUp(self):
        self.record = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.app = self.record["apps"][0]

    def load(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "versions.json"
            path.write_text(json.dumps(self.record), encoding="utf-8")
            return load_versions(path)

    def assert_rejected(self, *fragments):
        with self.assertRaises(VersionsError) as caught:
            self.load()
        for fragment in fragments:
            self.assertIn(fragment, str(caught.exception))

    def test_loads_the_committed_record(self):
        record = load_versions(ROOT / "docs" / "data" / "versions.json")
        self.assertIsInstance(record["apps"], list)

    def test_loads_the_fixture(self):
        app = load_versions(FIXTURE)["apps"][0]
        self.assertEqual((app["id"], app["environment"]), ("pa", "acc"))

    def test_build_and_icon_are_optional(self):
        del self.app["build"], self.app["icon"]
        self.assertEqual(self.load()["apps"][0]["id"], "pa")

    def test_rejects_unknown_environment(self):
        self.app["environment"] = "prod"
        self.assert_rejected("pa", "environment")

    def test_rejects_short_commit(self):
        self.app["commit"] = "0123456"
        self.assert_rejected("pa", "commit")

    def test_rejects_missing_commit(self):
        del self.app["commit"]
        self.assert_rejected("pa", "commit")

    def test_rejects_duplicate_id(self):
        self.record["apps"].append(copy.deepcopy(self.app))
        self.assert_rejected("pa", "more than once")

    def test_rejects_unknown_key(self):
        self.app["enviroment"] = "acc"
        self.assert_rejected("pa", "enviroment")

    def test_rejects_a_summary_in_one_language(self):
        del self.record["last_patch"]["summary"]["nl"]
        self.assert_rejected("last_patch", "summary.nl")
        self.record["last_patch"]["summary"] = "English only"
        self.assert_rejected("last_patch", "summary")

    def test_rejects_bad_date(self):
        self.app["commit_date"] = "2026-13-01"
        self.assert_rejected("pa", "commit_date")

    def test_rejects_a_run_that_is_not_a_positive_number(self):
        for run in (0, "17", True):
            with self.subTest(run=run):
                self.app["build"]["run"] = run
                self.assert_rejected("pa", "build.run")

    def test_rejects_a_url_that_is_not_https(self):
        self.app["build"]["run_url"] = "javascript:alert(1)"
        self.assert_rejected("pa", "build.run_url")

    def test_rejects_invalid_json_and_a_missing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "versions.json"
            with self.assertRaises(VersionsError):
                load_versions(path)
            path.write_text("{", encoding="utf-8")
            with self.assertRaises(VersionsError):
                load_versions(path)


class RenderExtraToml(unittest.TestCase):
    def setUp(self):
        self.record = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_render_round_trips(self):
        extra = rendered(self.record)
        self.assertEqual(extra["docs_built"], "2026-12-11")
        self.assertEqual(extra["last_patch"], self.record["last_patch"])
        self.assertEqual(extra["apps"], self.record["apps"])

    def test_render_escapes_strings(self):
        summary = 'A "quoted" back\\slash, é, a\ttab, a\nnewline and \x7f'
        self.record["last_patch"]["summary"]["nl"] = summary
        self.assertEqual(rendered(self.record)["last_patch"]["summary"]["nl"], summary)

    def test_render_with_no_apps(self):
        self.record["apps"] = []
        self.assertEqual(rendered(self.record)["apps"], [])


if __name__ == "__main__":
    unittest.main()
