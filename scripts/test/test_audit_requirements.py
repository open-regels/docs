"""Tests for scripts/audit-requirements.sh, with a stub in place of pip-audit: no network.
They need `sh` and `jq`, which the runners and Git for Windows setups here have."""

import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "audit-requirements.sh"
CLEAN = [{"name": "ok", "version": "1", "vulns": []}]


def vulnerable(name, advisory="PYSEC-1"):
    return {"name": name, "version": "1", "vulns": [{"id": advisory, "fix_versions": ["2"]}]}


@pytest.fixture
def audit(tmp_path):
    """Runs the script; `shipped` and `dev` are what pip-audit reports per file, None for
    a pip-audit that writes nothing."""

    def run(shipped=CLEAN, dev=CLEAN, accepted="", files=("requirements.txt", "requirements-dev.txt")):
        (tmp_path / "bin").mkdir()
        for name, found in (("shipped", shipped), ("dev", dev)):
            text = "" if found is None else json.dumps({"dependencies": found, "fixes": []})
            (tmp_path / f"{name}.json").write_text(text, encoding="utf-8")
        (tmp_path / "accepted.txt").write_text(accepted, encoding="utf-8")
        for name in files:
            (tmp_path / name).write_text("ok==1\n", encoding="utf-8")
        stub = tmp_path / "bin" / "pip-audit"
        stub.write_bytes(
            b'#!/bin/sh\necho "$@" >> calls.txt\n'
            b'case "$*" in *requirements-dev.txt*) cat dev.json ;; *) cat shipped.json ;; esac\nexit 1\n'
        )
        stub.chmod(0o755)
        env = {
            **os.environ,
            "PATH": f"{tmp_path / 'bin'}{os.pathsep}{os.environ['PATH']}",
            "AUDIT_REPORT_FILE": "report.md",
            "PIP_AUDIT_ACCEPTED": "accepted.txt",
        }
        env.pop("GITHUB_STEP_SUMMARY", None)
        done = subprocess.run(
            [shutil.which("sh"), SCRIPT.as_posix(), "acc", "requirements.txt", "requirements-dev.txt"],
            cwd=tmp_path, env=env, capture_output=True, text=True, encoding="utf-8", check=False,
        )
        return done.returncode, (tmp_path / "report.md").read_text(encoding="utf-8")

    return run


def test_clean(audit):
    code, report = audit()
    assert code == 0
    assert "No known advisories" in report


def test_an_advisory_in_a_shipped_package_fails(audit):
    code, report = audit(shipped=[vulnerable("urllib3")])
    assert code == 2
    assert "**urllib3 1**: PYSEC-1 (fixed in 2)" in report


def test_an_advisory_in_a_development_package_is_listed_only(audit):
    code, report = audit(dev=[vulnerable("urllib3")])
    assert code == 0
    assert "urllib3" in report.split("development only dependencies")[1]


def test_a_shipped_package_is_not_listed_as_development_only(audit):
    code, report = audit(shipped=[vulnerable("foo-bar")], dev=[vulnerable("Foo_Bar")])
    assert code == 2
    assert "development only" not in report


def test_accepted_advisories_are_passed_on_and_named(audit, tmp_path):
    _, report = audit(accepted="# why\nPYSEC-9  # until March\n")
    assert "--ignore-vuln PYSEC-9" in (tmp_path / "calls.txt").read_text(encoding="utf-8")
    assert "Accepted advisories ignored: PYSEC-9" in report


def test_no_report_is_not_clean(audit):
    code, report = audit(shipped=None)
    assert code == 2
    assert "could not run" in report


def test_a_missing_file_is_not_clean(audit):
    code, report = audit(files=("requirements-dev.txt",))
    assert code == 2
    assert "could not run for acc" in report


def test_a_skipped_shipped_package_is_not_clean(audit):
    code, report = audit(shipped=[{"name": "foo", "skip_reason": "not on PyPI"}])
    assert code == 2
    assert "not on PyPI" in report
