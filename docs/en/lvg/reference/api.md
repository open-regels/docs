---
app: lvg
---

# The API

The base address is `/api/v1` on the same site as the pages, for example
`https://acc.lvg.open-regels.nl/api/v1`. The contract is OpenAPI 3.0.3, with an example for every
response. You can read it at
[`/api/v1/openapi.json`](https://acc.lvg.open-regels.nl/api/v1/openapi.json){target="_blank" rel="noopener"}.
This page describes version 1.10.0, which both sites have.

## Operations

| Request | What it does |
| --- | --- |
| `GET /openapi.json` | The contract |
| `GET /wonen` | The cards of `Wonen` |
| `GET /woningen` | The properties in the owner's name, and how to show them: `leeg`, `direct` or `lijst` |
| `GET /woningen/{woningId}` | The summary of one property |
| `GET /woningen/{woningId}/kadaster` | Its land registry data |
| `GET /woningen/{woningId}/woz` | Its WOZ data |
| `GET /woningen/{woningId}/energielabel` | Its energy label, and whether it is still valid |
| `GET /woningen/{woningId}/dakisolatie` | The roof insulation advice |
| `GET /woningen/{woningId}/aannemers` | The contractors, the sets of data, the terms and the text of the consent |
| `POST /woningen/{woningId}/toestemmingen` | Gives a consent |
| `GET /toestemmingen` | Every consent, newest first. With `Accept: text/csv`, as a file |
| `GET /toestemmingen/{kenmerk}` | One consent, with its use and history |
| `POST /toestemmingen/{kenmerk}/intrekking` | Withdraws a consent |
| `GET /feedback/uitdaging` | A puzzle for the feedback form, valid for ten minutes. **Acceptance only** |
| `POST /feedback` | Creates a work item with the feedback. **Acceptance only** |

## Headers

| Header | What it does |
| --- | --- |
| `X-LVG-Scenario` | `geen-woning`, `een-woning` or `drie-woningen`. Without a valid one, `een-woning` |
| `X-LVG-Sessie` | A random UUID per browser tab. Without a valid one, requests share one sandbox |
| `Accept-Language` | Only Dutch is available. A request that refuses Dutch gets 406 |
| `API-Version` (response) | The full version of the API |

## Try it

```bash
curl -H "X-LVG-Scenario: drie-woningen" https://acc.lvg.open-regels.nl/api/v1/woningen
```

## Values

- Amounts are whole euros, rounded by the API. A payback time has one decimal, and is empty when an
  option saves nothing.
- `woningId` is an id without meaning, such as `w-7f3a`. `kenmerk` is the reference of a consent,
  such as `TS-2026-1229-0001`.
- `acties` are the links and buttons a page may offer, each with its type and text, such as
  `deel-met-aannemer`. A page shows only what it gets.
- A consent has a `status` (`actief`, `opgehaald`, `verlopen`, `ingetrokken`) and a `groep`, the
  tab it belongs to (`actief` or `verlopen`). `logboek` is still delivered but replaced by `gebruik`
  and `geschiedenis`.
- An advice that cannot be calculated is not an error: the answer is 200, with `advies.status`
  `niet-beschikbaar` and a message.

## Errors

Errors are `application/problem+json` (RFC 9457) with one extra field, `burgerActie`: what the
visitor can do now. The pages show it as it is.

| Code | When |
| --- | --- |
| 400 | The request cannot be read, or a field is wrong |
| 404 | Unknown property or consent, or feedback outside acceptance |
| 406 | Dutch is refused, or a form of the overview that is not offered |
| 409 | The consent was already withdrawn or has expired |
| 413, 429 | Feedback that is too large, or too many messages or a failed check |
| 500 | Something went wrong in the API |
| 503 | A source does not answer, or feedback is not set up |

## Versions

An addition that existing clients can ignore raises the minor version.

| Version | Date | What changed |
| --- | --- | --- |
| 1.10.0 | 29 December 2026 | An expired energy label is marked, with what the owner can do. `Accept-Language` follows RFC 4647 more closely |
| 1.9.0 | 29 December 2026 | Consents get a tab, a subject, their use and their history. `Toestemmingen` leaves the cards of `Wonen` for the menu |
| 1.8.0 | 5 December 2026 | The feedback operations (acceptance only) |
| 1.7.0 | 1 December 2026 | A sandbox per browser tab |
| 1.6.0 | 1 December 2026 | The overview of consents, also as a file, and withdrawing a consent |
| 1.5.0 | 1 December 2026 | A text of the consent per contractor, and the figures of the calculation |
| 1.4.0 | 19 November 2026 | A property says whether it is shown at once or in a list |
| 1.3.0 | 19 November 2026 | Questions and answers on a property |
| 1.2.1 | 19 November 2026 | One property is the default situation |
| 1.2.0 | 19 November 2026 | Questions and answers on `Koopwoningen` |
| 1.1.0 | 19 November 2026 | An example for every response |
| 1.0.0 | 19 November 2026 | The first version |

The full list is in
[`api/CHANGELOG.md`](https://github.com/open-regels/lvg/blob/acc/api/CHANGELOG.md){target="_blank" rel="noopener"}.
