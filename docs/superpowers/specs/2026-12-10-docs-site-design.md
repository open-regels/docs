# docs.open-regels.nl — design

Date: 10 December 2026. Status: draft for review.

## Intent

A documentation site at `docs.open-regels.nl` for the applications in the `open-regels`
GitHub organisation, in its own repository. It follows the example of the IOU architecture
site (`iou-architectuur`, MkDocs + Material) but is built on **Zensical** from the first
commit.

Two reasons, both the owner's:

1. **The apps need documentation.** The first two are `open-regels/pa` (Persoonlijke
   Assistent: an indicative 2026 income tax forecast for AOW pensioners) and
   `open-regels/lvg` (MijnOverheid Wonen). Both are work in progress and sandboxes; `main`
   is their "stable release", never "production".
2. **It is the pilot for issue #129.** `iou-architectuur` must leave MkDocs/Material
   before Material's maintenance ends on 5 May 2027 (sgort/iou-architectuur#129). What this
   site works out for two languages, page metadata and diagrams on Zensical becomes the
   migration pattern for `iou-architectuur`.

## Goals

- One site, two complete languages, **English and Dutch**, from the first page. No
  placeholder pages in either language, and no page in one language without its
  counterpart.
- Per app, the same four chapters: **Features**, **User Guides**, **Developer Docs**,
  **Reference**.
