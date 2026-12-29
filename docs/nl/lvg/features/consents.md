---
app: lvg
---

# Toestemmingen

`Toestemmingen` is een eigen onderdeel in het menu van MijnOverheid. `Mijn toestemmingen` toont
elke toestemming die de eigenaar aan een bedrijf gaf, met waar die over gaat en of hij is gebruikt.

## Actief en verlopen

Twee tabbladen, `Actief` en `Verlopen`, elk met het aantal, zoals `Actief (2)`.

| Status | Tabblad | Betekent |
| --- | --- | --- |
| `actief` | `Actief` | Gegeven, en nog niet gebruikt |
| `opgehaald` | `Actief` | Gegeven, en het bedrijf heeft gegevens opgehaald |
| `verlopen` | `Verlopen` | De termijn is voorbij |
| `ingetrokken` | `Verlopen` | De eigenaar heeft hem ingetrokken |

Beide actieve statussen staan er als `Actief`. Bij elke toestemming staan het bedrijf, `Gegevens
over uw woning (LVG)`, het adres met `Gebruikt` of `Nog niet gebruikt`, en een datum: `Geldig tot`,
`Verlopen op` of `Ingetrokken op`. Onder de lijst staan veelgestelde vragen.

![Mijn toestemmingen met het tabblad Actief en de knop om het overzicht te downloaden](/images/lvg/toestemmingen.png){ width="640" loading="lazy" }

## Eén toestemming

De pagina van een toestemming heet naar het bedrijf, met de status erbij. Er staan het kenmerk, het
onderwerp, de woning, het doel en de datum op, en drie kaarten:

- **`Gedeelde gegevens`**: welke sets gegevens het bedrijf mag ophalen. De pagina noemt de sets,
  niet de gegevens zelf.
- **`Gebruik`**: elke keer dat het bedrijf gegevens ophaalde, de nieuwste eerst, of `Deze
  toestemming is nog niet gebruikt.`
- **`Geschiedenis`**: wanneer de toestemming is gegeven, ingetrokken of verlopen.

## Intrekken

`Toestemming intrekken` staat er zolang de toestemming actief is. De volgende pagina vraagt
`Toestemming intrekken?` en zet op een rij wat dat betekent. Na `Ja, intrekken` zegt `Toestemming
ingetrokken` dat het bedrijf de gegevens niet meer kan ophalen, en dat de toestemming nu onder
`Verlopen` staat.

Heeft het bedrijf al gegevens opgehaald, dan legt het kader `Al opgehaalde gegevens verwijderen?`
uit dat de eigenaar het bedrijf op grond van de AVG kan vragen die te verwijderen, met de
privacyfunctionaris van het bedrijf als aanspreekpunt.

Een toestemming die al is verlopen of ingetrokken, kan niet nog eens worden ingetrokken:
`Deze toestemming is al ingetrokken of verlopen. Bekijk het overzicht.`

## Het overzicht als bestand

`Download overzicht (CSV)` bewaart `toestemmingen.csv`, met een regel per toestemming en deze
kolommen:

`Kenmerk;Bedrijf;Doel;Woning;Status;Gegeven op;Geldig tot;Ingetrokken op;Gebruik`

Het scheidingsteken is een puntkomma en de datums staan er als `2026-12-29`, zodat een Nederlandse
spreadsheet het bestand meteen goed opent. De knop staat er alleen als er minstens één toestemming
is.
