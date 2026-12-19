"""Build the site: the parity check, then English into site/ and Dutch into site/nl/.

Usage: python scripts/build.py [--versions PATH]

Zensical builds one language per configuration and runs no Python of ours, so this
script appends the version record to each base configuration before it starts Zensical.
"""

import argparse
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from importlib.util import find_spec
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from scripts.images import check_images  # noqa: E402
from scripts.parity import check_parity  # noqa: E402
from scripts.versions import VersionsError, load_versions, render_extra_toml  # noqa: E402

# English first: a Zensical build empties its output folder, and site/nl/ is inside site/.
LANGUAGES = ("en", "nl")

NO_ZENSICAL = """Zensical is not installed for this Python:
  {python}
Is the virtual environment active? Activate it, and try again:
  source venv/Scripts/activate    Windows, Git Bash
  venv\\Scripts\\Activate.ps1       Windows, PowerShell
  source venv/bin/activate        Linux, macOS
If it is active: pip install -r requirements.txt"""

_FRONT_MATTER = re.compile(r"\A---[ \t]*\r?\n(.*?)^---[ \t]*$", re.DOTALL | re.MULTILINE)
_APP = re.compile(r"^[\"']?app[\"']?[ \t]*:[ \t]*(.*?)[ \t]*(?:#.*)?$", re.MULTILINE)


def _unknown_apps(root: Path, record: dict) -> list[str]:
    """Pages that name an app the record lacks. A template cannot fail a build."""
    known = {app["id"] for app in record["apps"]}
    messages = []
    for page in sorted((root / "docs").glob("[en][nl]/**/*.md")):
        front_matter = _FRONT_MATTER.match(page.read_text(encoding="utf-8-sig"))
        app = _APP.search(front_matter[1]) if front_matter else None
        if app and (name := app[1].strip("\"'")) not in known:
            messages.append(f"{page.relative_to(root).as_posix()}: unknown app '{name}'")
    return messages


def _zensical(root: Path, config: str) -> int:
    result = subprocess.run(
        [sys.executable, "-m", "zensical", "build", "-f", config, "--strict"],
        cwd=root,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        encoding="utf-8",
        errors="replace",
    )
    print(result.stdout, end="")
    return result.returncode


def has_zensical() -> bool:
    """Whether this Python can build; if not, say what to do."""
    if find_spec("zensical") is not None:
        return True
    print(NO_ZENSICAL.format(python=sys.executable))
    return False


def build(root: Path, versions: Path, built: str | None = None) -> int:
    messages = check_parity(root) + check_images(root)
    try:
        record = load_versions(versions)
        messages += _unknown_apps(root, record)
    except VersionsError as error:
        messages.append(f"{versions.name}: {error}")
    if messages:
        print("The site was not built:")
        for message in messages:
            print(f"  {message}")
        return 1

    built = built or datetime.now(timezone.utc).date().isoformat()
    extra = render_extra_toml(record, built)
    for lang in LANGUAGES:
        # In the project root, because Zensical wants site_dir below the configuration.
        base = (root / f"zensical.{lang}.toml").read_text(encoding="utf-8")
        (root / f"_build.{lang}.toml").write_text(f"{base}\n{extra}", encoding="utf-8")

    for lang in LANGUAGES:
        if _zensical(root, f"_build.{lang}.toml") != 0:
            print(f"The {lang} build failed.")
            return 1
    # Azure Static Web Apps reads its configuration from the root of the site.
    shutil.copy(root / "staticwebapp.config.json", root / "site")
    # Once, for both languages: every page links to /images/.
    if (root / "docs" / "images").is_dir():
        shutil.copytree(root / "docs" / "images", root / "site" / "images")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the site in both languages.")
    parser.add_argument("--versions", type=Path, default=ROOT / "docs" / "data" / "versions.json")
    # Zensical's own output holds characters that a Windows console code page may lack.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    versions = parser.parse_args().versions.resolve()
    return build(ROOT, versions) if has_zensical() else 1


if __name__ == "__main__":
    sys.exit(main())
