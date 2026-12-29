---
app: lvg
---

# The pages

LVG has two entries in the MijnOverheid menu: `Wonen` and `Toestemmingen`. Every page has a
breadcrumb trail at the top on a wide screen, and a link back on a phone.

| Page | Address | What it shows |
| --- | --- | --- |
| `Wonen` | `/nl/wonen` | Three cards: news about the neighbourhood, `Ik ben woningeigenaar` and `Ik ben huurder` |
| `Koopwoningen` | `/nl/wonen/koopwoningen` | The [properties](properties.md) registered in the owner's name |
| The property | `…/koopwoningen/<id>` | Its address, and a summary of the building, land registry, WOZ and energy label data |
| `Kadastrale gegevens` | `…/<id>/kadaster` | The land registry data and map |
| `WOZ-gegevens` | `…/<id>/woz` | The WOZ value and how it was set |
| `Energielabel` | `…/<id>/energielabel` | The energy label, and a link to the advice when the property has a roof |
| `Dakisolatie` | `…/energielabel/dakisolatie` | The [roof insulation advice](insulation.md) |
| `Kies een aannemer` | `…/dakisolatie/aannemer` | The six contractors to [ask for a quote](consent.md) |
| `Welke gegevens mag … opvragen?` | `…/dakisolatie/toestemming` | Which data the contractor may fetch, and for how long |
| `Toestemming geregistreerd` | `…/toestemming/<kenmerk>` | The confirmation |
| `Mijn toestemmingen` | `/nl/toestemmingen` | [Every consent](consents.md), active or expired |
| The consent | `/nl/toestemmingen/<kenmerk>` | What was shared, its use and its history |
| `Toestemming intrekken?` | `…/<kenmerk>/intrekken` | The question before a consent is withdrawn |
| `Toestemming ingetrokken` | `…/<kenmerk>/ingetrokken` | The confirmation |

`Ik ben huurder` and some links lead to `Nog niet beschikbaar`: those pages are not part of LVG.
An unknown address shows `Pagina niet gevonden`. The old address of the overview,
`/nl/wonen/beheer-gegevens`, still leads to `Toestemmingen`.

## What LVG does not do

- **It decides nothing in the browser.** The pages show the statuses, amounts and choices that
  [the API](../reference/api.md) sends. Which links and buttons a page offers is the API's
  decision too.
- **It shares no data.** A consent is recorded in the sandbox only, and forgotten later.
- **It covers owner-occupied homes.** Rented homes get a card, not pages.
- **Its texts are partly placeholders.** Where the design still marks a text as a placeholder,
  LVG fills it with example content. Some links to a PDF lead nowhere.
