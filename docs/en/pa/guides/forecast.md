---
app: pa
---

# Make a forecast

This guide follows the example person from the start page to the last step. It takes about five
minutes. You can do it on
[the acceptance site](https://acc.pa.open-regels.nl){target="_blank" rel="noopener"} or on
[the stable site](https://pa.open-regels.nl){target="_blank" rel="noopener"}.

!!! warning "Use the example values"

    This is a sandbox. Do not enter your own data.

## 1. Check the situation

1. Open the site and press `Start mijn overzicht`.
2. Read the personal details and what they mean for the calculation.
3. Press `Naar uw inkomsten`.

You now see three sources of income: AOW from the SVB, and pensions from Metabo BV and Recycle
Steel BV. Together they are € 50.000.

## 2. Add an annuity

1. Press `Inkomsten toevoegen`.
2. Fill in the form with these values:

    | Field | Value |
    | --- | --- |
    | `Naam van de uitvoerder` | Verzekeraar Zekerheid |
    | `Bruto bedrag over heel 2026` | 5000 |
    | `Al ontvangen tot en met 31 augustus 2026` | 3350 |
    | `Ingehouden loonheffing tot en met 31 augustus 2026` | 598 |
    | `Ingehouden bijdrage Zvw tot en met 31 augustus 2026` | 162,48 |
    | `Wordt bij deze uitkering loonheffingskorting toegepast?` | `Nee` |

3. Press `Toevoegen`. The list now has a fourth source and the total is € 55.000.
4. Press `Inkomsten bevestigen`.

![The form Inkomsten toevoegen, filled in with the example values](/images/pa/toevoegen.png){ width="640" loading="lazy" }

If something is wrong, the form keeps what you typed and says per field what to change. Use a
comma for cents: `162,48`. A dot between thousands is allowed: `5.000,50`.

## 3. Check the loonheffingskorting

The page warns that the credit is applied at three payers. Leave the answers as they are and press
`Klopt, ga verder`.

To correct a payer, press `Wijzigen`, choose an answer and press `Opslaan`. Nothing changes at the
payer itself.

## 4. Read the forecast

1. See the expected income for the whole year and press `Naar uw belastingprognose`.
2. The forecast is **€ 10.635,49** to pay, with the status `INDICATIEF`. Below it you see why it is
   an estimate and how the amount is made up.
3. Press `Bekijk berekening` for the explanation. `Gebruikte gegevens en regels` shows every value
   and rule.
4. Do you want to see what other rules would do? Press `Versies van de rekenregels`, and then
   `Vergelijk met de huidige versie`. With the made-up version 2026.1 the forecast is € 10.150,49.

## 5. Compare and decide

1. Go back to `Uw belastingprognose` with `Vorige stap`, and press `Vergelijk wat u kunt doen`.
2. With the credit at the SVB only, € 519,88 more is withheld per month from September, and
   € 8.555,97 is left to pay.
3. Choose another payer and press `Bereken opnieuw` to see the difference.
4. Press `Naar uw volgende stap` for the list of things to do.

To start again, press `Opnieuw beginnen` in the yellow band.

## If it does not work

| You see | What to do |
| --- | --- |
| `De berekening is nu niet beschikbaar` | The rule engine does not answer, or the published version of the rules cannot be read. Wait a few minutes and press `Probeer opnieuw` |
| `Deze uitleg is nu niet beschikbaar.` | The same cause, on steps 1 and 3. You can go on |
| `Geen verbinding` | Check your internet connection |
| What you entered is gone | The server has restarted. Add the annuity again |
