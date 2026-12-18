# Two languages

The English pages are in `docs/en/`, the Dutch pages in `docs/nl/`. A page has the same
path in both, with an English file name: `docs/en/contributing/building.md` and
`docs/nl/contributing/building.md`. On the site that gives `/contributing/building/` and
`/nl/contributing/building/`.

Titles and menu labels are translated. The menu is the `nav` list in `zensical.en.toml` and
`zensical.nl.toml`.

## Both languages, always

Add or change a page in both languages in the same pull request. `scripts/parity.py`
compares the two, and the build stops when:

- a page exists in one language only;
- the two menus do not list the same pages in the same order and at the same level;
- a page is missing from the menu, or the menu lists a page that does not exist.

The check compares files and menus. Whether the two texts say the same thing is for the
reviewer.

## Writing in two languages

Write the Dutch page as Dutch, not as a word-for-word translation. Quote the text on an
application's screen as it is, in Dutch, on both pages. Put names from the code in
`backticks`.

## Files that are the same in both languages

Style sheets that both languages use are in `overrides/`, once. Images are in `docs/images/`,
also once. Both pages show the same file, each with a description in its own language.
[Screenshots](screenshots.md) explains how.
