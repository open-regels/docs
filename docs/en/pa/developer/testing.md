---
app: pa
---

# Testing

| Command | What it checks | Needs |
| --- | --- | --- |
| `npm test` | The pages and components, with an accessibility check (axe) on every state | – |
| `npm run test:api` | The API. Every response is checked against the contract, and every published version of the rules against its model | – |
| `npm run validate:dmn` | The models in `dmn/` and `publications/` | The Linked Data Explorer |
| `npm run test:dmn` | The decisions, on a real engine | Operaton |
| `npm run test:e2e` | Whole walkthroughs in Chromium, on a desktop and a phone size | Operaton, Chromium |
| `npm run lint:contract` | `api/openapi.yaml` against the Dutch API Design Rules | – |
| `npm run lint`, `npm run typecheck`, `npm run check-format` | The code itself | – |
| `npm run build`, then `npm run check-bundle` | That no engine address or login is in the files for the browser | – |

`lint:contract` gives one known warning, because the contract has a relative server address.

Install Chromium once with `npx playwright install chromium`. The walkthroughs start their own
servers, on ports 4173 and 4174, so they do not touch a running `npm run dev`.

## Testing the decisions

The tests deploy copies of the model under names of their own, so a development server on the same
engine keeps using the real one. They refuse an engine that is not on your own computer.

They cover the figures of the [example person](../guides/forecast.md), all four situations, refunds
and zero, and the status `BEREKEND`, which the real model cannot give yet. For that one they use a
copy in which the 2026 figures are marked as confirmed.

Every outcome is also calculated on a second engine, `edge-rule-engine`, and so are 300 generated
cases. The two have to agree exactly. Any difference fails the test.

Stored traces are calculated again in every run. If a change to the model changes an outcome, that
test fails. Was the change intended? Then renew the traces and review the difference:

```bash
cd api
UPDATE_TRACES=1 npx vitest run --config vitest.dmn.config.js test/dmn/replay.test.js
```

Afterwards run `npm run test:dmn` once more.

## Without an engine

Walkthroughs that check figures are skipped when Operaton does not answer, and say why. In the
pipeline they fail instead, so they cannot pass by not running.

## When the checks run

- **On a push**, a hook checks the installed packages, runs the linters and the front-end and API
  tests.
- **Before every deployment** the pipeline runs all of it, including the decisions and the
  walkthroughs, against an Operaton 2.1.5 that exists only for that run. The Linked Data Explorer,
  also started for that run only, validates the models first.
