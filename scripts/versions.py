"""The version record: which release of each application the pages describe.

`docs/data/versions.json` is the only place these facts are written down. `build.py`
validates it and appends it to both Zensical configurations, where the theme overrides
read it as `config.extra`. Zensical runs no Python of ours during a build.
"""

import json
import re
from datetime import date
from pathlib import Path


class VersionsError(Exception):
    """The record is missing, malformed or incomplete."""


def _matches(pattern):
    return lambda value: isinstance(value, str) and re.fullmatch(pattern, value) is not None


def _is_date(value):
    if not _matches(r"\d{4}-\d{2}-\d{2}")(value):
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def _is_text(value):
    return isinstance(value, str) and value.strip() != ""


def _is_run(value):
    return type(value) is int and value > 0


_is_url = _matches(r"https://[^\s\"'<>]+")

# Each table: field -> (check, what it must be). Anything else is an error.
_LAST_PATCH = {
    "date": (_is_date, "a date, YYYY-MM-DD"),
    "kind": (lambda value: isinstance(value, dict), "a text per language"),
    "summary": (lambda value: isinstance(value, dict), "a text per language"),
}
_PER_LANGUAGE = {"en": (_is_text, "text"), "nl": (_is_text, "text")}
_APP = {
    "id": (_matches(r"[a-z][a-z0-9-]*"), "lowercase letters, digits and hyphens"),
    "name": (_is_text, "text"),
    "icon": (_is_text, "text"),
    "version": (_is_text, "text"),
    "environment": (_matches("acc|stable"), '"acc" or "stable"'),
    "commit": (_matches(r"[0-9a-f]{40}"), "the full 40-character commit hash"),
    "commit_date": (_is_date, "a date, YYYY-MM-DD"),
    "build": (lambda value: isinstance(value, dict), "a table"),
    "repo_url": (_is_url, "an https URL"),
    "site_url": (_is_url, "an https URL"),
}
_APP_OPTIONAL = {"icon", "build"}
_BUILD = {
    "sha": (_matches(r"[0-9a-f]{7,40}"), "a commit hash of 7 to 40 characters"),
    "run": (_is_run, "a positive whole number"),
    "run_url": (_is_url, "an https URL"),
}


def _check(table, fields, where, optional=frozenset(), prefix=""):
    if not isinstance(table, dict):
        raise VersionsError(f"{where}: must be a table")
    for key in table:
        if key not in fields:
            raise VersionsError(f"{where}: unknown field '{prefix}{key}'")
    for key, (valid, expected) in fields.items():
        if key not in table:
            if key not in optional:
                raise VersionsError(f"{where}: '{prefix}{key}' is missing")
        elif not valid(table[key]):
            raise VersionsError(
                f"{where}: '{prefix}{key}' must be {expected}, not {table[key]!r}"
            )


def load_versions(path: Path) -> dict:
    try:
        record = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise VersionsError(f"cannot be read: {error}") from error

    _check(
        record,
        {
            "last_patch": (lambda value: isinstance(value, dict), "a table"),
            "apps": (lambda value: isinstance(value, list), "a list"),
        },
        "the record",
    )
    _check(record["last_patch"], _LAST_PATCH, "last_patch")
    for key in ("kind", "summary"):
        _check(record["last_patch"][key], _PER_LANGUAGE, "last_patch", prefix=f"{key}.")

    seen = set()
    for number, app in enumerate(record["apps"], start=1):
        name = app.get("id") if isinstance(app, dict) else None
        where = f"app '{name}'" if name else f"app number {number}"
        _check(app, _APP, where, _APP_OPTIONAL)
        if "build" in app:
            _check(app["build"], _BUILD, where, prefix="build.")
        if app["id"] in seen:
            raise VersionsError(f"{where}: is in the record more than once")
        seen.add(app["id"])
    return record


def _toml(value) -> str:
    if isinstance(value, dict):
        return "{ " + ", ".join(f"{key} = {_toml(item)}" for key, item in value.items()) + " }"
    if isinstance(value, int):
        return str(value)
    # A JSON string is a TOML basic string, except that TOML also escapes DEL.
    return json.dumps(value, ensure_ascii=False).replace("\x7f", "\\u007f")


def render_extra_toml(record: dict, built: str) -> str:
    """The record as a `[project.extra]` table, to append to a base configuration."""
    apps = "".join(f"  {_toml(app)},\n" for app in record["apps"])
    return (
        "[project.extra]\n"
        f"docs_built = {_toml(built)}\n"
        f"last_patch = {_toml(record['last_patch'])}\n"
        f"apps = [\n{apps}]\n"
    )
