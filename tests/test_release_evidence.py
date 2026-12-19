import json
import unittest
from pathlib import Path

from scripts.release_evidence import EvidenceError, compare_feedback, pick_build, proposed_entry

ROOT = Path(__file__).resolve().parent.parent
FIXTURE = ROOT / "tests" / "fixtures" / "versions-pa.json"


def run(number, sha, conclusion="success", event="push"):
    return {
        "number": number,
        "headSha": sha,
        "conclusion": conclusion,
        "event": event,
        "url": f"https://github.com/open-regels/pa/actions/runs/{number}000",
    }


def item(number, title="[Feedback] x"):
    return {"iid": number, "state": "opened", "created_at": "2026-12-14T10:00:00Z", "title": title}


class PickBuild(unittest.TestCase):
    def test_the_highest_successful_push_run_of_a_commit_in_the_release(self):
        runs = [
            run(64, "aaa"),
            run(70, "later"),
            run(69, "bbb", conclusion="failure"),
            run(68, "bbb"),
            run(67, "bbb", event="pull_request"),
        ]
        build = pick_build(runs, lambda sha: sha in {"aaa", "bbb"})
        self.assertEqual(build["run"], 68)
        self.assertEqual(build["sha"], "bbb")
        self.assertEqual(build["run_url"], runs[3]["url"])

    def test_no_build_is_an_error(self):
        with self.assertRaises(EvidenceError):
            pick_build([run(1, "aaa", conclusion="failure")], lambda sha: True)


class CompareFeedback(unittest.TestCase):
    PAGE = '<details class="or-item" id="feedback-26">\n<details class="or-item" id="feedback-13">'

    def test_new_closed_and_kept(self):
        result = compare_feedback([item(27), item(26)], self.PAGE)
        self.assertEqual(result, {"new": [27], "gone": [13], "kept": [26]})

    def test_nothing_open(self):
        self.assertEqual(compare_feedback([], self.PAGE)["gone"], [26, 13])


class ProposedEntry(unittest.TestCase):
    def setUp(self):
        self.entry = json.loads(FIXTURE.read_text(encoding="utf-8"))["apps"][0]
        self.build = {"sha": "b" * 40, "run": 68, "run_url": "https://example.org/68"}

    def test_only_the_release_changes(self):
        new = proposed_entry(self.entry, "2026.12.1", "c" * 40, "2026-12-19", self.build)
        changed = {key for key in new if new[key] != self.entry.get(key)}
        self.assertEqual(changed, {"version", "commit", "commit_date", "build"})
        self.assertEqual(new["environment"], self.entry["environment"])


if __name__ == "__main__":
    unittest.main()
