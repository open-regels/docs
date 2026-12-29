---
app: lvg
---

# The decision

`bereken_isolatie_opties` is one decision table with four rules, one for each target R-value:
3,0, 4,0, 6,0 and 8,0. The API evaluates it once per target and gets one row back each time
(hit policy `COLLECT`). Every rule applies when the current R-value is 0 or more and the roof area
is more than 0.

## The input

| Input | What it is | Value |
| --- | --- | --- |
| `huidige_r_waarde` | The current R-value of the roof | From the building data, such as 2,8 |
| `dak_oppervlakte_m2` | The area of the roof itself, not of the floor | From the building data, such as 120 |
| `doel_r_waarde` | The target | 3,0, 4,0, 6,0 or 8,0 |
| `lambda_w_mk` | Thermal conductivity of the insulation, W/m·K | 0,035 |
| `materiaal_cost_per_m3` | Material, per m³ | € 80 |
| `install_cost_per_m2_per_100mm` | Labour, per m² per 100 mm | € 25 |
| `subsidie_per_m2` | ISDE subsidy for roof insulation, per m² | € 16,25 |
| `subsidie_min_rd` | The least extra R-value that gets subsidy | 3,5 |
| `subsidie_min_m2` | The least roof area that gets subsidy | 20 m² |
| `subsidie_max_m2` | The most roof area that subsidy is paid for | 200 m² |
| `graaddagen` | Heating degree days per year | 2.900 |
| `kwh_per_m3_gas` | Heat per m³ of gas | 8,8 kWh |
| `gasprijs_per_m3` | Gas price | € 1,40 |

The figures are in the API (`api/src/operaton/parameters.js`), not in the decision, and the page
shows them under `Hoe hebben we dit berekend?`. The subsidy follows ISDE 2026 for one measure. The
degree days, the heat per m³ and the gas price are assumptions of this sandbox.

## The output

| Output | How it is calculated |
| --- | --- |
| `delta_r` | Target minus current R-value |
| `extra_dikte_mm` | `delta_r` × λ × 1000 |
| `materiaal_kosten`, `installatie_kosten`, `totale_kosten` | The volume of material times its price, the labour per 100 mm per m², and both together |
| `subsidie` | The subsidy per m² over the roof area, at most 200 m², and never more than the costs. Only when `delta_r` is at least 3,5 and the roof at least 20 m²; otherwise 0 |
| `netto_kosten` | Costs minus subsidy |
| `besparing_jaar` | Roof area × (1 / current − 1 / target) × degree days × 24 / 1000 / heat per m³ × gas price |
| `terugverdientijd` | Net costs / saving, to one decimal. Empty when nothing is saved |
| `aanbevolen`, `aanbeveling` | True for the lowest target that gets subsidy, with the reason |

The page's own line about the condition says `dak 20 tot 200 m²`. The decision has no upper limit
for the roof, only for the area the subsidy is paid for
([open-regels/lvg#81](https://github.com/open-regels/lvg/issues/81){target="_blank" rel="noopener"}).

## Rounding

The API rounds the amounts to whole euros and the payback time to one decimal. It uses
`delta_r`, `materiaal_kosten` and `installatie_kosten` not at all; the page shows the total.

## The example roof

For `Voorbeeldlaan 73 B` (R 2,8, 120 m²) the decision recommends R 8,0: € 7.207 in costs,
€ 1.950 subsidy, € 5.257 after subsidy, € 308 saved a year, and 17,1 years to earn it back.
R 3,0, 4,0 and 6,0 get no subsidy, because the extra R-value is less than 3,5.
