---
app: pa
---

# The test environment

The yellow band at the top of every page belongs to the sandbox, not to the app. It says
`Proefomgeving · voorbeeldgegevens` and which build is running.

## What is real and what is not

| Part | In PA |
| --- | --- |
| The person, the income and the withheld amounts | Invented, and delivered by simulated sources that carry the names of the BRP, the SVB, the Belastingdienst and the UWV Polisadministratie |
| The login | There is none |
| The calculation | Real: the rules run on a rule engine, Operaton |
| The 2026 figures | Taken from publications of the Belastingdienst and the design, but not yet confirmed |
| Version 2026.1 of the rules | Invented, to show [how two versions compare](explanation.md#the-versions-of-the-rules). PA uses it only for that comparison |
| The feedback form (acceptance only) | Real: what you send is stored |

## The example situations

On the acceptance site the band has a list called `Scenario:`, with four situations.

| Choice | What is different | Status |
| --- | --- | --- |
| `Loonheffingskorting bij meer instanties` | The default. Three payers apply the credit | `INDICATIEF` |
| `Loonheffingskorting bij één instantie` | Only the SVB applies it. There is still something to pay | `INDICATIEF` |
| `Loonheffingskorting onbekend` | It is unknown at one payer | `INDICATIEF` |
| `Loonheffing ontbreekt` | One payer did not report what it withheld | `NIET BEREKENBAAR` |

The switch is **acceptance only**. The stable site always shows the first situation.

## What PA remembers

What you enter belongs to one browser tab and one example situation. The browser keeps only a
random number for the tab and the name of the chosen situation. Your entries are in the memory
of the server, not in a database, so they can also disappear earlier than you expect.

`Opnieuw beginnen` in the band gives the tab a new number and goes back to the start. A new tab
also starts empty.
