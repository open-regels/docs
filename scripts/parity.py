"""The parity check: every page exists in English and Dutch, at the same place.

Run `python scripts/parity.py` to see what is out of step.
"""

import sys
import tomllib
from itertools import zip_longest
from pathlib import Path


def _pages(tree: Path) -> set[str]:
    return {path.relative_to(tree).as_posix() for path in tree.rglob("*.md")}


def check_files(en_dir: Path, nl_dir: Path) -> list[str]:
    en, nl = _pages(en_dir), _pages(nl_dir)
    return [f"only in docs/en: {name}" for name in sorted(en - nl)] + [
        f"only in docs/nl: {name}" for name in sorted(nl - en)
    ]


def _entries(nav: list, depth: int = 0):
    """Each navigation entry as (depth, page); a section's own heading has no page."""
    for entry in nav:
        if isinstance(entry, str):
            yield depth, entry
            continue
        for value in entry.values():
            if isinstance(value, str):
                yield depth, value
            else:
                yield depth, None
                yield from _entries(value, depth + 1)


def nav_paths(nav: list) -> list[str]:
    return [page for _, page in _entries(nav) if page is not None]


def _nav(config: Path) -> list:
    return tomllib.loads(config.read_text(encoding="utf-8"))["project"]["nav"]


def check_nav(en_config: Path, nl_config: Path) -> list[str]:
    def describe(entry):
        if entry is None:
            return "nothing"
        depth, page = entry
        return f"{page or 'a section'} (level {depth + 1})"

    pairs = zip_longest(_entries(_nav(en_config)), _entries(_nav(nl_config)))
    for number, (en, nl) in enumerate(pairs, start=1):
        if en != nl:
            return [
                f"navigation differs at entry {number}: "
                f"{describe(en)} in English, {describe(nl)} in Dutch"
            ]
    return []


def check_parity(root: Path) -> list[str]:
    en_dir, nl_dir = root / "docs" / "en", root / "docs" / "nl"
    en_config, nl_config = root / "zensical.en.toml", root / "zensical.nl.toml"
    en, nl = _pages(en_dir), _pages(nl_dir)
    listed = set(nav_paths(_nav(en_config))) | set(nav_paths(_nav(nl_config)))
    unlisted = sorted((en & nl) - listed)
    # Zensical does not check the menu, not even with --strict.
    missing = sorted(page for page in listed - en - nl if "://" not in page)
    return (
        check_files(en_dir, nl_dir)
        + check_nav(en_config, nl_config)
        + [f"not in the navigation: {name}" for name in unlisted]
        + [f"in the navigation, but there is no such page: {name}" for name in missing]
    )


if __name__ == "__main__":
    messages = check_parity(Path(__file__).resolve().parent.parent)
    print("\n".join(messages) or "parity: ok")
    sys.exit(1 if messages else 0)
