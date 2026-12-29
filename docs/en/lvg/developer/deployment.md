---
app: lvg
---

# Deployment and security

## The sites

| Site | Branch | Workflow |
| --- | --- | --- |
| `acc.lvg.open-regels.nl` | `acc` | `azure-lvg-acc.yml` |
| `lvg.open-regels.nl` | `main` | `azure-lvg-stable.yml` |
| `toestemming.open-regels.nl` | `main`, only `docs/Wireframes` | `azure-toestemming-wireframes.yml` |

Each is an Azure Static Web App of its own, with the API as its managed functions. Every change goes
through a pull request: into `acc` first, and from `acc` into `main` for a release. A pull request
into `acc` gets a preview on an address from Azure, closed again when the pull request closes. The
acceptance app has three preview slots; when they are full, the deployment of a new pull request
fails, and `npm run check-previews` finds the previews left behind.

A change in documentation only does not start a deployment. The build on a site can therefore be
older than the newest commit. The yellow band shows the version, the commit and the run number.

## A release

1. Branch from `acc`, and set the version in `package.json` and in both version fields of
   `package-lock.json`, in the form `YYYY.MM.patch`. Never with `npm version`, which writes
   `2026.08.3` as `2026.8.3`.
2. Write the bills of materials and check them: `npm run sbom` and `npm run sbom:check`.
3. Merge that into `acc`, and check the acceptance site.
4. Merge `acc` into `main`, and check the stable site.

The API keeps its own version, which follows [the contract](../reference/api.md#versions).

## What differs per site

Both sites run the same code. They differ on purpose, in the way they are built and in the
settings of their API:

| | Acceptance | Stable | Set by |
| --- | --- | --- | --- |
| Feedback form | In the build | Not in the files for the browser | `VITE_FEEDBACK=aan` in the build of `azure-lvg-acc.yml` |
| Feedback operations of the API | Answer | Answer 404 | The app setting `LVG_OMGEVING`: `acc` or `stable` |
| GitLab and ALTCHA settings | Set | Not there | App settings, acceptance only |
| Title in the browser tab | Starts with `ACC · ` | No prefix | `VITE_SITE_URL` in the build |
| Preview card | `og-image-acc.png`, marked | `og-image-prod.png` | `VITE_SITE_URL` in the build |
| Scenario switch, `Opnieuw beginnen` | On | On | Every build; the app setting `LVG_SCENARIOS=on` on both |
| Rule engine | `operaton.open-regels.nl` | `operaton.open-regels.nl` | The app setting `OPERATON_BASE_URL` on both |

So testers can send feedback from the acceptance site, and the stable site shows the pages as they
are released, without a form that creates work items.

## Security

- **The browser talks to its own site only.** The content security policy allows nothing else, and
  the site forbids being shown in a frame. The API is the only part that calls Operaton and GitLab.
- **Logs hold the name of an error**, never its message, which could contain what someone entered.
- **The feedback form** asks the browser to solve a puzzle (ALTCHA) and limits the number of
  messages per address. It is closed when a setting is missing. The text is changed so that GitLab
  cannot read a mention or a command in it.
- **Dependencies** are pinned, at least 14 days old when they change, and need an entry in a
  register with their licence before they are added. Every pull request into `acc` needs four
  checks: `audit`, `scan`, `Build and deploy ACC` and `lockfile-review`. A pull request into `main`
  needs `audit` and `scan`.
  [`SECURITY-PIPELINE.md`](https://github.com/open-regels/lvg/blob/acc/SECURITY-PIPELINE.md){target="_blank" rel="noopener"}
  has the details.