- A tab of **cross-cutting pages**: what `pa` and `lvg` share rather than what either does.
- Hosted on `docs.open-regels.nl` only, from `main`. The owner owns the domain. No
  acceptance docs site for now (owner's decision).
- Built natively on Zensical, without custom Python, so nothing in it waits for
  Zensical's Module API.
- A written record of what the Zensical choices taught, for #129.

## Non-goals

- No Project Start Architectuur (PSA) section.
- No ICTU assessment, scores or charts; no weekly pass; no "verified" stamps on the
  cross-cutting pages. (The version record, environment labels and build provenance *are*
  in scope: see below.)
- No sync skill yet. `/iou-document-patch` is set aside for now. The first passes are
  written by hand (with Claude Code) from the sources named under "Sources".
- No migration of `iou-architectuur` itself. This site informs it; it does not do it.
- No documentation of the components already covered by `iou-architectuur` (CPSV Editor,
  Linked Data Explorer, RONL Business API, CPRMV, Norm Editor). Later, maybe; not now.

## Anti-goals (would make it a failure even if it builds)

- **Describing the design as if it were built.** The apps' specs and plans
  (`docs/superpowers/`) describe intent. The site documents what the code on the
  documented branch does. Where the two differ, the code wins; a planned feature is
  either left out or clearly marked as not yet available.
- **A Dutch site that reads as a translation.** Dutch pages are written as Dutch
  documentation, with the apps' own Dutch terms and copy, not as a word-for-word
  rendering of the English.
- **Copying `iou-architectuur` pages wholesale.** Its structure and conventions are the
  example; its content is about other systems.
- **Custom build logic that only works on MkDocs** (hooks, MkDocs-only plugins). That
  would defeat the pilot.

## Constraints

- **Zensical has one language per project.** It sets a single canonical language and
  offers an `extra.alternate` language selector that links to other builds. Built-in
  i18n is on its roadmap, undated. (zensical.org/docs/setup/language, /roadmap, read
  10 Dec 2026.)
- **No arbitrary Python at build time.** The Module API is announced ("Spark first"),
  undated. Templates run on MiniJinja, which cannot call Python.
- **Supported, as documented:** `custom_dir` template overrides (Material 9.6.18+ based),
  Mermaid via `pymdownx.superfences` custom fences, `pymdownx.snippets`,
  `pymdownx.details`, `pymdownx.tabbed` (alternate style only), and the
  `git-revision-date-localized` and `git-authors` plugins. Unlisted MkDocs plugins are
  silently ignored, so any plugin used must be on Zensical's list.
- **Azure Static Web Apps do not support custom domains on preview or named
  environments** (noted in `lvg`'s `azure-lvg-acc.yml`). Pull-request previews are
  therefore reachable only on Azure's generated address.
- The owner's standing rules apply to the new repository: feature branches, `acc` and
  `main` change only through a merged pull request, no commit without asking, no Claude
  attribution anywhere, no bypassing hooks.

## Approaches considered

| | Approach | Trade-off | Verdict |
|---|---|---|---|
| **A** | **Two Zensical projects in one repository, sharing one theme.** `zensical.en.toml` builds `docs/en/` to `site/`; `zensical.nl.toml` builds `docs/nl/` to `site/nl/`. Linked by `extra.alternate`. | Each language gets its own interface language, search index and `lang` attribute. Two navigations to keep in step, which a parity check covers. It is the pattern #129 step 3 already sketches. | **Chosen by the owner.** |
| B | One Zensical project, languages as two folders in one navigation. | Simplest build, but Dutch pages get English interface text and the wrong `lang`, search mixes both languages, and the switcher is just a link. Works against two real languages. | Dropped. |
| C | MkDocs + Material + `mkdocs-static-i18n` now, Zensical later. | Proven (it is what `iou-architectuur` runs), but it starts on the stack #129 says to leave, and teaches nothing for that move. | Dropped. |

## The design

### Repository

- `open-regels/docs` on GitHub, public, licence EUPL 1.2 like `pa` and `lvg`. Local
  clone `C:\Users\gorts01\Development\open-regels-docs`. *(Repository name: my call.)*
- Default branch `acc`; `main` is the stable release. Rulesets on both: changes only
  through pull requests, required checks = the build (both languages) and the parity
  check.
- This design document and the plan that follows it live in `docs/superpowers/`, outside
  both content trees, so they are never published.

```
open-regels-docs/
├── zensical.en.toml          # English build → site/
├── zensical.nl.toml          # Dutch build   → site/nl/
├── overrides/                # shared theme overrides (both builds)
├── docs/
│   ├── en/                   # English content (docs_dir of the EN build)
│   ├── nl/                   # Dutch content   (docs_dir of the NL build)
│   ├── data/versions.json    # per app: version, environment, commit, build (one record)
│   ├── includes/             # shared snippets (abbreviations), per language where needed
│   └── superpowers/          # specs and plans — not published
├── scripts/                  # parity check, build wrapper
├── .github/workflows/        # build, deploy acc, deploy main, zizmor
├── requirements.txt          # pinned, with hashes
└── staticwebapp.config.json
```

### Site structure

Top-level tabs, identical in both languages:

| Tab | Contents |
|---|---|
| Home | What open-regels is, one card per app (what it is, its acc and stable URLs, its repository), the documentation status table (below), the language note. |
| PA | Features · User Guides · Developer Docs · Reference |
| LVG | Features · User Guides · Developer Docs · Reference |
| Cross-cutting | What the apps share (below) |

Paths are the same in both trees: `docs/en/lvg/features/index.md` ↔
`docs/nl/lvg/features/index.md`. Folder and file names are English in both trees, so
URLs line up (`/lvg/features/` and `/nl/lvg/features/`). The page titles and navigation
labels are translated.

#### The four chapters per app

- **Features.** What the app does and for whom, in terms a policy officer or a reviewer
  from Logius or the Belastingdienst can follow. One page per feature area (for LVG for
  example: Mijn woningen, isolatieadvies, toestemming, Beheer gegevens, feedback).
  Screenshots where they help.
- **User Guides.** Task-oriented, step by step: how a citizen (or a tester on acc) does
  one thing end to end, including the sandbox's mocked login and data, and what to expect
  where data is mocked.
- **Developer Docs.** Architecture (front-end, API, Operaton/DMN, the mocked sources),
  local setup, the iteration loop from `runbook.md`, testing (the suites and their
  commands), deployment and the sites per branch. App-specific only; what is shared goes
  to Cross-cutting.
- **Reference.** The API (from `api/openapi.yaml`), the DMN decisions and their
  inputs and outputs, routes, configuration and environment variables, the API changelog
  (`api/CHANGELOG.md`), and a glossary of the Dutch domain terms.

#### Cross-cutting pages

What `pa` and `lvg` do the same way, documented once and linked from each app's
Developer Docs:

- Branch model and integration: `acc`/`main`, pull requests only, rulesets.
- Supply-chain posture (`SECURITY-PIPELINE.md` in both repos): pinning, Renovate, the
  dependency register gate, `lockfile-review`, dependency audit and review, SBOM,
  Semgrep, zizmor.
- Deployment on Azure Static Web Apps: one app per branch, social cards, the build band.
- Decisions on Operaton: how the apps call DMN, and validating DMN before deployment.
- The way of working: specs, plans and runbook; roles; how iterations are logged.
- Contributing to this site: languages, page conventions, how to build locally, the
  parity check.

Which topics really are shared is checked against both repositories when writing. A
topic only one app has stays in that app's Developer Docs.

### Languages

- **Two builds**, one per language, with Zensical's `[project.theme] language` set to
  `en` and `nl`, so interface strings, search and `lang` are correct per build.
- **Language selector** via `[project.extra] alternate` in both configs: English → `/`,
  Nederlands → `/nl/`.
- **Stay on the page when switching.** The selector as configured links to the other
  build's root. A small script in the shared `overrides/` rewrites the alternate links on
  each page to the same path in the other language (the trees have identical paths, so
  this is a prefix swap). *(Mechanism: builder's call, as long as switching lands on the
  counterpart page and works with instant navigation if that is enabled.)*
- **Parity check** (`scripts/`): fails when a Markdown file exists in one tree and not the
  other, or when the two configs' navigations differ in structure. Runs locally and as a
  required check. *(Language for the script: Python, as the toolchain already is; builder
  may choose otherwise.)*
- **Both languages in the same pull request.** A page is added or changed in English and
  Dutch together; the parity check enforces the file half of that.
- Dutch interface copy and domain terms of the apps are quoted verbatim in both languages
  (in the English pages inside an English sentence); identifiers in backticks.

### Versions, environments and build provenance (the IOU approach)

Decided by the owner: the site works as `iou-architectuur` does. There is **one** set of
pages per app, and the site records, per app, which deployed release those pages were
last synced from, with an environment label and the build that was serving it.

- **Docs branches.** Docs work goes feature branch → pull request into `acc` (the
  integration branch, not deployed) → pull request `acc` → `main` (published on
  `docs.open-regels.nl`), as in `iou-architectuur`. The owner checks a batch on the
  pull request's preview URL (Azure's generated `*.azurestaticapps.net` address) or on a
  local build before it is promoted. The docs branches do *not* map to the
  apps' branches.
- **App environment, per app.** Each app's pages describe one deployed release, either on
  the app's acceptance site (label **ACC**, from the app's `acc`) or its stable site
  (label **STABLE**, from the app's `main`). An app moves from ACC to STABLE in the docs
  when it is promoted in its own repository and re-synced. *(Label "STABLE" rather than
  IOU's "PROD": my call, because `pa` and `lvg` call `main` the "stable release, never
  production".)* At the start both apps are recorded as ACC: `pa/main` is a single
  bootstrap commit, and `lvg/acc` is 40 commits ahead of its `main`.
- **One record, `docs/data/versions.json`**, in the shape of `iou-architectuur`'s
  `repo-versions.json` `repositories` entries, per app: `name`, `icon`, `version`
  (`package.json`), `environment` (`acc` | `stable`), `commit` and `commit_date` (the app
  commit the pages were synced from), `build` (`sha`, `run`, `run_url`: the front-end
  build serving that environment, which is often older than the branch head because the
  deploy workflows are path-filtered; taken from the app's deploy workflow runs,
  `azure-<app>-acc.yml` / `azure-<app>-stable.yml`, and the same `build <sha> · #<run>`
  the apps show in their frame), `repo_url`, `ci_repo`. Plus top-level `docs_built` and
  `last_patch` (date, kind, summary), as in IOU. It is updated by hand during a sync.
- **Per-page header.** A page declares `app: lvg` in its front matter. A template override
  renders, under the title, the git dates and the app badge line as in IOU: icon, app
  name, version, environment badge (ACC orange, STABLE green), and `build <sha> · #<run>`
  linking to the run.
- **Documentation status on Home**, as in IOU: "Documentation built on …", and a table
  with App, Version, Environment, Commit (linked), Commit date. Rendered at build time from
  the same record. *(Server-side rather than IOU's `doc-status.js` in the browser: my
  call, since the template has the data anyway.)*
- **No Python inside the build.** `iou-architectuur` gets this data to its templates
  through a hook (`hooks/repo_versions.py` filling `config.extra`). Here the build wrapper
  (`scripts/`) reads `versions.json` before running Zensical and hands it to both builds
  as `extra` configuration, which MiniJinja templates can read. *(How the wrapper injects
  it, for example by generating the two final configs from a shared base into a
  git-ignored folder, is the builder's call. The requirement is one source of truth and
  no hand-copied values.)* This is exactly the "pre-build script that writes data the
  templates read" route that #129 step 2 names for `repo_versions.py`, and the first
  result to report back.
- A **Build provenance** page under Cross-cutting explains the difference between the
  synced commit and the serving build, adapted from IOU's
  `contributing/build-provenance.md`.

### Sources for the first passes

Commit messages, the code and the tests of each app, at the commit recorded in
`versions.json` (at the start: the head of the app's `acc`). Running the app's test suites
is allowed and is how behaviour claims are checked. The specs, plans and `CLAUDE.md` of
the apps help to find things, but a claim on the site must be supported by code or a test.

- **How the app code is read and run** *(my call)*: from a clean export of the recorded
  commit (`git archive` from the app's local clone after `git fetch`) into a scratch
  folder, with `npm ci` and the tests run there. The owner's checkouts, their
  `node_modules` and any running dev server stay untouched. No worktrees, no branch
  switching in the owner's clones.
- **Screenshots** *(my call, following the owner's rule against self-driven browsers)*:
  the owner captures them from the recorded environment's site. A pass ships with a
  list of the screenshots it wants (page, what to show, file name) and the pages read
  well without them; the images are added when they arrive.

Consequence for **PA**: on `acc` it has the API (`api/src`: router, session, mocks,
Operaton client, the calculation resources), the OpenAPI contract 1.0.0, the DMN tests
and the pipeline, but hardly any front-end yet and no DMN file in `dmn/`. Its first pass
is therefore mostly Developer Docs and Reference. Its Features and User Guides chapters
start as one short page each, in both languages, that says what is in place and that the
citizen screens are being built, without describing the planned screens as existing.
*(My call: an honest short page is not a placeholder; leaving the chapter out would make
the two apps' structure differ.)*

### Build, hosting and CI

- **Build:** `zensical build -f zensical.en.toml` then `-f zensical.nl.toml` into
  `site/nl/`, wrapped in one script so local and CI builds are identical; strict mode
  (broken links fail the build) in both.
- **Hosting:** one Azure Static Web App, serving `main` on `docs.open-regels.nl`,
  deployed by GitHub Actions on push to `main`, with preview environments for pull
  requests into `main` (custom domains are not available on previews, so these use
  Azure's generated address). `acc` builds and runs the checks but is not deployed. The
  owner creates the DNS record and the Azure resource; the workflow and the steps to
  follow are part of the work.
- **Supply chain, lighter than the apps:** actions pinned by commit hash, Python
  dependencies pinned with hashes, Renovate, zizmor. No npm dependencies unless
  something requires them.
- `staticwebapp.config.json`: 404 page per language, security headers in line with the
  apps.
- **No GitLab mirror** *(my call)*: the repository starts on GitHub in the `open-regels`
  organisation, where the components are moving; there is no mirror to keep in step.

### Setting up, and the order of the first releases *(my calls)*

1. **Bootstrap.** The local folder becomes a git repository; the first commit on `acc` is
   the scaffold (configs, theme overrides, build wrapper, parity check, workflows,
   `versions.json`, Home and one page per language to prove the build). The owner is asked
   before the repository is created on GitHub (it is public), before the first push, and
   before every commit.
2. **The owner's steps**, handed over as a checklist: the Static Web App, its deploy
   token as a repository secret (`AZURE_STATIC_WEB_APPS_API_TOKEN`, or whatever the owner
   prefers), the DNS record for `docs`, Renovate access, secret scanning and push
   protection.
3. **Rulesets** on `acc` and `main` go on once the build and parity checks have run once,
   so they can be required. From then on, everything reaches `acc` and `main` through a
   pull request.
4. **Releases in batches**, each its own pull request into `acc`, then promoted to `main`
   by a pull request whose preview the owner checks:
   1. scaffold, Home (with the documentation status) and Cross-cutting;
   2. LVG, all four chapters, both languages;
   3. PA, all four chapters, both languages, as far as PA's code goes.

   `docs.open-regels.nl` goes live with the first promotion. Each batch is complete in
   both languages; no batch adds an empty chapter.
5. The new repository is added to the owner's list of repositories whose `acc` and `main`
   change only through a pull request (global `CLAUDE.md`), by the owner.

### What goes back to #129

A page under Cross-cutting › Contributing to this site ("Built with Zensical") and a
comment on sgort/iou-architectuur#129 recording, from this site:

- the two-config language setup, the selector and the stay-on-page script, and whether
  Zensical's own i18n has landed by then;
- the version record handed to the templates by a pre-build step, and the page header and
  status table rendered from it in MiniJinja, as the replacement for
  `hooks/repo_versions.py`, `doc-meta.html` and `doc-status.js`;
- which Markdown extensions and plugins `iou-architectuur` uses that worked unchanged
  here (Mermaid, snippets/abbreviations, tabs, details, admonitions, revision dates), and
  which did not;
- what `iou-architectuur` still needs that this site did not test (the three hooks:
  `repo_versions.py`, `kpi_charts.py`, `code_glyphs.py`, and `process_control.py`).

## Left to the builder

- The exact Zensical version to pin (check the changelog at the start; 0.x line).
- The stay-on-page mechanism and the parity-check implementation, within the behaviour
  above.
- Page breakdown within each chapter, guided by what the code on `acc` has.
- Colours and logo: a neutral Material-style palette until the owner says otherwise.
- Whether to enable instant navigation, provided the language switch keeps working.
