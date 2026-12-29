---
app: lvg
---

# Architecture

LVG is a React front end, a small API and one DMN decision. Each has one job: **the API decides
what a page may show and offer, the decision calculates the advice, the pages present.** That
division follows the conditions Logius sets for content in MijnOverheid: no business logic in the
front end.

```mermaid
flowchart LR
  subgraph swa["Azure Static Web App"]
    frame["Stand-in frame<br/>src/frame"] --> pages["Pages<br/>React, TypeScript"]
    pages -->|"/api/v1"| api["LVG API<br/>Azure Functions, Node 22"]
    api --> registers["Simulated registers"]
    api --> sandbox["Sandbox<br/>in memory, per tab"]
  end
  api -->|"evaluate"| engine["Operaton<br/>bereken_isolatie_opties"]
  api -.->|"feedback, acceptance only"| gitlab["GitLab"]
```

## One request

1. A page's route loader asks for, for example, `GET /api/v1/woningen/w-7f3a/dakisolatie`. It sends
   `Accept-Language: nl`, the chosen situation in `X-LVG-Scenario`, and the tab's id in
   `X-LVG-Sessie`.
2. The API reads the roof from the simulated registers.
3. It evaluates `bereken_isolatie_opties` on Operaton four times at once, once for each target.
4. It rounds the amounts, decides which actions the page may offer, and maps the result to
   [the contract](../reference/api.md).
5. The front end checks the answer against its copy of the contract, and the page shows it. After
   15 seconds without an answer it gives up.

When Operaton does not answer, the API still answers 200, with the advice marked
`niet-beschikbaar` and a message. There is no fallback calculation.

## Rules the code keeps

| Rule | How it is kept |
| --- | --- |
| No business logic in `src/` | Statuses, amounts, texts and the actions a page offers (`acties`) come from the API |
| Only `src/api/` makes requests | ESLint refuses `fetch` anywhere else |
| Pages never import the frame | ESLint refuses it; the frame can be left out of a build |
| Contract first | A field is in `api/openapi.yaml`, with an example, before code uses it. The API's tests check every answer against it |
| Strict content security policy | No inline scripts or styles. LUX's styles are moved into a stylesheet at build time |
| No engine address in the browser | The build check refuses the Operaton addresses, the local login and the GitLab settings in the files for the browser |

## The repository

| Folder | What is in it |
| --- | --- |
| `src/` | The front end: `api/`, `pages/`, `features/`, `components/` (on LUX), `frame/` and `lib/` |
| `api/` | The contract, the router, the resources, the simulated registers, the sandbox and the Operaton client. A package of its own |
| `dmn/` | The decision, `bereken_isolatie_opties.dmn` |
| `e2e/` | The walkthroughs in a real browser |
| `vite/` | Vite plugins: the API during development, LUX's styles, the headers, the preview cards |
| `scripts/` | The dependency and supply-chain checks, the bundle check and the Operaton scripts |
| `docs/` | The designs, the wireframes, the runbook and the bills of materials (SBOMs) |
