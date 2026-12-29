# Screenshots

Screenshots come from the application's own acceptance site, taken by a script. So they show the
release that the pages describe, and can be taken again after every release.

## Where everything is

| What | Where |
| --- | --- |
| The pictures | `docs/images/<app>/`, once for both languages |
| The list: which pages, with which steps | `docs/data/screenshots.json` |
| The script | `scripts/screenshots.py` |

## Take them again

Install what the script needs once, with the virtual environment active:

```bash
pip install playwright==1.65.3
python -m playwright install chromium
```

Then, after updating [the version record](versions.md):

```bash
python scripts/screenshots.py pa --dry-run   # do every step, write nothing
python scripts/screenshots.py pa
```

The script stops, and leaves every picture as it was, when a step does not work or when the site
runs another build than the version record says. A changed button therefore shows up here, and not
only to a reader. Look at the new pictures before you commit them, and check the text around them.

It photographs only the content of the page, not the yellow band. It never sends feedback, because
that would create a real work item.

## Add one

Add an entry to the list, with a file name and the steps of a visitor:

| Step | What it does |
| --- | --- |
| `["open", "/"]` | Opens a page |
| `["scenario", "…"]` | Chooses an example situation in the yellow band |
| `["fill", "label", "value"]` | Fills in a field |
| `["choose", "label"]` | Chooses a radio button |
| `["click", "text"]` | Presses a button or a link |
| `["see", "text"]` | Waits until the text is on the page. Always the last step |

The window is 900 pixels wide. When a page of an application does not fit in it, give that
application its own `"width"` next to its `"shots"`, such as `1280`, from 375 to 1920.

Use example values only. Show the picture on the same page in both languages, and describe in words
what matters in it:

```markdown
![The forecast page: € 10.635,49 to pay](/images/pa/prognose.png){ width="640" loading="lazy" }
```

The build stops when a picture is missing, has no description, is not in the list, or is shown in one
language only. It also stops when a picture is not used anywhere.
