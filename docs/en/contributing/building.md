# Building the site

## What you need

Python 3.14 and Git. Everything else is in `requirements.txt`, with a hash for every
package, so your computer and the pipeline install exactly the same files.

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

In PowerShell, step 3 is `venv\Scripts\Activate.ps1`.

The English site is now on `http://localhost:8000/` and the Dutch one on
`http://localhost:8000/nl/`. Save a file, and the preview builds the site again and reloads
the page. If something is wrong, the terminal says what. Is port 8000 in use? Add
`--port 8001`.

The preview sends the same security headers as the real site, and shows the same 404 page.
To build without the preview, run `python scripts/build.py`. The result is in `site/`.

## What the build does

```mermaid
flowchart TD
  parity["Compare the English and Dutch pages"] --> images["Check the images"]
  images --> record["Check the version record"]
  record --> config["Add the record to both configurations"]
  config --> en["Build English into site/"]
  en --> nl["Build Dutch into site/nl/"]
```

Each step stops the build if something is wrong, and says which file to look at. A link to
a page that does not exist also stops it, as long as you write the link as the path of the
file: `[Two languages](languages.md)`. Links written as a web address, such as
`/contributing/languages/`, are not checked.

!!! warning "Use our scripts, not `zensical build` or `zensical serve`"

    Zensical handles one language at a time, and empties the output folder before it writes
    to it. An English build on its own therefore removes the Dutch pages, which are inside
    that folder.

## The tests

```bash
python -m unittest discover -s tests -v
```

Run this with the virtual environment active. The tests cover the version record, the
comparison of the two languages, the images, the list of feedback, the preview and the script that
collects the facts about a release. They also build the whole site in a temporary folder to check the
result. The tests of the screenshots are skipped when [Playwright](screenshots.md) is not installed. The pipeline runs the same tests.
