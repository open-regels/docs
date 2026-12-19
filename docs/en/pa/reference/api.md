---
app: pa
---

# The API

The base address is `/api/v1` on the same site as the pages, for example
`https://acc.pa.open-regels.nl/api/v1`. The contract is OpenAPI 3.0.3, with an example for every
response. You can read it at
[`/api/v1/openapi.json`](https://acc.pa.open-regels.nl/api/v1/openapi.json){target="_blank" rel="noopener"}.
This page describes version 1.6.0, which both sites have.

## Operations

| Request | What it does | Step |
| --- | --- | --- |
| `GET /openapi.json` | The contract | – |
| `GET /situatie` | The personal details, each with its source and reference date, and rules F01 and F02 in words | 1 |
| `GET /inkomsten` | The sources of income, the total and whether the list is confirmed | 2 |
| `POST /inkomsten` | Adds an annuity. Amounts are text, as typed: `5000`, `162,48`, `5.000,50` | 2 |
| `POST /inkomsten/bevestiging` | Records that the list is complete | 2 |
| `GET /loonheffingskorting` | The credit per payer, and the warning of rule F11 | 3 |
| `GET /loonheffingskorting/{bronId}` | One payer, without calling the rule engine | 3 |
| `PUT /loonheffingskorting/{bronId}` | Records the answer: `JA`, `NEE` or `ONBEKEND` | 3 |
| `GET /prognoses/{belastingjaar}` | The forecast, the explanation, the options, the actions and the trace. `?instantie=` chooses the payer for option B, `?regelversie=` a published version of the rules | 4–8 |
| `GET /regelversies` | The published versions of the rules: number, date, what changed, which one is current and which are made up | 6 |
| `GET /feedback/uitdaging` | A puzzle for the feedback form, valid for ten minutes | acceptance only |
| `POST /feedback` | Creates a work item with the feedback | acceptance only |

## Headers

| Header | What it does |
| --- | --- |
| `X-PA-Sessie` | A random UUID per browser tab. Without a valid one, requests share one sandbox |
| `X-PA-Scenario` | `bram`, `lhk-een`, `lhk-onbekend` or `lh-ontbreekt`. Ignored on the stable site |
| `Accept-Language` | Only Dutch is available. A request that refuses Dutch gets 406 |
| `API-Version` (response) | The full version of the API |

## Try it

```bash
curl -H "X-PA-Scenario: lh-ontbreekt" https://acc.pa.open-regels.nl/api/v1/prognoses/2026
```

## Values

- Amounts are numbers in euros, rounded by the rule engine.
- A missing value is left out, never sent as 0. Only the trace (`spoor`) lists it, as `null`.
- `bronId` is an id without meaning, such as `b-7m2x`.
- `spoor.regelversie` names the version of the rules behind the amounts: its number (`nummer`), whether
  it is the current one (`huidig`) and whether it is made up (`fictief`). Do not use the amounts of a
  made-up version.
- Under `NIET_BEREKENBAAR` there is no calculated amount in the whole response.

## Errors

Errors are `application/problem+json` (RFC 9457) with two extra fields: `burgerActie`, what the
visitor can do now, and for a form `fouten`, a message per field.

| Code | When |
| --- | --- |
| 400 | The request cannot be read, or a field is wrong |
| 404 | Unknown source or address, another year than 2026, a version of the rules that is not published, or feedback outside acceptance |
| 406 | Dutch is refused |
| 413, 429 | Feedback that is too large, or too many messages or a failed check |
| 500 | Something went wrong in the API |
| 503 | The rule engine does not answer, the published versions of the rules cannot be read, or feedback is not set up |

## Versions

The major version is in the address. An addition that existing clients can ignore raises the minor
version. A breaking change gets a new address, `/api/v2`, beside the old one for at least six
months.

| Version | Date | What changed |
| --- | --- | --- |
| 1.6.0 | 19 December 2026 | The forecast follows the published version of the rules. The versions can be requested, and a forecast with one of them |
| 1.5.2 | 19 December 2026 | The current rules have number 2026.2 |
| 1.5.1 | 18 December 2026 | A newly deployed decision counts at once |
| 1.5.0 | 14 December 2026 | The feedback operations (acceptance only) |
| 1.4.0 | 11 December 2026 | The link back to the start as part of the action |
| 1.3.0 | 11 December 2026 | The trace names the unit of each value, and gives codes in words |
| 1.2.0 | 11 December 2026 | One payer's loonheffingskorting can be requested |
| 1.1.0 | 10 December 2026 | Option B says whether more or less is withheld; missing amounts are left out |
| 1.0.0 | 10 December 2026 | The first version |

The full list is in
[`api/CHANGELOG.md`](https://github.com/open-regels/pa/blob/acc/api/CHANGELOG.md){target="_blank" rel="noopener"}.
