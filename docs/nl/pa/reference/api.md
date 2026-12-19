---
app: pa
---

# De API

Het basisadres is `/api/v1` op dezelfde site als de pagina's, bijvoorbeeld
`https://acc.pa.open-regels.nl/api/v1`. Het contract is OpenAPI 3.0.3, met bij elk antwoord een
voorbeeld. U leest het op
[`/api/v1/openapi.json`](https://acc.pa.open-regels.nl/api/v1/openapi.json){target="_blank" rel="noopener"}.
Deze pagina beschrijft versie 1.6.0. Die draait op beide sites.

## Operaties

| Verzoek | Wat het doet | Stap |
| --- | --- | --- |
| `GET /openapi.json` | Het contract | – |
| `GET /situatie` | De persoonlijke gegevens, elk met bron en peildatum, en regel F01 en F02 in woorden | 1 |
| `GET /inkomsten` | De inkomstenbronnen, het totaal en of de lijst is bevestigd | 2 |
| `POST /inkomsten` | Voegt een lijfrente toe. Bedragen zijn tekst, zoals getypt: `5000`, `162,48`, `5.000,50` | 2 |
| `POST /inkomsten/bevestiging` | Legt vast dat de lijst compleet is | 2 |
| `GET /loonheffingskorting` | De korting per instantie, en de waarschuwing van regel F11 | 3 |
| `GET /loonheffingskorting/{bronId}` | Eén instantie, zonder de rekenkern aan te roepen | 3 |
| `PUT /loonheffingskorting/{bronId}` | Legt het antwoord vast: `JA`, `NEE` of `ONBEKEND` | 3 |
| `GET /prognoses/{belastingjaar}` | De prognose, de uitleg, de mogelijkheden, de acties en het spoor. Met `?instantie=` kiest u de instantie voor mogelijkheid B, met `?regelversie=` een gepubliceerde versie van de regels | 4–8 |
| `GET /regelversies` | De gepubliceerde versies van de regels: nummer, datum, wat er is veranderd, welke nu geldt en welke verzonnen is | 6 |
| `GET /feedback/uitdaging` | Een puzzel voor het feedbackformulier, tien minuten geldig | alleen acceptatie |
| `POST /feedback` | Maakt een werkitem met de feedback | alleen acceptatie |

## Headers

| Header | Wat die doet |
| --- | --- |
| `X-PA-Sessie` | Een willekeurige UUID per tabblad. Zonder geldige UUID delen verzoeken één sandbox |
| `X-PA-Scenario` | `bram`, `lhk-een`, `lhk-onbekend` of `lh-ontbreekt`. Op de stabiele site genegeerd |
| `Accept-Language` | Er is alleen Nederlands. Wie Nederlands weigert, krijgt een 406 |
| `API-Version` (antwoord) | De volledige versie van de API |

## Proberen

```bash
curl -H "X-PA-Scenario: lh-ontbreekt" https://acc.pa.open-regels.nl/api/v1/prognoses/2026
```

## Waarden

- Bedragen zijn getallen in euro's, afgerond door de rekenkern.
- Een ontbrekend gegeven wordt weggelaten en nooit als 0 verstuurd. Alleen het spoor (`spoor`) noemt het,
  als `null`.
- `bronId` is een nummer zonder betekenis, zoals `b-7m2x`.
- `spoor.regelversie` noemt de versie van de regels achter de bedragen: het nummer (`nummer`), of het de
  huidige versie is (`huidig`) en of de versie verzonnen is (`fictief`). Gebruik de bedragen van een
  verzonnen versie niet.
- Bij `NIET_BEREKENBAAR` staat er in het hele antwoord geen berekend bedrag.

## Fouten

Fouten zijn `application/problem+json` (RFC 9457) met twee extra velden: `burgerActie`, wat de bezoeker nu
kan doen, en bij een formulier `fouten`, met een melding per veld.

| Code | Wanneer |
| --- | --- |
| 400 | Het verzoek is niet te lezen of een veld klopt niet |
| 404 | Onbekende bron of onbekend adres, een ander jaar dan 2026, een versie van de regels die niet is gepubliceerd, of feedback buiten acceptatie |
| 406 | Nederlands is geweigerd |
| 413, 429 | Te grote feedback, of te veel meldingen of een mislukte controle |
| 500 | Er ging iets mis in de API |
| 503 | De rekenkern antwoordt niet, de gepubliceerde versies van de regels zijn niet te lezen, of feedback is niet ingesteld |

## Versies

Het hoofdnummer van de versie staat in het adres. Een toevoeging die bestaande gebruikers kunnen negeren,
verhoogt het tweede nummer. Een wijziging die wel iets breekt, krijgt een nieuw adres, `/api/v2`. Het oude
blijft daarnaast minstens zes maanden bestaan.

| Versie | Datum | Wat er veranderde |
| --- | --- | --- |
| 1.6.0 | 19 december 2026 | De prognose volgt de gepubliceerde versie van de regels. De versies zijn op te vragen, net als een prognose met een ervan |
| 1.5.2 | 19 december 2026 | De huidige regels hebben nummer 2026.2 |
| 1.5.1 | 18 december 2026 | Een nieuwe deployment van de beslissing telt meteen mee |
| 1.5.0 | 14 december 2026 | De operaties voor feedback (alleen acceptatie) |
| 1.4.0 | 11 december 2026 | De link terug naar het begin hoort bij de actie |
| 1.3.0 | 11 december 2026 | Het spoor noemt van elke waarde de eenheid en zet codes om in woorden |
| 1.2.0 | 11 december 2026 | De loonheffingskorting van één instantie is op te vragen |
| 1.1.0 | 10 december 2026 | Mogelijkheid B zegt of er meer of minder wordt ingehouden; ontbrekende bedragen worden weggelaten |
| 1.0.0 | 10 december 2026 | De eerste versie |

De volledige lijst staat in
[`api/CHANGELOG.md`](https://github.com/open-regels/pa/blob/acc/api/CHANGELOG.md){target="_blank" rel="noopener"}.
