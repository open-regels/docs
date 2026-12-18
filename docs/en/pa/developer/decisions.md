---
app: pa
---

# Change the decisions

All rules and figures are in one file, `dmn/pa_prognose_2026.dmn`. The API calls one decision in
it, `pa_prognose_2026`, which calls the others. [What each one does](../reference/decisions.md) is
in the reference.

## The steps

1. Change the model.
2. **Validate it**: `npm run validate:dmn` sends it to the Linked Data Explorer. Errors stop a
   deployment, warnings do not.
3. **Deploy it to your own engine**: `bash scripts/deploy-dmn-local.sh`. It validates first, and
   refuses any other engine.
4. **Test it**: `npm run test:dmn`.
5. If an outcome changed on purpose, [renew the stored traces](testing.md#testing-the-decisions).
6. Does the model give a new reason, action or figure? Add its Dutch text to
   `api/src/mock/teksten.js`. An API test fails if one is missing.

The owner deploys to the shared engine, `operaton.open-regels.nl`, with
`scripts/deploy-dmn-public.sh`. Both sites use that engine, so a new version there affects the
stable site as well. The API reads which version is deployed and names it in the trace. The
versions on the shared engine are listed in
[`dmn/README.md`](https://github.com/open-regels/pa/blob/acc/dmn/README.md){target="_blank" rel="noopener"}.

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
