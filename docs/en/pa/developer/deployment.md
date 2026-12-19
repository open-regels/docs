---
app: pa
---

# Deployment and security

## The sites

| Site | Branch | Workflow |
| --- | --- | --- |
| `acc.pa.open-regels.nl` | `acc` | `azure-pa-acc.yml` |
| `pa.open-regels.nl` | `main` | `azure-pa-stable.yml` |

Each is an Azure Static Web App of its own, with the API as its managed functions. Every change
goes through a pull request: into `acc` first, and from `acc` into `main` for a release. A pull
request gets a preview on an address from Azure.

A change in documentation only does not start a deployment. The build on a site can therefore be
older than the newest commit. The yellow band shows the version, the commit and the run number.

## A release

1. Set the version in `package.json` and `package-lock.json`, in the form `YYYY.MM.patch`.
2. Write the software bills of materials: `npm run sbom`.
3. Add what changed to the log in `docs/runbook.md`.
4. Merge that into `acc`, and check the acceptance site.
5. Does the stable site need a new setting? Add it first. Then merge `acc` into `main`, and check the
   stable site.

The Claude Code command `/bump-release`
([`bump-release.md`](https://github.com/open-regels/pa/blob/acc/.claude/commands/bump-release.md){target="_blank" rel="noopener"})
goes through these steps.

[A new version of the rules](decisions.md#publish-it) is not a release. Both sites follow the same
publication, so it reaches them at the same time.

The API has its own version, which follows [the contract](../reference/api.md#versions).

## What differs per site

| | Acceptance | Stable |
| --- | --- | --- |
| Scenario switch | On, in the build and in the API | Off. The API ignores a chosen scenario |
| Feedback form | On | Not in the files for the browser, and the API answers 404 |

## Security

- **The browser talks to its own site only.** The content security policy allows nothing else. The
  API is the only part that calls Operaton, TriplyDB and GitLab, and the build fails if an engine address or
  a login ends up in the files for the browser.
- **Logs hold the name or status of an error**, never its message, which could contain what
  someone entered.
- **The feedback form** asks the browser to solve a puzzle (ALTCHA), accepts each solution once,
  and limits the number of messages per address. If a setting is missing, it is closed.
- **Dependencies** are pinned, at least 14 days old when they change, and assessed before they are
  added. An exception to the 14 days is written down with its reason. The workflows are scanned with zizmor and the code with Semgrep.
  [`SECURITY-PIPELINE.md`](https://github.com/open-regels/pa/blob/acc/SECURITY-PIPELINE.md){target="_blank" rel="noopener"}
  has the details.
