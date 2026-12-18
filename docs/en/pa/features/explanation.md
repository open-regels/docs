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
