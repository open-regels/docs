---
app: pa
---

# The explanation

## In four steps

Step 6, `Uw belasting uitgelegd`, explains the forecast in plain Dutch with the person's own
amounts:

1. `Inkomsten worden samengevoegd`: PA looks at all income together, while each payer sees
   only its own part.
2. `Tarieven werken over het totaal`: part of the total falls under a higher rate, which no
   payer takes into account.
3. `Heffingskortingen kunnen afnemen`: the credits get smaller as the income gets higher, while
   payers assume the full credit.
4. `Voorheffingen worden verrekend`: what was withheld is subtracted.

Without a calculated outcome the same four steps appear without the person's amounts.

## The data and the rules

`Gebruikte gegevens en regels` shows everything behind the outcome:

| Part | What it lists |
| --- | --- |
| `Berekening` | A reference, the tax year, the status, the version of the rules and the set of figures |
| `Gebruikte gegevens` | Every value that went in, with its source, its reference date (`peildatum`) and whether the person stated it |
| `Toegepaste regels` | Each [rule](../reference/decisions.md), what it does, its outcome and its legal basis |
| `Gebruikte bedragen en percentages` | Each [2026 figure](../reference/parameters.md), where it comes from and whether it still has to be confirmed |

The same data and the same version of the rules always give the same outcome. No generative AI
is involved in the amounts or the outcomes.

## The versions of the rules

PA always calculates with the version of the rules that is published as the current one. The link
`Versies van de rekenregels`, under `Berekening`, leads to a page with every published version: its
number, its date and what changed. `Vergelijk met de huidige versie` puts the forecast with that
version next to the current one.

There are two versions:

- **2026.2** is the current version.
- **2026.1** is a made-up example, with no Zvw contribution over the first € 10.000 of income. For the
  example person with the annuity, the comparison shows € 10.150,49 to pay instead of € 10.635,49.

The rules of 2026.1 have never applied. The page says so above the amounts:
`Versie 2026.1 is een fictief voorbeeld. Deze regels hebben nooit gegolden. Gebruik deze bedragen niet.`

![The page Versies van de rekenregels: the cards of versions 2026.2 and 2026.1, and below them a table with € 10.635,49 and € 10.150,49 to pay](/images/pa/regelversies.png){ width="640" loading="lazy" }
