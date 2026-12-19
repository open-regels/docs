---
app: pa
---

# The decisions

The rules are in `dmn/pa_prognose_2026.dmn`: eighteen decisions, each written in FEEL. The codes
F01 to F12 come from the functional design, and the app shows them under
`Gebruikte gegevens en regels`.

Together the rules have a version number, now `2026.2`. It is the version tag of `pa_prognose_2026`, and
[a new version](../developer/decisions.md) counts once it is published.

## The rules

| Rule | Decision | What it does | Legal basis, as the app shows it |
| --- | --- | --- | --- |
| F01 | `belastingplicht_en_scope` | Whether the person is in the group PA covers | Wet IB 2001, art. 2.1 e.v. |
| F02 | `tariefgroep` | AOW age all year, and where the first bracket ends | Wet IB 2001, art. 2.10/2.10a; AOW |
| F03 | `kwalificatie_inkomstenbronnen` | In which box each source of income falls | Wet IB 2001, art. 3.1 & 3.100 e.v. |
| F04 | `belastbaar_inkomen` | Taxable income, `verzamelinkomen` and the income for the Zvw | Wet IB 2001, art. 2.17 & 3.1 |
| F05 | `belasting_box1` | Tax and contributions in box 1 | Wet IB 2001, art. 2.10 / 2.10a |
| F06 | `algemene_heffingskorting` | The general tax credit | Wet IB 2001, art. 8.10 |
| F07 | `ouderenkorting` | The credit for older people | Wet IB 2001, art. 8.17 |
| F08 | `alleenstaandeouderenkorting` | The credit for single older people | Wet IB 2001, art. 8.18 |
| F09 | `voorheffingen` | Adds up what is withheld, and drops a source that was delivered twice | Wet IB 2001, Wet LB 1964 & Zvw |
| F10 | `verwacht_saldo` | The balance for options A, B and C | Wet IB 2001 & Zvw systematiek |
| F11 | `meervoudige_loonheffingskorting` | Whether the credit is applied at more than one payer | Wet LB 1964, art. 22/23 |
| F12 | `berekeningsstatus` | The status, the reasons and what is missing | Functionele kwaliteitsregel |

Six more decisions have no code of their own: `parameters_2026` (the
[figures](parameters.md)), `arbeidskorting`, `toepasbare_heffingskortingen`, `bijdrage_zvw`,
`acties` (what the person can do) and `pa_prognose_2026`, which brings everything together.

## Rounding

Each part is rounded to cents, half up. A total is the sum of rounded parts. Nothing outside the
model rounds again.

## How the status is decided

The first line that applies counts.

1. **`NIET_BEREKENBAAR`**: the person is out of scope, does not have the AOW age all year, or a
   required value is missing. Also if a balance cannot be calculated for another reason.
2. **`INDICATIEF`**: the figures are not confirmed, a source was entered by the person, the
   loonheffingskorting of a payer is unknown, the list of income is not confirmed, or an optional
   value is missing.
3. **`BEREKEND`**: none of these.

## The input

The codes D02 to D22 also come from the functional design.

| Code | What it is | When it is missing |
| --- | --- | --- |
| D02, D03, D04 | Date of birth, country of residence for tax, start of the AOW | No forecast |
| D05 | The sources of income. For each of them: | No forecast |
| D06, D07, D09 | Kind of income, start date, who withholds the tax | No forecast |
| D08 | End date | Means: no end date |
| D10 | Status of the loonheffingskorting | No forecast. If the payer or the person says it is unknown: `INDICATIEF` |
| D11, D12 | Gross amount received, and expected | No forecast |
| D13 | Special payments, such as holiday allowance | – |
| D14, D15 | Withheld loonheffing and Zvw contribution | No forecast |
| D17, D18, D19 | Income from box 2 and box 3, deductions | `INDICATIEF`, and left out |
| D20 | Fiscal partner | Not used in the calculation |
| D21 | AOW for a single person | `INDICATIEF`, and the credit is left out |
| D22 | Provisional assessment already paid | `INDICATIEF`, and left out |

The expected withholdings for the rest of the year also go in. For an annuity that the person
entered, rule F09 estimates them.
