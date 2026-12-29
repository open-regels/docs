"""Take the screenshots in docs/data/screenshots.json from an application's own site.

Usage: python scripts/screenshots.py pa [--dry-run]

Run by hand, after the version record has been updated; never in the pipeline. It needs the
development requirements and Chromium: python -m playwright install chromium.

It stops, and leaves every picture as it was, when a step does not work or when the site runs
another build than docs/data/versions.json says. It never sends feedback: that would create a
real work item for the people who build the application.
"""

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from scripts.images import IMAGES, MANIFEST, ImagesError, load_shots  # noqa: E402
from scripts.versions import VersionsError, load_versions  # noqa: E402

# The window. An application whose pages do not fit in it sets its own width in the list.
VIEWPORT = {"width": 900, "height": 900}
TIMEOUT_MS = 20_000
# The build line in the band: a paragraph in PA, a span next to the scenario switch in LVG.
BUILD_LINE = re.compile(r"build [0-9a-f]{7} · #\d+")


class CaptureError(Exception):
    """A picture could not be taken as the list describes it."""


def browser_available() -> bool:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return False
    with sync_playwright() as playwright:
        return Path(playwright.chromium.executable_path).exists()


def _step(page, site: str, step: list) -> None:
    verb, *values = step
    content = page.locator("main")
    if verb == "open":
        page.goto(site + values[0])
    elif verb == "scenario":
        page.get_by_role("combobox", name="Scenario").select_option(label=values[0])
    elif verb == "fill":
        content.get_by_label(values[0], exact=True).fill(values[1])
    elif verb == "choose":
        content.get_by_role("radio", name=values[0], exact=True).check()
    elif verb == "click":
        button = content.get_by_role("button", name=values[0], exact=True)
        button.or_(content.get_by_role("link", name=values[0], exact=True)).click()
    elif verb == "see":
        content.get_by_text(values[0]).first.wait_for(state="visible")


def _picture(browser, site: str, shot: dict, expected: str, timeout: int,
             width: int) -> tuple[bytes, str]:
    """One picture and the build line of the site. A context of its own is a visitor of its own."""
    from playwright.sync_api import Error

    context = browser.new_context(
        viewport={**VIEWPORT, "width": width}, device_scale_factor=2, locale="nl-NL", reduced_motion="reduce"
    )
    try:
        context.set_default_timeout(timeout)
        context.route("**/feedback**", lambda route: route.abort())
        page = context.new_page()
        for step in shot["steps"]:
            try:
                _step(page, site, step)
            except Error as error:
                reason = str(error).splitlines()[0]
                raise CaptureError(f"{shot['file']}: {step} did not work: {reason}") from error
        line = page.locator("aside").get_by_text(BUILD_LINE).first
        build = " ".join(line.inner_text().split())
        if expected not in build:
            raise CaptureError(
                f"{shot['file']}: the site runs '{build}', but the record says '{expected}'"
            )
        # The focus ring and the fonts: the first would be in the picture, the second not yet.
        page.evaluate("document.activeElement?.blur()")
        page.evaluate("document.fonts.ready.then(() => true)")
        return page.locator("main").screenshot(animations="disabled"), build
    except Error as error:
        raise CaptureError(f"{shot['file']}: {str(error).splitlines()[0]}") from error
    finally:
        context.close()


def _as_text(record: dict) -> str:
    """The list as JSON, with each step on a line of its own."""
    text = json.dumps(record, ensure_ascii=False, indent=2)
    # Only a step is a list that starts with text on the next line.
    return re.sub(r'\[\n\s+(?=")([^\[\]{}]*?)\n\s+\]',
                  lambda match: f"[{re.sub(r',\n\s+', ', ', match[1])}]", text) + "\n"


def capture(root: Path, app: str, versions: dict, today: str,
            timeout: int = TIMEOUT_MS, dry_run: bool = False) -> list[str]:
    """Take every picture of an application, and only then write them."""
    from playwright.sync_api import sync_playwright

    record = load_shots(root)
    entry = next((item for item in versions["apps"] if item["id"] == app), None)
    if app not in record or entry is None or "build" not in entry:
        raise CaptureError(f"{app}: needs a list of shots, and a build in the version record")
    expected = f"build {entry['build']['sha'][:7]} · #{entry['build']['run']}"

    pictures = {}
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        for shot in record[app]["shots"]:
            pictures[shot["file"]], build = _picture(
                browser, entry["site_url"], shot, expected, timeout,
                record[app].get("width", VIEWPORT["width"]),
            )
        browser.close()
    if dry_run:
        return list(pictures)

    for name, content in pictures.items():
        path = root / IMAGES / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    record[app].update(date=today, build=build)
    (root / MANIFEST).write_text(_as_text(record), encoding="utf-8", newline="\n")
    return list(pictures)


def main() -> int:
    parser = argparse.ArgumentParser(description="Take the screenshots of an application.")
    parser.add_argument("app", help="the id in the version record, such as pa")
    parser.add_argument("--dry-run", action="store_true", help="do every step, write nothing")
    options = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if not browser_available():
        print("Playwright or its Chromium is missing: see the 'Screenshots' page.")
        return 1
    try:
        versions = load_versions(ROOT / "docs" / "data" / "versions.json")
        names = capture(
            ROOT, options.app, versions, date.today().isoformat(), dry_run=options.dry_run
        )
    except (CaptureError, ImagesError, VersionsError) as error:
        print(f"No picture was written. {error}")
        return 1
    print("\n".join(names))
    return 0


if __name__ == "__main__":
    sys.exit(main())
