---
app: lvg
---

# LVG, MijnOverheid Wonen

LVG is a working version of the "Wonen" pages that Logius is to publish in MijnOverheid. A
homeowner sees their properties with the data the government holds about them: the land
registry, the WOZ value and the energy label. They get advice on roof insulation, and can choose
which of that data a contractor may fetch for a quote. Under `Toestemmingen`, an item of its own
in the MijnOverheid menu, they see every consent they gave, and can withdraw one.

The pages are meant to be ported to the MijnOverheid code. LVG shows how they work, with the
data and the decisions behind them.

!!! warning "A sandbox, with example data"

    There is no login and no real data. LVG shows the invented data of an example homeowner,
    `R. Janssen`, and the MijnOverheid frame around the pages is an imitation. Consent you give
    here reaches no company. Do not enter your own data.

## The sites

| Site | Branch | What is different |
| --- | --- | --- |
| [acc.lvg.open-regels.nl](https://acc.lvg.open-regels.nl){target="_blank" rel="noopener"} (acceptance) | `acc` | Has the feedback form. The title in the browser tab starts with `ACC · ` |
| [lvg.open-regels.nl](https://lvg.open-regels.nl){target="_blank" rel="noopener"} (stable) | `main` | Has no feedback form |
| [toestemming.open-regels.nl](https://toestemming.open-regels.nl){target="_blank" rel="noopener"} | `main` | The wireframes of the consent pages, as drawings. Not the app |

Both sites of the app have the switch between example situations and `Opnieuw beginnen`, and
each has its own preview card for a shared link. [What differs per site](developer/deployment.md#what-differs-per-site)
is set up that way on purpose: testers send feedback from the acceptance site, and the stable
site shows the pages as they are released.

These pages describe the release on the acceptance site, shown at the top of each page. What
the stable site does not have is marked **acceptance only**. The app itself is in Dutch, so its
screens, buttons and messages are quoted in Dutch.

## Where to go

- **Features**: [the pages](features/index.md), from `Wonen` to `Toestemmingen`.
- **User Guides**: [get advice and give consent](guides/insulation.md) with the example homeowner.
- **Developer Docs**: [the architecture](developer/index.md) and how to run LVG yourself.
- **Reference**: [the API](reference/api.md), [the decision](reference/decision.md) and
  [the Dutch terms](reference/glossary.md).
