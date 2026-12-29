---
app: lvg
---

# De API

Het basisadres is `/api/v1` op dezelfde site als de pagina's, bijvoorbeeld
`https://acc.lvg.open-regels.nl/api/v1`. Het contract is OpenAPI 3.0.3, met een voorbeeld bij elk
antwoord. U leest het op
[`/api/v1/openapi.json`](https://acc.lvg.open-regels.nl/api/v1/openapi.json){target="_blank" rel="noopener"}.
Deze pagina beschrijft versie 1.10.0, die beide sites hebben.

## Operaties

| Verzoek | Wat het doet |
| --- | --- |
| `GET /openapi.json` | Het contract |
| `GET /wonen` | De kaarten van `Wonen` |
| `GET /woningen` | De woningen op naam van de eigenaar, en hoe ze te tonen: `leeg`, `direct` of `lijst` |
| `GET /woningen/{woningId}` | De samenvatting van één woning |
| `GET /woningen/{woningId}/kadaster` | De gegevens van het Kadaster |
| `GET /woningen/{woningId}/woz` | De WOZ-gegevens |
| `GET /woningen/{woningId}/energielabel` | Het energielabel, en of het nog geldig is |
| `GET /woningen/{woningId}/dakisolatie` | Het advies over dakisolatie |
| `GET /woningen/{woningId}/aannemers` | De aannemers, de sets gegevens, de termijnen en de tekst van de toestemming |
| `POST /woningen/{woningId}/toestemmingen` | Geeft een toestemming |
| `GET /toestemmingen` | Elke toestemming, de nieuwste eerst. Met `Accept: text/csv` als bestand |
| `GET /toestemmingen/{kenmerk}` | Eén toestemming, met het gebruik en de geschiedenis |
| `POST /toestemmingen/{kenmerk}/intrekking` | Trekt een toestemming in |
| `GET /feedback/uitdaging` | Een puzzel voor het feedbackformulier, tien minuten geldig. **Alleen acceptatie** |
| `POST /feedback` | Maakt een werkitem met de feedback. **Alleen acceptatie** |

## Headers

| Header | Wat hij doet |
| --- | --- |
| `X-LVG-Scenario` | `geen-woning`, `een-woning` of `drie-woningen`. Zonder geldige waarde `een-woning` |
| `X-LVG-Sessie` | Een willekeurige UUID per tabblad. Zonder geldige UUID delen verzoeken één proefomgeving |
| `Accept-Language` | Alleen Nederlands is beschikbaar. Een verzoek dat Nederlands weigert, krijgt 406 |
| `API-Version` (antwoord) | De volledige versie van de API |

## Proberen

```bash
curl -H "X-LVG-Scenario: drie-woningen" https://acc.lvg.open-regels.nl/api/v1/woningen
```

## Waarden

- Bedragen zijn hele euro's, afgerond door de API. Een terugverdientijd heeft één decimaal, en is
  leeg als een keuze niets bespaart.
- `woningId` is een id zonder betekenis, zoals `w-7f3a`. `kenmerk` is het kenmerk van een
  toestemming, zoals `TS-2026-1229-0001`.
- `acties` zijn de links en knoppen die een pagina mag aanbieden, elk met een soort en een tekst,
  zoals `deel-met-aannemer`. Een pagina toont alleen wat ze krijgt.
- Een toestemming heeft een `status` (`actief`, `opgehaald`, `verlopen`, `ingetrokken`) en een
  `groep`, het tabblad waar hij bij hoort (`actief` of `verlopen`). `logboek` wordt nog geleverd,
  maar is vervangen door `gebruik` en `geschiedenis`.
- Een advies dat niet berekend kan worden, is geen fout: het antwoord is 200, met `advies.status`
  `niet-beschikbaar` en een melding.

## Fouten

Fouten zijn `application/problem+json` (RFC 9457) met één extra veld, `burgerActie`: wat de
bezoeker nu kan doen. De pagina's tonen het zoals het is.

| Code | Wanneer |
| --- | --- |
| 400 | Het verzoek is niet te lezen, of een veld klopt niet |
| 404 | Onbekende woning of toestemming, of feedback buiten acceptatie |
| 406 | Nederlands wordt geweigerd, of een vorm van het overzicht die er niet is |
| 409 | De toestemming is al ingetrokken of verlopen |
| 413, 429 | Feedback die te groot is, of te veel berichten of een mislukte controle |
| 500 | Er ging iets mis in de API |
| 503 | Een bron antwoordt niet, of feedback is niet ingesteld |

## Versies

Een toevoeging die bestaande clients kunnen negeren, verhoogt de minor-versie.

| Versie | Datum | Wat er veranderde |
| --- | --- | --- |
| 1.10.0 | 29 december 2026 | Een verlopen energielabel wordt gemarkeerd, met wat de eigenaar kan doen. `Accept-Language` volgt RFC 4647 nauwkeuriger |
| 1.9.0 | 29 december 2026 | Toestemmingen krijgen een tabblad, een onderwerp, hun gebruik en hun geschiedenis. `Toestemmingen` verhuist van de kaarten van `Wonen` naar het menu |
| 1.8.0 | 5 december 2026 | De feedbackoperaties (alleen acceptatie) |
| 1.7.0 | 1 december 2026 | Een proefomgeving per tabblad |
| 1.6.0 | 1 december 2026 | Het overzicht van toestemmingen, ook als bestand, en een toestemming intrekken |
| 1.5.0 | 1 december 2026 | Een toestemmingstekst per aannemer, en de cijfers van de berekening |
| 1.4.0 | 19 november 2026 | Een woning zegt of hij meteen of in een lijst wordt getoond |
| 1.3.0 | 19 november 2026 | Veelgestelde vragen bij een woning |
| 1.2.1 | 19 november 2026 | Eén woning is de standaardsituatie |
| 1.2.0 | 19 november 2026 | Veelgestelde vragen bij `Koopwoningen` |
| 1.1.0 | 19 november 2026 | Een voorbeeld bij elk antwoord |
| 1.0.0 | 19 november 2026 | De eerste versie |

De volledige lijst staat in
[`api/CHANGELOG.md`](https://github.com/open-regels/lvg/blob/acc/api/CHANGELOG.md){target="_blank" rel="noopener"}.
