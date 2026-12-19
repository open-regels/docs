# The version record

The pages about an application describe one release of it, on one environment. Which one is
written down in a single file, `docs/data/versions.json`. The site shows it in two places:

- on the [home page](../index.md), in a table with every application;
- at the top of every page about an application.

## The environments

| Label | What it means |
| --- | --- |
| <span class="or-badge or-badge--acc">ACC</span> | The release on the acceptance site, from the application's `acc` branch |
| <span class="or-badge or-badge--stable">STABLE</span> | The release on the stable site, from the application's `main` branch |

The label is "stable", not "production": the applications are sandboxes.

## The fields

Each application has an entry in `apps`:

| Field | What it holds |
| --- | --- |
| `id` | A short name in lowercase, such as `pa`. Pages refer to it |
| `name` | The name as the site shows it |
| `icon` | An emoji (optional) |
| `version` | The version in the application's `package.json` |
| `environment` | `acc` or `stable` |
| `commit`, `commit_date` | The commit the pages were written from, as a full hash, and its date |
| `build` | `sha`, `run` and `run_url` of the build that served the site at that moment (optional) |
| `repo_url` | The repository on GitHub |
| `site_url` | The address of the site on that environment |

`last_patch` says when these pages last changed (`date`) and what changed (`summary`). The summary is
in both languages, and the home page shows it after `Last change`. It has no date and no version of
an application: the box already shows the build date in its title and the versions in its table. The
build date is not in the file: the build adds it.

`commit` and `build.sha` can differ. An application is not built again for a change that
does not affect the site, so the build is sometimes older than the newest commit.

After a release, `python scripts/release_evidence.py pa` prints the new entry. It needs `gh` and
`glab`, both signed in. It leaves `environment` as it is, because the owner decides which site the
pages describe.

## Showing the release on a page

Put the `id` of the application at the top of the file:

```yaml
---
app: pa
---
```

The build stops if the record is incomplete, has a field it does not know, or if a page
names an application that is not in it.
