---
app: pa
---

# Architecture

PA is a React front end, a small API and a set of DMN decisions. Each has one job: **the
decisions decide, the API collects and translates, the pages present.**

```mermaid
flowchart LR
  subgraph swa["Azure Static Web App"]
    pages["Pages<br/>React, TypeScript"] -->|"/api/v1"| api["PA API<br/>Azure Functions, Node 22"]
    api --> sources["Simulated sources"]
    api --> sandbox["Sandbox<br/>in memory, per tab"]
  end
  api -->|"evaluate"| engine["Operaton<br/>pa_prognose_2026"]
  api -.->|"feedback, acceptance only"| gitlab["GitLab"]
```

## One forecast

1. A page asks for `GET /api/v1/prognoses/2026`, with the tab's id in `X-PA-Sessie`.
2. The API collects the data of the simulated sources and adds what the person entered in that tab.
3. It evaluates the decision `pa_prognose_2026` once on Operaton.
4. It maps the result to the [contract](../reference/api.md) and adds the Dutch texts and the
   trace: every value, rule and figure used.
5. The page shows it. It calculates nothing.

Steps 1 and 3 of the app use the same decision for their explanation. They still work when
Operaton does not answer, without that explanation. The forecast itself then answers 503: there
is no fallback calculation.

## Rules the code keeps

| Rule | What it means |
| --- | --- |
| No business logic in `src/` | No rates, thresholds, rounding or choice of actions in the front end |
| The DMN decides | The API adds no rule of its own and does not round again |
| Contract first | A field is in `api/openapi.yaml`, with an example, before code uses it |
| Missing is never zero | A missing value stays `null` and lowers the status |
| One place per task | Only `src/api/` makes requests, and only `api/` talks to Operaton |
| Privacy | No citizen service number (BSN) in the sample data, and nothing personal in URLs, logs or browser storage |
| Strict content security policy | No inline scripts and no `style` attributes |

## The repository

| Folder | What is in it |
| --- | --- |
| `src/` | The front end: `api/`, `pages/`, `features/`, `components/`, `shell/` (the frame and the yellow band) and `lib/` |
| `api/` | The contract, the request handlers, the simulated sources, the sandbox and the Operaton client. A package of its own |
| `dmn/` | The decisions and the 2026 figures |
| `e2e/` | The walkthroughs in a real browser |
| `vite/` | Vite plugins, one of which serves the API during development |
| `scripts/` | DMN validation and deployment, and the dependency checks |

The front end uses React 18, React Router 7, Vite, zod and the LUX design system. The API is
JavaScript, the front end strict TypeScript. Field names in the API are Dutch, and so is every
text a visitor sees. Those that come from the API are in `api/src/mock/teksten.js`.
