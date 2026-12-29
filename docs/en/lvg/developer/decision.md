---
app: lvg
---

# Change the decision

The advice comes from one decision, `bereken_isolatie_opties`, in
`dmn/bereken_isolatie_opties.dmn`. What it calculates is in [the reference](../reference/decision.md).

## Make a change

1. Change the DMN file.
2. Put it on the local Operaton: `bash scripts/deploy-dmn-local.sh`. The script prints the
   deployment and the version of the decision; a deployment of an unchanged file is skipped.
3. Check the outcome: `bash scripts/evaluate-dmn-local.sh 2.8 120`, with the current R-value and the
   roof area.
4. Run `npm run test:api`, and the walkthrough `dakisolatie`.

Putting the decision on the public engine, `operaton.open-regels.nl`, is a step for the owner of
LVG. Both sites and the walkthroughs in the pipeline use that engine, so a new version reaches both
sites at the same time.

## A new input or figure

The figures, such as the gas price, are not in the decision: the API sends them with every
evaluation. A new input therefore also means a change in `api/src/operaton/parameters.js`, the type
of the variable in `api/src/operaton/client.js`, and the list of figures the page shows under
`Hoe hebben we dit berekend?` (`api/src/resources/dakisolatie.js`).

## How the API calls it

For each of the four targets, R 3,0, 4,0, 6,0 and 8,0, the API sends one evaluation to
`/decision-definition/key/bereken_isolatie_opties/evaluate`, all four at once, each with a limit of
10 seconds. It uses the newest version on the engine. An answer without a number for the extra
thickness, the costs, the subsidy, the net costs or the saving counts as a failure, and the whole
advice is then `niet-beschikbaar`.
