# Built with Zensical

This site runs on [Zensical](https://zensical.org/) 0.1.6, the successor to Material for
MkDocs from the same team. It is also a trial for the IOU architecture site, which has to
leave MkDocs before May 2027
([iou-architectuur#129](https://github.com/sgort/iou-architectuur/issues/129)). This page
records what we found.

## What replaces what

| On the MkDocs site | Here |
| --- | --- |
| `mkdocs-static-i18n` builds both languages | Two configurations, one per language, built one after the other |
| A Python hook gives the version record to the templates | `scripts/build.py` adds the record to both configurations before the build |
| A script in the browser fills the status table | A template writes the table during the build |

## What we found

- **One language per project.** Zensical builds one language at a time. The language button
  comes from `extra.alternate`, which links to fixed addresses. Our version of
  `partials/alternate.html` adds the address of the current page, so you stay on the same
  page.
- **`zensical serve` shows one language.** The language button then leads nowhere, so
  `scripts/serve.py` previews both.
- **The order matters.** A build empties its output folder. The Dutch site is inside the
  English one, so English goes first.
- **The output must be below the configuration.** Zensical refuses a `site_dir` outside the
  folder of the configuration file. The generated configurations are therefore in the root
  of the project, and Git ignores them.
- **Templates can read our data.** Templates run on MiniJinja, which cannot call Python, but
  `page.meta` and `config.extra` work as they do in MkDocs.
- **Shared files can be in the theme folder.** Zensical copies a style sheet in `overrides/`
  to the site, so both languages use one file.
- **`--strict` finds broken links.** A link to a `.md` file that does not exist stops the build.
  Zensical does not check the menu, so our own check does.
- **Diagrams come from another site.** Mermaid is loaded from `unpkg.com` on pages with a
  diagram, so the site's security policy has to allow that address.

## What we chose

- **Instant navigation is off.** The language button is in the header and has to match the
  current page.
- **One 404 page, in both languages.** Azure Static Web Apps has one 404 page per site.

## Not tried yet

- `git-revision-date-localized`, for the dates of a page. Zensical lists it as supported.
- Snippets and abbreviations from a shared file.
- The other hooks of the IOU site: `kpi_charts.py`, `code_glyphs.py` and
  `process_control.py`.
