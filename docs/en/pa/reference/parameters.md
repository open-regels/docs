---
app: pa
---

# The 2026 figures

The rates, limits and credits that PA calculates with are one set, `2026.2`, in the decision
`parameters_2026`.

!!! warning "Not confirmed"

    The Belastingdienst has not confirmed this set. That is why every forecast is `INDICATIEF`
    at best. The values marked "To be confirmed" were looked up in publications of the
    Belastingdienst. The others are in the functional design.

The amounts are written as the app writes them: `€ 38.883` is thirty-eight thousand euros, and
`17,85%` is a little under eighteen percent.

| Code | Name in the app | Value | Sources | Status |
| --- | --- | --- | --- | --- |
| `eersteSchijfGrens` | Grens eerste schijf, geboren in of na 1946 | € 38.883 | FO, BD-box1 | From the design |
| `eersteSchijfGrensVoor1946` | Grens eerste schijf, geboren vóór 1946 | € 41.123 | FO, BD-box1 | From the design |
| `tweedeSchijfGrens` | Grens tweede schijf | € 78.426 | BD-box1 | To be confirmed |
| `tariefSchijf1Aow` | Tarief eerste schijf, AOW-leeftijd | 17,85% | FO, BD-box1, BD-hk | From the design |
| `tariefSchijf1Belasting` | Waarvan belasting | 8,1% | BD-cijfers, BD-hk | To be confirmed |
| `premieAnw` | Waarvan premie Anw | 0,1% | BD-cijfers, BD-hk | To be confirmed |
| `premieWlz` | Waarvan premie Wlz | 9,65% | BD-cijfers, BD-hk | To be confirmed |
| `premieAow` | Waarvan premie AOW | 0% | BD-cijfers | To be confirmed |
| `tariefSchijf2` | Tarief tweede schijf | 37,56% | FO, BD-cijfers | From the design |
| `tariefSchijf3` | Tarief derde schijf | 49,5% | FO, BD-cijfers | From the design |
| `maximumPremieInkomen` | Maximum premie-inkomen volksverzekeringen | € 38.883 | BD-premies | To be confirmed |
| `ahkMaximum` | Algemene heffingskorting, maximum | € 1.556 | FO, BD-ahk | From the design |
| `ahkAfbouwgrens` | Algemene heffingskorting, afbouw vanaf | € 29.736 | FO, BD-ahk | From the design |
| `ahkAfbouw` | Algemene heffingskorting, afbouwpercentage | 3,195% | FO, BD-ahk | From the design |
| `okMaximum` | Ouderenkorting, maximum | € 2.067 | FO, BD-cijfers | From the design |
| `okAfbouwgrens` | Ouderenkorting, afbouw vanaf | € 46.002 | FO, BD-cijfers | From the design |
| `okAfbouw` | Ouderenkorting, afbouwpercentage | 15% | FO, BD-cijfers | From the design |
| `aokBedrag` | Alleenstaandeouderenkorting | € 540 | FO, BD-cijfers | From the design |
| `akGrens1` | Arbeidskorting, grens eerste deel | € 11.965 | FO, BD-cijfers | From the design |
| `akPercentage1` | Arbeidskorting, percentage eerste deel | 4,156% | FO, BD-cijfers | From the design |
| `akGrens2` | Arbeidskorting, grens tweede deel | € 25.845 | FO, BD-cijfers | From the design |
| `akBasis2` | Arbeidskorting, basisbedrag tweede deel | € 498 | FO, BD-cijfers | From the design |
| `akPercentage2` | Arbeidskorting, percentage tweede deel | 15,483% | FO, BD-cijfers | From the design |
| `akGrens3` | Arbeidskorting, grens derde deel | € 45.592 | FO, BD-cijfers | From the design |
| `akBasis3` | Arbeidskorting, basisbedrag derde deel | € 2.647 | FO, BD-cijfers | From the design |
| `akPercentage3` | Arbeidskorting, percentage derde deel | 0,974% | FO, BD-cijfers | From the design |
| `akBasis4` | Arbeidskorting, basisbedrag vierde deel | € 2.840 | FO, BD-cijfers | From the design |
| `akPercentage4` | Arbeidskorting, afbouwpercentage vierde deel | 3,25% | FO, BD-cijfers | From the design |
| `akGrens4` | Arbeidskorting, nihil vanaf | € 132.920 | FO, BD-cijfers | From the design |
| `zvwTarief` | Bijdrage Zvw, percentage | 4,85% | BD-zvw | To be confirmed |
| `zvwMaximum` | Bijdrage Zvw, maximum bijdrage-inkomen | € 79.409 | BD-zvw | To be confirmed |

The credit for employed people (`arbeidskorting`) counts only for income from work. The example
person has none.

The earlier version `2026.1` is [a made-up example](../features/explanation.md#the-versions-of-the-rules).
It has one figure more, an exemption from the Zvw contribution over the first € 10.000
(`zvwVrijstelling`). That exemption has never existed.

## The sources

All read on 9 December 2026.

| Code | Source |
| --- | --- |
| FO | Integraal functioneel ontwerp MVP PersoonlijkeAssistent v0.2, the functional design. Not published |
| BD-box1 | Belastingdienst, [Box 1](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/boxen_en_tarieven/box_1/box_1){target="_blank" rel="noopener"} |
| BD-cijfers | Belastingdienst, [Cijferbijlage loonheffingen 2026, Uitgave 3](https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b63fd.pdf){target="_blank" rel="noopener"} |
| BD-hk | Belastingdienst, [fisin 2026, Heffingskortingen](https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/heffingskortingen){target="_blank" rel="noopener"} |
| BD-ahk | Belastingdienst, [Tabel algemene heffingskorting 2026](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/heffingskortingen/algemene_heffingskorting/tabel-algemene-heffingskorting-2026){target="_blank" rel="noopener"} |
| BD-premies | Belastingdienst, [Hoeveel moet u betalen (volksverzekeringen)](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/werk_en_inkomen/sociale_verzekeringen/premies_volks_en_werknemersverzekeringen/volksverzekeringen/hoeveel_moet_u_betalen){target="_blank" rel="noopener"} |
| BD-zvw | Belastingdienst, [Percentages Zvw](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/werk_en_inkomen/zorgverzekeringswet/veranderingen-bijdrage-zvw/percentages-zvw){target="_blank" rel="noopener"} |
