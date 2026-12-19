---
app: pa
---

# Change the decisions

All rules and figures are in one file, `dmn/pa_prognose_2026.dmn`. The API calls one decision in
it, `pa_prognose_2026`, which calls the others. [What each one does](../reference/decisions.md) is
in the reference.

The rules have a version number, now `2026.2`. PA calculates with the version that is **published**
as the current one, not with the newest one on the engine. So a change has two parts: make and test
the new version, and then publish it.

## Make a new version

1. Change the model, and give it the next number: the version tag of `pa_prognose_2026` and the `id`
   of the set of figures.
2. **Validate it**: `npm run validate:dmn` sends it to the Linked Data Explorer. Errors stop a
   deployment, warnings do not. It also checks the models in `publications/`.
3. **Deploy it to your own engine**: `bash scripts/deploy-dmn-local.sh`. It validates first, and
   refuses any other engine. It also deploys the earlier versions in `publications/`.
4. **Test it**: `npm run test:dmn`.
5. If an outcome changed on purpose, [renew the stored traces](testing.md#testing-the-decisions).
6. Does the model give a new reason or action? Add its Dutch text to `api/src/mock/teksten.js`. A
   new figure needs a `naam` in the model.

## Publish it

The owner publishes with the TTL App, the CPSV Editor. It deploys the model to the shared engine,
`operaton.open-regels.nl`, and publishes the rules in TriplyDB, with the list of versions and the
deployment that belongs to each.

- **Both sites follow the same publication.** A new version counts on acceptance and on the stable
  site within five minutes, without a release or a restart.
- **A deployment alone changes nothing** on either site. `scripts/deploy-dmn-public.sh` is only for
  trying a model on the shared engine.
- **The deployment of a published version has to stay on the engine**, also for an earlier version.
  Without it, that version gives no forecast.

Afterwards the version gets a folder in `publications/` and a line in
`api/src/regels/opgenomen.js`, the list that a local engine uses. `npm run test:api` checks that the
two agree. All steps are in
[`publications/README.md`](https://github.com/open-regels/pa/blob/acc/publications/README.md){target="_blank" rel="noopener"}.

## Things to know about FEEL on Operaton

- **A typing error in a function name is not an error.** The result is `null`, without a message.
  So test every expression.
- **Recursion inside a context also gives `null`.** The model does without.
- **Use `date(x).month`**, not `month of`.
- **`<variable>` comes before `<informationRequirement>`** in the file. Otherwise Operaton
  refuses it.
- **The order of the keys in a result is not fixed.** Compare results as objects.

## How the API sends the data

Lists go as a `Json` variable with the list as text, and dates as a `String` in the form
`2026-08-31`. A missing value goes as `null`, and comes back as `null`.
