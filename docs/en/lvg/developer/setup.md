---
app: lvg
---

# Run LVG locally

## What you need

- Node.js 24.22.2, the version in `.nvmrc`, with npm 11.10 or newer. Older npm versions ignore the
  rule that a dependency must be 14 days old.
- An Operaton on `http://localhost:8081`, with the login `demo` and `demo`, for the advice. Without
  it the advice shows as not available, and the rest works.

## Start

```bash
npm ci
npm ci --prefix api
npx playwright install chromium   # once, for the walkthroughs
bash scripts/deploy-dmn-local.sh  # puts the decision on the local Operaton
npm run dev
```

`npm run dev` first checks that both installs match their lockfiles, and stops with the command to
run if they do not. The pages are on
[http://localhost:5173/nl/wonen](http://localhost:5173/nl/wonen), and the API on
`http://localhost:5173/api/v1/`. Restart the server after a change in `api/`.

`bash scripts/evaluate-dmn-local.sh` evaluates the four targets on the local Operaton and prints a
row for each. It takes the current R-value and the roof area, `2.8` and `120` unless you give
others. Both scripts refuse any engine but the local one.

## Settings

Put local settings in `.env.local`, which is never committed. The development server passes the
settings that start with `OPERATON_`, `LVG_` and `ALTCHA_` to the API, and turns the scenarios on.
To see the feedback form, add `VITE_FEEDBACK=aan`, `LVG_OMGEVING=lokaal` and an
`ALTCHA_HMAC_KEY` of your own, and restart. Sending then still ends in `Feedback is nu niet
beschikbaar` (503), on purpose: the GitLab settings never reach the local API, so nothing is posted.

To use the public engine, set `OPERATON_BASE_URL=https://operaton.open-regels.nl/engine-rest`. It
needs no login. All settings are in [Pages and settings](../reference/configuration.md).

## A dependency to add

A new direct dependency needs an entry in `dependency-register.json`, or in
`api/dependency-register.json` for the API, and must be at least 14 days old. A check on every pull
request refuses it otherwise. See [Deployment and security](deployment.md#security).
