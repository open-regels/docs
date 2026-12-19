# docs.open-regels.nl

The documentation site for the applications in the
[`open-regels`](https://github.com/open-regels) organisation, in English and Dutch, built
with [Zensical](https://zensical.org/). It records, per application, which deployed release
its pages describe. The pages about
[PA](https://github.com/open-regels/pa) are here; those about
[LVG](https://github.com/open-regels/lvg) are still to be written.

The site is also the pilot for moving the IOU architecture site from MkDocs to Zensical
([iou-architectuur#129](https://github.com/sgort/iou-architectuur/issues/129)).

## Build locally

You need Python 3.14.

```bash
# 1. Clone the repository
git clone https://github.com/open-regels/docs.git
cd docs

# 2. Create a virtual environment
python -m venv venv

# 3. Activate it
source venv/bin/activate        # Linux, macOS
source venv/Scripts/activate    # Windows, Git Bash

# 4. Install the dependencies
pip install -r requirements.txt

# 5. Start the preview
python scripts/serve.py
```

The English site is on <http://localhost:8000/>, the Dutch one on
<http://localhost:8000/nl/>. The preview builds again when you save a file, and reloads the
page. `--port 8001` picks another port.

To build without the preview, or to run the tests:

```bash
python scripts/build.py                  # English into site/, Dutch into site/nl/
python -m unittest discover -s tests
```

Do not run `zensical build` or `zensical serve`: they handle one language, and the English
build empties `site/`, the Dutch pages included.

## Layout

| Path                                   | What it holds                                                     |
| -------------------------------------- | ----------------------------------------------------------------- |
| `docs/en/`, `docs/nl/`                 | The pages, at the same paths in both languages                    |
| `docs/data/versions.json`              | Which release of each application the pages describe              |
| `zensical.en.toml`, `zensical.nl.toml` | One configuration per language                                    |
| `overrides/`                           | Theme overrides shared by both languages                          |
| `scripts/`                             | The preview, the build, the parity check and the version record   |
| `pyproject.toml`, `requirements*.txt` | The dependencies, and the pins compiled from them              |
| `docs/superpowers/`                    | The [design](docs/superpowers/specs/2026-12-10-docs-site-design.md) and plans; not published |

## Contributing

Work goes from a feature branch to `acc` and from `acc` to `main`, through pull requests
only. `main` is published. Add or change a page in both languages in the same pull request.

What the pipeline checks, and how packages are pinned and assessed, is in
[SECURITY-PIPELINE.md](SECURITY-PIPELINE.md). To run the quick checks before every push:

```bash
git config core.hooksPath .githooks
```

## Licence

[EUPL 1.2](LICENSE)
