"""The images: which there are, how they are made, and whether the pages use them well.

An image is in `docs/images/` once, for both languages, and a page shows it as
`![description](/images/pa/name.png)`. `docs/data/screenshots.json` says how
`scripts/screenshots.py` makes each one. `build.py` runs these checks, because Zensical does
not check a link that starts with a slash, not even with --strict.
"""

import json
import re
from pathlib import Path

MANIFEST = Path("docs") / "data" / "screenshots.json"
IMAGES = Path("docs") / "images"

# Each step: the number of values it takes. There is no step for anything else, so a picture
# cannot be made to depend on something the list does not show.
STEPS = {"open": 1, "scenario": 1, "fill": 2, "choose": 1, "click": 1, "see": 1}

_CODE = re.compile(r"^(```|~~~).*?^\1[ \t]*$|`[^`\n]*`", re.DOTALL | re.MULTILINE)
_IMAGE = re.compile(r"!\[([^\]]*)\]\(\s*([^)\s]+)[^)]*\)")


class ImagesError(Exception):
    """The list of screenshots is missing or malformed."""


def _check_shot(app: str, shot: dict, seen: set[str]) -> None:
    if not isinstance(shot, dict) or set(shot) != {"file", "steps"}:
        raise ImagesError(f"{app}: every shot needs exactly file, steps")
    name, steps = shot["file"], shot["steps"]
    if not re.fullmatch(rf"{re.escape(app)}/[a-z0-9-]+\.png", str(name)):
        raise ImagesError(f"{name}: must be a .png in {app}/")
    if name in seen:
        raise ImagesError(f"{name}: is in the list more than once")
    seen.add(name)
    for verb, *values in steps:
        if verb not in STEPS:
            raise ImagesError(f"{name}: unknown step '{verb}'")
        if len(values) != STEPS[verb]:
            raise ImagesError(f"{name}: '{verb}' takes {STEPS[verb]} values")
    # Otherwise the picture may show a page that is still loading.
    if not steps or steps[-1][0] != "see":
        raise ImagesError(f"{name}: the last step must be 'see'")


def load_shots(root: Path) -> dict:
    """The list of screenshots, per application."""
    try:
        record = json.loads((root / MANIFEST).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise ImagesError(f"cannot be read: {error}") from error
    seen: set[str] = set()
    for app, entry in record.items():
        if not isinstance(entry, dict) or not {"date", "build", "shots"} <= set(entry) <= {
            "date", "build", "shots", "width"
        }:
            raise ImagesError(f"{app}: needs date, build, shots, and may have width")
        width = entry.get("width", 900)
        if type(width) is not int or not 375 <= width <= 1920:
            raise ImagesError(f"{app}: width is a number of pixels from 375 to 1920")
        for shot in entry["shots"]:
            _check_shot(app, shot, seen)
    return record


def _page_images(page: Path) -> tuple[set[str], list[str]]:
    """The images from docs/images/ that a page shows, and what is wrong with its images."""
    used, messages = set(), []
    for text, target in _IMAGE.findall(_CODE.sub("", page.read_text(encoding="utf-8"))):
        if target.startswith("https://"):
            continue
        if not target.startswith("/images/"):
            messages.append(f"write {target} as /images/…, from {IMAGES.as_posix()}/")
            continue
        name = target.removeprefix("/images/")
        used.add(name)
        if not text.strip():
            messages.append(f"{name} has no description")
    return used, messages


def check_images(root: Path) -> list[str]:
    try:
        listed = {shot["file"] for app in load_shots(root).values() for shot in app["shots"]}
    except ImagesError as error:
        return [f"{MANIFEST.as_posix()}: {error}"]
    folder = root / IMAGES
    files = {path.relative_to(folder).as_posix() for path in folder.rglob("*") if path.is_file()}

    shown, messages = {}, []
    for lang in ("en", "nl"):
        tree = root / "docs" / lang
        for page in sorted(tree.rglob("*.md")):
            name = page.relative_to(tree).as_posix()
            used, problems = _page_images(page)
            shown[lang, name] = used
            problems += [
                f"there is no image {IMAGES.as_posix()}/{image}" for image in sorted(used - files)
            ]
            messages += [f"docs/{lang}/{name}: {problem}" for problem in problems]
    for (lang, name), used in shown.items():
        other = "nl" if lang == "en" else "en"
        for image in sorted(shown.get((other, name), set()) - used):
            messages.append(f"docs/{lang}/{name}: lacks {image}, which docs/{other}/{name} shows")

    everywhere = set().union(*shown.values()) if shown else set()
    for image in sorted(files):
        if image not in listed:
            messages.append(f"{IMAGES.as_posix()}/{image}: not in {MANIFEST.as_posix()}")
        if image not in everywhere:
            messages.append(f"{IMAGES.as_posix()}/{image}: no page shows it")
    return messages
