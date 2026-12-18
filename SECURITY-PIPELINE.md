# Pipeline supply-chain posture

Policy: nothing a pipeline downloads or runs may float. Use a commit hash, exact version or
package hash wherever one exists. This follows `open-regels/lvg` and `open-regels/pa`; the
scripts for Python packages come from `open-regels/cprmv`.

**20 `uses:` references across 8 workflows.**

## Manual prerequisites

- The Renovate GitHub App has access: it is installed for all repositories of the organisation.
- Dependabot alerts, secret scanning and push protection are on since 18 December 2026.
  Transferring the repository switches the last two off.
- `SEMGREP_APP_TOKEN` is a repository secret since 18 December 2026.
- `AZURE_STATIC_WEB_APPS_API_TOKEN` must be set as a repository secret before `main` is created.
- The issue labels `security`, `ci` and `dependencies` exist.
- The rulesets on `acc` and `main` are GitHub state, not a file. Pull requests only, merge
  commits only, no force-push, no deletion, and no one can bypass them. Required checks:
  `audit`, `scan`, `build` and `requirements-review`.

## Pinned

| Dependency | Pin | Version | Maintained by |
| --- | --- | --- | --- |
| `Azure/static-web-apps-deploy` (×2) | `4d27395796ac319302594769cfe812bd207490b1` | v1 | manual, because Renovate would pick a 2021 tag |
| `actions/checkout` (×8) | `3d3c42e5aac5ba805825da76410c181273ba90b1` | v7.0.1 | Renovate |
| `actions/setup-node` (×1) | `949feb2413d6458794dcd2491c4babbbce0c15c1` | v7.1.0 | Renovate |
| `actions/setup-python` (×7) | `6d4fd22b20465ccc0f7354476588e8df7c9ca0e0` | v7.1.0 | Renovate |
| `actions/upload-artifact` (×1) | `cf430e030ddbb5b0abf93d22962f4752f3646cd9` | v7.0.2 | Renovate |
| `zizmorcore/zizmor-action` (×1) | `1b4550e929643b8b26a62303c6bd64814271a4f1` | v0.9.2 | Renovate |
| zizmor (the audit tool) | `version: '1.29.0'` in `audit.yml` | 1.29.0 | Renovate; merge the action update first |
| semgrep | `semgrep==1.176.1` in `semgrep.yml` | 1.176.1 | manual |
| pip-tools | `pip-tools==7.6.2` in `audit.yml` | 7.6.2 | manual, with `constraints` in `renovate.json` and `update-requirements.sh` |
| pip and the Python image for compiling | `pip==26.3` and a digest in `update-requirements.sh` | 26.3, 3.14.3 | manual |
| pip-audit | `pip-audit==2.10.1` in `dependency-audit.yml` | 2.10.1 | manual |
| cyclonedx-bom | `cyclonedx-bom==8.0.1` in `sbom.yml` | 8.0.1 | manual |
| renovate config validator | `renovate@44.50.3` in `audit.yml` | 44.50.3 | manual |
| Python packages | hashes in `requirements.txt` and `requirements-dev.txt` | exact | Renovate |

`node scripts/check-supply-chain.mjs` compares this table with the workflows and resolves each
hash against GitHub. When Renovate updates an action, update its row on the same branch.

Not pinned by hash: the command-line tools above are exact versions, but pip and npx
resolve the packages those tools need at run time. None of them builds the site.

Not pinned by hash either: the Chromium that `python -m playwright install chromium` downloads.
The locked Playwright version decides which build it is. It is used by hand only, to take the
screenshots. No workflow installs Playwright or runs it.

Not covered at all: the fonts and the diagram script that the published pages load from other
sites (#2).

## Checks

| Check | Workflow | Covers |
| --- | --- | --- |
| `audit` | `audit.yml` | Workflow analysis (zizmor), Renovate configuration, this table, requirements against `pyproject.toml`, a hash for every package |
| `scan` | `semgrep.yml` | Semgrep Code and Supply Chain, `semgrep ci --no-suppress-errors` |
| `build` | `build.yml` | Tests, both languages side by side, the images, broken links, the whole site |
| `requirements-review` | `requirements-review.yml` | What a pull request changes in the requirements, and the dependency gate on it |
| `requirements-review-comment` | `requirements-review.yml` | Posts the review as one comment; holds the write token and runs no repository code |
| `dependency-audit` | `dependency-audit.yml` | Daily, `acc` and `main`: fails on any advisory in `requirements.txt`, lists those in development packages. Not a merge check |
| `dependency-review` | `dependency-review.yml` | Quarterly: is every direct dependency still maintained? Opens an issue labelled `dependencies`; never fails on its findings |
| `sbom` | `sbom.yml` | CycloneDX document of what each push to `main` publishes, kept 90 days. Not a merge check |

Required checks match by job name, so renaming a job means updating the rulesets.

The site has no release numbers, so no SBOM per release is committed, as `pa` and `lvg` do.
`requirements.txt` at the published commit holds the same packages and hashes, and `sbom.yml`
can be run again on it.

`.githooks/pre-push` runs the site tests, the register check and the offline pin check.
Switch it on once per clone: `git config core.hooksPath .githooks`.

## The 14-day cooldown

Package versions younger than 14 days are not taken. Renovate waits that long, `update-requirements.sh`
leaves younger versions out, and `requirements-review` fails a
pull request that adds or moves a pin to one. The ways through, all of them logged in the
comment:

- a security update by Renovate (label `security`);
- any other pull request by Renovate. It waited for the package it updates, but it cannot be
  told to do the same for the packages that one brings along;
- an entry under `cooldownOverrides` in `dependency-register.json` that cites an open issue.

## The dependency register

Every new direct dependency needs an entry in `dependency-register.json` in the same pull
request: a verdict and a reason for six criteria, the version assessed, and an outcome. The
criteria are in linked-data-explorer's `docs/dependency-criteria.md`. The gate compares the
entry with evidence from PyPI and GitHub. `lockfile-review.json` holds the cooldown and the
licences that pass without a look.

Known limit: the job runs the pull request's own copy of the gate, so a pull request can
weaken it. The diff shows that.

## Accepted findings

Advisories listed in `scripts/pip-audit-accepted.txt` need a row here, with a reason and a
review date.

None.
