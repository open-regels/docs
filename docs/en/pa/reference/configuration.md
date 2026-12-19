---
app: pa
---

# Pages and settings

## Pages

| Address | Page | Step |
| --- | --- | --- |
| `/` | Start | – |
| `/situatie` | Personal situation | 1 |
| `/inkomsten` | Sources of income | 2 |
| `/inkomsten/toevoegen` | Add an annuity | 2 |
| `/loonheffingskorting` | The credit per payer | 3 |
| `/loonheffingskorting/:bronId` | State it for one payer | 3 |
| `/inkomen` | Expected income | 4 |
| `/prognose` | Forecast | 5 |
| `/uitleg` | Explanation | 6 |
| `/uitleg/gegevens-en-regels` | The data and the rules | 6 |
| `/uitleg/regelversies` | The versions of the rules. `?vergelijk=` is the version to compare with | 6 |
| `/scenarios` | Options side by side. `?instantie=` is the payer chosen for option B | 7 |
| `/volgende-stap` | What to do now | 8 |
| `/account` | `Mijn account`: what the sandbox is and what it keeps | – |

## Settings of the API

Locally they come from `.env.local`, on the sites from the settings of the Static Web App.

| Setting | Default | What it does |
| --- | --- | --- |
| `OPERATON_BASE_URL` | `http://localhost:8081/engine-rest` | The address of the rule engine |
| `OPERATON_USER`, `OPERATON_PASSWORD` | `demo`, `demo` | The login, only for an engine on your own computer. Another engine gets no login |
| `REGELVERSIES_SPARQL_URL` | none | The `https` address where the published versions of the rules are read. Without it there is no forecast, except with a local engine, which does not use it |
| `PA_SCENARIOS` | `on` locally | `on` lets `X-PA-Scenario` choose an example situation |
| `PA_OMGEVING` | `lokaal` locally | `acc` or `lokaal` switches the feedback operations on. Anything else, also nothing, is off |
| `ALTCHA_HMAC_KEY` | a development key locally | Signs the puzzle in the feedback form. Secret |
| `GITLAB_TOKEN` | none | The token that creates the work item. Secret |
| `GITLAB_PROJECT_PATH` | none | The project that the work items go to |
| `GITLAB_BASE_URL` | `https://git.open-regels.nl` | The GitLab server |

## Settings of the build

| Setting | What it does |
| --- | --- |
| `VITE_SCENARIOS` | `aan` shows the scenario switch. On by default with `npm run dev` |
| `VITE_FEEDBACK` | `aan` builds the feedback form in. On by default with `npm run dev` |
| `VITE_SITE_URL` | The address of the site, for the tab title and the link preview |
| `VITE_BUILD_SHA`, `VITE_BUILD_RUN` | The commit and run number in the yellow band. Without them it says `lokale build` |

## Settings of the scripts

| Setting | Default | What it does |
| --- | --- | --- |
| `LDE_BASE_URL` | `http://localhost:3001/v1` | The Linked Data Explorer, which validates the decisions |
| `OPERATON_PUBLIC_USERNAME`, `OPERATON_PUBLIC_PASSWORD` | none | The login for a deployment to the shared engine |
