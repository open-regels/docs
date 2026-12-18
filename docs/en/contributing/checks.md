# Checks and dependencies

## Checks on every pull request

Four checks have to pass before a pull request can be merged into `acc` or `main`.

| Check | What it looks at |
| --- | --- |
| `build` | The tests, the two languages side by side, the images, broken links, and the whole site |
| `audit` | The workflows, the fixed versions of everything the pipeline uses, and the list of packages |
| `scan` | The code and the packages, for known security problems (Semgrep) |
| `requirements-review` | What changes in the packages, and whether a new one has been assessed |

Two more run on a schedule. Every day, the packages are compared with the known security
advisories. Every quarter, a review looks at whether each package is still maintained. If
either finds something, it opens an issue.

To run the quick checks on your own computer before every push, switch on the hook once:

```bash
git config core.hooksPath .githooks
```

## Update a package

[Renovate](https://docs.renovatebot.com/) opens pull requests for updates. It waits until a
version is 14 days old, except for security fixes.

To update a package yourself, change it in `pyproject.toml` and compile the requirements.
The script does that on Linux, in Docker, so Docker has to be running:

```bash
sh update-requirements.sh
```

It leaves out versions younger than 14 days. Commit `pyproject.toml` and
both requirements files together. Do not edit `requirements.txt` or `requirements-dev.txt` by
hand, because `audit` compiles them again and fails on any difference.

## Add a package

Every package this site uses directly has an entry in `dependency-register.json`. It answers
six questions: is the package maintained, by whom, under which licence, how does it release
new versions, what does it bring along, and do we need it? Add the entry in the same pull
request. `requirements-review` compares your answers with what PyPI and GitHub say.

## More detail

The exact versions, the exceptions and the known limits are in
[SECURITY-PIPELINE.md](https://github.com/open-regels/docs/blob/acc/SECURITY-PIPELINE.md).
