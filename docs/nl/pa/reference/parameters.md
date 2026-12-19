---
app: pa
---

# De cijfers voor 2026

De tarieven, grenzen en kortingen waarmee PA rekent, vormen samen één set: `2026.2`. Die staat in
de beslissing `parameters_2026`.

!!! warning "Nog niet bevestigd"

    De Belastingdienst heeft deze set nog niet bevestigd. Daarom is elke prognose op zijn best
    `INDICATIEF`. De waarden met "Te bevestigen" zijn opgezocht in publicaties van de
    Belastingdienst. De andere staan in het functioneel ontwerp.

| Code | Naam in de app | Waarde | Bronnen | Status |
| --- | --- | --- | --- | --- |
| `eersteSchijfGrens` | Grens eerste schijf, geboren in of na 1946 | € 38.883 | FO, BD-box1 | Uit het ontwerp |
| `eersteSchijfGrensVoor1946` | Grens eerste schijf, geboren vóór 1946 | € 41.123 | FO, BD-box1 | Uit het ontwerp |
| `tweedeSchijfGrens` | Grens tweede schijf | € 78.426 | BD-box1 | Te bevestigen |
| `tariefSchijf1Aow` | Tarief eerste schijf, AOW-leeftijd | 17,85% | FO, BD-box1, BD-hk | Uit het ontwerp |
| `tariefSchijf1Belasting` | Waarvan belasting | 8,1% | BD-cijfers, BD-hk | Te bevestigen |
| `premieAnw` | Waarvan premie Anw | 0,1% | BD-cijfers, BD-hk | Te bevestigen |
| `premieWlz` | Waarvan premie Wlz | 9,65% | BD-cijfers, BD-hk | Te bevestigen |
| `premieAow` | Waarvan premie AOW | 0% | BD-cijfers | Te bevestigen |
| `tariefSchijf2` | Tarief tweede schijf | 37,56% | FO, BD-cijfers | Uit het ontwerp |
| `tariefSchijf3` | Tarief derde schijf | 49,5% | FO, BD-cijfers | Uit het ontwerp |
| `maximumPremieInkomen` | Maximum premie-inkomen volksverzekeringen | € 38.883 | BD-premies | Te bevestigen |
| `ahkMaximum` | Algemene heffingskorting, maximum | € 1.556 | FO, BD-ahk | Uit het ontwerp |
| `ahkAfbouwgrens` | Algemene heffingskorting, afbouw vanaf | € 29.736 | FO, BD-ahk | Uit het ontwerp |
| `ahkAfbouw` | Algemene heffingskorting, afbouwpercentage | 3,195% | FO, BD-ahk | Uit het ontwerp |
| `okMaximum` | Ouderenkorting, maximum | € 2.067 | FO, BD-cijfers | Uit het ontwerp |
| `okAfbouwgrens` | Ouderenkorting, afbouw vanaf | € 46.002 | FO, BD-cijfers | Uit het ontwerp |
| `okAfbouw` | Ouderenkorting, afbouwpercentage | 15% | FO, BD-cijfers | Uit het ontwerp |
| `aokBedrag` | Alleenstaandeouderenkorting | € 540 | FO, BD-cijfers | Uit het ontwerp |
| `akGrens1` | Arbeidskorting, grens eerste deel | € 11.965 | FO, BD-cijfers | Uit het ontwerp |
| `akPercentage1` | Arbeidskorting, percentage eerste deel | 4,156% | FO, BD-cijfers | Uit het ontwerp |
| `akGrens2` | Arbeidskorting, grens tweede deel | € 25.845 | FO, BD-cijfers | Uit het ontwerp |
| `akBasis2` | Arbeidskorting, basisbedrag tweede deel | € 498 | FO, BD-cijfers | Uit het ontwerp |
| `akPercentage2` | Arbeidskorting, percentage tweede deel | 15,483% | FO, BD-cijfers | Uit het ontwerp |
| `akGrens3` | Arbeidskorting, grens derde deel | € 45.592 | FO, BD-cijfers | Uit het ontwerp |
| `akBasis3` | Arbeidskorting, basisbedrag derde deel | € 2.647 | FO, BD-cijfers | Uit het ontwerp |
| `akPercentage3` | Arbeidskorting, percentage derde deel | 0,974% | FO, BD-cijfers | Uit het ontwerp |
| `akBasis4` | Arbeidskorting, basisbedrag vierde deel | € 2.840 | FO, BD-cijfers | Uit het ontwerp |
| `akPercentage4` | Arbeidskorting, afbouwpercentage vierde deel | 3,25% | FO, BD-cijfers | Uit het ontwerp |
| `akGrens4` | Arbeidskorting, nihil vanaf | € 132.920 | FO, BD-cijfers | Uit het ontwerp |
| `zvwTarief` | Bijdrage Zvw, percentage | 4,85% | BD-zvw | Te bevestigen |
| `zvwMaximum` | Bijdrage Zvw, maximum bijdrage-inkomen | € 79.409 | BD-zvw | Te bevestigen |

De arbeidskorting telt alleen voor inkomen uit werk. De voorbeeldpersoon heeft dat niet.

De eerdere versie `2026.1` is [een verzonnen voorbeeld](../features/explanation.md#de-versies-van-de-regels).
Daarin staat één cijfer meer: een vrijstelling van de bijdrage Zvw over de eerste € 10.000
(`zvwVrijstelling`). Die vrijstelling heeft nooit bestaan.

## De bronnen

Allemaal geraadpleegd op 9 december 2026.

| Code | Bron |
| --- | --- |
| FO | Integraal functioneel ontwerp MVP PersoonlijkeAssistent v0.2. Niet gepubliceerd |
| BD-box1 | Belastingdienst, [Box 1](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/boxen_en_tarieven/box_1/box_1){target="_blank" rel="noopener"} |
| BD-cijfers | Belastingdienst, [Cijferbijlage loonheffingen 2026, Uitgave 3](https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b63fd.pdf){target="_blank" rel="noopener"} |
| BD-hk | Belastingdienst, [fisin 2026, Heffingskortingen](https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/heffingskortingen){target="_blank" rel="noopener"} |
| BD-ahk | Belastingdienst, [Tabel algemene heffingskorting 2026](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/heffingskortingen/algemene_heffingskorting/tabel-algemene-heffingskorting-2026){target="_blank" rel="noopener"} |
| BD-premies | Belastingdienst, [Hoeveel moet u betalen (volksverzekeringen)](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/werk_en_inkomen/sociale_verzekeringen/premies_volks_en_werknemersverzekeringen/volksverzekeringen/hoeveel_moet_u_betalen){target="_blank" rel="noopener"} |
| BD-zvw | Belastingdienst, [Percentages Zvw](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/werk_en_inkomen/zorgverzekeringswet/veranderingen-bijdrage-zvw/percentages-zvw){target="_blank" rel="noopener"} |
