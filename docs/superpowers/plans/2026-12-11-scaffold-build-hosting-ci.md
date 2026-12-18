# docs.open-regels.nl scaffold — build, hosting and CI — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A working, deployable bilingual Zensical site in `open-regels/docs`: the two
builds, the version record and what it renders, the parity check, Home and the
contributing pages, CI, and the hosting on `docs.open-regels.nl`. No app content yet.

**Architecture:** Two committed base configs (`zensical.en.toml`, `zensical.nl.toml`)
share one `overrides/` theme. `scripts/build.py` runs the parity check, appends the
version record from `docs/data/versions.json` to each base config as generated,
git-ignored configs in the project root, and builds English into `site/` and then Dutch
into `site/nl/`, both with `--strict`. GitHub Actions run the tests and the build on
every pull request and deploy `site/` to one Azure Static Web App from `main`.

**Tech Stack:** Python 3.14, Zensical 0.1.6 (MiniJinja templates), Python standard
library only for scripts and tests (`unittest`, `tomllib`, `json`), GitHub Actions,
Azure Static Web Apps, Renovate, zizmor.

**Spec:** `docs/superpowers/specs/2026-12-10-docs-site-design.md` (approved 11 December
2026). Read it before any task.

**Scope now:** the spec's "Setting up" steps 1–3 and the scaffold part of release batch 1
(Home and the Cross-cutting tab's "Contributing to this site" section). The other
Cross-cutting topics are written with the PA pass, from the code. The PA pass (against
`pa`'s `acc` once PA is released) and LVG (backlog) are separate plans.

## Global Constraints

- **English in conversation and reports; site content in both languages.** Every page exists in `docs/en/` and `docs/nl/` at the same path, added in the same commit. Dutch pages are written as Dutch documentation, not literal translations.
- **No placeholder pages.** No chapter or tab without real content: the PA and LVG tabs are not added in this plan.
- **No custom Python inside the Zensical build** (no hooks, no MkDocs-only plugins). Data reaches templates only through generated config.
- **Zensical pinned to `0.1.6`**, installed from `requirements.txt` with hashes.
- **Git:** work on branch `feat/scaffold` from `acc` in the main checkout (no worktree). **Every commit step means: stage, report what is staged, and stop to ask the owner.** Never commit unasked, never add Claude attribution (no `Co-Authored-By`, no "Generated with"), never `--no-verify`. Nothing reaches `acc` or `main` except through a merged pull request; the one-time creation of `main` needs the owner's explicit go-ahead at that moment.
- **Never start, stop or restart a server the owner manages.** Checking the built site locally is the owner's step (see Task 7).
- **Actions pinned by full commit hash** with the version in a comment; runners `ubuntu-24.04`.
- **Labels:** environment badges read `ACC` (orange) and `STABLE` (green), never "PROD"/"production".

## Review Focus

1. **Building English after Dutch wipes `site/nl/`** (verified in a spike: a Zensical build empties its `site_dir`). The wrapper must always build EN first, then NL, and a test must prove `site/nl/index.html` exists after a full build. → Task 4, `test_full_build_keeps_both_languages`.
2. **A Dutch page with no English counterpart (or the reverse), or a nav entry in one config only**, must fail the build before Zensical runs, naming the file. → Task 3 tests, Task 4 `test_build_stops_on_parity_failure`.
3. **Language switch from a nested page** must land on the same page in the other language (`/nl/contributing/building/` ↔ `/contributing/building/`), not on the other Home. → Task 5, `test_alternate_links_keep_the_page`.
4. **A malformed or incomplete `versions.json`** (unknown environment, missing commit, non-hex SHA, an `app:` page whose app is not in the record) must fail the build with a message, not render an empty or broken header. → Task 2 tests, Task 5 `test_unknown_app_fails_the_build`.
5. **A broken internal link** must fail CI (`--strict` exits 1, verified in the spike). → Task 4, `test_strict_fails_on_broken_link`.

---

## File structure

```
.gitignore                       site/, .cache/, _build.*.toml, __pycache__/, .venv/
LICENSE                          EUPL 1.2 (copy from ../lvg/LICENSE)
README.md                        what this is, local build, layout, link to the spec
requirements.in                  zensical==0.1.6
requirements.txt                 pip-compile output with --generate-hashes
renovate.json                    github-actions + pip-compile managers
staticwebapp.config.json         404, headers, CSP
zensical.en.toml                 English base config (no version data)
zensical.nl.toml                 Dutch base config (no version data)
docs/data/versions.json          the version record (outside both docs_dirs)
docs/en/…, docs/nl/…             content (same paths)
overrides/main.html              page header block: app line + doc-status include
overrides/partials/app-meta.html the app badge line
overrides/partials/doc-status.html the documentation status table
overrides/partials/alternate.html language selector that keeps the page
overrides/404.html               bilingual 404
scripts/versions.py              load/validate the record, render it as TOML
scripts/parity.py                file and nav parity between the two trees
scripts/build.py                 the wrapper: parity → generate configs → build EN → build NL
tests/test_versions.py
tests/test_parity.py
tests/test_build.py              end-to-end builds in a temp copy of the project
tests/fixtures/versions-pa.json  a record with one app, for the build tests
.github/workflows/build.yml      tests + build on PRs and pushes (required check `build`)
.github/workflows/deploy.yml     SWA deploy from main, previews for PRs into main
.github/workflows/audit.yml      zizmor + renovate config validation (required check `audit`)
```

Tests run with `python -m unittest discover -s tests -v` from the repository root, in a
virtual environment at `.venv` created from `requirements.txt`.

---

### Task 1: Repository basics and the pinned toolchain

**Files:**
- Create: `.gitignore`, `LICENSE`, `README.md`, `requirements.in`, `requirements.txt`

**Interfaces:**
- Produces: `.venv` recipe used by all later tasks: `python -m venv .venv` then `.venv/Scripts/python -m pip install --require-hashes -r requirements.txt` (Windows) / `.venv/bin/python …` (CI).

- [ ] **Step 1: Create the branch** — `git switch -c feat/scaffold` from an up-to-date `acc` (`git pull --ff-only` first). Expected: `git branch --show-current` prints `feat/scaffold`.
- [ ] **Step 2: Write `requirements.in`** with the single line `zensical==0.1.6`, and generate `requirements.txt` with hashes: in a throwaway venv in the scratchpad, `pip install pip-tools` then `pip-compile --generate-hashes --strip-extras --output-file requirements.txt requirements.in` run from the repo root. pip-tools is not added to the repo.
- [ ] **Step 3: Verify the install** — create `.venv`, install with `--require-hashes`, run `.venv/Scripts/zensical --version`. Expected: output contains `0.1.6`.
- [ ] **Step 4: Write `.gitignore`, `LICENSE`, `README.md`.** README (English): one paragraph on what the site is (from the spec's Intent), "Build locally" (venv recipe, `python scripts/build.py`, then view `site/` with any static file server — the owner's step), "Layout" (the tree above, short), and a link to the spec. `git status` must not show `.venv/`.
- [ ] **Step 5: Commit** (ask first), including this plan file (`docs/superpowers/plans/2026-12-11-scaffold-build-hosting-ci.md`, untracked until now): `chore: pin Zensical 0.1.6 and add the repository basics`

---

### Task 2: The version record

**Files:**
- Create: `docs/data/versions.json`, `scripts/versions.py`, `scripts/__init__.py` (empty), `tests/test_versions.py`, `tests/fixtures/versions-pa.json`

**Interfaces:**
- Produces:
  - `load_versions(path: Path) -> dict` — reads and validates; raises `VersionsError(message)` naming the field and app.
  - `render_extra_toml(record: dict, built: str) -> str` — TOML text that, appended to a base config, adds `project.extra.docs_built` (the `built` argument, `YYYY-MM-DD`), `project.extra.last_patch` (table) and `project.extra.apps` (array of tables, one per app, in record order; `build` a sub-table or absent).
  - `class VersionsError(Exception)`.

The record's schema (the spec's IOU shape, with `id` added for lookup and `site_url` for
the environment's site):

```json
{
  "last_patch": { "date": "2026-12-11", "kind": "Scaffold", "summary": "…" },
  "apps": [
    {
      "id": "pa", "name": "PA", "icon": "🧾",
      "version": "2026.12.0", "environment": "acc",
      "commit": "<40 hex>", "commit_date": "2026-12-11",
      "build": { "sha": "<7–40 hex>", "run": 17, "run_url": "https://github.com/open-regels/pa/actions/runs/…" },
      "repo_url": "https://github.com/open-regels/pa",
      "site_url": "https://acc.pa.open-regels.nl"
    }
  ]
}
```

Validation: `environment` ∈ {`acc`, `stable`}; `commit` 40 lowercase hex; `build.sha`
7–40 hex; `build.run` positive int; dates `YYYY-MM-DD`; `id` matches `^[a-z][a-z0-9-]*$`
and is unique; all fields above required except `build` and `icon`. Unknown keys are an
error (catches typos).

- [ ] **Step 1: Write the failing tests** in `tests/test_versions.py`:
  - `test_loads_the_committed_record` — `load_versions(Path("docs/data/versions.json"))["apps"] == []`.
  - `test_loads_the_fixture` — the fixture's single app has `id == "pa"` and `environment == "acc"`.
  - `test_rejects_unknown_environment` — `"environment": "prod"` raises `VersionsError` whose message contains `"pa"` and `"environment"`.
  - `test_rejects_short_commit`, `test_rejects_duplicate_id`, `test_rejects_unknown_key`, `test_rejects_bad_date` — each raises `VersionsError`.
  - `test_render_round_trips` — `tomllib.loads("[project]\n" + render_extra_toml(fixture, "2026-12-11"))["project"]["extra"]` has `docs_built == "2026-12-11"`, `apps[0]["build"]["run"] == 17`, and `apps[0]["name"] == "PA"`.
  - `test_render_escapes_strings` — a summary containing `"`, `\` and `é` round-trips unchanged.
  - `test_render_with_no_apps` — round-trips to `apps == []` (emit `apps = []`).
- [ ] **Step 2: Run** `python -m unittest tests.test_versions -v`. Expected: FAIL (module not found).
- [ ] **Step 3: Write `docs/data/versions.json`** with `apps: []` and `last_patch` `{date: today, kind: "Scaffold", summary: "The site's scaffold: two languages, the version record and CI; no app documented yet."}`, and the fixture with one PA entry (any well-formed values; `run: 17`).
- [ ] **Step 4: Implement `scripts/versions.py`.** Strings are emitted with `json.dumps(s, ensure_ascii=False)` (valid TOML basic strings); no TOML library is added.
- [ ] **Step 5: Run** the tests. Expected: all PASS.
- [ ] **Step 6: Commit** (ask first): `feat: the version record and its validation`

---

### Task 3: The parity check

**Files:**
- Create: `scripts/parity.py`, `tests/test_parity.py`

**Interfaces:**
- Produces:
  - `check_files(en_dir: Path, nl_dir: Path) -> list[str]` — one message per Markdown file present in one tree only, e.g. `"only in docs/nl: contributing/x.md"`; sorted; empty when in step.
  - `nav_paths(nav: list) -> list[str]` — the page paths of a Zensical `nav` value in order (entries are `{label: "path.md"}` or `{label: [ … ]}`; labels ignored).
  - `check_nav(en_config: Path, nl_config: Path) -> list[str]` — compares `nav_paths` of `project.nav` in both base configs; reports the first index where they differ, with both paths.
  - `check_parity(root: Path) -> list[str]` — both checks over `root/docs/en`, `root/docs/nl`, `root/zensical.en.toml`, `root/zensical.nl.toml`.
  - CLI: `python scripts/parity.py` prints each message and exits 1 if any, else prints `parity: ok` and exits 0.

- [ ] **Step 1: Write the failing tests** (each builds a small tree in `tempfile.TemporaryDirectory`):
  - `test_in_step_trees_pass` → `[]`.
  - `test_page_only_in_dutch` → `["only in docs/nl: a/b.md"]`.
  - `test_page_only_in_english` → `["only in docs/en: a/b.md"]`.
  - `test_non_markdown_files_ignored` — an image in one tree only → `[]`.
  - `test_nav_order_differs` → one message naming both paths.
  - `test_nav_nested_sections_flattened` — `nav_paths([{"A": "index.md"}, {"B": [{"C": "b/c.md"}]}]) == ["index.md", "b/c.md"]`.
- [ ] **Step 2: Run** `python -m unittest tests.test_parity -v`. Expected: FAIL.
- [ ] **Step 3: Implement `scripts/parity.py`** (`tomllib` for the configs).
- [ ] **Step 4: Run** the tests. Expected: PASS.
- [ ] **Step 5: Commit** (ask first): `feat: the parity check between the English and Dutch trees`

---

### Task 4: Base configs, the build wrapper, Home and the contributing pages

**Files:**
- Create: `zensical.en.toml`, `zensical.nl.toml`, `scripts/build.py`, `tests/test_build.py`
- Create, in both `docs/en/` and `docs/nl/`: `index.md`, `contributing/index.md`, `contributing/building.md`, `contributing/languages.md`, `contributing/versions.md`, `contributing/zensical.md`

**Interfaces:**
- Consumes: `check_parity(root)` (Task 3); `load_versions`, `render_extra_toml`, `VersionsError` (Task 2).
- Produces:
  - `build(root: Path, versions: Path, built: str | None = None) -> int` — 0 on success, 1 on any failure (parity, record, Zensical exit code), printing why. Steps: parity → load record → write `root/_build.en.toml` and `root/_build.nl.toml` (base text + `render_extra_toml`, `built` defaults to today, UTC) → `zensical build -f _build.en.toml --strict` → `zensical build -f _build.nl.toml --strict`, always in that order, with `cwd=root`, using the `zensical` executable next to `sys.executable`.
  - CLI: `python scripts/build.py [--versions PATH]` (default `docs/data/versions.json`), exit code = `build(...)`.
  - The generated configs must sit in the project root: Zensical refuses a `site_dir` outside the config file's directory ("site_dir must be within project root", seen in the spike).

Base config contents (both files identical apart from what is listed):

| Key | EN | NL |
|---|---|---|
| `project.site_name` | `Open Regels documentation` | `Open Regels documentatie` |
| `project.site_url` | `https://docs.open-regels.nl/` | `https://docs.open-regels.nl/nl/` |
| `project.docs_dir` | `docs/en` | `docs/nl` |
| `project.site_dir` | `site` | `site/nl` |
| `project.theme.language` | `en` | `nl` |
| nav labels | Home · Cross-cutting › Contributing to this site › … | Home · Overkoepelend › Bijdragen aan deze site › … |
| `project.extra.labels` | English strings | Dutch strings |

Shared: `project.theme.custom_dir = "overrides"`; features from `zensical new`'s defaults
**plus** `navigation.tabs`, `navigation.tabs.sticky`, **minus** `navigation.instant` and
`navigation.instant.prefetch` (the language selector override in Task 5 renders per page;
instant navigation would keep a stale header); `project.extra.alternate` = English `/`
(`en`), Nederlands `/nl/` (`nl`); markdown extensions from `zensical new`'s defaults plus
`pymdownx.superfences.custom_fences` for Mermaid. `project.extra.labels` keys (used by
Task 5): `built_on`, `status_intro`, `col_app`, `col_version`, `col_environment`,
`col_commit`, `col_commit_date`, `no_apps`, `not_found_title`, `not_found_body`.

Pages: Home says what the site is, which apps are coming (PA, LVG, named, without links
to tabs that do not exist yet), and shows the status table (`doc_status: true` in front
matter). The contributing section documents this repository as built: building locally,
the two languages and the parity rule, the version record and its fields (from Task 2's
schema), and "Built with Zensical": the findings so far for sgort/iou-architectuur#129 —
two configs and `extra.alternate`; generated configs must sit in the project root; an
English build empties `site/` so English builds first; `page.meta` and `config.extra`
readable in MiniJinja overrides; `--strict` fails on a missing page; the alternate
partial override for staying on the page. Each page in Dutch is written as Dutch.

- [ ] **Step 1: Write the failing tests** in `tests/test_build.py`. A helper copies `zensical.*.toml`, `docs/`, `overrides/`, `scripts/` into a temp dir and calls `build(tmp, versions, built="2026-12-11")`:
  - `test_full_build_keeps_both_languages` — returns 0; `site/index.html` and `site/nl/index.html` exist; they contain `<html lang="en"` and `<html lang="nl"` respectively.
  - `test_unpublished_folders_stay_out` — no `superpowers` or `data` path under `site/`.
  - `test_build_stops_on_parity_failure` — add `docs/nl/extra.md` only → returns 1 and `site/` is not created.
  - `test_strict_fails_on_broken_link` — add `[x](missing.md)` to both `contributing/index.md` → returns 1.
  - `test_generated_configs_are_ignored` — `git check-ignore _build.en.toml` (in the real repo) succeeds.
- [ ] **Step 2: Run** `python -m unittest tests.test_build -v`. Expected: FAIL.
- [ ] **Step 3: Write both base configs, `scripts/build.py`, and the pages** (Home and five contributing pages, in both languages).
- [ ] **Step 4: Run** `python -m unittest discover -s tests -v` and `python scripts/build.py`. Expected: all PASS; the build prints no warnings and exits 0.
- [ ] **Step 5: Commit** (ask first): `feat: two-language build with Home and the contributing pages`

---

### Task 5: Theme overrides — app header, status table, language selector, 404

**Files:**
- Create: `overrides/main.html`, `overrides/partials/app-meta.html`, `overrides/partials/doc-status.html`, `overrides/partials/alternate.html`, `overrides/404.html`
- Modify: `tests/test_build.py`

**Interfaces:**
- Consumes: `config.extra.apps` (list of tables), `config.extra.docs_built`, `config.extra.last_patch`, `config.extra.labels` (Tasks 2 and 4); page front matter `app: <id>` and `doc_status: true`.
- Produces: rendered HTML with stable class names that tests and later content rely on: `.or-app-meta`, `.or-badge.or-badge--acc` / `.or-badge--stable`, `.or-build`, `.or-doc-status`.

Behaviour:
- **App line** (`app-meta.html`, included in `main.html`'s `content` block before
  `super()`, only when `page.meta.app` is set): icon, name, `version`, environment badge
  (`ACC` / `STABLE`), and `build <sha[:7]> · #<run>` linked to `run_url` when `build` is
  present. Lookup: `{% for a in config.extra.apps if a.id == page.meta.app %}`. If
  no app matches, the build must fail — `scripts/build.py` checks every page's `app:`
  front matter against the record before running Zensical (a template cannot fail a
  build), reporting `"<page>: unknown app '<id>'"`.
- **Status table** (`doc-status.html`, when `page.meta.doc_status`): an info admonition
  "`labels.built_on` `docs_built`", the `last_patch` summary, then a table with the five
  `col_*` columns per app (commit as the first 7 characters linked to
  `repo_url/commit/<commit>`), or `labels.no_apps` when `apps` is empty.
- **Language selector** (`partials/alternate.html`, overriding the theme's partial of
  the same name in `zensical_ui/templates/partials/`): each link is
  `alt.link ~ page.url`, so `/` + `contributing/building/` and
  `/nl/` + `contributing/building/`. Keep the theme's markup and classes.
- **404**: one page for both languages (Azure Static Web Apps allows a single 404
  override), with `not_found_title`/`not_found_body` from both configs shown, and links
  to `/` and `/nl/`. *(Deviation from the spec's "404 page per language": record it in
  the contributing "Built with Zensical" page.)*

- [ ] **Step 1: Write the failing tests** (build with `tests/fixtures/versions-pa.json` and a temp `docs/{en,nl}/pa-probe.md` carrying `app: pa`, added to both navs in the temp copy):
  - `test_app_line_renders` — `site/pa-probe/index.html` contains `or-badge--acc`, `ACC`, and `#17`; the NL page the same.
  - `test_unknown_app_fails_the_build` — `app: nope` → `build` returns 1 and the output names `nope`.
  - `test_status_table_lists_apps` — `site/index.html` contains `or-doc-status`, the PA row and `2026-12-11`; with the committed (empty) record it contains the `no_apps` label instead.
  - `test_alternate_links_keep_the_page` — `site/contributing/building/index.html` contains `href="/nl/contributing/building/"`, and `site/nl/contributing/building/index.html` contains `href="/contributing/building/"`.
  - `test_404_is_bilingual` — `site/404.html` contains both `not_found_title` values.
- [ ] **Step 2: Run** the tests. Expected: the five new tests FAIL.
- [ ] **Step 3: Implement** the overrides and the `app:` check in `scripts/build.py`; styles for the badges in `overrides` via an `extra_css` file `docs/{en,nl}/stylesheets/or.css` (same file in both trees — the parity check covers only `.md`, so add it to both deliberately), colours ACC `#f59e0b`, STABLE `#16a34a`.
- [ ] **Step 4: Run** `python -m unittest discover -s tests -v`. Expected: all PASS.
- [ ] **Step 5: Commit** (ask first): `feat: app header, documentation status and a language switch that keeps the page`

---

### Task 6: Hosting config and CI

**Files:**
- Create: `staticwebapp.config.json`, `.github/workflows/build.yml`, `.github/workflows/deploy.yml`, `.github/workflows/audit.yml`, `renovate.json`
- Modify: `scripts/build.py` (copy `staticwebapp.config.json` into `site/` after the NL build), `tests/test_build.py`

**Interfaces:**
- Consumes: `python scripts/build.py` (Task 4), the test command.
- Produces: required check names `build` and `audit` (Task 7 rulesets match them by name); repository secret name `AZURE_STATIC_WEB_APPS_API_TOKEN` (owner creates it).

Details:
- `staticwebapp.config.json`: `responseOverrides.404` → `/404.html` (status 404);
  `globalHeaders` with `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`,
  `Referrer-Policy: strict-origin-when-cross-origin`, and a CSP starting from
  `iou-architectuur`'s (`default-src 'self'; script-src 'self' 'unsafe-inline' …;
  style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self'
  https://fonts.gstatic.com; img-src 'self' data: https:`) with no `connect-src` beyond
  `'self'`. Add `https://unpkg.com`/`https://cdn.jsdelivr.net` to `script-src` only for
  hosts the built site actually loads (grep `site/` for `https://` script sources and
  list them in the step's output). No `platform.apiRuntime` (no API).
- `build.yml` (`name: Build`): on `pull_request` (no filters) and `push` to `acc`,
  `main`; one job **named `build`**: checkout (`actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1`,
  `persist-credentials: false`, `fetch-depth: 0` for revision dates later),
  `actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0` with
  `python-version: '3.14.3'`, install with `--require-hashes`, run the tests, run
  `python scripts/build.py`. `permissions: contents: read`.
- `deploy.yml` (`name: Deploy`): on `push` to `main` and `pull_request` (types
  opened, synchronize, reopened, closed) into `main`. Build job as above, then
  `Azure/static-web-apps-deploy@4d27395796ac319302594769cfe812bd207490b1 # v1`
  (the same pin as `lvg`, see its `renovate.json` note) with `action: upload`,
  `app_location: '/site'`, `skip_app_build: true`, `output_location: ''`,
  token `${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}`; a `close` job with
  `action: close` when a PR closes. Permissions as in `lvg`'s deploy workflow
  (`contents: read`, `pull-requests: write` for the preview comment).
- `audit.yml` (`name: Supply-chain audit`): job **named `audit`** running
  `zizmorcore/zizmor-action` (pin from `lvg`'s `zizmor.yml`, with `version: '1.29.0'`,
  `advanced-security: false`, `online-audits: false`) and
  `npx --yes --package renovate@44.50.3 renovate-config-validator --strict`.
- `renovate.json`: `config:recommended`, `helpers:pinGitHubActionDigests`,
  `minimumReleaseAge: "14 days"`, `vulnerabilityAlerts` with label `security`, the
  `Azure/static-web-apps-deploy` disable rule copied from `lvg` with its description,
  and the `pip-compile` manager on `requirements.txt` (as in `cprmv`'s
  `renovate.json`).

- [ ] **Step 1: Write the failing test** `test_site_carries_the_swa_config` — after a build, `site/staticwebapp.config.json` exists, parses as JSON, has `responseOverrides["404"]["rewrite"] == "/404.html"` and a `content-security-policy` without `unsafe-eval`.
- [ ] **Step 2: Run** it. Expected: FAIL.
- [ ] **Step 3: Implement** the copy step and write the config, the three workflows and `renovate.json`.
- [ ] **Step 4: Verify** — the full test suite passes; `zizmor .github/workflows` (installed in a scratchpad venv, `pip install zizmor==1.29.0`) reports no findings; `npx --yes --package renovate@44.50.3 renovate-config-validator --strict` passes.
- [ ] **Step 5: Commit** (ask first): `ci: build, deploy and audit workflows, and the Static Web App config`

---

### Task 7: Pull request, the owner's setup, `main` and the rulesets

**Files:** none (repository settings and a pull request).

- [ ] **Step 1: Ask, then push** `feat/scaffold` and open a pull request into `acc` titled `Scaffold: two-language Zensical build, version record and CI`, body: what is in it, the test command and its result, and the owner's checklist below. No attribution line. Expected: the `build` and `audit` checks run and pass on the PR (`gh pr checks`).
- [ ] **Step 2: Hand the owner the checklist** and stop until it is done:
  1. Look at the site: `python scripts/build.py`, then serve `site/` with a static server of your choice and check Home, the contributing pages, the language switch on a nested page, and the 404.
  2. Create the Azure Static Web App (Free plan is enough; no API), and add its deployment token as repository secret `AZURE_STATIC_WEB_APPS_API_TOKEN`.
  3. Add the DNS `CNAME` for `docs.open-regels.nl` to the app's default host name, then add the custom domain in the Static Web App.
  4. Enable Dependabot alerts, secret scanning and push protection; confirm the Renovate app covers `open-regels/docs`.
  5. Merge the pull request into `acc` (the owner's merge).
- [ ] **Step 3: Create `main`** — only after the owner's explicit go-ahead at that moment (global `CLAUDE.md`): `git push origin origin/acc:refs/heads/main` once, as a copy of `origin/acc`. Expected: `git ls-remote origin main` equals `git ls-remote origin acc`, and the `Deploy` workflow's first run on `main` succeeds (`gh run list --workflow deploy.yml`).
- [ ] **Step 4: Rulesets** on `acc` and `main`, created by the owner or, with their go-ahead, with `gh api repos/open-regels/docs/rulesets`: require a pull request, required checks `build` and `audit`, block force pushes and deletion. Expected: `gh api repos/open-regels/docs/rulesets` lists both.
- [ ] **Step 5: Verify live** — `curl -sI https://docs.open-regels.nl/` returns 200; `curl -s https://docs.open-regels.nl/nl/ | grep 'lang="nl"'` matches; `curl -sI https://docs.open-regels.nl/missing` returns 404; response headers include the CSP. Report the deploy run and these results.
