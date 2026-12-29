---
app: lvg
---

# De beslissing

`bereken_isolatie_opties` is één beslistabel met vier regels, één per doel-R-waarde: 3,0, 4,0, 6,0
en 8,0. De API evalueert hem één keer per doel en krijgt elke keer één regel terug (hit policy
`COLLECT`). Elke regel geldt als de huidige R-waarde 0 of meer is en de dakoppervlakte meer dan 0.

## De invoer

| Invoer | Wat het is | Waarde |
| --- | --- | --- |
| `huidige_r_waarde` | De huidige R-waarde van het dak | Uit de gebouwgegevens, zoals 2,8 |
| `dak_oppervlakte_m2` | De oppervlakte van het dak zelf, niet van de vloer | Uit de gebouwgegevens, zoals 120 |
| `doel_r_waarde` | Het doel | 3,0, 4,0, 6,0 of 8,0 |
| `lambda_w_mk` | Warmtegeleiding van het isolatiemateriaal, W/m·K | 0,035 |
| `materiaal_cost_per_m3` | Materiaal, per m³ | € 80 |
| `install_cost_per_m2_per_100mm` | Arbeid, per m² per 100 mm | € 25 |
| `subsidie_per_m2` | ISDE-subsidie voor dakisolatie, per m² | € 16,25 |
| `subsidie_min_rd` | De kleinste extra R-waarde met subsidie | 3,5 |
| `subsidie_min_m2` | De kleinste dakoppervlakte met subsidie | 20 m² |
| `subsidie_max_m2` | De grootste oppervlakte waarover subsidie wordt betaald | 200 m² |
| `graaddagen` | Graaddagen per jaar | 2.900 |
| `kwh_per_m3_gas` | Warmte per m³ gas | 8,8 kWh |
| `gasprijs_per_m3` | Gasprijs | € 1,40 |

De cijfers staan in de API (`api/src/operaton/parameters.js`), niet in de beslissing, en de pagina
toont ze onder `Hoe hebben we dit berekend?`. De subsidie volgt de ISDE 2026 voor één maatregel. De
graaddagen, de warmte per m³ en de gasprijs zijn aannames van deze proefomgeving.

## De uitvoer

| Uitvoer | Hoe die wordt berekend |
| --- | --- |
| `delta_r` | Doel min huidige R-waarde |
| `extra_dikte_mm` | `delta_r` × λ × 1000 |
| `materiaal_kosten`, `installatie_kosten`, `totale_kosten` | De hoeveelheid materiaal maal de prijs, de arbeid per 100 mm per m², en die twee samen |
| `subsidie` | De subsidie per m² over de dakoppervlakte, hooguit 200 m², en nooit meer dan de kosten. Alleen als `delta_r` minstens 3,5 is en het dak minstens 20 m²; anders 0 |
| `netto_kosten` | Kosten min subsidie |
| `besparing_jaar` | Dakoppervlakte × (1 / huidig − 1 / doel) × graaddagen × 24 / 1000 / warmte per m³ × gasprijs |
| `terugverdientijd` | Nettokosten / besparing, op één decimaal. Leeg als er niets wordt bespaard |
| `aanbevolen`, `aanbeveling` | Waar voor het laagste doel met subsidie, met de reden |

De regel over de voorwaarde op de pagina zegt `dak 20 tot 200 m²`. De beslissing heeft geen
bovengrens voor het dak, alleen voor de oppervlakte waarover subsidie wordt betaald
([open-regels/lvg#81](https://github.com/open-regels/lvg/issues/81){target="_blank" rel="noopener"}).

## Afronden

De API rondt de bedragen af op hele euro's en de terugverdientijd op één decimaal. `delta_r`,
`materiaal_kosten` en `installatie_kosten` gebruikt hij niet; de pagina toont het totaal.

## Het voorbeelddak

Voor `Voorbeeldlaan 73 B` (R 2,8, 120 m²) adviseert de beslissing R 8,0: € 7.207 aan kosten,
€ 1.950 subsidie, € 5.257 na subsidie, € 308 besparing per jaar, en 17,1 jaar om dat terug te
verdienen. R 3,0, 4,0 en 6,0 krijgen geen subsidie, omdat de extra R-waarde kleiner is dan 3,5.
