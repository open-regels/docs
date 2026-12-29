---
app: lvg
---

# Pages and settings

## Pages

| Address | Page |
| --- | --- |
| `/` | Leads to `/nl/wonen` |
| `/nl/wonen` | `Wonen` |
| `/nl/wonen/koopwoningen` | `Koopwoningen` |
| `/nl/wonen/koopwoningen/<id>` | One property |
| `…/<id>/kadaster`, `…/<id>/woz`, `…/<id>/energielabel` | Its land registry, WOZ and energy label data |
| `…/<id>/energielabel/dakisolatie` | The advice |
| `…/dakisolatie/aannemer` | `Kies een aannemer` |
| `…/dakisolatie/toestemming?aannemer=<id>` | The consent. Without a known contractor, back to the choice |
| `…/dakisolatie/toestemming/<kenmerk>` | `Toestemming geregistreerd` |
| `/nl/toestemmingen`, `?tab=verlopen` | `Mijn toestemmingen` |
| `/nl/toestemmingen/<kenmerk>` | One consent |
| `…/<kenmerk>/intrekken`, `…/<kenmerk>/ingetrokken` | Withdrawing it, and the confirmation |
| `/nl/wonen/beheer-gegevens…` | The old address of `Toestemmingen`; leads there |
| `/nl/wonen/nog-niet-beschikbaar` | `Nog niet beschikbaar` |
| Any other address | `Pagina niet gevonden` |

`?kader=uit` after any address shows the page without the frame.

## Settings of the API

The settings stay on the server. On Azure they are app settings of the Static Web App; locally,
lines in `.env.local`.

| Setting | Default | What it does |
| --- | --- | --- |
| `OPERATON_BASE_URL` | Locally `http://localhost:8081/engine-rest`. On Azure none | The rule engine. Without it the advice is not available |
| `OPERATON_USER`, `OPERATON_PASSWORD` | `demo`, for the local engine only | The login of the engine. The public engine needs none |
| `LVG_SCENARIOS` | Locally `on`. On Azure off | `on` lets `X-LVG-Scenario` choose the situation |
| `LVG_OMGEVING` | None | `acc` or `lokaal` opens the feedback operations. It is also the label of the work item |
| `ALTCHA_HMAC_KEY` | None | Signs and checks the puzzle of the feedback form |
| `GITLAB_TOKEN`, `GITLAB_PROJECT_PATH` | None | Where feedback goes: the project `showcases/lvg` |
| `GITLAB_BASE_URL` | `https://git.open-regels.nl` | The GitLab server |

Without a feedback setting the feedback operations answer 503, and without `LVG_OMGEVING` 404.

## Settings of the build

| Setting | What it does |
| --- | --- |
| `VITE_FEEDBACK` | `aan` puts the feedback form in the build. `npm run build:feedback` sets it |
| `VITE_SITE_URL` | The address of the site: the `ACC · ` prefix and the preview card follow from it |
| `VITE_FRAME` | `off` builds the pages without the frame |
| `VITE_BUILD_SHA`, `VITE_BUILD_RUN` | The commit and run number in the build line. Without them it says `local build` |

[What each site sets](../developer/deployment.md#what-differs-per-site) is on the deployment page.

## Settings of the scripts

`scripts/deploy-dmn-local.sh` and `scripts/evaluate-dmn-local.sh` use `OPERATON_BASE_URL`,
`OPERATON_USER` and `OPERATON_PASSWORD` too, and refuse any engine but the one on `localhost:8081`.
