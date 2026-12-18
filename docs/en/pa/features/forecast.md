---
app: pa
---

# The forecast and its status

Step 5 gives one amount: what the person is likely to pay or get back at the annual settlement.

![The page Uw belastingprognose: € 10.635,49 to pay, labelled INDICATIEF, with the reasons why it is an estimate and a table that shows how the amount is made up](/images/pa/prognose.png){ width="640" loading="lazy" }

*The example person, after adding an annuity and confirming the list of income.*

## How the amount is made up

| Row on the page | What it is |
| --- | --- |
| `Verwachte belasting en premies` | Tax and national insurance contributions on the expected income for all of 2026 |
| `Heffingskortingen` | The tax credits the person is entitled to, subtracted |
| `Verwachte bijdrage Zvw` | The income-related healthcare contribution |
| `Ingehouden loonheffing en Zvw` | What the payers withhold over the whole year, received and expected, subtracted |
| `Voorlopige aanslag betaald` | What was already paid on a provisional assessment, subtracted |
| `Verwacht saldo` | The result: to pay, to get back, or nothing |

## The status

The status says how far the amount can be trusted. The page always gives the reason in words.

| Status | When | What the pages show |
| --- | --- | --- |
| `BEREKEND` | All required data is there and the 2026 figures are confirmed | The amount |
| `INDICATIEF` | The amount can be calculated, but something is uncertain | The amount, with `Waarom is dit een schatting?` |
| `NIET BEREKENBAAR` | Required data is missing, or the person is outside the group PA covers | No calculated amount anywhere, but what is missing and what to do |

`INDICATIEF` applies when the 2026 figures are not confirmed, the person entered an annuity, the
loonheffingskorting of a payer is unknown, the list of income is not confirmed, or optional data
is missing.

!!! note "You will not see `BEREKEND` yet"

    The Belastingdienst has not confirmed the 2026 figures in PA, so `INDICATIEF` is the
    best possible status in this release.

![The same page with the label NIET BEREKENBAAR: the withheld loonheffing of Metabo BV is missing, so there is no amount, and two actions follow](/images/pa/niet-berekenbaar.png){ width="640" loading="lazy" }

*One payer did not report what it withheld. PA does not guess.*

## The warning about the loonheffingskorting

If the credit is applied at more than one payer, steps 3 and 5 say so and name the number of
payers. A payer where it is unknown is named separately and is not counted as "no".

![The page Controleer uw loonheffingskorting: three payers apply the credit, the annuity does not, and a warning says that only one payer may](/images/pa/loonheffingskorting.png){ width="640" loading="lazy" }
