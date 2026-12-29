---
app: lvg
---

# Consent for a contractor

A homeowner who wants a quote chooses a contractor and decides which data that company may fetch,
and for how long. Nothing is shared without that consent.

## Kies een aannemer

Six contractors, each with what it specialises in. `Volgende` without a choice says
`Kies een aannemer.`

## Which data, and for how long

The page asks `Welke gegevens mag <naam> opvragen?`. It names who asks, `Vooraf gecontroleerde
organisatie`, the purpose, `Offerte voor dakisolatie maken`, and until when the consent holds.

1. **`Welke gegevens worden gedeeld?`** Four sets of data:

    | Set | |
    | --- | --- |
    | `Woning en dak` | Always shared |
    | `Huidige isolatie` | Always shared |
    | `Energiegegevens` | Optional, chosen by default |
    | `Advies dakisolatie` | Optional, not chosen by default |

    The page counts what is chosen, such as `3 van 4 onderdelen geselecteerd`.

2. **`Hoe lang mag het bedrijf de gegevens ophalen?`** 14 days, unless the homeowner changes it
   with `Aanpassen` to 7 or 30 days.
3. **`In het kort`**: what the consent means. `Lees de volledige juridische tekst` shows the full
   text, which is an example: it has not been checked by a lawyer.

`Geef toestemming` works only after ticking that the homeowner has read who asks, for what, which
data and until when. `Weiger` goes back to the advice, which then says `U gaf geen toestemming.
Er zijn geen gegevens gedeeld.`

![The consent page for EcoTherm Isolatie with the four sets of data and the term](/images/lvg/toestemming.png){ width="640" loading="lazy" }

## Toestemming geregistreerd

The confirmation repeats with whom the data is shared, for what, which sets, until when, and the
reference of the consent, such as `TS-2026-1229-0001`. The consent is then in
[`Toestemmingen`](consents.md), where it can be withdrawn.

In the sandbox, a consent stays for the browser tab, at most until the next day. See
[what LVG remembers](sandbox.md#what-lvg-remembers).
