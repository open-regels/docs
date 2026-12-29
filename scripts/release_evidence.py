"""What changed since the pages about an application were last updated.

Usage: python scripts/release_evidence.py pa

It fetches this repository and the application's clone next to it, and prints: the entry for
docs/data/versions.json, the application's commits and changed files since the recorded commit,
the changes to this repository since its record last changed, and which feedback came and went.
It changes no page, no record and no branch. It needs `gh` and `glab`, both signed in.
"""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from scripts.versions import VersionsError, load_versions  # noqa: E402

RECORD = "docs/data/versions.json"
BRANCHES = {"acc": "acc", "stable": "main"}
GITLAB = "git.open-regels.nl"
# The GitLab project that receives the feedback of an application.
FEEDBACK = {"lvg": "showcases/lvg", "pa": "showcases/pa"}
# Lockfiles and SBOMs change in every release and say nothing about the application.
NOISE = [":!docs/superpowers", ":!*package-lock.json", ":!*docs/sbom/*"]


class EvidenceError(Exception):
    """A fact could not be established."""


def _run(*command: str) -> str:
    try:
        done = subprocess.run(command, capture_output=True, encoding="utf-8", timeout=60)
    except (OSError, subprocess.TimeoutExpired) as error:
        raise EvidenceError(f"{command[0]}: {error}") from error
    if done.returncode:
        raise EvidenceError(f"{' '.join(command)}: {done.stderr.strip()}")
    return done.stdout.strip()


def _git(repo: Path, *args: str) -> str:
    return _run("git", "-C", str(repo), *args)


def _is_ancestor(repo: Path, sha: str, head: str) -> bool:
    command = ["git", "-C", str(repo), "merge-base", "--is-ancestor", sha, head]
    return subprocess.run(command, capture_output=True, timeout=60).returncode == 0


def pick_build(runs: list[dict], in_release) -> dict:
    """The newest deployment that succeeded, of a commit that is in the release."""
    for run in sorted(runs, key=lambda run: run["number"], reverse=True):
        wanted = run["event"] == "push" and run["conclusion"] == "success"
        if wanted and in_release(run["headSha"]):
            return {"sha": run["headSha"], "run": run["number"], "run_url": run["url"]}
    raise EvidenceError("no successful deployment of this release")


def proposed_entry(entry: dict, version: str, commit: str, commit_date: str, build: dict) -> dict:
    """The recorded entry with the facts of the release. The environment stays the owner's."""
    facts = {"version": version, "commit": commit, "commit_date": commit_date, "build": build}
    return {**entry, **facts}


def compare_feedback(opened: list[dict], page: str) -> dict:
    listed = {int(number) for number in re.findall(r'id="feedback-(\d+)"', page)}
    now = {item["iid"] for item in opened}
    return {
        "new": sorted(now - listed, reverse=True),
        "gone": sorted(listed - now, reverse=True),
        "kept": sorted(now & listed, reverse=True),
    }


def _heading(text: str) -> None:
    print(f"\n== {text}")


def _application(entry: dict, clone: Path) -> None:
    branch = BRANCHES[entry["environment"]]
    head = f"origin/{branch}"
    versions = {
        name: json.loads(_git(clone, "show", f"origin/{name}:package.json"))["version"]
        for name in BRANCHES.values()
    }
    repository = entry["repo_url"].removeprefix("https://github.com/")
    workflow = f"azure-{entry['id']}-{entry['environment']}.yml"
    fields = "number,headSha,conclusion,event,url"
    runs = json.loads(
        _run("gh", "run", "list", "-R", repository, "-w", workflow, "-b", branch,
             "-L", "40", "--json", fields)
    )  # fmt: skip
    build = pick_build(runs, lambda sha: _is_ancestor(clone, sha, head))
    commit, day = _git(clone, "log", "-1", "--format=%H %cs", head).split()
    new = proposed_entry(entry, versions[branch], commit, day, build)

    _heading(f"{entry['name']}: recorded {entry['version']} ({entry['environment']})")
    print(f"origin/acc has {versions['acc']}, origin/main has {versions['main']}")
    same = _git(clone, "rev-parse", "origin/acc^{tree}") == _git(
        clone, "rev-parse", "origin/main^{tree}"
    )
    print("acc and main hold " + ("the same files" if same else "DIFFERENT files"))

    _heading(f"The entry for {RECORD}")
    print(json.dumps(new, ensure_ascii=False, indent=2))

    if not _is_ancestor(clone, entry["commit"], head):
        raise EvidenceError(f"the recorded commit {entry['commit'][:7]} is not in {head}")
    since = f"{entry['commit']}..{head}"
    _heading(f"Commits in {since}")
    print(_git(clone, "log", "--no-merges", "--format=%h %cs %s", since) or "none")
    _heading("Changed files, without lockfiles, SBOMs and plans")
    print(_git(clone, "diff", "--stat=160", since, "--", ".", *NOISE) or "none")


def _this_repository() -> None:
    baseline = _git(ROOT, "log", "-1", "--format=%H", "origin/acc", "--", RECORD)
    since = f"{baseline}..origin/acc"
    _heading(f"This repository since its record last changed ({baseline[:7]})")
    print(_git(ROOT, "log", "--no-merges", "--format=%h %cs %s", since) or "no commits")
    print(_git(ROOT, "diff", "--stat=160", since) or "no changed files")


def _feedback(app: str) -> None:
    project = FEEDBACK.get(app)
    if project is None:
        _heading("Feedback: no GitLab project is known for this application")
        return
    path = f"projects/{project.replace('/', '%2F')}/issues"
    query = "state=opened&labels=Feedback&per_page=100"
    answer = _run("glab", "api", "--hostname", GITLAB, "--paginate", "--output", "ndjson",
                  f"{path}?{query}")  # fmt: skip
    opened = [json.loads(line) for line in answer.splitlines() if line.strip()]
    page = ROOT / "docs" / "en" / app / "feedback.md"
    result = compare_feedback(opened, page.read_text(encoding="utf-8") if page.exists() else "")
    _heading(f"Feedback in {project}: {len(opened)} open")
    for name, text in (("new", "to add"), ("gone", "closed, to remove"), ("kept", "to keep")):
        print(f"{text}: {', '.join(f'#{number}' for number in result[name]) or 'none'}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("app", help="the id in docs/data/versions.json, such as pa")
    app = parser.parse_args().app
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        entries = {entry["id"]: entry for entry in load_versions(ROOT / RECORD)["apps"]}
        if app not in entries:
            raise EvidenceError(f"'{app}' is not in {RECORD}, which has {', '.join(entries)}")
        clone = ROOT.parent / app
        for repo in (ROOT, clone):
            _git(repo, "fetch", "--quiet", "--prune", "origin")
        behind = _git(ROOT, "rev-list", "--count", "HEAD..origin/acc")
        print(f"This branch is {behind} commits behind origin/acc")
        _application(entries[app], clone)
        _this_repository()
        _feedback(app)
    except (EvidenceError, VersionsError) as error:
        print(f"STOP: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
