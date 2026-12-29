---
app: lvg
---

# The test environment

LVG's pages are shown inside an imitation of the MijnOverheid frame: the header with
`R. Janssen`, the menu and the footer. Only `Wonen` and `Toestemmingen` in the menu work. The
frame is not part of what LVG delivers, and the pages never depend on it.

Above the frame, a yellow band says so: `Nagebootst MijnOverheid-kader. Geen onderdeel van de
oplevering.` It holds the switch between example situations, `Opnieuw beginnen`, on the
acceptance site the feedback button, and the build line, such as
`acc.lvg.open-regels.nl · v2026.12.1 · build d8f5cea · #117`.

## What is real and what is not

| Part | In LVG |
| --- | --- |
| The homeowner, the properties and the register data | Invented, under the names of the BAG, the Kadaster, the WOZ and RVO's energy labels |
| The login | There is none |
| The contractors and the earlier consents | Invented |
| The advice | Real: the decision runs on a rule engine, Operaton |
| A consent you give or withdraw | Kept for a short time in the sandbox only. No company receives anything |
| Texts the design still marks as placeholders | Example content |
| The feedback form (acceptance only) | Real: what you send is stored |

## The example situations

The band has a list called `Scenario`, on both sites. Choosing opens `Koopwoningen`.

| Choice | What the homeowner has |
| --- | --- |
| `Eén woning` | The default: `Voorbeeldlaan 73 B` in Rotterdam. `Koopwoningen` opens it at once |
| `Drie woningen` | Also `Straatnaam 23` with label A, and `Regenboogweg 9`, with a flat roof and an [expired label](properties.md#an-expired-label) |
| `Geen woning` | No property, and no consents |

Four earlier consents come with a property, dated in the days before today: one active, one
fetched, one expired and one withdrawn.

## What LVG remembers

The choice and the sandbox belong to one browser tab. The browser keeps the name of the situation
and a random number for the tab, nothing else. Consents you give or withdraw are in the memory of
the server, not in a database: they last at most until the next day, and can disappear earlier.

`Opnieuw beginnen` gives the tab a new number and goes back to `Wonen`; the situation stays. A new
tab starts with the default.

## Without the frame

Add `?kader=uit` to an address to see the page without the frame and the band, as it would sit
inside MijnOverheid.
