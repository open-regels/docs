---
app: lvg
---

# Toestemmingen

`Toestemmingen` is its own item in the MijnOverheid menu. `Mijn toestemmingen` lists every
consent the homeowner gave to a company, with what it is about and whether it was used.

## Active and expired

Two tabs, `Actief` and `Verlopen`, each with its number, such as `Actief (2)`.

| Status | Tab | Means |
| --- | --- | --- |
| `actief` | `Actief` | Given, and not used yet |
| `opgehaald` | `Actief` | Given, and the company fetched data |
| `verlopen` | `Verlopen` | The term has passed |
| `ingetrokken` | `Verlopen` | The homeowner withdrew it |

Both active statuses are shown as `Actief`. Each row shows the company, `Gegevens over uw woning
(LVG)`, the address with `Gebruikt` or `Nog niet gebruikt`, and a date: `Geldig tot`,
`Verlopen op` or `Ingetrokken op`. Questions and answers follow the list.

![Mijn toestemmingen with the tab Actief and the button to download the overview](/images/lvg/toestemmingen.png){ width="640" loading="lazy" }

## One consent

The page of a consent is named after the company, with its status. It shows the reference, the
subject, the property, the purpose and the date, and three cards:

- **`Gedeelde gegevens`**: which sets of data the company may fetch. The page names the sets, not
  the data itself.
- **`Gebruik`**: every time the company fetched data, newest first, or `Deze toestemming is nog
  niet gebruikt.`
- **`Geschiedenis`**: when it was given, withdrawn or expired.

## Withdrawing

`Toestemming intrekken` is there while the consent is active. The next page asks
`Toestemming intrekken?` and lists what that means. After `Ja, intrekken`, `Toestemming
ingetrokken` says that the company can no longer fetch the data, and that the consent is now under
`Verlopen`.

If the company already fetched data, a box `Al opgehaalde gegevens verwijderen?` explains that
the AVG (the GDPR) lets the homeowner ask the company to delete it, with the company's privacy
officer as the contact.

A consent that has already expired or been withdrawn cannot be withdrawn again:
`Deze toestemming is al ingetrokken of verlopen. Bekijk het overzicht.`

## The overview as a file

`Download overzicht (CSV)` saves `toestemmingen.csv`, with one row per consent and these columns:

`Kenmerk;Bedrijf;Doel;Woning;Status;Gegeven op;Geldig tot;Ingetrokken op;Gebruik`

The separator is a semicolon and the dates are written as `2026-12-29`, so that a spreadsheet in
Dutch opens it as it is. The button is there only when there is at least one consent.
