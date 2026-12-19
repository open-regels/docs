---
app: pa
---

# Run PA locally

## What you need

- Node.js in the version that `.nvmrc` names, with npm 11.10 or newer;
- a local Operaton on `http://localhost:8081`, for every page that calculates;
- the backend of the Linked Data Explorer on `http://localhost:3001`, only to
  [deploy the decisions](decisions.md).

Without Operaton the app starts and the first steps work, but there is no forecast.

## Start

```bash
git clone https://github.com/open-regels/pa.git
cd pa
npm ci
npm ci --prefix api
bash scripts/deploy-dmn-local.sh   # the decisions, to your own Operaton
npm run dev
```

The app is on `http://localhost:5173` and the API on `http://localhost:5173/api/v1/`. One command
runs both. After a change in `api/`, restart it.

A local engine has no publication to follow. Instead, the API looks on your own engine for the version
that `api/src/regels/opgenomen.js` names. So run `deploy-dmn-local.sh` again when you update the code and
the rules have a new version. Otherwise there is no forecast.

## Settings

Everything has a default that fits the setup above. To change one, put it in `.env.local`, which
Git ignores. The most used ones:

| Setting | Default | For |
| --- | --- | --- |
| `OPERATON_BASE_URL` | `http://localhost:8081/engine-rest` | Another rule engine |
| `OPERATON_USER`, `OPERATON_PASSWORD` | the demo login of Operaton | The login of a local engine. PA never sends it to another one |
| `LDE_BASE_URL` | `http://localhost:3001/v1` | The service that validates the decisions |

[All settings](../reference/configuration.md) are in the reference.

!!! note "The feedback form locally"

    The form is visible, but sending ends in an error as long as there is no GitLab token. That is
    intended. Do not set `PA_OMGEVING` in `.env.local`: the walkthroughs of the stable build expect
    it to be absent.

## A dependency to add

Use `npm install`, never a manual change to the lockfile. Versions younger than 14 days are
refused, and a new direct dependency needs an assessment in `dependency-register.json`, or in
`api/dependency-register.json` for the API.
